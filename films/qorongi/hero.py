"""Qo'rqoq tog': asosiy kadr. python3 hero.py out.png eni namuna tuk_ulushi"""
import bpy, sys, math, numpy as np
from mathutils import Vector
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
OUT=sys.argv[1]; W=int(sys.argv[2]); SPP=int(sys.argv[3]); HF=float(sys.argv[4])
rng=np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
def link(o): col.objects.link(o); return o

# ---------- shakl (SDF) ----------
def ell(P,c,r):
    q=(P-np.array(c))/np.array(r); k=np.linalg.norm(q,axis=-1); return (k-1)*min(r)
def cap(P,a,b,ra,rb):
    a=np.array(a,float);b=np.array(b,float);d=b-a
    t=np.clip(((P-a)@d)/(d@d),0,1); return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def su(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def ss(a,b,k): return -su(-a,b,k)      # a minus b
def mesh(f,lo,hi,h,name):
    ax=[np.arange(l,u,h) for l,u in zip(lo,hi)]
    P=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32)
    v,t,_,_=marching_cubes(f(P).astype(np.float32),0,spacing=(h,)*3); v=v+np.array(lo)
    t=t[:,::-1]
    m=bpy.data.meshes.new(name); m.from_pydata(v.tolist(),[],t.tolist()); m.update()
    m.polygons.foreach_set('use_smooth',np.ones(len(t),bool))
    a=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
    c=v[t].mean(1); e=.4*h
    g=f(c+a/np.linalg.norm(a,axis=1)[:,None].clip(1e-9)*e)-f(c)
    if np.median(g)<0: m.flip_normals(); t=t[:,::-1]
    return link(bpy.data.objects.new(name,m)),v,t
def grad(f,p,e=.02):
    g=np.stack([f(p+np.eye(3)[i]*e)-f(p-np.eye(3)[i]*e) for i in range(3)],-1)
    return g/np.linalg.norm(g,axis=-1,keepdims=True).clip(1e-9)

# ---------- material ----------
def mat(name,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m,m.node_tree,b
def hairmat(name,rough=.32,coat=0.):
    m=bpy.data.materials.new(name); m.use_nodes=True; T=m.node_tree; T.nodes.clear()
    o=T.nodes.new('ShaderNodeOutputMaterial'); h=T.nodes.new('ShaderNodeBsdfHairPrincipled')
    h.parametrization='COLOR'; a=T.nodes.new('ShaderNodeAttribute'); a.attribute_name='col'
    i=T.nodes.new('ShaderNodeHairInfo'); r=T.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].color=(.35,.35,.4,1); r.color_ramp.elements[1].color=(1.25,1.25,1.2,1)
    x=T.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1
    T.links.new(i.outputs['Intercept'],r.inputs[0]); T.links.new(a.outputs['Color'],x.inputs[6]); T.links.new(r.outputs[0],x.inputs[7])
    T.links.new(x.outputs[2],h.inputs['Color']); h.inputs['Roughness'].default_value=rough
    h.inputs['Radial Roughness'].default_value=.4; h.inputs['Random Roughness'].default_value=.2
    T.links.new(h.outputs[0],o.inputs[0]); return m

