"""rock ko'zoynak va tilla zanjir. head / chest suyagiga bog'lanadi"""
import gpath
from rend import *
def _rot2(P,a): c,s=np.cos(a),np.sin(a);return np.c_[P[:,0]*c-P[:,1]*s,P[:,0]*s+P[:,1]*c]
def lens_outline(n=72,grow=0.):
    """bold angular wayfarer, outer top corner lifted.  local x outward, z up"""
    t=np.linspace(0,2*np.pi,n,endpoint=False);c,s=np.cos(t),np.sin(t);e=2/4.2;x=np.sign(c)*np.abs(c)**e;z=np.sign(s)*np.abs(s)**e
    w=(.250+grow)*(1+.13*z);h=.190+grow;X=x*w+.012*z;Z=z*h+.050*np.clip(x,-.3,1)*(z>0)*np.abs(z)+.012*x-.022*(z<0)*np.clip(-x,0,1)*z;return np.c_[X,Z]
def wrap(x): return -.872+.46*np.abs(x)**2.1
LC=(.300,2.140)
def loft(rings,closed=True):
    k=len(rings);n=len(rings[0]);i=np.arange(k*n).reshape(k,n);a=i if not closed else np.concatenate([i,i[:1]]);j=np.roll(a,-1,1)
    return np.concatenate(rings),np.stack([a[:-1],j[:-1],j[1:],a[1:]],-1).reshape(-1,4)
def fix(v,f):
    import bmesh;m=bpy.data.meshes.new('t');m.from_pydata(v.tolist(),[],f.tolist());bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.verts.ensure_lookup_table();f2=np.array([[q.index for q in p.verts] for p in bm.faces]);bm.free();bpy.data.meshes.remove(m);return f2
def bevel(o,w,s=3): m=o.modifiers.new('b','BEVEL');m.width=w;m.segments=s;m.limit_method='ANGLE';m.angle_limit=.6
def glasses(ao):
    fr=M('gl_frame').s(Base_Color=(.004,.004,.005,1),Roughness=.16,Coat_Weight=1.,Coat_Roughness=.04).m
    ln=M('gl_lens').s(Base_Color=(.004,.005,.007,1),Roughness=.03,Coat_Weight=1.,Coat_Roughness=.01,Specular_IOR_Level=.9);
    au=gold('gl_gold');O=[]
    for s in(1,-1):
        def pl(q,dy=0.): x=s*(LC[0]+q[:,0]);return np.c_[x,wrap(x)+dy,LC[1]+q[:,1]]
        i_,o_=lens_outline(),lens_outline(grow=.036);o_[:,1]+=.020*(o_[:,1]>.1)
        v,f=loft([pl(o_,-.030),pl(i_,-.034),pl(i_,.022),pl(o_,.026)]);o=add(f'frame{s}',v,fix(v,f),fr);bevel(o,.008);O.append(o)
        k=[np.zeros((1,3))];R=[i_*r for r in(1.02,.8,.55,.3,.05,.0005)];v,f=loft([pl(q,-.008-.022*(1-np.abs(q[:,0]/.29)**2-.0)*(1-(q[:,1]/.24)**2)) for q in R],False);o=add(f'lens{s}',v,f,ln.m);O.append(o)
        # temple: from the outer corner back above the ear
        t=np.linspace(0,1,26);a=np.array([.615,-.735,2.235]);x=a[0]+(.835-a[0])*np.clip(t*1.6,0,1)**.8;y=a[1]+(-.03-a[1])*t;z=a[2]+.03*np.sin(t*2)-.05*np.clip(t-.8,0,1)
        h=.052*(1-.45*t);w=.017;v,f=loft([np.array([[s*(x[i]-w),y[i],z[i]-h[i]],[s*(x[i]+w),y[i],z[i]-h[i]],[s*(x[i]+w),y[i],z[i]+h[i]],[s*(x[i]-w),y[i],z[i]+h[i]]]) for i in range(26)],False)
        f=np.concatenate([f,[[0,1,2,3]]]);o=add(f'temple{s}',v,fix(v,f),fr);bevel(o,.006);O.append(o)
        for dz in(-.018,.018):      # two gold studs on the corner
            u=np.linspace(0,2*np.pi,20,endpoint=False);c=np.array([s*.602,wrap(.602)-.034,2.285+dz-.0]);R=[(.0135,0.),(.0135,-.008),(.009,-.013),(.0005,-.015)];v,f=loft([c+np.c_[r*np.cos(u),0*u+d,r*np.sin(u)] for r,d in R],False);o=add('stud',v,fix(v,f),au);O.append(o)
    x=np.linspace(-.05,.05,15);v,f=loft([np.array([[q,wrap(q)-.030+dy,2.205+.018*np.cos(q*25)+dz] for dy,dz in((0,-.026),(0,.026),(.05,.026),(.05,-.026))]) for q in x],False);o=add('bridge',v,fix(v,f),fr);bevel(o,.008);O.append(o)
    e=bpy.data.objects.new('GL',None);bpy.context.scene.collection.objects.link(e)
    for o in O: o.parent=e
    return e,O
