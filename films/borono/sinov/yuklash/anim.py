"""Yuklanish ekrani loop videosi (8 s, 30 kadr/s, 2560x1180). python3 anim.py <papka> [kadr | a b]  ; argumentsiz hammasi va ffmpeg"""
import os,sys,math,subprocess
os.environ.setdefault('SS','1.0')
argv=sys.argv[1:];OUT=argv[0];sys.argv=[sys.argv[0],OUT];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2,skia
import rasm as R
from olam2 import fon,qora_bulut,toglar
FPS=30;N=int(R.LOOP*FPS);SS=R.SS
hy=int(R.YH*SS)+14
B=fon(R.FW,R.FH,SS,R.CX,R.YH,R.F,R.CH,orqa=False)
def qatlam(fn):      # qatlamni (rang*alfa, alfa) qilib ajratish: qora va oq fonga chizib
    k=np.zeros_like(B);w=np.full_like(B,255);fn(k);fn(w)
    a=1-(w[:hy,:,:3].astype(np.float32)-k[:hy,:,:3])/255;return k[:hy,:,:3].astype(np.float32),np.clip(a.mean(-1,keepdims=True),0,1)
BUL=qatlam(lambda a:qora_bulut(a,SS,R.CX));TOG=qatlam(lambda a:toglar(a,SS,R.YH))
h,w=hy,B.shape[1]
X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
ph1=(X/(210*SS)+Y/(150*SS)).astype(np.float32);ph2=(X/(170*SS)-Y/(120*SS)).astype(np.float32)
g_=B[hy:,:,:3].astype(np.float32)
lava=((g_[...,0]>170)&(g_[...,1]>60)&(g_[...,2]<110)&(X[0][None,:]>R.CX*SS)).astype(np.float32)
lava=cv2.GaussianBlur(lava,(0,0),3*SS)[...,None]
def baza():
    t=R.T_()*2*math.pi;a=B.copy()
    edge=np.clip((Y[:,:]/SS)/120,0,1)
    osm=cv2.remap(B[:hy],X+(15*SS*np.sin(ph1+t)).astype(np.float32),Y+(7*SS*np.sin(ph2+t*2)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)[...,:3].astype(np.float32)
    # qora bulut qaynaydi
    mx=X+(22*SS*np.sin(ph2*1.6+t*2)).astype(np.float32);my=Y+(15*SS*np.sin(ph1*1.7-t*2)).astype(np.float32)
    c=cv2.remap(BUL[0],mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);al=cv2.remap(BUL[1],mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)[...,None]
    osm=osm*(1-al)+c*(1+.10*math.sin(t*3))
    osm=osm*(1-TOG[1])+TOG[0]
    a[:hy,:,:3]=np.clip(osm,0,255)
    a[hy:,:,:3]=np.clip(a[hy:,:,:3]+lava*np.array([60,30,0],np.float32)*(math.sin(t*4)+.3),0,255)
    return a
R.BAZA=baza
USTI=None
def yozuv_qatlam():
    """faqat nom: shaffof qatlam"""
    W,H=int(R.W*SS),int(R.H*SS);sf=skia.Surface(W,H);cv=sf.getCanvas();cv.clear(0);cv.scale(SS,SS)
    tf=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf');f=skia.Font(tf,150);t='BORONO';ws=[f.measureText(c) for c in t];x=R.W/2-(sum(ws)+24*5)/2
    for c,wd in zip(t,ws):
        cv.drawString(c,x,192,f,R.fillp('#14041a',.6,14));cv.drawString(c,x,186,f,R.strokep(19,'#2a1030'))
        cv.drawString(c,x,186,f,R.fillp('#ffffff',shader=R.lin2((0,70),(0,186),['#fffbe4','#ffe390','#f2a62a'])));x+=wd+24
    return sf.toarray(colorType=skia.kRGBA_8888_ColorType)
def kadr(i):
    global USTI
    R.TT=i/N;R._R.clear() if len(R._R)>9000 else None
    a=R.linza(R.tekis(),zum=.008*(1-math.cos(2*math.pi*i/N)))
    if USTI is None:USTI=yozuv_qatlam()
    al=USTI[...,3:].astype(np.float32)/255;a[...,:3]=np.clip(a[...,:3]*(1-al)+USTI[...,:3],0,255)
    return a
if __name__=='__main__':
    args=[int(v) for v in argv[1:]]
    if len(args)==1:
        cv2.imwrite(f'{OUT}/k{args[0]:03d}.png',cv2.cvtColor(kadr(args[0]),cv2.COLOR_RGBA2BGR))
    elif len(args)==2:          # ishchi: a, qadam
        for i in range(args[0],N,args[1]):
            cv2.imwrite(f'{OUT}/k{i:03d}.png',cv2.cvtColor(kadr(i),cv2.COLOR_RGBA2BGR),[cv2.IMWRITE_PNG_COMPRESSION,1])
