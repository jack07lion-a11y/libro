"""CLAY (with rig) over RENDER, 1080x1920.   split.py <claydir> <renderdir> <outdir> [i n] [hours]"""
import sys,os,pickle,math,numpy as np,cv2;sys.path.insert(0,'.');import post,sign
from PIL import Image,ImageDraw,ImageFont
W='/tmp/claude-0/s/480294628634/scratchpad/';w,h=1080,1920;Y0=380;PH=960;PY=490;BAR=0;SS=2
G=pickle.load(open(W+'rigfull.pkl','rb'));N={n:i for i,n in enumerate(G['names'])};F=w/2/math.tan(math.radians(post.HF/2))
FT='/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
OR,OR2,GR=(250,214,84),(214,92,206),(70,70,78)      # yellow and pink controls
def pr(P,M):
    P=np.atleast_2d(P);x,y,z=post.project(P[:,:3]);p=np.c_[w/2+x*F,h/2-y*F,np.ones(len(P))]@M.T;return p,z
def panel_rig(f,img):
    M=post.camM(f,w,h).copy();M[1,2]-=PY;b=G['M'][f];big=cv2.resize(img,None,fx=SS,fy=SS,interpolation=cv2.INTER_CUBIC);lay=big.copy()
    def line(P,c,t=1.5,closed=False):
        p,z=pr(P,M)
        if (z<.8).any(): return
        cv2.polylines(lay,[np.round(p*SS*16).astype(np.int32)],closed,c,max(1,int(round(t*SS))),cv2.LINE_AA,4)
    def bw(n,p): return (b[N[n]]@np.r_[p,1.])[:3]
    def ring(n,r,off=0,ax='xz',c=OR,t=1.5,sq=1.):
        a=np.linspace(0,2*math.pi,72,endpoint=False);u,v=r*np.cos(a),r*sq*np.sin(a);o=np.zeros_like(a)+off;Q=np.c_[u,o,v]if ax=='xz' else np.c_[u,v,o];line((np.c_[Q,np.ones(len(a))]@b[N[n]].T)[:,:3],c,t,True)
    def flat(p,r,c=OR,t=1.6,sq=1.): a=np.linspace(0,2*math.pi,96,endpoint=False);line(np.c_[p[0]+r*np.cos(a),p[1]+r*sq*np.sin(a),np.zeros(96)+p[2]],c,t,True)
    def bone(n,k=.1):
        l=G['L'][N[n]];r=l*k;q=np.array([[0,0,0],[r,.13*l,r],[-r,.13*l,r],[-r,.13*l,-r],[r,.13*l,-r],[0,l,0]]);p,z=pr((np.c_[q,np.ones(6)]@b[N[n]].T)[:,:3],M)
        if (z<.8).any(): return
        for a in range(4):
            i,j=1+a,1+(a+1)%4
            for tri,s in(((0,i,j),1.25),((5,i,j),.7+.22*a)): cv2.fillConvexPoly(lay,np.round(p[list(tri)]*SS*16).astype(np.int32),tuple(int(min(x*s,255)) for x in GR),cv2.LINE_AA,4)
            for i_,j_ in((0,i),(5,i),(i,j)): cv2.line(lay,*[tuple(int(v) for v in np.round(p[q_]*SS*16)) for q_ in(i_,j_)],(24,24,28),1,cv2.LINE_AA,4)
    for n in G['names']:
        if n.startswith(('IK_','POLE','root','COG','eye')) : continue
        bone(n,.075 if n.startswith(('spine','pelvis','upper','fore','thigh','shin','clav')) else .1)
    flat((.09,.6,.05),4.6,OR,1.8,.72);flat((.09,.6,.05),4.85,OR2,1.2,.72)
    for n,r in(('spine1',2.7),('spine2',2.6),('spine3',2.3)): ring(n,r,G['L'][N[n]]*.5,t=1.5)
    ring('head',2.25,.55,t=1.7);ring('j_belly',1.5,1.9);ring('j_chest',1.35,1.8,c=OR2);ring('j_sac',1.05,1.6);ring('j_cheek.L',.55,1.1);ring('j_cheek.R',.55,1.1);ring('j_hump',1.,1.4,c=OR2)
    for i in(1,2,3,4): ring(f'eye{i}',.20,.28,t=1.3)
    e=[bw(f'eye{i}',(0,3.2,0)) for i in(1,2,3,4)];flat(np.mean(e,0),.35,OR2,1.3)
    for i,p in enumerate(e): line([bw(f'eye{i+1}',(0,.3,0)),p],OR2,.9)
    for s in'LR':
        ring('upperarm.'+s,1.15,1.5);ring('forearm.'+s,.98,1.3);ring('j_tri.'+s,.5,.8,c=OR2)
        p=b[N['IK_hand.'+s]][:3,3];flat(p,1.25,OR,2.);flat(p,1.36,OR,1.2);p=b[N['IK_foot.'+s]][:3,3];flat(p,1.,OR,1.6)
        for k,j in(('elbow','forearm.'),('knee','shin.')): q=b[N[f'POLE_{k}.{s}']][:3,3];line([b[N[j+s]][:3,3],q],OR2,1.);[line([q-np.eye(3)[a]*.25,q+np.eye(3)[a]*.25],OR,1.6) for a in range(3)]
        for i in(1,2,3,4): ring(f'finger{i}_1.{s}',.24,.1,t=1.2);ring(f'finger{i}_2.{s}',.21,.15,t=1.2)
    c=b[N['COG']][:3,3];q=1.9;line([c+[-q,-q,0],c+[q,-q,0],c+[q,q,0],c+[-q,q,0]],OR,1.7,True)
    for x,y in((-9,7),(9.5,7),(-6.3,-2.5),(6.3,-2.5)): line([(x,y,0),c],OR2,.8)      # relationship lines
    for z in(0.,): line([(-14,4,z),(14,4,z)],OR2,.8)
    out=cv2.addWeighted(lay,.88,big,.12,0);return cv2.resize(out,(img.shape[1],img.shape[0]),interpolation=cv2.INTER_AREA)
