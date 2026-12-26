"""Who runs where.  Loop-safe paths for the crowd, clips for people who fall, ragdolls for the people in the fist."""
import sys;sys.path.insert(0,'.')
import numpy as np,pickle,math,people as P,types
S_='/tmp/claude-0/s/480294628634/scratchpad/'
sys.modules.setdefault('bpy',types.ModuleType('bpy'))
import act
PS=.66;T=432
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.spatial.transform import Rotation as Ro
src=open('env.py').read();i0=src.index('rg=np.random');i1=src.index('WZ=-.26');i2=src.index('HOUSES=[');ns={'np':np};exec('from scipy.ndimage import gaussian_filter\n'+src[i0:i1],ns);H=ns['H'];river=ns['river'];exec(src[i2:src.index(']\n',i2)+1],ns);HO=ns['HOUSES'];CAM=(.35,-14.2);TH=math.tan(math.radians(23))
OBS=[(h[0],h[1],2.75) for h in HO]+[(-2.95,-.85,1.15),(1.85,-2.5,1.15),(1.2,2.6,1.2),(-.75,1.8,1.2),(.2,2.2,1.5),(-.7,-4.9,.95),(-4.6,-2.2,.35),(4.35,-3.9,.35),(-2.4,-3.15,.55),(1.45,-3.8,.55)]
OB=np.array(OBS)
def relax(W,L):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(W,axis=0),axis=1))];C=CubicSpline(d,W)(np.linspace(0,d[-1],150))
    for _ in range(140):
        v=C[:,None]-OB[None,:,:2];l=np.linalg.norm(v,axis=2)+1e-6;p=np.maximum(OB[None,:,2]+.12-l,0)/l;C+=(v*p[...,None]).sum(1)*.6
        dd,ii=ns['RT'].query(C);m=(dd<2.0)&(C[:,1]<62);nr=C-ns['RC'][ii];nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-6;C[m]+=(nr*np.maximum(2.05-dd,0)[:,None])[m]*.5
        C[1:-1]=.5*C[1:-1]+.25*(C[2:]+C[:-2])
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];f=CubicSpline(s,C);return f,s[-1]
def vis(p,m=.5): d=p[...,1]-CAM[1];return (d>1)&(np.abs(p[...,0]-CAM[0])<d*TH+m)&(p[...,1]<36)
from numba import njit
@njit(cache=True)
def hit(pos,RR,n,X,V,rr):
    for t in range(X.shape[0]):
        if not V[t]: continue
        for i in range(n):
            r=(RR[i]+rr)*.5+.06;dx=pos[i,t,0]-X[t,0];dy=pos[i,t,1]-X[t,1]
            if dx*dx+dy*dy<r*r: return True
    return False