# ---------- tuk ----------
def fur(name,f,v,t,n,length,flow,colour,keep,m,rad,seg=7,clump=.5,cs=.35,lift=.45,droop=.25,curl=.05):
    a=v[t]; ar=np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1)
    n=int(n*HF); k=rng.choice(len(t),n,p=ar/ar.sum()); u=rng.random((n,2)); s=np.sqrt(u[:,:1])
    p=a[k,0]*(1-s)+a[k,1]*s*(1-u[:,1:])+a[k,2]*s*u[:,1:]
    N=grad(f,p); q=keep(p,N); p=p[q];N=N[q];n=len(p)
    L=length(p)*rng.uniform(.65,1.15,n)
    F=flow(p); F=F-(F*N).sum(1,keepdims=True)*N; F/=np.linalg.norm(F,axis=1,keepdims=True).clip(1e-6)
    from scipy.spatial import cKDTree
    c=p[rng.choice(n,max(8,int(n/45)),replace=False)]; _,ci=cKDTree(c).query(p); C=c[ci]
    jit=np.random.default_rng(3).normal(size=(len(c),3))[ci]*.28
    D=N*lift+F*(1-lift)+jit*.6+rng.normal(size=(n,3))*.09; D/=np.linalg.norm(D,axis=1,keepdims=True)
    T=np.linspace(0,1,seg)[None,:,None]; Lx=L[:,None,None]
    X=p[:,None]+D[:,None]*T*Lx+F[:,None]*(T**2)*Lx*.35+np.array([0,0,-1.])*(T**2)*Lx*droop
    tip=(C-p)[:,None]; X+=tip*clump*T**1.5
    ph=rng.random(n)[:,None]*6.28; side=np.cross(N,F)
    X+=side[:,None]*(np.sin(T[...,0]*5+ph)*T[...,0]*curl)[...,None]*Lx
    h=bpy.data.hair_curves.new(name); h.add_curves([seg]*n)
    h.attributes['position'].data.foreach_set('vector',X.astype(np.float32).ravel())
    R=(rad*(1-T[0,:,0]**2*.85))[None].repeat(n,0)*rng.uniform(.7,1.2,(n,1))
    ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',R.astype(np.float32).ravel())
    cc=np.clip(colour(p)*rng.uniform(.75,1.25,(n,1)),0,1); cc=np.c_[cc,np.ones(n)]
    h.attributes.new('col','FLOAT_COLOR','CURVE').data.foreach_set('color',cc.astype(np.float32).ravel())
    h.materials.append(m); return link(bpy.data.objects.new(name,h))

def ball(name,c,r,m,scale=(1,1,1),seg=64):
    import bmesh
    b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=seg//2,radius=r); me=bpy.data.meshes.new(name); b.to_mesh(me); b.free()
    me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.materials.append(m)
    o=link(bpy.data.objects.new(name,me)); o.location=c; o.scale=scale; return o
def tube(name,pts,r,m,cyc=False):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4
    s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u=not cyc; s.use_cyclic_u=cyc; s.order_u=3
    for q,p in zip(s.points,pts): q.co=(*p,1)
    c.materials.append(m); return link(bpy.data.objects.new(name,c))

# ko'z: rang nurlari, qorachiq, nam yaltirash; qarash yo'nalishi bo'yicha
def eye(name,c,r,target,inner,outer,iris,pupil,glow=0.):
    m=bpy.data.materials.new(name); m.use_nodes=True; T=m.node_tree; b=T.nodes['Principled BSDF']; L=T.links.new
    tc=T.nodes.new('ShaderNodeTexCoord'); sx=T.nodes.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0])
    def M(op,a,b_=None):
        n=T.nodes.new('ShaderNodeMath'); n.operation=op
        for i,z in enumerate((a,b_)):
            if z is None: continue
            if isinstance(z,(int,float)): n.inputs[i].default_value=z
            else: L(z,n.inputs[i])
        return n.outputs[0]
    rr=M('SQRT',M('ADD',M('MULTIPLY',sx.outputs[0],sx.outputs[0]),M('MULTIPLY',sx.outputs[1],sx.outputs[1])))
    rr=M('DIVIDE',rr,r); an=M('ARCTAN2',sx.outputs[1],sx.outputs[0])
    cb=T.nodes.new('ShaderNodeCombineXYZ'); L(M('MULTIPLY',M('SINE',an),4.5),cb.inputs[0]); L(M('MULTIPLY',M('COSINE',an),4.5),cb.inputs[1]); L(M('MULTIPLY',rr,1.6),cb.inputs[2])
    no=T.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.6; no.inputs['Detail'].default_value=6; L(cb.outputs[0],no.inputs['Vector'])
    x=M('ADD',rr,M('MULTIPLY',M('SUBTRACT',no.outputs[0],.5),.10))
    ra=T.nodes.new('ShaderNodeValToRGB'); e=ra.color_ramp; L(M('DIVIDE',x,iris),ra.inputs[0])
    p=pupil/iris
    e.elements[0].position=p; e.elements[0].color=(.002,.002,.004,1)
    e.elements[1].position=min(p+.05,.9); e.elements[1].color=(*inner,1)
    for q,cc in ((.80,outer),(.97,tuple(z*.12 for z in outer))): n=e.elements.new(q); n.color=(*cc,1)
    st=T.nodes.new('ShaderNodeMapRange'); L(rr,st.inputs[0]); st.inputs[1].default_value=iris*.97; st.inputs[2].default_value=iris*1.07
    mx=T.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; L(st.outputs[0],mx.inputs[0]); L(ra.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.72,.70,.64,1)
    fr=M('MULTIPLY',M('ADD',M('MULTIPLY',no.outputs[0],1.3),.3),1.)
    L(mx.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.25; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.015; b.inputs['Coat IOR'].default_value=1.45
    if glow:
        inv=M('SUBTRACT',1.,st.outputs[0]); L(ra.outputs[0],b.inputs['Emission Color']); L(M('MULTIPLY',M('MULTIPLY',inv,fr),glow),b.inputs['Emission Strength'])
    o=ball(name,c,r,m,seg=128); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(target)-Vector(c)).to_track_quat('Z','Y'); return o

