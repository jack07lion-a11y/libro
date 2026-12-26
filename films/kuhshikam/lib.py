import bpy,numpy as np,math
from mathutils import Vector
S_='/tmp/claude-0/s/480294628634/scratchpad/'
def mesh(n,V,Fs,attrs={},mat=None,smooth=True,link=True,col=None):
    """Fs: list of face arrays (tri / quad)"""
    m=bpy.data.meshes.new(n);V=np.asarray(V,np.float32);m.vertices.add(len(V));m.vertices.foreach_set('co',V.ravel());li=np.concatenate([np.asarray(F,np.int32).ravel() for F in Fs]);cnt=np.concatenate([np.full(len(F),np.asarray(F).shape[1],np.int32) for F in Fs])
    m.loops.add(len(li));m.loops.foreach_set('vertex_index',li);m.polygons.add(len(cnt));m.polygons.foreach_set('loop_start',np.r_[0,np.cumsum(cnt)[:-1]].astype(np.int32));m.update(calc_edges=True)
    if smooth: m.shade_smooth()
    for k,a in attrs.items():
        a=np.asarray(a,np.float32);v=a.ndim==2;x=m.attributes.new(k,'FLOAT_VECTOR' if v else 'FLOAT','POINT');x.data.foreach_set('vector' if v else 'value',a.ravel())
    if mat: m.materials.append(mat)
    if not link: return m
    o=bpy.data.objects.new(n,m);(col or bpy.context.scene.collection).objects.link(o);return o
class NT:
    def __init__(s,name,mat=None):
        s.m=mat or bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=s.t.nodes.get('Principled BSDF');s.out=s.t.nodes.get('Material Output')
    def n(s,k,_in={},**kw):
        x=s.t.nodes.new('ShaderNode'+k)
        for a,b in kw.items(): setattr(x,a,b)
        for a,b in _in.items(): s.l(b,x.inputs[a])
        return x
    def l(s,b,i):
        if isinstance(b,bpy.types.NodeSocket): s.t.links.new(b,i)
        else: i.default_value=b
    def math(s,op,a,b=0.,c=None,clamp=False):
        x=s.n('Math',operation=op,use_clamp=clamp);s.l(a,x.inputs[0]);s.l(b,x.inputs[1])
        if c is not None: s.l(c,x.inputs[2])
        return x.outputs[0]
    def vm(s,op,a,b=(0,0,0)): x=s.n('VectorMath',operation=op);s.l(a,x.inputs[0]);s.l(b,x.inputs[1]);return x.outputs[0]
    def mix(s,f,a,b,mode='MIX'): x=s.n('Mix',data_type='RGBA',blend_type=mode);s.l(f,x.inputs[0]);s.l(a,x.inputs[6]);s.l(b,x.inputs[7]);return x.outputs[2]
    def attr(s,k,o='Fac'): return s.n('Attribute',attribute_name=k).outputs[o]
    def noise(s,v,sc,de=5.,ro=.6,di=0.,**k): return s.n('TexNoise',{'Vector':v,'Scale':sc,'Detail':de,'Roughness':ro,'Distortion':di},**k).outputs[0]
    def rng(s,v,a,b,c=0.,d=1.): x=s.n('MapRange',{0:v,1:a,2:b,3:c,4:d});return x.outputs[0]
    def ramp(s,f,st):
        x=s.n('ValToRGB',{'Fac':f});e=x.color_ramp.elements
        while len(e)<len(st): e.new(.5)
        for q,(p,c) in zip(e,st): q.position=p;q.color=(*c,1) if len(c)==3 else c
        return x.outputs[0]
    def xyz(s,v): return s.n('SeparateXYZ',{0:v}).outputs
    def comb(s,x,y,z): return s.n('CombineXYZ',{0:x,1:y,2:z}).outputs[0]
def crowd_mat():
    s=NT('crowd');re=s.attr('rest','Vector');C=s.attr('C','Vector');cl=s.attr('cls');rnd=s.n('ObjectInfo').outputs['Random'];isc=s.math('MULTIPLY',s.math('GREATER_THAN',cl,.5),s.math('LESS_THAN',cl,1.8));iss=s.math('LESS_THAN',cl,.5);ism=s.math('MULTIPLY',s.math('GREATER_THAN',cl,2.6),s.math('LESS_THAN',cl,3.4))
    hs=s.n('HueSaturation',{'Hue':s.math('ADD',.5,s.math('MULTIPLY',s.math('MULTIPLY',s.math('SUBTRACT',rnd,.5),.16),isc)),'Saturation':.85,'Value':s.math('ADD',.62,s.math('MULTIPLY',s.math('FRACT',s.math('MULTIPLY',rnd,17.3)),.55)),'Color':C}).outputs[0]
    d=s.noise(re,7.,6.);g=s.noise(s.vm('MULTIPLY',re,(130,130,90)),1.,2.);z=s.xyz(re)[2]
    c=s.mix(isc,s.mix(iss,C,s.n('HueSaturation',{'Saturation':1.05,'Value':.85,'Color':C}).outputs[0]),hs);dirt=s.math('MULTIPLY',s.rng(d,.42,.68),s.rng(z,.9,.15,.25,.95));c=s.mix(s.math('MULTIPLY',dirt,.8),c,(.045,.032,.022,1));c=s.mix(s.math('MULTIPLY',isc,.35),c,s.mix(1.,c,s.ramp(g,[(.35,(.35,.35,.35)),(.65,(1.3,1.3,1.3))]),'MULTIPLY'))
    c=s.mix(1.,c,s.mix(iss,(.56,.55,.56,1),(.80,.76,.74,1)),'MULTIPLY');s.l(c,s.b.inputs['Base Color']);s.l(ism,s.b.inputs['Metallic']);s.l(s.math('ADD',.85,s.math('ADD',s.math('MULTIPLY',ism,-.47),s.math('MULTIPLY',iss,-.36))),s.b.inputs['Roughness']);s.l(s.math('MULTIPLY',isc,.12),s.b.inputs['Sheen Weight'])
    wr=s.noise(s.vm('MULTIPLY',re,(1,1,.45)),16.,4.,.55,1.2);s.l(s.n('Bump',{'Height':s.math('MULTIPLY',wr,s.math('ADD',.15,s.math('MULTIPLY',isc,.85))),'Strength':.8,'Distance':.035}).outputs[0],s.b.inputs['Normal']);return s.m
def cam(loc,tgt,hfov,rx=1080,ry=1920):
    sc=bpy.context.scene;c=bpy.data.cameras.new('cam');o=bpy.data.objects.new('cam',c);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=18/math.tan(math.radians(hfov/2));c.clip_end=2000;sc.camera=o;sc.render.resolution_x=rx;sc.render.resolution_y=ry;return o
def light(t,loc,tgt,e,col,size=1.):
    l=bpy.data.lights.new('l',t);l.energy=e;l.color=col;o=bpy.data.objects.new('l',l);bpy.context.scene.collection.objects.link(o);o.location=loc
    if t!='POINT': o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if t=='AREA': l.size=size
    elif t=='SUN': l.angle=size
    else: l.shadow_soft_size=size
    return o
def setup(spp):
    sc=bpy.context.scene;r=sc.render;r.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.03;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2;sc.cycles.transparent_max_bounces=12;sc.cycles.sample_clamp_indirect=3;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False;r.use_persistent_data=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';return sc