def path(a):
    seed,hs,v=a;q=np.random.default_rng(seed);Lp=v*T;c=q.random();sg=q.choice([-1,1])
    if hs or c<.26: W=[(q.uniform(-7,7),q.uniform(26,38)),(q.uniform(-5,6),16),(sg*q.uniform(3.4,5.0),6),(sg*q.uniform(3.9,5.2),q.uniform(-.5,1.5)),(sg*q.uniform(6,9),q.uniform(-4.5,-1)),(sg*16,-4)]
    elif c>.955: y=q.uniform(-11.15,-10.55);W=[(-sg*32,y+q.normal(0,1)),(-sg*10,y),(-sg*3,y),(sg*3,y+q.normal(0,.1)),(sg*10,y),(sg*32,y+q.normal(0,1))]
    elif c<.60: y=q.uniform(-6.4,-3.2) if q.random()<.75 else q.uniform(-2.0,1.2);W=[(-sg*15,y+q.normal(0,1)),(-sg*6,y+q.normal(0,.6)),(0,y-(1.4 if y>-3.4 else 0)+q.normal(0,.3)),(sg*6,y+q.normal(0,.6)),(sg*15,y+q.normal(0,1))]
    elif c<.74: y=q.uniform(5.5,24);W=[(-sg*(9+.45*y+3),y+q.normal(0,2)),(-sg*4,y+q.normal(0,1.2)),(sg*4,y+q.normal(0,1.2)),(sg*(9+.45*y+3),y+q.normal(0,2))]
    else: W=[(sg*15,-3),(sg*q.uniform(5.5,7),q.uniform(-3,-.5)),(sg*q.uniform(3.6,5),4),(q.uniform(-4,5),14),(q.uniform(-6,6),26),(q.uniform(-8,8),38)]
    f,Lt=relax(np.array(W,float),Lp)
    for _ in range(12):
        s0=q.uniform(-Lp*.3,max(Lt-Lp*.7,0));s=s0+v*np.arange(T+1);X=f(np.clip(s,0,Lt));a_=f(0,1);b_=f(Lt,1);X=X+np.where(s<0,s,0)[:,None]*a_/np.linalg.norm(a_)+np.where(s>Lt,s-Lt,0)[:,None]*b_/np.linalg.norm(b_)
        if vis(X[:1]).any() or vis(X[-1:]).any(): continue
        X=X[:T];V=vis(X)
        if V.sum()<(14 if W[2][1]<-10 else 60): continue
        if (np.linalg.norm(X[:,None]-OB[None,:,:2],axis=2)-OB[None,:,2]*.80)[V].min()<0: continue
        return X
def runners():
    from concurrent.futures import ProcessPoolExecutor
    L=pickle.load(open(S_+'people.pkl','rb'));nper=len(L)-6;q=np.random.default_rng(5);J=[]
    for i in range(5200): hs=i%16==6;k=nper+int(q.integers(6)) if hs else int(q.integers(nper));J.append((k,hs,L[k]['stride']*PS/L[k]['n']))
    with ProcessPoolExecutor(4) as ex: XS=list(ex.map(path,[(1000+i,hs,v) for i,(k,hs,v) in enumerate(J)],chunksize=20))
    out=[];pos=np.zeros((0,T,2));Vs=np.zeros((0,T),bool);nn=0;RR=np.zeros(0);vc=np.zeros(T,int);print('paths',sum(x is not None for x in XS),flush=True)
    for (k,hs,v),X0 in zip(J,XS):
        if X0 is None or len(out)>=340: continue
        near=bool((X0[vis(X0),1]<-10).any())
        if near and nn>=9: continue
        rr=.80 if hs else .30;best=None
        for sh in q.permutation(T)[:36]:
            X=np.roll(X0,int(sh),0);V=vis(X);bad=False
            for (t,kx,x,y) in act.HITS[:4]:
                fr=np.arange(int(t*24)-8,int(t*24)+12)%T
                if (np.hypot(X[fr,0]-x,X[fr,1]-y)<1.40+(.6 if hs else 0)).any(): bad=True
            if bad: continue
            if len(pos) and hit(pos,RR,len(pos),X,V,rr): continue
            sc=(vc*V).sum()
            if best is None or sc<best[0]: best=(sc,int(sh),X,V)
        if best is None: continue
        _,sh,X,V=best;nn+=near;pos=np.r_[pos,X[None]];RR=np.r_[RR,rr];vc+=V;d=np.diff(np.r_[X,X[:1]],axis=0);hd=np.arctan2(d[:,0],-d[:,1]);j=(sh-1)%T;hd[j]=hd[(j-1)%T]
        out.append(dict(k=k,X=X.astype(np.float32),Z=H(X[:,0],X[:,1]).astype(np.float32),h=hd.astype(np.float32),ph=((np.arange(T)-sh)%L[k]['n']).astype(int),s=PS,v=v,sh=sh))
    seen=np.array([vis(o['X'],0) for o in out]);print('people',len(out),'visible at once',seen.sum(0).min(),round(seen.sum(0).mean()),seen.sum(0).max(),'horses',sum(o['k']>=nper for o in out));return out