def opening(x,z):                       # ko'z ochiqligi: xavotirli qovoq, ichki burchagi baland
    e=np.sqrt(((x-EX)/2.55)**2+((z-EZ+.05)/2.45)**2)
    return np.maximum(e,1+(z-(EZ+1.72-.24*(x-EX)))/2.4)
# ================= BAHAYBAT =================
EX,EY,EZ,ER=4.7,3.9,3.5,2.65
def giant(P):
    X=P.copy(); X[...,0]=np.abs(X[...,0])
    d=ell(X,(0,11,2),(11.5,8,8)); d=su(d,ell(X,(1.6,5,-4.1),(5.2,4.8,3.2)),1.6)
    d=su(d,ell(X,(EX,EY+.25,EZ),(3.35,3.1,3.35)),.9)
    d=su(d,cap(X,(2.2,1.7,7.3),(8.0,3.4,5.9),.8,.6),1.1)               # qosh
    op=opening(X[...,0],X[...,2])-1
    op=np.maximum(op*2.4,X[...,1]-EY); d=ss(d,op,.35)
    return ss(d,ell(X,(EX,EY,EZ),(ER+.02,)*3),.05)
go,gv,gt=mesh(giant,(-12.5,-1,-8.5),(12.5,12,11),.16,'giant')
skin,_,_=mat('teri',Base_Color=(.012,.03,.045,1),Roughness=.7); go.data.materials.append(skin)
noseP=np.array([0,1,-1.75])
def nose(P):
    X=P.copy(); X[...,0]=np.abs(X[...,0])
    d=su(ell(X,(0,1.2,-1.55),(2.5,1.9,1.45)),ell(X,(1.35,.9,-2.2),(1.35,1.4,1.0)),.6)
    return ss(d,ell(X,(1.25,-.75,-2.35),(.62,.8,.42)),.3)
no,_,_=mesh(nose,(-3.2,-1.6,-4),(3.2,3.6,.6),.05,'burun')
nm,T,b=mat('burun',Base_Color=(.020,.017,.026,1),Roughness=.33,Coat_Weight=.6,Coat_Roughness=.18)
vo=T.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=7; tc=T.nodes.new('ShaderNodeTexCoord'); bu=T.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.55; bu.inputs['Distance'].default_value=.05; bu.invert=True
T.links.new(tc.outputs['Object'],vo.inputs['Vector']); T.links.new(vo.outputs['Distance'],bu.inputs['Height']); T.links.new(bu.outputs[0],b.inputs['Normal']); no.data.materials.append(nm)
LOOK=(0,.1,1.3)
for s in(-1,1): eye(f'kz{s}',(s*EX,EY,EZ),ER,(s*1.2,-3.5,1.6),(1.0,.55,.10),(.10,.42,.30),.60,.34,glow=.35)

