import people as P,numpy as np,time,pickle,sys
from concurrent.futures import ProcessPoolExecutor
OUT='/tmp/claude-0/s/480294628634/scratchpad/people.pkl'
# kind, fatness, arms, height, frames per stride, amplitude
S=[('man',1.0,'pump',1.0,18,1.),('man',1.0,'up',1.03,18,1.),('man',1.75,'pump',.98,18,.8),('man',.82,'back',1.10,18,1.),('man',2.1,'up',.95,24,.75),('man',.9,'head',.90,18,1.),('man',1.2,'back',1.0,18,.95),('man',.85,'pump',1.15,16,1.1),
('woman',1.0,'up',.93,18,.85),('woman',1.0,'pump',.95,18,.9),('woman',1.6,'pump',.92,18,.75),('woman',.88,'head',.97,18,.85),('woman',1.25,'back',.90,18,.8),('woman',.92,'back',1.0,16,.95),
('soldier',1.0,'weapon',1.03,18,1.),('soldier',1.15,'weapon',1.06,18,1.),('soldier',1.5,'weapon',1.0,18,.85),('soldier',.95,'weapon',.97,16,1.05),('soldier',1.05,'pump',1.05,18,1.),('soldier',1.0,'back',1.0,18,1.),
('man',1.35,'head',.96,18,.9),('man',1.0,'up',.86,18,1.),('man',.80,'up',1.16,18,1.05),('man',1.9,'back',.93,24,.8),('man',1.0,'pump',.90,16,1.1),('woman',1.9,'up',.90,24,.7),('woman',.85,'up',1.02,18,1.),('man',1.1,'head',1.05,18,1.)]
def tri(F): F=np.asarray(F);return F
def pack(f,V,G,Fg,Cg,s):
    n0=len(f.V);cls=np.r_[P.classes(f),np.ones(len(Cg),np.float32)*1.5];rest=np.r_[f.V,G[0]]
    return dict(kind=f.kind,F3=f.F.astype(np.int32),F4=(Fg+n0).astype(np.int32),C=np.r_[f.C,Cg].astype(np.float32),cls=cls,rest=rest.astype(np.float32),V=(np.stack([np.r_[a,b] for a,b in zip(V,G)])*s).astype(np.float32),s=s)
def one(i):
    k,fat,a,s,n,amp=S[i];f=P.human(k,fat,seed=i*7+3,arm=a,h=.0145);V,G,Fg,Cg,sp=P.fullcycle(f,n,i,amp);q=pack(f,V,G,Fg,Cg,s);q.update(stride=sp*s,n=n);return q
def hr(i):
    hs=P.horse(i,h=.026);rd=P.human('soldier' if i%2 else ('woman' if i==4 else 'man'),1.+.25*(i%3),seed=60+i,ride=True,h=.0165);n=18;Vs=[];Ms=[];Hv=[]
    for j in range(n):
        p=j/n;w=2*np.pi*p;M=hs.mats(P.gallop(hs,p));Vh=hs.skin(M);z=Vh[:,2].min()-.10*max(0,np.sin(w+.6))
        Q={'pel':P.E(16+4*np.sin(w)),'sp':P.E(8),'ch':P.E(8+5*np.sin(w+.5)),'hd':P.E(-22+5*np.sin(w))}
        for s,x in(('L',1),('R',-1)): Q['th'+s]=P.E(-72,-x*30,0);Q['sh'+s]=P.E(84);Q['ft'+s]=P.E(-6);Q['ua'+s]=P.E(-34+7*np.sin(w+1),x*-10);Q['fa'+s]=P.E(-48+7*np.sin(w))
        A=P.shift({'a':M['sp']},(0,0,-z))['a']@np.array([[1,0,0,0],[0,1,0,.06],[0,0,1,.78+.035*np.sin(w+.4)],[0,0,0,1.]]);Mr={k:A@m for k,m in rd.mats(Q).items()};Ms.append(Mr);Vs.append(rd.skin(Mr));Hv.append(Vh-np.array([0,0,z]))
    rd.wom=False;G,Fg,Cg=P.dress(rd,Ms,60+i,wind=(0,7.5,0));n0=len(hs.V);n1=n0+len(rd.V);hc=np.where(hs.C.max(1)<.03,2,5).astype(np.float32)
    return dict(kind='horse',F3=np.r_[hs.F,rd.F+n0].astype(np.int32),F4=(Fg+n1).astype(np.int32),C=np.r_[hs.C,rd.C,Cg].astype(np.float32),cls=np.r_[hc,P.classes(rd),np.full(len(Cg),1.5)].astype(np.float32),rest=np.r_[hs.V,rd.V,G[0]].astype(np.float32),V=np.stack([np.r_[a,b,c] for a,b,c in zip(Hv,Vs,G)]).astype(np.float32),stride=5.6,n=n,s=1.)
if __name__=='__main__':
    t=time.time();P.CL_  # compile once
    one(0)
    with ProcessPoolExecutor(4) as ex: A=[ex.submit(one,i) for i in range(len(S))];B=[ex.submit(hr,i) for i in range(6)];L=[x.result() for x in A+B]
    pickle.dump(L,open(OUT,'wb'));print([(q['kind'][0],q['V'].shape[1],round(q['stride'],2)) for q in L]);print('gap',[round(float(np.abs(q['V'][0]-q['V'][-1]).max()),2) for q in L][:8],time.time()-t)
