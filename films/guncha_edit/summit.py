"""tog' cho'qqisi: qoya, bulutlar dengizi, uzoq qorli tog'lar, uch xil osmon"""
import gpath
import world as WD
from world import *
from summit_g import ground,g
def pinnacle():
    nr,na=640,1500;r=np.concatenate([np.linspace(0.001,4.,330),np.geomspace(4.02,40,nr-330)]);a=np.linspace(0,2*np.pi,na,endpoint=False);Rr,A=np.meshgrid(r,a,indexing='ij');x,y=Rr*np.cos(A),Rr*np.sin(A);z=ground(x,y)
    # broken faces: planes cut by a 3D cell pattern, pushed out of the wall (nothing moves under the feet)
    from scipy.spatial import cKDTree
    P3=np.c_[x.ravel(),y.ravel(),z.ravel()];w=(ss(.75,1.7,Rr)).ravel();rg_=np.random.default_rng(4);dsp=np.zeros(len(P3))
    for sc,am in((1.5,.42),(.55,.17),(.21,.055)):
        n=int(min(60000,26*26*30/sc**3*.35));lo,hi=np.array([-13,-13,-24]),np.array([13,13,1.5]);c=rg_.uniform(lo,hi,(n,3));nv=rg_.normal(size=(n,3));nv/=np.linalg.norm(nv,axis=1,keepdims=True);h=rg_.random(n);q=P3*[1,1,1.35]+.35*sc*np.c_[vn(P3[:,0]*1.3/sc,P3[:,2]*1.3/sc,1),vn(P3[:,1]*1.3/sc,P3[:,2]*1.3/sc,2),vn(P3[:,0]*1.3/sc,P3[:,1]*1.3/sc,3)];d,k=cKDTree(c).query(q,k=1,workers=2);dsp+=am*((h[k]-.5)*1.1+((q-c[k])*nv[k]).sum(1)/sc*.9)
    out=np.c_[np.cos(A).ravel(),np.sin(A).ravel(),np.full(A.size,.25)];wl=ss(.9,2.2,Rr).ravel();up=np.array([0,0,1.]);P3=P3+dsp[:,None]*w[:,None]*(out*wl[:,None]+up*(1-wl[:,None])*.45);x,y,z=[P3[:,q].reshape(A.shape) for q in range(3)]
    i=np.arange(nr*na).reshape(nr,na);j=np.roll(i,-1,1);F=np.stack([i[:-1],i[1:],j[1:],j[:-1]],-1).reshape(-1,4)
    m=M('rock');m.s(Roughness=.82);geo=m.n('ShaderNodeNewGeometry');P=geo.outputs['Position']
    def nz(sc,d,rg=.6,**k): q=m.n('ShaderNodeTexNoise',i_Scale=sc,i_Detail=d,i_Roughness=rg);m.l(P,q.inputs['Vector']);return q.outputs[0]
    def ma(op,a,b):
        q=m.n('ShaderNodeMath',operation=op)
        for k,v in enumerate((a,b)):
            if isinstance(v,(int,float)): q.inputs[k].default_value=v
            else: m.l(v,q.inputs[k])
        return q.outputs[0]
    n1,n2,n3=nz(1.1,8.),nz(9.,9.,.68),nz(48.,5.,.7);v=m.n('ShaderNodeTexNoise',i_Scale=1.0,i_Detail=9.,i_Roughness=.72,i_Distortion=.8);mpv=m.n('ShaderNodeMapping');mpv.inputs['Scale'].default_value=(.7,.9,1.9);mpv.inputs['Rotation'].default_value=(.35,.22,0);m.l(P,mpv.inputs[0]);m.l(mpv.outputs[0],v.inputs['Vector']);crack=ramp(m,[(0,(0,0,0)),(.36,(.10,.10,.10)),(.47,(.95,.95,.95)),(.56,(.45,.45,.45)),(1,(1,1,1))],v.outputs[0])
    c=ramp(m,[(.30,(.085,.074,.072)),(.45,(.19,.160,.142)),(.56,(.31,.25,.20)),(.72,(.47,.385,.305))],ma('ADD',ma('MULTIPLY',n1,.6),ma('MULTIPLY',n2,.4)));mc=m.n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mc.inputs[0].default_value=.45;m.l(c,mc.inputs[6]);m.l(crack,mc.inputs[7])
    # snow lies on the flat places away from the feet; lichen specks
    sp=m.n('ShaderNodeSeparateXYZ');m.l(geo.outputs['Normal'],sp.inputs[0]);at_=m.n('ShaderNodeAttribute',attribute_name='sn');sn=ramp(m,[(0,(0,0,0)),(.55,(0,0,0)),(.62,(1,1,1)),(1,(1,1,1))],ma('ADD',ma('MULTIPLY',sp.outputs[2],.42),ma('ADD',ma('MULTIPLY',n1,.55),ma('SUBTRACT',at_.outputs['Fac'],.62))));mx=m.n('ShaderNodeMix',data_type='RGBA');m.l(sn,mx.inputs[0]);m.l(mc.outputs[2],mx.inputs[6]);mx.inputs[7].default_value=(.80,.83,.90,1);m.l(mx.outputs[2],m.b.inputs['Base Color'])
    h=ma('ADD',ma('MULTIPLY',n2,.7),ma('ADD',ma('MULTIPLY',n3,.22),ma('MULTIPLY',crack,.75)));bp=m.n('ShaderNodeBump',i_Strength=.85,i_Distance=.09);m.l(h,bp.inputs['Height']);m.l(bp.outputs[0],m.b.inputs['Normal']);haze2(m,m.b.outputs[0],20,150,.45)
    return add('pinnacle',np.c_[x.ravel(),y.ravel(),z.ravel()],F,m.m,dict(sn=(.30*ss(1.2,2.6,Rr)-.25*ss(1.3,.7,Rr)).ravel()))