def eyed(p): return opening(np.abs(p[:,0]),p[:,2])
def gflow(p):
    x=np.abs(p[:,0]); s=np.sign(p[:,0]); f=np.stack([p[:,0]*.35,(p[:,1]-1)*.12,(p[:,2]+1.2)*.35],1)
    e=np.stack([(x-EX)*s,0*x,p[:,2]-EZ],1); w=np.exp(-((eyed(p)-1)/.35)**2)[:,None]
    f=f/np.linalg.norm(f,axis=1,keepdims=True)*(1-w)+e/np.linalg.norm(e,axis=1,keepdims=True)*w
    b=(p[:,2]>5.2)[:,None]*np.stack([s*1.1,0*x,.45+0*x],1); f=f+b
    return f+.35*np.stack([np.sin(p[:,2]*1.1+p[:,0]*.5),0*x,np.cos(p[:,0]*1.2)],1)
def glen(p):
    d=eyed(p); a=.22+1.25*np.clip((d-1.02)/.9,0,1); mz=np.exp(-((np.linalg.norm((p-noseP)/[3.4,3,2.6],axis=1)-.8)/.5)**2); a*=1-.65*mz
    return a+.9*np.exp(-((p[:,2]-7.7+.24*np.abs(p[:,0]))/.8)**2)*(p[:,1]<5)
def gcol(p):
    a=np.array([.030,.17,.24]);b=np.array([.10,.40,.42]);c=np.array([.16,.10,.34])
    t=np.clip(.5+.5*np.sin(p[:,0]*.9+np.sin(p[:,2]*1.3)*1.5),0,1)[:,None]; k=a*(1-t)+b*t*.6+a*t*.4
    u=np.clip((p[:,2]-5)/4,0,1)[:,None]; k=k*(1-u*.7)+c*u*.7
    w=np.exp(-((eyed(p)-1.1)/.25)**2)[:,None]; m=np.exp(-(np.linalg.norm((p-noseP)/[4.5,4,3.2],axis=1)/1)**4)[:,None]
    q=np.array([.42,.60,.55]); return k*(1-.75*np.maximum(w,m))+q*.75*np.maximum(w,m)
def gkeep(p,N): return (N[:,1]<.35)&(nose(p[:,None])[:,0]>-.02)&(eyed(p)>1.0)&(p[:,1]<11.5)
G=hairmat('tuk_katta',.35)
fur('g1',giant,gv,gt,620000,glen,gflow,gcol,gkeep,G,.016,seg=8,clump=.55,lift=.33,droop=.3,curl=.07)

# tuk orasida qo'ziqorin va yaltiroq qurtlar
capm,_,_=mat('qalpoq',Base_Color=(.75,.20,.10,1),Roughness=.35,Emission_Color=(1,.30,.10,1),Emission_Strength=.25,Subsurface_Weight=.3)
stm,_,_=mat('poya',Base_Color=(.8,.72,.55,1),Roughness=.6)
def onhead(x,z):
    y=np.linspace(-1,11,900); d=giant(np.stack([np.full(900,x),y,np.full(900,z)],-1)); i=np.argmax(d<0); return np.array([x,y[i],z])
for x,z,s in((-8.7,5.6,.75),(-9.3,5.0,.5),(-8.0,6.2,.45),(9.0,4.4,.6),(8.6,5.4,.8),(9.5,5.2,.42),(1.0,7.5,.45),(.4,7.7,.6)):
    p=onhead(x,z); n=grad(giant,p[None])[0]; d=n*.6+np.array([0,-.1,.8]); d/=np.linalg.norm(d); t=p+d*(1.0+s)
    tube('poya',[p,p+n*(.5+s*.5),t],s*.17,stm)
    o=ball('qalpoq',t,s,capm,(1,1,.55),40); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(d).to_track_quat('Z','Y')

