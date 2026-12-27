"""Instagram covers 9:16 cut from the finished frames; everything important sits in the central 3:4 (y 240..1680).   cover.py <outdir>"""
import sys,os,math,cv2,numpy as np;sys.path.insert(0,'.');import post,split,sign
from PIL import Image,ImageDraw,ImageFont
W=split.W;w,h=1080,1920;out=sys.argv[1];os.makedirs(out,exist_ok=True);A='fonts/anton.ttf';B='fonts/barlow.ttf'
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def depth(f): return cv2.warpAffine(cv2.medianBlur(post.load(W+f'fr/{f:04d}.exr')[1],5),post.camM(f,w,h),(w,h),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
def place(a,T,fl=cv2.INTER_LANCZOS4): return cv2.warpAffine(a,T,(w,h),flags=fl,borderMode=cv2.BORDER_REFLECT)
def mask(s,font,width,cx,y,sp=0,size=None):
    """text mask; y = top of the letters"""
    S=2;L=lambda ft:sum(ft.getlength(c) for c in s)+sp*S*(len(s)-1);ft=ImageFont.truetype(font,200)
    ft=ImageFont.truetype(font,size*S if size else int(200*(width*S-sp*S*(len(s)-1))/sum(ft.getlength(c) for c in s)));m=Image.new('L',(w*S,h*S));d=ImageDraw.Draw(m);t=ft.getbbox('H');x=cx*S-L(ft)/2
    for c in s: d.text((x,y*S-t[1]),c,font=ft,fill=255);x+=ft.getlength(c)+sp*S
    return np.asarray(m.resize((w,h),Image.LANCZOS),np.float32)[...,None]/255,(t[3]-t[1])/S
def ink(I,m,col,shadow=.6,r=14): return (I*(1-shadow*np.clip(G(m[...,0],r)*1.3,0,1)[...,None]))*(1-m)+col*m
yy=np.arange(h,dtype=np.float32)[:,None,None]
def title(I,front,s,y,width=990):
    m,H=mask(s,A,width,w/2,y);m=m*(1-front);u=np.clip((yy-y)/H,0,1);col=np.array([247,238,224.])*(1-u)+np.array([255,128,52.])*u;col=col/255*(.96+.06*np.random.default_rng(1).normal(0,1,(h,w,1)).clip(-1,1)*.5)
    gl=G(m[...,0],26)[...,None]*np.array([.42,.15,.04])*(1-front);return ink(I,m,col,.55,18)+gl*(1-m)
def grade(I):
    I=I+.45*(I-G(I,1.3))+.18*(I-G(I,24));L=I.mean(2,keepdims=True);return np.clip(L+(I-L)*1.13,0,1)
def ends(I,a=.75,b=.86): return I*(1-a*np.clip((250-yy)/330,0,1)**1.3)*(1-b*np.clip((yy-1330)/360,0,1)**.9)
def save(I,n):
    I=(np.clip(I,0,1)*255+.5).astype(np.uint8)[...,::-1];cv2.imwrite(f'{out}/{n}.jpg',I,[1,96]);return I
rd=lambda p:cv2.imread(p)[...,::-1].astype(np.float32)/255
def front(f,T,lim=30): z=depth(f);m=((z<lim)).astype(np.float32);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3)));return np.clip(G(place(m,T,cv2.INTER_LINEAR),1.),0,1)[...,None]
# ---- 1 : the film
f=126;s=1.15;T=np.float32([[s,0,-62],[0,s,45]]);I=ends(grade(place(rd(W+f'fc/{f:04d}.png'),T)),.75,.62);I=title(I,front(f,T),'KUHSHIKAM',362)
m,_=mask('U HALI TO‘YMADI',A,640,w/2,1505,4);I=ink(I,m,np.array([.97,.94,.89]))
m,_=mask('18 SONIYA  ·  6 SOAT RENDER',B,0,w/2,1622,3,42);I=ink(I,m,np.array([1.,.66,.36]))
save(I,'cover_film')
# ---- 2 : clay | render, one body cut in two
f=274;s=1.22;T=np.float32([[s,0,-70],[0,s,105]]);r=rd(W+f'fc/{f:04d}.png')
M=post.camM(f,w,h);c0=c=cv2.imread(W+f"cl/{f:04d}.png").astype(np.float32).mean(2)/255;Q=M.copy();Q[:,2]+=M[:,1]*split.Y0;c=cv2.warpAffine(c,Q,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
cov=cv2.warpAffine(np.ones((c0.shape[0],w),np.float32),Q,(w,h));cov=np.clip(G(cv2.erode(cov,np.ones((61,1))),16),0,1);q=G(r.mean(2),36);hz=G((1-np.exp(-np.maximum(depth(f)-15,0)/26)).astype(np.float32),.8)
g=np.maximum(c,0)**1.25*(.32+1.25*np.clip(q,0,.62))*1.45+.1*q;g=g*(1-.9*hz)+hz*(.035+.5*q**1.15);g=g*cov+(1-cov)*r.mean(2)*.62;g=np.clip(g,0,1);split.PY=0
c=split.panel_rig(f,(np.stack([g]*3,2)*255).astype(np.uint8)).astype(np.float32)/255
a,b=place(r,T),place(c,T);x=np.arange(w,dtype=np.float32)[None,:,None];e=x-(505-(yy-960)*.10);k=np.clip(e+.5,0,1);I=ends(grade(a)*k+np.clip(b+.3*(b-G(b,1.3)),0,1)*(1-k))
fd=1-np.clip((yy-1400)/90,0,1);I=I+fd*np.exp(-(e/2.2)**2)*np.array([1.,.86,.66])*.95+fd*np.exp(-np.abs(e)/16)*np.array([.5,.22,.07])*.55
I=title(I,front(f,T),'KUHSHIKAM',372)
for t,cx in(('CLAY',250),('RENDER',830)): m,_=mask(t,B,0,cx,1500,12,74);I=ink(I,m,np.array([.97,.95,.92]))
m,_=mask('BITTA KADR, IKKI DUNYO',B,0,w/2,1622,3,42);I=ink(I,m,np.array([1.,.66,.36]))
save(I,'cover_clay')
for n in('cover_film','cover_clay'): I=cv2.imread(f'{out}/{n}.jpg');cv2.imwrite(f'{out}/{n}.jpg',sign.sign(I,2.2,cx=.5,cy=.945,width=.36),[1,96])