def main():
    L=pickle.load(open(S_+'people.pkl','rb'))
    # ---------------- people who are thrown down by the shock and scramble up again
    clips=[]
    for j,(hx,hy,tt,side,k) in enumerate([(-4.4,-4.6,act.GR+.05,-1,0),(-3.6,-4.9,act.GR+.15,-1,8),(-1.0,-3.3,act.GR+.08,1,13),(3.1,-4.9,act.GL+.05,1,2),(3.9,-2.6,act.GL+.12,1,9),(.1,-3.9,act.GL+.1,-1,15),(-4.9,-1.2,act.PR+.05,-1,3),(3.9,-1.3,act.PL+.05,1,7)]):
        import mkpeople as MK
        kd,fat,arm,sc,n,amp=MK.S[k];F=P.human(kd,fat,seed=k*7+3+500+j,arm=arm,h=.0145);tf=int(round(tt*24));v=L[k]['stride']*PS/L[k]['n'];pre=60;down=58;post=84;N=pre+down+post
        w=np.ones(N);t=np.arange(N)-pre;w=np.where((t>=0)&(t<down),np.interp(t,[0,5,11,14,30,44,down],[1,.9,.35,0,.06,.35,1]),1.);S=np.r_[0,np.cumsum(w)][:N]*v;S-=S[pre];ph=np.cumsum(np.where((t>3)&(t<down-10),.0,1.))/L[k]['n']
        a0=side*(1.1+.25*np.sin(j*2.1));dx,dy=np.sin(a0),-np.cos(a0)*.45;l=np.hypot(dx,dy);dx,dy=dx/l,dy/l;hd=np.arctan2(dx,-dy);Ms=[];Vb=[]
        lie=dict(pel=P.E(0),sp=P.E(-6),ch=P.E(-12),hd=P.E(-26,0,20),uaL=P.E(-140,20,0),faL=P.E(-35),uaR=P.E(-120,-30,0),faR=P.E(-60),thL=P.E(12,-8,0),shL=P.E(16),ftL=P.E(40),thR=P.E(-18,14,0),shR=P.E(62),ftR=P.E(30))
        crawl=dict(pel=P.E(0),sp=P.E(8),ch=P.E(4),hd=P.E(-46),uaL=P.E(-82),faL=P.E(-12),uaR=P.E(-66),faR=P.E(-30),thL=P.E(-88),shL=P.E(84),ftL=P.E(20),thR=P.E(-40),shR=P.E(88),ftR=P.E(20))
        slerp=lambda A,B,x:(Ro.from_matrix(A)*Ro.from_rotvec((Ro.from_matrix(A).inv()*Ro.from_matrix(B)).as_rotvec()*x)).as_matrix();ss=lambda a,b,x:float(np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1)))
        for i in range(N):
            R=P.runpose(F,ph[i],amp);x=t[i];a=ss(0,10,x)*(1-ss(28,40,x));b=ss(28,40,x)*(1-ss(43,57,x));tw=.35*np.sin(x*.5)*a
            Q={n_:slerp(slerp(R.get(n_,np.eye(3)),lie[n_],a),crawl[n_],b) if n_ in lie else R.get(n_,np.eye(3)) for n_ in F.b};pit=np.interp(x,[0,10,13,28,40,57],[0,86,82,82,52,0]);root=P.E(pit+3*np.sin(x*.9)*a,0,0);M=F.mats(Q);G=np.eye(4);G[:3,:3]=root;M={n_:G@m for n_,m in M.items()};V=F.skin(M);hop=.045*max(0,np.sin(4*np.pi*ph[i]-2.0))*(1-max(a,b));z=V[:,2].min()-hop-(.10*math.sin(math.pi*np.clip(x/9,0,1)) if x<9 else 0)
            px,py=hx+dx*S[i],hy+dy*S[i];g=float(H(px,py))/PS/sc;Rz=np.eye(4);Rz[:3,:3]=P.rotz(hd);Rz[:3,3]=(px/PS/sc,py/PS/sc,g-z);M={n_:Rz@m for n_,m in M.items()};Ms.append(M);Vb.append(F.skin(M))
        Gm,Fg,Cg=P.dress(F,Ms,700+j,periodic=False,wind=(0,0,0),floor=float(min(H(hx,hy),H(hx+dx,hy+dy)))/PS/sc+.01);q_=MK.pack(F,Vb,Gm,Fg,Cg,sc*PS);q_.update(f0=tf-pre,N=N,kind='fall');clips.append(q_)
    print('fallers',len(clips),flush=True)
    fall=clips;pickle.dump(fall,open(S_+'fall.pkl','wb'))
