"""Qo'lda chizilgan uslub dvigateli: nuqta -> qiyshaytirish -> chizish.
Har chizma (drawing) alohida: nuqtalar avval deformatsiya qilinadi, keyin bir xil
qalinlikdagi qora kontur bilan qaytadan chiziladi (rasm cho'zilmaydi)."""
import skia, numpy as np, math
W,H=1920,1080
INK='#0d0a09'
def col(c,a=1.0):
    c=c.lstrip('#'); return skia.Color4f(int(c[0:2],16)/255,int(c[2:4],16)/255,int(c[4:6],16)/255,a)
def mix(a,b,t):
    a=[int(a[i:i+2],16) for i in(1,3,5)];b=[int(b[i:i+2],16) for i in(1,3,5)]
    return '#%02x%02x%02x'%tuple(int(p+(q-p)*t) for p,q in zip(a,b))
def fillp(c,a=1.,blur=0,mode=None,shader=None):
    p=skia.Paint(AntiAlias=True); p.setColor4f(col(c,a))
    if shader:p.setShader(shader)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if mode:p.setBlendMode(mode)
    return p
def strokep(w,c=INK,a=1.):
    p=fillp(c,a);p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join);return p
def curve(pts,closed=False,t=1.):
    """Catmull-Rom silliq chiziq"""
    P=np.asarray(pts,float);n=len(P);p=skia.Path();p.moveTo(*P[0])
    for i in range(n if closed else n-1):
        g=(lambda k:P[k%n]) if closed else (lambda k:P[min(max(k,0),n-1)])
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        c1=b+(c-a)*t/5.4; c2=c-(d-b)*t/5.4
        p.cubicTo(*c1,*c2,*c)
    if closed:p.close()
    return p
def blob(pts,t=1.0):return curve(pts,True,t)
def poly(pts,closed=True):
    p=skia.Path();p.moveTo(*map(float,pts[0]))
    for q in pts[1:]:p.lineTo(*map(float,q))
    if closed:p.close()
    return p
def ell(cx,cy,rx,ry,rot=0,n=12):
    a=np.linspace(0,2*np.pi,n,endpoint=False);x=rx*np.cos(a);y=ry*np.sin(a);r=math.radians(rot)
    return np.c_[cx+x*math.cos(r)-y*math.sin(r),cy+x*math.sin(r)+y*math.cos(r)]
def capsule(a,b,w0,w1=None):
    """yo'g'onligi o'zgaruvchi barmoq/qo'l bo'lagi"""
    w1=w0 if w1 is None else w1;a=np.array(a,float);b=np.array(b,float);d=b-a;L=np.hypot(*d) or 1;d/=L
    ang=math.atan2(d[1],d[0]);A=[a+w0/2*np.array([math.cos(ang+t),math.sin(ang+t)]) for t in np.linspace(math.pi/2,1.5*math.pi,13)]
    B=[b+w1/2*np.array([math.cos(ang+t),math.sin(ang+t)]) for t in np.linspace(-math.pi/2,math.pi/2,13)]
    return poly(A+B)
def limb(p0,p1,p2,w0,w1,n=14):
    """egilgan qo'l/oyoq: kvadratik egri chiziq bo'ylab"""
    p0,p1,p2=[np.array(p,float) for p in(p0,p1,p2)];t=np.linspace(0,1,n)[:,None]
    C=(1-t)**2*p0+2*t*(1-t)*p1+t*t*p2;T=np.gradient(C,axis=0);T/=np.maximum(np.hypot(T[:,0],T[:,1])[:,None],1e-6)
    N=np.c_[-T[:,1],T[:,0]];w=(w0+(w1-w0)*t)/2
    p=poly(np.vstack([C+N*w,(C-N*w)[::-1]]));p=skia.Simplify(p) or p
    for c,r in((C[0],w0/2),(C[-1],w1/2)):p=union(p,blob(ell(*c,r*1.01,r*1.01,n=20)))
    return p,C
def union(*ps):
    r=ps[0]
    for q in ps[1:]:
        try:r=skia.Op(r,q,skia.kUnion_PathOp)
        except RuntimeError:r=skia.Path(r);r.addPath(q)
    return r
def wob(pts,seed,amp):
    """har yangi chizmada qo'l sal boshqacha yuradi"""
    P=np.asarray(pts,float);return P+np.random.default_rng(seed).normal(0,amp,P.shape).clip(-2*amp,2*amp)
def lin(p0,p1,cs,pos=None):
    return skia.GradientShader.MakeLinear([skia.Point(*p0),skia.Point(*p1)],[col(c).toColor() if isinstance(c,str) else col(*c).toColor() for c in cs],pos)
def rad(c,r,cs,pos=None):
    return skia.GradientShader.MakeRadial(skia.Point(*c),r,[col(x).toColor() if isinstance(x,str) else col(*x).toColor() for x in cs],pos)
def rough(cv,pts,w,c='#1b110a',seed=0,smooth=False,a=1.):
    """fon chizig'i: quruq cho'tka, cheti notekis"""
    P=np.asarray(pts,float)
    if smooth:
        n=len(P);Q=[]
        for i in range(n-1):
            A,B,C,D=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]
            for t in np.linspace(0,1,10,endpoint=False):
                Q.append(.5*((2*B)+(C-A)*t+(2*A-5*B+4*C-D)*t*t+(3*B-A-3*C+D)*t**3))
        P=np.array(Q+[P[-1]])
    S=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=S[-1];n=max(int(L/3),4);s=np.linspace(0,L,n)
    C=np.c_[np.interp(s,S,P[:,0]),np.interp(s,S,P[:,1])];r=np.random.default_rng(abs(int(seed)))
    T=np.gradient(C,axis=0);T/=np.maximum(np.hypot(T[:,0],T[:,1])[:,None],1e-6);N=np.c_[-T[:,1],T[:,0]]
    lo=np.interp(np.arange(n),np.arange(0,n+20,20),r.normal(0,1,len(np.arange(0,n+20,20))))
    k=np.minimum(1,np.minimum(np.arange(n)+3,np.arange(n)[::-1]+3)/6)
    wl=w/2*(1+.14*lo)*k;C=C+N*(lo*.5)[:,None]
    j=lambda:r.normal(0,min(.85,w*.07),n)
    cv.drawPath(poly(np.vstack([C+N*(wl+j())[:,None],(C-N*(wl+j())[:,None])[::-1]])),fillp(c,a))
def to_np(surf):
    return surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:,:,:3]
def cam_apply(cv,cam):
    x,y,z=cam[:3];cv.translate(W/2,H/2)
    if len(cam)>3:cv.rotate(cam[3])
    cv.scale(z,z);cv.translate(-x,-y)
