"""zarb effektlari va rang: post.py kirish chiqish [kadrlar]  -> 1080x1920 png"""
import gpath,sys,os,cv2,numpy as np,pickle
from edit import *
from multiprocessing import Pool
cv2.setNumThreads(1);W,H=1080,1920
AMP={55:1.,73:.8,91:.75,109:.7,128:1.2,146:.75,156:.65,165:.75,174:.7,183:.8,201:1.15,220:.7,238:1.,257:.9,275:1.1,294:.75,312:1.,330:.9,349:1.}
WAVE={0:1.,201:1.,349:1.};VERT=(128,312)
SOFT=[13,17,31]+[81,100,118,192,209,229,247,266,302,321,339,356]      # small beats inside a shot
SRC=OUT=None
def rd(n): a=cv2.imread(f'{SRC}/{n}.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/65535.;return a if a.shape[1]==W else cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4).clip(0,1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def smear(x,vx,vy,n):
    o=np.zeros_like(x)
    for t in np.linspace(-.5,.5,n): o+=cv2.remap(x,xx+np.float32(vx*t),yy+np.float32(vy*t),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    return o/n
def pupil(f,k=2):
    """pupil outline of his left eye on screen"""
    d=pickle.load(open(gpath.WORK+'/s02.pkl','rb'))[f][0].astype(float);M=d[IX['eye.L']];c=M[:3,3];ax=M[:3,1]/np.linalg.norm(M[:3,1]);loc,t,l,ro=cam(f,k);z=(t-loc)/np.linalg.norm(t-loc);r=np.cross(z,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,z)
    a=np.cross(ax,[0,0,1.]);a/=np.linalg.norm(a);b=np.cross(a,ax);th=np.linspace(0,2*np.pi,90);R=.25*np.sin(.68)*.468;q=c+ax*(.25*np.cos(.68)-.030)+R*(np.cos(th)[:,None]*a+np.sin(th)[:,None]*b)-loc;dz=np.maximum(q@z,.01);s=l/36*H;return np.c_[W/2+q@r/dz*s,H/2-q@u/dz*s]
def one(f):
    k=shot_of(f);c=CUT[k];n=f-c;x=rd(f'{f:04d}')[:,:,:3];A=AMP.get(c,0.) if n<9 else 0.;e=np.exp(-n/1.7)*A
    if 47<=f<55 and os.path.exists(f'{SRC}/a{f:04d}.png'):      # the next shot rises from below, in front of this one
        a=rd(f'a{f:04d}');q=(f-46)/9.;dy=int(H*(1-q)**1.6*.95);b=np.zeros_like(a);b[dy:]=a[:H-dy];b=np.concatenate([smear(b,0,dy*.10,7)],2);x=cv2.GaussianBlur(x,(0,0),1+5*q)*(1-.25*q);al=b[:,:,3:];x=x*(1-al)+b[:,:,:3]      # premultiplied
    if k==2 and n<9 and os.path.exists(f'{SRC}/e{f:04d}.png'):  # through the pupil
        P=pupil(f);m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[np.clip(P,-20000,20000).astype(np.int32)],1.);m=cv2.GaussianBlur(m,(0,0),3)[:,:,None];cx,cy=np.clip(P.mean(0),[0,0],[W,H]);sc=np.clip(np.ptp(P[:,1])/H*1.05,.22,1.25);pr=rd(f'e{f:04d}')[:,:,:3];M=np.float32([[sc,0,cx-W/2*sc],[0,sc,cy-H/2*sc]]);pr=cv2.warpAffine(pr,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101);fd=np.clip(1.15-n/7.5,0,1);x=x*(1-m)+m*(pr*fd+x*(1-fd))
    # --- hit
    if A or (c in WAVE and n<9):
        sg=1 if k%2 else -1;z=1+.13*e;ph=n*2.35+k;d=np.exp(-n/2.3)*A;dx=sg*44*d*np.cos(ph);dy=62*d*np.sin(ph+.9);r=sg*1.9*d*np.cos(ph*1.1)
        w=WAVE.get(c,0.)*np.exp(-n/2.6);M=cv2.getRotationMatrix2D((W/2,H/2),r,1/z);u=M[0,0]*xx+M[0,1]*yy+M[0,2]+dx;v=M[1,0]*xx+M[1,1]*yy+M[1,2]+dy
        if w>.02: u=u+34*w*np.sin(yy/H*2*np.pi*2.1+n*.9);v=v+12*w*np.sin(xx/W*2*np.pi*1.2+n)
        x=cv2.remap(x,u.astype(np.float32),v.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
        if n<3 and A:
            if c in VERT: x=smear(x,0,190*A*.42**n,23)
            else: s=.085*A*.42**n;x=smear(x,(xx-W/2)*s,(yy-H/2)*s,13)
            q=5*A*.5**n;b_=x.copy();x[:,:,0]=cv2.remap(b_[:,:,0],xx+np.float32((xx-W/2)/W*2*q),yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);x[:,:,2]=cv2.remap(b_[:,:,2],xx-np.float32((xx-W/2)/W*2*q),yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    pl=max([np.exp(-(f-s)/2.) for s in SOFT if 0<=f-s<7]+[0.])
    if pl>.05: M=cv2.getRotationMatrix2D((W/2,H/2),0,1+.014*pl);x=cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)*(1+.07*pl)
    x=np.clip(x,0,1)
    # --- colour: clean contrast, clear edges, no grain (Instagram siqqanda xira qilmasin)
    l=(x@np.array([.0722,.7152,.2126],np.float32))[:,:,None];x=x+.20*(x*x*(3-2*x)-x);x=l+(x-l)*1.06;x=x+(1-l)**2*np.array([.010,.002,-.005])+l**2*np.array([-.012,.001,.010])
    s1=cv2.GaussianBlur(x,(0,0),1.1);s2=cv2.GaussianBlur(x,(0,0),14);x=x+(x-s1)*.55*(1-min(1,e*1.4))+(x-s2)*.10
    q=cv2.resize(np.clip(x,0,1),(W//4,H//4),interpolation=cv2.INTER_AREA);b=q*np.clip((q.max(2,keepdims=True)-.80)/.2,0,1)**1.5;b=cv2.resize(cv2.GaussianBlur(b,(0,0),12),(W,H));x=1-(1-np.clip(x,0,1.3))*(1-b*.22)
    if e>.03: x=np.clip(x,0,1.3)*(1+1.15*e)+np.array([.16,.15,.12])*e
    x=x*(1-.10*np.clip(((xx/W*2-1)**2*.6+(yy/H*2-1)**2*.8),0,1.4)**1.5)[:,:,None]
    cv2.imwrite(f'{OUT}/{f:04d}.png',(np.clip(x,0,1)*255+np.random.default_rng(f).random((H,W,1))-.5).clip(0,255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1]);return f
if __name__=='__main__':
    SRC,OUT=sys.argv[1:3];os.makedirs(OUT,exist_ok=True);L=[int(q) for q in sys.argv[3].split(',')] if len(sys.argv)>3 else [f for f in range(NF) if os.path.exists(f'{SRC}/{f:04d}.png')]
    with Pool(4) as p_: print(len(list(p_.imap_unordered(one,L,chunksize=2))))