def victim(a):
    sd,tg,tb,i,k=a;L=pickle.load(open(S_+'people.pkl','rb'));RG=pickle.load(open(S_+'rig.pkl','rb'));gr=int(round(tg*24))+3;bi=int(round(tb*24));HD=RG['head'][:,:16].reshape(-1,4,4)
    import mkpeople as MK
    kd,fat,arm,sc,n,amp=MK.S[k];F=P.human(kd,fat,seed=900+k,arm=arm,h=.0125);v=L[k]['stride']*PS/L[k]['n'];PV=PS*1.2;XO=[-.15,-.45,.30,.42][i];LONG=i in(0,3);end=bi+([56,0,0,44][i] if LONG else 6);st=gr-78;N=end-st;u=(i-1)*.36
    # the hole of the closed fist : its axis runs from the little finger to the index finger
    K=lambda n:RG[n+'.'+sd];hub=np.mean([K(f'finger{m}_1')[:,16:19]*.5+K(f'finger{m}_2')[:,19:22]*.5 for m in(1,2,3,4)],0);ax=K('finger1_1')[:,16:19]-K('finger4_1')[:,16:19];ln=np.linalg.norm(ax,axis=1,keepdims=True);ax=ax/ln;out=hub-K('hand')[:,16:19];out-=(out*ax).sum(1,keepdims=True)*ax;out/=np.linalg.norm(out,axis=1,keepdims=True);sdv=np.cross(ax,out)
    HX=[1,-1,-1,1][i];SW=[1,-1,1,-1][i];SPL=[-.30,-.32,.42,.45][i];tgt=hub+ax*HX*(ln*.5+[.66,.52,.60,.50][i])+sdv*[-.20,-.20,.30,.30][i]+out*[.05,.0,-.05,-.05][i]
    gx=tgt[gr].copy();Ms=[];Vb=[];r=np.random.default_rng(k)
    ang=(1.25 if sd=='R' else -1.25)*(1 if i%2 else -1)+.35*(i-1);dirv=np.array([np.sin(ang),-np.cos(ang)*.30]);dirv/=np.linalg.norm(dirv);hd=np.arctan2(dirv[0],-dirv[1]);cm=np.array([0,0,1.02]);up=np.array([0,0,1.]);vel=np.zeros(3);c_prev=None;swing=np.array([0,0,1.]);sv=np.zeros(3)
    for j in range(N):
        f=st+j;fl=f%T
        if f<gr:
            Q=P.runpose(F,(f-gr)/L[k]['n'],amp);M=F.mats(Q);V=F.skin(M);z=V[:,2].min()-.045*max(0,np.sin(4*np.pi*((f-gr)/L[k]['n'])-2.0));x=gx[:2]+dirv*v*(f-gr);G=np.eye(4);G[:3,:3]=P.rotz(hd);G[:3,3]=(x[0]/PV/sc,x[1]/PV/sc,float(H(x[0],x[1]))/PV/sc-z);M={a:G@m for a,m in M.items()}
            c_prev=np.array([x[0],x[1],0]);cz=float(H(x[0],x[1]))+(cm[2]-z)*PV*sc;c_prev[2]=cz
        else:
            e=(f-gr);a=min(e/7,1);a=a*a*(3-2*a);c=tgt[fl].copy()
            # into the mouth : the fist passes them on to the throat
            mt=(HD[fl]@np.array([-.90+XO,-3.05 if LONG else -2.0,6.53 if LONG else 6.9,1]))[:3];inn=(HD[fl]@np.array([-.85,-.85,6.80,1]))[:3]
            b=np.clip((f-(bi-9))/8,0,1);b=b*b*(3-2*b);c=c*(1-b)+mt*b
            if f>bi-1: x=f-bi+1;g=np.clip(x/5,0,1) if not LONG else float(np.interp(x,[0,22,26,34,38,46,50,56] if i==0 else [0,14,18,26,30,38,42,45],[0,.0,.10,.11,.21,.22,.42,.6]));c=c*(1-g)+(inn+(0,0,-.1))*g
            c=c_prev*(1-a)+c*a if e<8 else c;ac=c-c_prev;c_prev=c.copy()
            # pendulum: the free ends of the body lag behind the fist
            wantv=ax[fl]*SW*HX+sdv[fl]*SPL*SW+np.array([.22*np.sin(f*.42+k),.20*np.cos(f*.37+k*2),.12*np.sin(f*.31+k)])-ac*SW*HX*1.6
            if b>0: d_=(HD[fl][:3,:3]@np.array([-.35*XO,1.,.30 if LONG else -.1]));wantv=wantv*(1-b)+d_*b*1.5
            sv=.66*sv+.30*(wantv/np.linalg.norm(wantv)-swing);swing=swing+sv;swing/=np.linalg.norm(swing);t0=np.array([np.sin(hd),-np.cos(hd),0]);bb=np.clip((f-(bi-9))/8,0,1) if f>=gr else 0.;t0=t0*(1-bb)+np.array([0,-.15,-1.])*bb;t0/=np.linalg.norm(t0);fw=t0-(t0@swing)*swing
            if np.linalg.norm(fw)<.2: fw=np.array([0,0,1.])-swing[2]*swing
            fw/=np.linalg.norm(fw);Rm=np.stack([np.cross(-fw,swing)*-1,-fw,swing],1);Rm[:,0]=np.cross(Rm[:,1],Rm[:,2])
            Qr=P.runpose(F,(f-gr)/L[k]['n'],amp);Qf=P.flail(F,(f-gr)/21.,k);slerp=lambda A,B,x:(Ro.from_matrix(A)*Ro.from_rotvec((Ro.from_matrix(A).inv()*Ro.from_matrix(B)).as_rotvec()*x)).as_matrix();Q={n_:slerp(Qr.get(n_,np.eye(3)),Qf.get(n_,np.eye(3)),a) for n_ in F.b};M=F.mats(Q);R0=P.rotz(hd);Rm=slerp(R0,Rm,a);G=np.eye(4);G[:3,:3]=Rm;G[:3,3]=c/PV/sc-Rm@cm;M={n_:G@m for n_,m in M.items()}
        Ms.append(M);Vb.append(F.skin(M))
    Gm,Fg,Cg=P.dress(F,Ms,800+k,periodic=False,wind=(0,0,0),floor=-1.);q_=MK.pack(F,Vb,Gm,Fg,Cg,sc*PV);q_.update(f0=st,N=N,kind='victim',side=sd);return q_
VJ=[('R',act.GR,act.BR,i,k) for i,k in enumerate([1,13,10,3])]+[('L',act.GL,act.BL,i,k) for i,k in enumerate([4,26,14,8])]
def victims():
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: v=list(ex.map(victim,VJ))
    fall=pickle.load(open(S_+'fall.pkl','rb'));pickle.dump(fall+v,open(S_+'clips.pkl','wb'));print('fall',len(fall),'victims',len(v),[bool(np.isnan(x['V']).any()) for x in v],[(x['f0'],x['N'],np.abs(np.diff(x['V'],axis=0)).max().round(2)) for x in v])
if __name__=='__main__':
    if 'vic' in sys.argv: victims()
    if 'run' in sys.argv: pickle.dump(runners(),open(S_+'runners.pkl','wb'))
    if 'clips' in sys.argv: main()