def text(im,xy,s,size,wt='Regular',sp=0,right=False):
    d=ImageDraw.Draw(im);ft=ImageFont.truetype(FT%wt,size);x,y=xy;L=sum(d.textlength(c,font=ft)+sp for c in s)-sp
    if right: x-=L
    for off,col in(((0,2),(0,0,0)),((0,0),(255,255,255))):
        X=x
        for c in s: d.text((X+off[0],y+off[1]),c,font=ft,fill=col);X+=d.textlength(c,font=ft)+sp
SK,SP=2.,dict(cx=.182,cy=.571,width=.26)      # signature under the RENDER label, on the dark forest
def make(f,clay,ren,label):
    M=post.camM(f,w,h).copy();c=cv2.imread(clay)[...,::-1];T=M.copy();T[:,2]+=M[:,1]*Y0;T[1,2]-=PY;c=cv2.warpAffine(c,T,(w,PH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    r=cv2.imread(ren)[PY:PY+PH,:,::-1]
    # the clay takes the mood of the film : dark, lit where the render is lit, haze in the sky
    q=cv2.GaussianBlur(cv2.resize(r.astype(np.float32).mean(2)/255,(w//4,PH//4),interpolation=cv2.INTER_AREA),(0,0),9);q=cv2.resize(q,(w,PH),interpolation=cv2.INTER_CUBIC);g=c.astype(np.float32).mean(2)/255
    g=g**1.25*(.26+1.15*np.clip(q,0,.62))+.10*q;
    Z=post.load(W+f'fr/{f:04d}.exr')[1];Z=cv2.medianBlur(Z,5);K=M.copy();K[1,2]-=PY;hz=cv2.warpAffine((1-np.exp(-np.maximum(Z-15,0)/26)).astype(np.float32),K,(w,PH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);hz=cv2.GaussianBlur(hz,(0,0),.8)
    g=np.maximum(g,0)*1.22;g=g*(1-.9*hz)+hz*(.035+.50*q**1.15);g=np.clip(g,0,1);c=np.stack([g*1.0,g*.985,g*1.0],2);c=np.clip(c*255+.5,0,255).astype(np.uint8);c=panel_rig(f,np.ascontiguousarray(c));o=np.zeros((h,w,3),np.uint8);gd=np.clip((np.arange(PH)-(PH-170))/110,0,1)[:,None,None];c=(c*(1-.62*gd)).astype(np.uint8);o[BAR:BAR+PH]=c;o[BAR+PH:BAR+2*PH]=r;im=Image.fromarray(o)
    text(im,(56,BAR+44),'CLAY',50,'Light',7);text(im,(56,BAR+PH+40),'RENDER',50,'Light',7);text(im,(50,BAR+PH-64),f'Render vaqti: {label} soat (1080p)',31,'Light',.6);text(im,(w-50,BAR+PH-64),f'Render Time: {label} Hours (1080p)',31,'Light',.6,True)
    return np.ascontiguousarray(sign.sign(np.array(im)[...,::-1],SK,**SP)[...,::-1])
if __name__=='__main__':
    A=sys.argv;os.makedirs(A[3],exist_ok=True);i,n=(int(A[4]),int(A[5])) if len(A)>5 else(0,1);lab=A[6] if len(A)>6 else 6
    for x in sorted(os.listdir(A[1])):
        if x[:4].isdigit() and int(x[:4])%n==i and os.path.exists(f'{A[2]}/{x}') and not os.path.exists(f'{A[3]}/{x}'): cv2.imwrite(f'{A[3]}/{x}',make(int(x[:4]),f'{A[1]}/{x}',f'{A[2]}/{x}',lab)[...,::-1])
