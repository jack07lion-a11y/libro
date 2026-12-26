"""Skin-wide flesh waves.  Every body vertex is a mass on a spring that is tied to its neighbours, driven by the acceleration of the animated body.
Writes final vertex positions of every creature mesh for the 432 frames to creature.dat (float32 memmap)."""
import sys,time;sys.path.insert(0,'.');from lib import *
from numba import njit,prange
from scipy.spatial import cKDTree
import json
T0=time.time();bpy.ops.wm.open_mainfile(filepath=S_+'kuh_act.blend');sc=bpy.context.scene;body=bpy.data.objects['KUH_Body'];me=body.data;n=len(me.vertices)
obs=[o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('KUH_Eye_')];eyes=[o for o in bpy.data.objects if o.name.startswith('KUH_Eye_')];obs=[body]+[o for o in obs if o is not body]+eyes
E=np.empty(len(me.edges)*2,np.int32);me.edges.foreach_get('vertices',E);E=E.reshape(-1,2);A=np.r_[E,E[:,::-1]];A=A[np.argsort(A[:,0],kind='stable')];ptr=np.r_[0,np.cumsum(np.bincount(A[:,0],minlength=n))].astype(np.int64);nb=A[:,1].astype(np.int32)
R=np.empty(n*3,np.float32);me.vertices.foreach_get('co',R);R=R.reshape(-1,3)
G=lambda c,r,k:k*np.exp(-(np.linalg.norm(R-np.array(c),axis=1)/r)**2.4)
fat=np.maximum.reduce([G((.3,-.6,3.2),2.2,1.),G((-.3,-1.2,4.9),1.7,.95),G((-.7,-2.3,5.1),1.1,1.),G((.75,-1.6,6.6),.8,.9),G((-1.9,-1.4,6.7),.7,.8),G((.4,2.2,7.5),2.6,.75),G((.3,3.4,3.4),2.4,.8),G((2.5,-1.0,5.4),1.25,.85),G((-3.0,.2,5.5),1.2,.85),G((2.2,-1.9,3.2),.9,.55),G((-2.9,-.4,3.),.9,.55)])
face=np.exp(-(((R[:,0]+.85)/1.35)**2+((R[:,2]-7.0)/.62)**2)**1.5)*(R[:,1]<-.9);fat=np.clip(fat*(1-.72*face),0,1)*np.clip((R[:,2]-.55)/1.2,0,1);fat=np.maximum(fat,.04)
co=lambda o:(lambda ev:(lambda a:(ev.foreach_get('co',a),a.reshape(-1,3).copy())[1])(np.empty(len(ev)*3,np.float32)))(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices)
@njit(parallel=True,fastmath=True,cache=True)
def step(u,v,un,acc,ptr,nb,fat,K,D,C,h):
    for i in prange(len(u)):
        a,b=ptr[i],ptr[i+1];m=1./max(b-a,1)
        for k in range(3):
            s=0.;q=0.
            for j in range(a,b): s+=u[nb[j],k];q+=v[nb[j],k]
            L=s*m-u[i,k];Lv=q*m-v[i,k]
            f=-K[i]*u[i,k]+C*(.25+.75*fat[i])*L+34.*Lv-D[i]*v[i,k]-1.6*acc[i,k]*fat[i]
            un[i,k]=v[i,k]+h*f
    for i in prange(len(u)):
        for k in range(3): v[i,k]=un[i,k];u[i,k]+=h*un[i,k]
hz=1.9+4.2*(1-fat);K=((2*np.pi*hz)**2).astype(np.float32);D=(2*.13*2*np.pi*hz).astype(np.float32);fat=fat.astype(np.float32)
sizes=[len(o.data.vertices) for o in obs];off=np.r_[0,np.cumsum(sizes)];tot=int(off[-1]);dat=np.memmap(S_+'creature.dat',np.float32,'w+',shape=(432,tot,3));json.dump(dict(names=[o.name for o in obs],off=off.tolist()),open(S_+'creature.json','w'))
tr=cKDTree(R);near=[]
for o in obs:
    X=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',X);d,i=tr.query(X.reshape(-1,3),k=4,workers=4);w=1/(d+.03);near.append((i,(w/w.sum(1,keepdims=True)).astype(np.float32)))
stiff={'KUH_RoofPlanks':.25,'KUH_Chimney':.15}
u=np.zeros((n,3),np.float32);v=u.copy();un=u.copy();P={}
def frame(f):
    f%=432
    sc.frame_set(f);return [co(o) for o in obs]
warm=60;seq=list(range(-warm,432));cur=frame(seq[0]-1);prev=frame(seq[0]-2)[0];nxt=None;mx=[];SUB=16;h=1/24/SUB;c0=frame(seq[0]);X0,X1=cur[0],c0[0]
for q,f in enumerate(seq):
    c1=frame(f+1);X2=c1[0];acc=(X2-2*X1+X0)*576.;l=np.linalg.norm(acc,axis=1,keepdims=True);acc=(acc*(130*np.tanh(l/130)/(l+1e-6))).astype(np.float32)
    acc[:,2]+=0.
    for s in range(SUB): step(u,v,un,acc,ptr,nb,fat,K,D,16000.,h)
    if f>=0:
        l=np.linalg.norm(u,axis=1,keepdims=True);U=u*(.34*np.tanh(l/.34)/(l+1e-6));mx.append(float(l.max()))
        for k,o in enumerate(obs):
            Y=c0[k]
            if o.name.startswith('KUH_Eye_') or 'Teeth' in o.name or 'Gum' in o.name or 'Tongue' in o.name: W=0
            elif k==0: W=U
            else: W=(U[near[k][0]]*near[k][1][...,None]).sum(1)*stiff.get(o.name,1.)
            dat[f,off[k]:off[k+1]]=Y+W
    X0,X1=X1,X2;c0=c1
dat.flush();print('max flesh offset',round(max(mx),3),'mean',round(float(np.mean(mx)),3),'nan',bool(np.isnan(u).any()),'time',round(time.time()-T0))
d=[np.abs(dat[(f+1)%432,:n]-dat[f,:n]).max() for f in(429,430,431,0,1)];print('loop step',[round(float(x),3) for x in d])
