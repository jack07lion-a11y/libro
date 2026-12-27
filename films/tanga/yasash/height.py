"""Coin relief: the front is recovered from the owner's footage, the back is drawn from the picture sent (2001 coin)."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
N=2048;K=1000/460;D='/home/user/libro/films/tanga/assets/'
c=lambda p:((np.array(p,float)-512)*K+1024)
S=4   # supersample for text
im=Image.new('L',(N*2,N*2));d=ImageDraw.Draw(im)
q=lambda px:[tuple(c((130+x/2.6,140+y/2.6))*2) for x,y in px]
from scipy.interpolate import splprep,splev
def crv(P,n=14):
    P=np.array(P,float);t,_=splprep(P.T,s=0,k=min(3,len(P)-1));return list(zip(*splev(np.linspace(0,1,n),t)))
one=[(838,50),(925,50)]+[(922,830)]+crv([(922,830),(938,900),(985,950),(1080,980)])+[(1080,1045),(533,1045),(531,1000)]+crv([(531,1000),(620,962),(690,905),(714,810)])+[(716,312),(580,308),(578,236)]+crv([(578,236),(690,175),(775,115),(838,50)])
d.polygon(q(one),fill=255)
F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',800)
for ch,b in zip('СОМОНИ',[(62,1182,264,1416),(280,1184,502,1413),(508,1190,798,1416),(803,1186,1022,1413),(1022,1192,1260,1412),(1288,1192,1528,1412)]):
    g=Image.new('L',(1200,1200));ImageDraw.Draw(g).text((100,100),ch,font=F,fill=255);g=g.crop(g.getbbox());(x0,y0),(x1,y1)=q([b[:2],b[2:]])
    g=g.resize((int(x1-x0),int(y1-y0)),1);im.paste(g,(int(x0),int(y0)),g)
(x0,y0),(x1,y1)=q([(1315,1128),(1497,1164)]);d.rectangle((x0,y0,x1,y1),fill=255)
txt=np.array(im.resize((N,N),3)).astype(np.float32)/255
h=np.load('h_orn.npy').astype(np.float32)
Z=1.032;A=np.float32([[Z/K,0,512-1024*Z/K],[0,Z/K,512-1024*Z/K]])
H=cv2.warpAffine(h,A,(N,N),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
yy,xx=np.mgrid[0:N,0:N].astype(np.float32);r=np.hypot(xx-1024,yy-1024)
H=H-cv2.GaussianBlur(H,(0,0),60)*.4
o=(H>2.2).astype(np.float32)
top=c((0,728))[1];o[(xx>yy)|(yy<top)|(r>1000*438/460-8)]=0
# despeckle, smooth the outline like a struck die
u=(o*255).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(u);keep=np.isin(l,[i for i in range(1,n) if s[i,4]>700]);iv=(~keep).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(iv,connectivity=4);keep|=np.isin(l,[i for i in range(1,n) if s[i,4]<90])
keep[1800:1935,715:885]=0
o=(cv2.GaussianBlur(keep.astype(np.float32),(0,0),4)>.5)
o|=o.T
o=cv2.GaussianBlur(o.astype(np.float32),(0,0),1.2)
txt=(cv2.GaussianBlur(txt,(0,0),3)>.30).astype(np.float32)
cv2.imwrite('mask.png',np.maximum(txt,o)*255)
def rim(ri=440):
    a=ri*K;return np.clip((r-a)/9,0,1)
def relief(m,bev=10):
    b=(m>.5).astype(np.uint8);dt=cv2.distanceTransform(b,2,5);e=np.clip(dt/bev,0,1);return cv2.GaussianBlur(e*(.8+.2*np.clip(dt/26,0,1)),(0,0),2.2)
rng=np.random.default_rng(7)
def wear(seed):
    g=np.random.default_rng(seed);W=np.zeros((N,N),np.float32)
    for i in range(1100):
        L=g.exponential(80)+12;a=g.normal(0.05,.35) if g.random()<.6 else g.uniform(0,np.pi);x,y=g.uniform(60,N-60,2);t=np.zeros((N,N),np.uint8) if False else None
        cv2.line(W,(int(x*8),int(y*8)),(int((x+L*np.cos(a))*8),int((y+L*np.sin(a))*8)),float(g.uniform(.15,1)**2),1 if g.random()<.85 else 2,cv2.LINE_AA,3)
    for i in range(130):
        x,y=g.uniform(60,N-60,2);cv2.circle(W,(int(x),int(y)),int(g.integers(1,4)),float(g.uniform(.3,1)),-1,cv2.LINE_AA)
    return cv2.GaussianBlur(W,(0,0),.8)
def out(m,nm,seed,soft=None):
    h=np.maximum(relief(m),rim()*1.05)
    if soft is not None:h=np.maximum(h,soft)
    w=wear(seed);f=cv2.GaussianBlur(rng.normal(0,1,(N,N)).astype(np.float32),(0,0),3)*2.5;h=h-.055*w+.006*f
    cav=np.clip(cv2.GaussianBlur(h,(0,0),9)-h,0,1)   # dirt settles beside the raised parts
    cv2.imwrite(D+nm+'_h.png',np.clip((h+.3)/1.6*65535,0,65535).astype(np.uint16))
    cv2.imwrite(D+nm+'_m.jpg',np.dstack([np.clip(w,0,1),cav*2.2,np.zeros_like(w)]).clip(0,1)[...,::-1]*255,[1,92]);return h
hf=out(np.maximum(txt,o),'coin_front',3)
# --- back
p=cv2.imread('/root/.claude/uploads/f2acd874-4bc4-5ad3-95f7-2c1b512b635d/5530d55c-image.png',0)[0:163,162:325].astype(np.float32)
P=cv2.resize(p,(2000,2000),interpolation=cv2.INTER_CUBIC);P=cv2.copyMakeBorder(P,24,24,24,24,1);P=cv2.GaussianBlur(P,(0,0),7);P=P-cv2.GaussianBlur(P,(0,0),120)
P=np.clip(P/90+.25,0,1);mk=np.clip((690-np.hypot(xx-1040,(yy-1010)*.98))/50,0,1)
im=Image.new('L',(N,N));F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',215)
def ringtext(s,mid,flip=False,rad=800,sp=1.0):
    w=[F.getlength(ch)*sp+14 for ch in s];T=sum(w);a=-T/2
    for ch,wi in zip(s,w):
        an=(a+wi/2)/rad;a+=wi;ph=mid+(an if not flip else -an);x,y=1024+rad*np.sin(ph),1024-rad*np.cos(ph)
        g=Image.new('L',(420,420));ImageDraw.Draw(g).text((210,210),ch,font=F,fill=255,anchor='mm');g=g.rotate(-np.degrees(ph)+(180 if flip else 0),resample=3);im.paste(g,(int(x-210),int(y-210)),g)
ringtext('ҶУМҲУРИИ ТОҶИКИСТОН',0.03);ringtext('ЯК СОМОНӢ',np.pi,True)
for a in (np.radians(-118),np.radians(118)):x,y=1024+800*np.sin(a),1024-800*np.cos(a);ImageDraw.Draw(im).ellipse((x-16,y-16,x+16,y+16),fill=255)
hb=out(np.array(im).astype(np.float32)/255,'coin_back',11,P*mk*.9)
def shade(h):
    gy,gx=np.gradient(cv2.GaussianBlur(h,(0,0),1));return np.clip(120+gy*900+gx*200,0,255)
cv2.imwrite('sh.jpg',np.hstack([shade(hf),shade(hb)])[::2,::2])