# ================= MITTI =================
S=1.62; B=np.array([0,.05,-.02])           # burun ustida o'tiribdi
def loc(p): return B+np.array(p)*S
def mini(P):
    X=(P-B)/S; Y=X.copy(); Y[...,0]=np.abs(Y[...,0])
    d=su(ell(X,(0,0,.55),(.60,.52,.56)),ell(X,(0,-.02,1.18),(.66,.56,.52)),.28)
    d=su(d,cap(Y,(.55,.05,1.38),(1.18,.12,1.18),.17,.10),.12)                # quloq
    d=su(d,cap(Y,(.28,-.32,.20),(.36,-.80,.10),.17,.15),.12)                 # oyoq
    d=su(d,ell(Y,(.37,-.92,.17),(.17,.13,.24)),.08)
    d=su(d,cap(X,(-.46,-.15,.72),(-.30,-.52,.70),.12,.09),.08)
    d=su(d,cap(X,(.46,-.12,.72),(.86,-.42,.82),.12,.09),.08)
    d=ss(d,ell(Y,(.255,-.47,1.20),(.225,.225,.24)),.03)
    return d*S
mo,mv,mt=mesh(mini,(-1.9,-1.7,-.4),(1.9,1.2,2.4),.035,'mitti')
ms,_,_=mat('mteri',Base_Color=(.55,.24,.13,1),Roughness=.6,Subsurface_Weight=.2); mo.data.materials.append(ms)
def ml(p): return (p-B)/S
def mflow(p):
    q=ml(p); f=np.stack([q[:,0]*.5,.25+0*q[:,0],-1+0*q[:,0]],1)
    h=q[:,2]>.85; f[h]=np.stack([q[h,0]*1.6,.5+0*q[h,0],(q[h,2]-1.12)*1.6],1); return f
def mlen(p):
    q=ml(p); x=np.abs(q[:,0]); e=np.sqrt(((x-.255)/.25)**2+((q[:,2]-1.2)/.26)**2); L=np.full(len(p),.20)
    L*=np.where((q[:,1]<-.2)&(q[:,2]>.8),np.clip((e-.9)*.9,.12,1),1); L=np.where(q[:,2]<.34,.07,L)
    L=np.where((x>.66)&(q[:,2]>1.0),.26,L); return L*S
def mcol(p):
    q=ml(p); x=np.abs(q[:,0]); a=np.array([.96,.23,.045]); c=np.array([1.,.80,.56])
    w=np.exp(-(x/.42)**4)*(q[:,1]<-.1); w=np.maximum(w,np.clip((x-.95)*4,0,1)); k=a*(1-w[:,None])+c*w[:,None]
    return np.where((q[:,2]<.2)[:,None],a*.6,k)
def mkeep(p,N):
    q=ml(p); x=np.abs(q[:,0]); return ~((((x-.255)/.225)**2+((q[:,2]-1.2)/.24)**2<1)&(q[:,1]<-.2)) & ~((q[:,1]<-.98)&(q[:,2]<.4))
