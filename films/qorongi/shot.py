# Harakat sinovi, 6 s, 24 k/s: python3 hero.py <papka> 1280 8 .8 anim <boshi> <qadam>. hero.py ichidan chaqiriladi.
import os
from mathutils import Quaternion, Matrix
def ss_(t,a,b): u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
def back(t,a,b): u=min(1,max(0,(t-a)/(b-a))); return 1+2.7*(u-1)**3+1.7*(u-1)**2 if u>0 else 0
def lid(name,c,r,mt,n,L,colf,mh,rad):
    f=lambda P: np.linalg.norm(P,axis=-1)-r
    import bmesh; b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=72,v_segments=48,radius=r); bmesh.ops.delete(b,geom=[q for q in b.verts if q.co.z<-1e-4],context='VERTS'); bmesh.ops.triangulate(b,faces=b.faces[:])
    me=bpy.data.meshes.new(name); b.to_mesh(me); b.free(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.materials.append(mt); o=link(bpy.data.objects.new(name,me)); o.location=c; o.rotation_mode='XYZ'
    v=np.array([q.co for q in me.vertices]); t=np.array([list(q.vertices) for q in me.polygons])
    h=fur(name+'f',f,v,t,n,lambda p:np.full(len(p),L),lambda p:np.stack([p[:,0]*.25,-.6-0*p[:,0],-1+0*p[:,0]],1),colf,lambda p,N:p[:,2]>r*.02,mh,rad,seg=5,clump=.4,lift=.25,droop=0)
    h.parent=o; return o
eyesG=[bpy.data.objects[n] for n in('kz-1','kz1')]; eyesM=[bpy.data.objects[n] for n in('mk-1','mk1')]
lg=[lid(f'lg{s}',(s*EX,EY,EZ),ER*1.03,skin,42000,.42,lambda p:np.tile([.06,.27,.30],(len(p),1)),G,.014) for s in(-1,1)]
hm=bpy.data.objects['m1'].data.materials[0]
lm=[lid(f'lm{s}',tuple(loc((s*.255,-.43,1.20))),.225*S*1.045,ms,5000,.05*S,lambda p:np.tile([.95,.62,.36],(len(p),1)),hm,.0035) for s in(-1,1)]
frown=[o for o in bpy.data.objects if o.name=='ogiz'][0]
smile=tube('tabassum',[loc((x,-.578-.012*math.cos(x*20),.905+x*x*3.2)) for x in np.linspace(-.12,.12,15)],.016*S,mm)
root=bpy.data.objects.new('ildiz',None); link(root); root.location=loc((0,0,0)); bpy.context.view_layer.update()
names=('mitti','m1','mk-1','mk1','mburun','ogiz','yong','dum','lm-1','lm1','tabassum','dasta','hal','sim','shisha','alanga')
flame=None
for o in list(bpy.data.objects):
    if o.name.split('.')[0] in names: o.parent=root; o.matrix_parent_inverse=root.matrix_world.inverted()
    if o.type=='LIGHT' and o.data.type=='POINT': flame=o; o.parent=root; o.matrix_parent_inverse=root.matrix_world.inverted()
flm=fl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; warm=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='AREA' and abs(o.data.energy-135)<1][0]
fly=[(o,o.location.copy(),i) for i,o in enumerate(q for q in bpy.data.objects if q.name.split('.')[0]=='qurt')]
def aim(o,c,tg): o.rotation_quaternion=(Vector(tg)-Vector(c)).to_track_quat('Z','Y')
mix=lambda a,b,u: tuple(x+(y-x)*u for x,y in zip(a,b))
A0,ST=int(sys.argv[6]),int(sys.argv[7]); NF=int(os.environ.get('NF',144)); ONLY=os.environ.get('ONLY')
fr=[int(q) for q in ONLY.split(',')] if ONLY else range(A0,NF,ST)
for i in fr:
    p=f'{OUT}/{i:04d}.png'
    if os.path.exists(p): continue
    t=i/24
    # ulkan qovoq: yumuq 92, ochiq -36; avval sal pirpiraydi
    a=92-14*ss_(t,1.35,1.55)+10*ss_(t,1.6,1.8)-124*back(t,1.95,2.55)
    if 4.05<t<4.4: a+=120*math.sin(math.pi*(t-4.05)/.35)**2
    for o in lg: o.rotation_euler=(math.radians(a),0,0)
    foc=ss_(t,2.75,2.95)
    for s,o in zip((-1,1),eyesG): aim(o,(s*EX,EY,EZ),mix((s*4.7,-20,7),(s*.9,-3.0,1.7),foc))
    # mitti: xotirjam, sezadi, qotadi, ko'zi sekin orqaga, yutinadi
    alarm=ss_(t,2.95,3.08); slide=ss_(t,3.3,4.5); snap=ss_(t,5.05,5.13)
    g=mix((-1.6,-3.2,.9),(-.4,-4,1.9),ss_(t,.7,.95)); g=mix(g,(-2.0,-5,2.0),alarm); g=mix(g,(2.3,-3.0,2.55),slide); g=mix(g,(-2.4,-6,2.05),snap)
    for s,o in zip((-1,1),eyesM): c_=loc((s*.255,-.43,1.20)); aim(o,c_,(g[0]+s*.35,g[1],g[2]))
    bl=max([math.sin(math.pi*(t-b)/.2)**2 if b<t<b+.2 else 0 for b in(.75,1.7,5.02)]+[0]); la=6-50*alarm; la=la+(95-la)*bl
    for o in lm: o.rotation_euler=(math.radians(la),0,0)
    gul=math.sin(math.pi*(t-4.68)/.32) if 4.68<t<5.0 else 0; br=.012*math.sin(t*2.6)*(1-alarm); up=.075*(back(t,2.95,3.2)); tr=(.010*alarm)*math.sin(t*61)
    z=1+br+up-.09*gul; q=1/math.sqrt(z); root.scale=(q,q,z); root.rotation_euler=(-.03*alarm,.035*math.sin(t*1.5)*(1-alarm)+tr,.0); root.location=Vector(loc((0,0,0)))+Vector((tr*.8,0,0))
    frown.hide_render=t<2.95; smile.hide_render=t>=2.95
    fk=1+.10*math.sin(t*23)+.08*math.sin(t*37+1); out=1-ss_(t,5.55,5.62)+(.7 if 5.68<t<5.74 else 0)
    flame.data.energy=330*fk*out; flm.default_value=22*fk*out; warm.data.energy=135*(.25+.75*out)
    for o,l,k in fly: o.location=l+Vector((.35*math.sin(t*.9+k),.25*math.sin(t*.7+k*2),.3*math.sin(t*1.1+k*3)))
    u=ss_(t,0,6); co.location=(-2.6+.25*u,-6.9+.75*u,2.05+.06*u); co.rotation_quaternion=(Vector((.95,0,1.86))-co.location).to_track_quat('-Z','Y'); cam.lens=36; cam.dof.focus_distance=6.4-.6*u; cam.dof.aperture_fstop=.15
    sc.cycles.seed=i; sc.render.filepath=p; sc.render.image_settings.color_depth='8'; bpy.ops.render.render(write_still=True)
