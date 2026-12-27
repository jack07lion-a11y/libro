"""muqova yig'ish: osmon ustida yozuv, G'uncha yozuv oldida. cover_text.py chiqish.jpg"""
import sys,cv2,gpath,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W_=gpath.WORK;w,h=1080,1920
def rd(n): a=cv2.imread(f'{W_}/{n}.png',-1).astype(np.float32)/65535.;return cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC if a.shape[1]<w else cv2.INTER_AREA).clip(0,1)
bg,fg=rd('cover_bg')[:,:,:3],rd('cover_fg');A=fg[:,:,3:]
def grade(x):
    x=np.clip(x,0,1);x=x+.26*(x*x*(3-2*x)-x);l=(x@np.array([.0722,.7152,.2126],np.float32))[:,:,None];x=l+(x-l)*1.06;return x+(x-cv2.GaussianBlur(x,(0,0),1.2))*.5+(x-cv2.GaussianBlur(x,(0,0),16))*.12
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
b=grade(bg);T="G\u2018UNCHA";F=lambda s:ImageFont.truetype(gpath.HERE+'/Anton-Regular.ttf',s)
def text(t,size,cx,cy,sp=0):
    m=Image.new('L',(w,h));d=ImageDraw.Draw(m);f=F(size);ws=[d.textlength(c,font=f) for c in t];tw=sum(ws)+sp*(len(t)-1);x=cx-tw/2
    for c,q in zip(t,ws): d.text((x,cy),c,font=f,fill=255,anchor='ls');x+=q+sp
    return np.asarray(m,np.float32)[:,:,None]/255.,tw
size=100
while text(T,size,540,700)[1]<930: size+=4
m,_=text(T,size,540,int(sys.argv[2]) if len(sys.argv)>2 else 735)
g=np.clip((yy-360)/(400),0,1)[:,:,None];col=np.array([.86,.95,1.])*(1-g)+np.array([.30,.62,1.])*g      # cream to orange, BGR
glow=cv2.GaussianBlur(m,(0,0),38)[:,:,None];x=b*(1-.30*glow)+glow*np.array([.10,.18,.42])*.55;x=x*(1-m)+col*m
# G'uncha in front of the letters, taken from the full picture so that light and shade agree
halo=cv2.GaussianBlur(A,(0,0),16)[:,:,None]*m;x=x*(1-.42*halo*(1-A));a=A;x=x*(1-a)+b*a
k=np.clip((yy-1330)/420,0,1)[:,:,None];x=x*(1-.62*k)
t1,_=text('200 000 TUK. 12 SONIYA.',84,540,1648,3);sh=cv2.GaussianBlur(t1,(0,0),10)[:,:,None];x=x*(1-.6*sh);x=x*(1-t1)+np.array([.86,.95,1.])*t1
x=x*(1-.16*np.clip((xx/w*2-1)**2*.6+(yy/h*2-1)**2*.6,0,1.2)[:,:,None]);cv2.imwrite(sys.argv[1],(np.clip(x,0,1)*255).round().astype(np.uint8),[1,95])