def gold(n='gold'):
    m=M(n).s(Base_Color=(1.,.62,.20,1),Metallic=1.,Roughness=.17,Coat_Weight=.3,Coat_Roughness=.05);return m.m
def chain(body_pts):
    """cuban links lying on the chest; path found from the real body surface"""
    from scipy.spatial import cKDTree
    from scipy.ndimage import gaussian_filter1d
    q=body_pts;n=400;th=np.linspace(-np.pi/2,1.5*np.pi,n,endpoint=False);fr=-np.sin(th);d=np.clip((fr+.35)/1.35,0,1)**1.55;z=1.455-.43*d;x=.365*np.cos(th);P=np.zeros((n,3))
    for i in range(n):
        if fr[i]>-.12:                 # front half: lie on the chest
            m=(np.hypot(q[:,0]-x[i],q[:,2]-z[i])<.05)&(q[:,1]<.05);y=np.percentile(q[m][:,1],8)-.082
        else: y=.06+.36*(-fr[i])
        P[i]=x[i],y,z[i]
    P=gaussian_filter1d(P,11,axis=0,mode='wrap');C=np.concatenate([P,P[:1]]);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
    pitch=.078;N=int(L[-1]/pitch/2)*2;s=np.arange(N)/N*L[-1];at_=lambda s:np.stack([np.interp(s%L[-1],L,C[:,k]) for k in range(3)],1)
    p=at_(s);t=at_(s+.01)-at_(s-.01);t/=np.linalg.norm(t,axis=1,keepdims=True);o=p-np.c_[0*s,0*s+.03,p[:,2]-.06*(p[:,1]<0)];o-=t*(o*t).sum(1,keepdims=True);o/=np.linalg.norm(o,axis=1,keepdims=True);b=np.cross(t,o)
    V=[];F=[];k=0;U,Vv=30,12;u=np.linspace(0,2*np.pi,U,endpoint=False);w=np.linspace(0,2*np.pi,Vv,endpoint=False)
    A,Rr=.072,.050;cx,cz=np.cos(u)*A,np.sin(u)*Rr;ta=np.stack([-np.sin(u)*A,np.cos(u)*Rr],1);ta/=np.linalg.norm(ta,axis=1,keepdims=True);nn=np.stack([ta[:,1],-ta[:,0]],1);r=.0205
    ring=np.stack([(cx[:,None]+nn[:,:1]*r*np.cos(w)),(cz[:,None]+nn[:,1:]*r*np.cos(w)),np.broadcast_to(r*1.15*np.sin(w),(U,Vv))],-1).reshape(-1,3);i=np.arange(U*Vv).reshape(U,Vv);f=np.stack([i,np.roll(i,-1,0),np.roll(np.roll(i,-1,0),-1,1),np.roll(i,-1,1)],-1).reshape(-1,4)
    for j in range(N):
        tw=np.radians(34);T,B_,O_=t[j],b[j],o[j];B2=B_*np.cos(tw)+O_*np.sin(tw);O2=O_*np.cos(tw)-B_*np.sin(tw);V.append(p[j]+ring@np.stack([T,B2,O2]));F.append(f+k);k+=U*Vv
    v=np.concatenate(V).astype(float);o_=add('chain',v,fix(v[:U*Vv],f)[None].repeat(N,0).reshape(-1,4)+np.repeat(np.arange(N)*U*Vv,len(f))[:,None],gold());return o_,v