fur('m1',mini,mv,mt,210000,mlen,mflow,mcol,mkeep,hairmat('tuk_mitti',.38),.0042,seg=6,clump=.45,lift=.42,droop=.12)
for s in(-1,1): eye(f'mk{s}',loc((s*.255,-.43,1.20)),.225*S,loc((s*.255-1.1,-3.0,2.3)),(.50,.20,.05),(.22,.07,.02),.72,.50)
nb,_,_=mat('mburun',Base_Color=(.30,.06,.05,1),Roughness=.25,Coat_Weight=.6); ball('mburun',loc((0,-.60,1.045)),.058*S,nb,(1.3,.8,.85),32)
mm,_,_=mat('ogiz',Base_Color=(.07,.01,.012,1),Roughness=.5)
tube('ogiz',[loc((x,-.578-.012*math.cos(x*20),.925+.018*math.sin(x*60)-.0*x)) for x in np.linspace(-.105,.105,15)],.016*S,mm)
# yong'oq qalpoq
ac,T,b=mat('qalpoqcha',Base_Color=(.20,.09,.03,1),Roughness=.55); vo=T.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=9; tc=T.nodes.new('ShaderNodeTexCoord'); bu=T.nodes.new('ShaderNodeBump'); bu.invert=True; bu.inputs['Distance'].default_value=.08
T.links.new(tc.outputs['Object'],vo.inputs['Vector']); T.links.new(vo.outputs['Distance'],bu.inputs['Height']); T.links.new(bu.outputs[0],b.inputs['Normal'])
def acorn(P):
    X=(P-B)/S; d=ell(X,(0,.03,1.53),(.52,.48,.30)); return np.maximum(su(d,ell(X,(0,.03,1.50),(.56,.52,.09)),.05),-(ell(X,(0,.0,1.28),(.48,.45,.30))))*S
q,_,_=mesh(acorn,(-1.1,-1.1,1.7),(1.1,1.1,3.3),.025,'yong'); q.data.materials.append(ac)
tube('dum',[loc((0,.03,1.80)),loc((.02,.03,1.95)),loc((.10,.03,2.04))],.045*S,ac)
# fonar
met,_,_=mat('mis',Base_Color=(.55,.30,.10,1),Metallic=1,Roughness=.32); gl,_,_=mat('shisha',Base_Color=(1,.95,.85,1),Roughness=.03,Transmission_Weight=1,IOR=1.12)
fl,_,_=mat('alanga',Emission_Color=(1,.42,.08,1),Emission_Strength=22)
hc=np.array([.90,-.50,.80]); lc=hc+np.array([.02,-.02,-.40])
tube('dasta',[loc(lc+[-.14,0,.16]),loc(lc+[-.13,0,.34]),loc(hc+[.02,-.02,.03]),loc(lc+[.13,0,.34]),loc(lc+[.14,0,.16])],.013*S,met)
for z,r,h in((.16,.17,.05),(.21,.10,.05),(-.17,.17,.05)): ball('hal',loc(lc+[0,0,z]),r*S,met,(1,1,h/r),40)
for a in range(4):
    c,s=math.cos(a*1.571+.78)*.15,math.sin(a*1.571+.78)*.15; tube('sim',[loc(lc+[c,s,-.17]),loc(lc+[c,s,0]),loc(lc+[c,s,.16])],.012*S,met)
g_=ball('shisha',loc(lc),.135*S,gl,(1,1,1.15)); g_.visible_shadow=False
ball('alanga',loc(lc+[0,0,-.03]),.035*S,fl,(1,1,1.9),24)
def light(kind,loc_,e,c,size,tgt=None,**k):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=c
    if kind=='AREA': l.size=size; l.shape='DISK'
    else: l.shadow_soft_size=size
    o=link(bpy.data.objects.new('l',l)); o.location=loc_
    if tgt is not None: o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(tgt)-Vector(loc_)).to_track_quat('-Z','Y')
    return o
light('POINT',loc(lc+[0,-.02,0]),330,(1,.50,.17),.09)

# ================= muhit =================
light('AREA',(-15,17,17),4600,(.42,.62,1),7,(0,4,3))        # oy: orqadan
light('AREA',(15,9,14),2300,(.55,.45,1),6,(2,4,2))
light('AREA',(-9,-12,9),520,(.30,.55,.95),9,(0,3,2))        # yumshoq to'ldirish
light('AREA',(1.9,-5.2,2.6),135,(1,.55,.24),1.1,(0,0,1.6))
light('AREA',(5,-4,-3.5),110,(1,.42,.15),2,(3,3,0))
rim=light('AREA',(-3.2,2.2,5.6),190,(.6,.75,1),1.6,(0,0,1.6))
rc=bpy.data.collections.new('mitti')
for o in col.objects:
    if o.name.split('.')[0] in('mitti','m1','mk-1','mk1','mburun','yong','dum'): rc.objects.link(o)
