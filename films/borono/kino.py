"""Kino dvigateli: har kadr = qatlamlar (chuqurlik, xiralik, parallaks) + harakatlanuvchi fx. Ekran 16:9."""
from sets import *
from multiprocessing import Pool
FPS=24;TOP=0;VHH=1080;PAD=290;Q=1.2
SHOTS=[]
OGIZ={}   # kadr nomi -> f(t): gapirayotgan og'iz holati 0 yopiq, 1 yarim, 2 ochiq (film.py to'ldiradi)
def og(n,k,d=0):return lambda t:1. if (OGIZ[n](t) if n in OGIZ else d)==k else 0.
def shot(sec,part,name,cam,his,tov,key=.6):
    def d(fn):SHOTS.append(dict(sec=sec,part=part,name=name,cam=cam,his=his,tov=tov,key=key,fn=fn));return fn
    return d
def Y(draw,a=(0,0,1.),b=None,blur=0,op=None,ease_=True,rot=0):return dict(draw=draw,a=a,b=b or a,blur=blur,op=op,ease=ease_,rot=rot)
def smooth(k):k=min(max(k,0),1);return k*k*(3-2*k)
def step(a,b):return lambda t:smooth((t-a)/max(b-a,1e-6))
def off(a,b):return lambda t:1-smooth((t-a)/max(b-a,1e-6))
def sil(cv,fn,c='#0e0a16',rim=None,o=(8,-5)):
    if rim:cv.save();cv.translate(*o);cv.saveLayer(None,None);fn(cv);cv.drawPaint(fillp(rim,1,0,skia.BlendMode.kSrcIn));cv.restore();cv.restore()
    cv.saveLayer(None,None);fn(cv);cv.drawPaint(fillp(c,1,0,skia.BlendMode.kSrcIn));cv.restore()
def tint(cv,fn,c,a):cv.saveLayer(None,None);fn(cv);cv.drawPaint(fillp(c,a,0,skia.BlendMode.kSrcATop));cv.restore()
def mist(cv,y,h,c,a=.6):cv.drawPath(R(-400,y,2800,h),fillp('#ffffff',shader=skia.GradientShader.MakeLinear([skia.Point(0,y),skia.Point(0,y+h)],[skia.Color4f(*rgb(c),0).toColor(),skia.Color4f(*rgb(c),a).toColor(),skia.Color4f(*rgb(c),0).toColor()],[0,.5,1])))
def ray(cv,x,y,c,a,angs,L=1700,w=.07):
    for t in angs:t=math.radians(t);cv.drawPath(poly([(x,y),(x+math.cos(t-w)*L,y+math.sin(t-w)*L),(x+math.cos(t+w)*L,y+math.sin(t+w)*L)]),fillp(c,a,22,skia.BlendMode.kScreen))
class Shot:
    def __init__(s,i,ow):
        s.d=SHOTS[i];s.s=ow/1920;s.w=ow;s.h=int(VHH*s.s)//2*2;r=s.d['fn']();s.fx=r[1] if isinstance(r,tuple) else None;s.sh=r[2] if isinstance(r,tuple) and len(r)>2 else ();s.im=[]
        q=s.s*Q;W2,H2=int((1920+2*PAD)*q),int((1080+2*PAD)*q)
        for l in(r[0] if isinstance(r,tuple) else r):
            sf=skia.Surface(W2,H2);cv=sf.getCanvas();cv.clear(0);cv.scale(q,q);cv.translate(PAD,PAD);l['draw'](cv);a=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType) if 0 else sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
            a=a.astype(np.float32);a[...,:3]*=a[...,3:]/255
            if l['blur']:a=cv2.GaussianBlur(a,(0,0),l['blur']*q)
            s.im.append(a.clip(0,255).astype(np.uint8))
        s.L=r[0] if isinstance(r,tuple) else r
        y,x=np.mgrid[0:s.h,0:s.w].astype(np.float32);d=np.hypot((x/s.w-.5)*1.5,(y/s.h-.5)*1.25);s.vig=np.clip(1.04-np.clip(d-.38,0,1)*1.1,.25,1)[...,None]
        g=np.random.default_rng(1);n=cv2.GaussianBlur(g.normal(0,1,(s.h,s.w)).astype(np.float32),(0,0),1.3);n/=n.std();s.gr=1+.02*n[...,None]
    def frame(s,t):
        k0=t/s.d['sec'];acc=np.zeros((s.h,s.w,3),np.float32);q=s.s*Q;sx=math.sin(t*1.7)*2.2+math.sin(t*.9+1)*2;sy=math.cos(t*1.3)*2
        for t0,a,dec in s.sh:
            if t>=t0:u=t-t0;m=a*math.exp(-dec*u);sx+=math.sin(u*61)*m;sy+=math.cos(u*53)*m
        for l,im in zip(s.L,s.im):
            o=1. if l['op'] is None else l['op'](t)
            if o<=0:continue
            k=smooth(k0) if l['ease'] else k0;dx,dy,z=[a+(b-a)*k for a,b in zip(l['a'],l['b'])]
            e=s.s*z/q;M=np.array([[e,0,s.s*((-PAD-960)*z+960+dx+sx*z)],[0,e,s.s*((-PAD-540)*z+540+dy+sy*z-TOP)]],np.float32)
            w=cv2.warpAffine(im,M,(s.w,s.h),flags=cv2.INTER_LINEAR).astype(np.float32);acc=acc*(1-w[...,3:]*(o/255))+w[...,:3]*o
        if s.fx:
            a=np.dstack([acc.clip(0,255).astype(np.uint8),np.full((s.h,s.w),255,np.uint8)]).copy();sf=skia.Surface(a);cv=sf.getCanvas();cv.scale(s.s,s.s);cv.translate(sx,sy-TOP);s.fx(cv,t);del cv,sf;acc=a[...,:3].astype(np.float32)
        return (acc*s.vig*s.gr).clip(0,255).astype(np.uint8)