HZ=[]
def haze2(m,sh,near,far,mx):
    cd=m.n('ShaderNodeCameraData');mr=m.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');mr.inputs[1].default_value=near;mr.inputs[2].default_value=far;mr.inputs[4].default_value=mx;m.l(cd.outputs['View Distance'],mr.inputs[0]);em=m.n('ShaderNodeEmission');ms=m.n('ShaderNodeMixShader');m.l(mr.outputs[0],ms.inputs[0]);m.l(sh,ms.inputs[1]);m.l(em.outputs[0],ms.inputs[2]);m.l(ms.outputs[0],m.o.inputs[0]);m.m.cycles.emission_sampling='NONE';HZ.append(em)
def clouds():
    """sea of clouds under the summit"""
    r=np.geomspace(6,1400,330);a=np.linspace(0,2*np.pi,700,endpoint=False);Rr,A=np.meshgrid(r,a,indexing='ij');x,y=Rr*np.cos(A),Rr*np.sin(A)
    b=1-np.abs(2*fbm(x*.030+9,y*.030+4,6,5,2.1,.52)-1);c=fbm(x*.010+3,y*.010+7,4,6);z=-25+b**2*11*(.4+c)+7*(c-.45)+ss(40,400,Rr)*-6
    i=np.arange(r.size*a.size).reshape(r.size,a.size);j=np.roll(i,-1,1);F=np.stack([i[:-1],i[1:],j[1:],j[:-1]],-1).reshape(-1,4)
    m=M('cloudsea');m.t.nodes.remove(m.b);d=m.n('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(.88,.89,.93,1);t=m.n('ShaderNodeBsdfTranslucent');t.inputs[0].default_value=(.9,.88,.88,1);x_=m.n('ShaderNodeMixShader');x_.inputs[0].default_value=.35;m.l(d.outputs[0],x_.inputs[1]);m.l(t.outputs[0],x_.inputs[2]);haze2(m,x_.outputs[0],70,1100,.62)
    return add('cloudsea',np.c_[x.ravel(),y.ravel(),z.ravel()],F,m.m)
def peaks():
    HZn=WD.haze;WD.haze=lambda m,s,*k:haze2(m,s,150,1200,.52);o=WD.mountains();WD.haze=HZn;o.location=(0,0,-42);return o
LOOK=dict(   # horizon..zenith, sun colour, sun energy, glow, haze colour, sun height, sky strength
 gold=dict(st=[(0,(1.0,.42,.10)),(.07,(.90,.42,.17)),(.20,(.42,.33,.38)),(.45,(.085,.17,.37)),(1,(.025,.065,.20))],sun=(1.,.70,.42),e=7.5,glow=(1.,.46,.12),hz=(.50,.31,.22),el=13,k=.85),
 dusk=dict(st=[(0,(1.0,.22,.06)),(.05,(.80,.18,.12)),(.15,(.36,.12,.26)),(.38,(.075,.065,.23)),(1,(.018,.025,.10))],sun=(1.,.50,.27),e=7.5,glow=(1.,.25,.06),hz=(.30,.15,.22),el=6,k=.85),
 blue=dict(st=[(0,(.62,.62,.64)),(.08,(.36,.50,.68)),(.25,(.115,.29,.60)),(.55,(.030,.115,.37)),(1,(.015,.05,.21))],sun=(1.,.86,.66),e=8.5,glow=(1.,.80,.55),hz=(.33,.44,.62),el=30,k=.85))
def sky(name,L):
    w=bpy.data.worlds.new(name);w.use_nodes=True;t=w.node_tree;N=t.nodes;bg=N['Background'];Lk=t.links.new
    def n(ty,**k):
        x=N.new(ty)
        for a,v in k.items(): setattr(x,a,v)
        return x
    def ma(op,a,b=0.):
        q=n('ShaderNodeMath',operation=op)
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: Lk(v,q.inputs[i])
        return q.outputs[0]
    def rp(st,i):
        r=n('ShaderNodeValToRGB');e=r.color_ramp;e.elements[0].position=st[0][0];e.elements[0].color=(*st[0][1],1);e.elements[1].position=st[-1][0];e.elements[1].color=(*st[-1][1],1)
        for p,c in st[1:-1]: q=e.elements.new(p);q.color=(*c,1)
        Lk(i,r.inputs[0]);return r.outputs[0]
    tc=n('ShaderNodeTexCoord');mp=n('ShaderNodeMapping',vector_type='POINT');mp.name='ROT';Lk(tc.outputs['Generated'],mp.inputs[0]);d=mp.outputs[0];sx=n('ShaderNodeSeparateXYZ');Lk(d,sx.inputs[0]);z=sx.outputs[2];base=rp(L['st'],ma('MAXIMUM',z,0.))
    el=np.radians(L['el']);S=(0,np.cos(el),np.sin(el));dt=n('ShaderNodeVectorMath',operation='DOT_PRODUCT');Lk(d,dt.inputs[0]);dt.inputs[1].default_value=S;cs=ma('MAXIMUM',dt.outputs['Value'],0.);glow=ma('ADD',ma('MULTIPLY',ma('POWER',cs,9.),.34),ma('ADD',ma('MULTIPLY',ma('POWER',cs,70.),1.5),ma('MULTIPLY',ma('POWER',cs,2600.),14.)))
    g_=n('ShaderNodeMix',data_type='RGBA',blend_type='ADD');g_.clamp_result=False;g_.clamp_factor=False;Lk(glow,g_.inputs[0]);Lk(base,g_.inputs[6]);g_.inputs[7].default_value=(*L['glow'],1)
    dv=ma('ADD',ma('MAXIMUM',z,0.),.11);cx=n('ShaderNodeCombineXYZ');Lk(ma('DIVIDE',sx.outputs[0],dv),cx.inputs[0]);Lk(ma('MULTIPLY',ma('DIVIDE',sx.outputs[1],dv),1.9),cx.inputs[1]);nz=n('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.62;nz.inputs['Detail'].default_value=11;nz.inputs['Roughness'].default_value=.60;nz.inputs['Distortion'].default_value=.5;Lk(cx.outputs[0],nz.inputs['Vector'])
    cf=ma('MULTIPLY',rp([(.47,(0,0,0)),(.58,(.5,.5,.5)),(.72,(.95,.95,.95)),(1,(1,1,1))],nz.outputs[0]),rp([(0,(0,0,0)),(.03,(.5,.5,.5)),(.12,(1,1,1)),(1,(.55,.55,.55))],z));h=np.array(L['hz']);cc=rp([(0,tuple(h*1.7)),(.58,tuple(h*1.45)),(.80,tuple(h*.60)),(1,tuple(h*.35))],nz.outputs[0])
    lit=n('ShaderNodeMix',data_type='RGBA',blend_type='ADD');lit.clamp_result=False;lit.clamp_factor=False;Lk(ma('ADD',ma('MULTIPLY',ma('POWER',cs,5.),.85),.05),lit.inputs[0]);Lk(cc,lit.inputs[6]);lit.inputs[7].default_value=(*L['glow'],1)
    mx=n('ShaderNodeMix',data_type='RGBA');mx.clamp_result=False;Lk(cf,mx.inputs[0]);Lk(g_.outputs[2],mx.inputs[6]);Lk(lit.outputs[2],mx.inputs[7]);Lk(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=L['k'];w.cycles.sampling_method='MANUAL';w.cycles.sample_map_resolution=512;return w
class Summit:
    def __init__(s):
        s.rock=pinnacle();s.cl=clouds();s.mt=peaks();s.w={k:sky(k,L) for k,L in LOOK.items()};l=bpy.data.lights.new('sun','SUN');l.angle=np.radians(1.);s.sun=bpy.data.objects.new('sun',l);bpy.context.scene.collection.objects.link(s.sun);s.last=None
    def look(s,k,az):
        """az: compass direction of the sun, degrees from +y clockwise seen from above"""
        if s.last==(k,az): return
        s.last=(k,az);L=LOOK[k];w=s.w[k];bpy.context.scene.world=w;w.node_tree.nodes['ROT'].inputs['Rotation'].default_value=(0,0,np.radians(az));a,e=np.radians(az),np.radians(L['el']+ (3 if L['el']<9 else 0));S=np.array([np.sin(a)*np.cos(e),np.cos(a)*np.cos(e),np.sin(e)]);s.S=S;s.sun.rotation_euler=Q(-S).to_track_quat('-Z','Y').to_euler();s.sun.data.energy=L['e'];s.sun.data.color=L['sun']
        for q in HZ: q.inputs[0].default_value=(*L['hz'],1);q.inputs[1].default_value=.95