rim.light_linking.receiver_collection=rc       # mitti konturi
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.03,.07,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
def em(n,c,s): m,_,_=mat(n,Base_Color=(0,0,0,1),Emission_Color=(*c,1),Emission_Strength=s); return m
sky=bpy.data.materials.new('osmon'); sky.use_nodes=True; T=sky.node_tree; T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputMaterial'); e=T.nodes.new('ShaderNodeEmission'); r=T.nodes.new('ShaderNodeValToRGB'); tc=T.nodes.new('ShaderNodeTexCoord'); sp=T.nodes.new('ShaderNodeSeparateXYZ')
T.links.new(tc.outputs['Generated'],sp.inputs[0]); T.links.new(sp.outputs[1],r.inputs[0]); T.links.new(r.outputs[0],e.inputs[0]); T.links.new(e.outputs[0],o.inputs[0])
r.color_ramp.elements[0].color=(.018,.075,.13,1); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].color=(.006,.012,.05,1); r.color_ramp.elements[1].position=.62
me=bpy.data.meshes.new('osmon'); me.from_pydata([(-90,0,-45),(90,0,-45),(90,0,65),(-90,0,65)],[],[(0,1,2,3)]); me.materials.append(sky); so=link(bpy.data.objects.new('osmon',me)); so.location=(0,70,0)
# Generated y yo'q (tekis), shuning uchun z
T.links.new(sp.outputs[2],r.inputs[0])
for k in range(34):
    x=rng.uniform(-46,46); y=rng.uniform(30,60); h=rng.uniform(14,30); f=(y-30)/30
    tm=em('d',(.006+.012*f,.03+.05*f,.05+.07*f),1.); vs=[];fs=[]
    for j in range(9):
        z=-12+h*j/9; rr=(1-j/9.5)*h*.17; i=len(vs); vs+= [(x-rr,y,z),(x+rr,y,z),(x+rr*.18,y,z+h*.2),(x-rr*.18,y,z+h*.2)]; fs.append((i,i+1,i+2,i+3))
    me=bpy.data.meshes.new('d'); me.from_pydata(vs,[],fs); me.materials.append(tm); link(bpy.data.objects.new('d',me))
ff=em('qurt',(1,.55,.09),14)
for k in range(75):
    if k<48: x,z=rng.uniform(-11,11),rng.uniform(-3,9); y=rng.uniform(-2,3)
    else: x,z,y=rng.uniform(-28,28),rng.uniform(-6,16),rng.uniform(16,28)
    if abs(x)<2.2 and -1<z<4 and y<3: continue
    ball('qurt',(x,y,z),rng.uniform(.4,1)**3*.055*(1 if y<5 else 2.2),ff,seg=12)

cam=bpy.data.cameras.new('c'); co=link(bpy.data.objects.new('c',cam)); co.location=(.6,-13.6,.75); co.rotation_mode='QUATERNION'; co.rotation_quaternion=(Vector((.0,2,1.75))-co.location).to_track_quat('-Z','Y')
cam.lens=29; cam.dof.use_dof=True; cam.dof.focus_distance=13.2; cam.dof.aperture_fstop=.13; sc.camera=co
if len(sys.argv)>5:                      # yaqin kadr
    co.location=(-2.6,-6.6,2.1); co.rotation_quaternion=(Vector((.75,0,1.75))-co.location).to_track_quat('-Z','Y'); cam.lens=40; cam.dof.focus_distance=6.2; cam.dof.aperture_fstop=.12
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_denoising=True; c.max_bounces=8; c.transparent_max_bounces=8; c.sample_clamp_indirect=6; c.caustics_reflective=c.caustics_refractive=False
sc.render.resolution_x=W; sc.render.resolution_y=W*9//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
sc.render.filepath=OUT; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_depth='16'
MODE=sys.argv[5] if len(sys.argv)>5 else ''
if MODE!='anim': bpy.ops.render.render(write_still=True)
else:
    exec(open('shot.py').read())
