"""Qo'lda chizilgandek chizish: har chizma noldan. Kontur qalin-ingichka, chiziq 'nafas oladi' (boil)."""
import numpy as np, skia, math, cv2
INK=(43,24,30); BOIL=[0]
def C(c,a=1.): return skia.Color(int(c[0]),int(c[1]),int(c[2]),int(255*a))
def hx(s): return tuple(int(s[i:i+2],16) for i in(0,2,4))
def paint(c,a=1.,w=0,blur=0,mode=None):
    p=skia.Paint(AntiAlias=True,Color=C(c,a))
    if w: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if mode: p.setBlendMode(mode)
    return p
MUL=skia.BlendMode.kMultiply; SCR=skia.BlendMode.kScreen
def cr(P,closed=False,n=8):
    P=np.asarray(P,float); m=len(P)
    if m<3 and not closed: return np.linspace(P[0],P[-1],n+1)
    Q=np.r_[P[-1:],P,P[:2]] if closed else np.r_[2*P[:1]-P[1:2],P,2*P[-1:]-P[-2:-1]]
    t=np.linspace(0,1,n,endpoint=False)[:,None]; o=[]
    for i in range(m if closed else m-1):
        a,b,c,d=Q[i:i+4]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.concatenate(o); return o if closed else np.r_[o,P[-1:]]
def poly(P,closed=True):
    p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in P],closed); return p
def blob(P,n=8): return poly(cr(P,True,n))
def line(P): return poly(cr(P),False)
def circ(c,r,ry=None,rot=0):
    a=np.linspace(0,2*math.pi,36,endpoint=False); x=np.cos(a)*r;y=np.sin(a)*(ry or r); k,s=math.cos(rot),math.sin(rot)
    return poly(np.c_[c[0]+x*k-y*s,c[1]+x*s+y*k])
def U(*ps):
    q=ps[0]
    for p in ps[1:]:
        try: r=skia.Op(q,p,skia.PathOp.kUnion_PathOp)
        except RuntimeError: r=skia.Path(q); r.addPath(p)      # kamdan-kam: Skia qo'sha olmasa, ustma-ust
        q=r if r is not None else q
    return q
def D(a,b):
    r=skia.Op(a,b,skia.PathOp.kDifference_PathOp); return r if r is not None else a
def I(a,b):
    r=skia.Op(a,b,skia.PathOp.kIntersect_PathOp); return r if r is not None else a
def limb(P,W,n=8):
    P=np.asarray(P,float); c=cr(P,False,n); w=np.interp(np.linspace(0,1,len(c)),np.linspace(0,1,len(W)),W)
    d=np.gradient(c,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True).clip(1e-6); N=np.c_[-d[:,1],d[:,0]]
    body=poly(np.r_[c+N*w[:,None],(c-N*w[:,None])[::-1]]); body=skia.Simplify(body) or body
    k=[circ(c[i],w[i]) for i in (0,len(c)//2,len(c)-1) if w[i]>.8]
    return U(body,*k)
def _noise(n,seed,k):
    r=np.random.default_rng(abs(int(seed))); m=max(4,n//k); a=r.normal(size=m); return np.interp(np.arange(n)*m/n,np.arange(m+1),np.r_[a,a[0]])
def rough(path,amp,step=5.,rnd=5.):
    """konturni qayta chizish: qo'l titrashi va yumaloq burchak"""
    out=skia.Path(); con=[]; cur=[]; cl=False
    for verb,pts in path:
        if verb==skia.Path.kMove_Verb:
            if cur: con.append((cur,cl))
            cur=[(pts[0].x(),pts[0].y())]; cl=False
        elif verb==skia.Path.kClose_Verb: cl=True
        elif verb==skia.Path.kDone_Verb: break
        else: cur+=[(q.x(),q.y()) for q in pts[1:]]
    if cur: con.append((cur,cl))
    for ci,(P,cl) in enumerate(con):
        P=np.array(P); P=np.r_[P,P[:1]] if cl else P
        l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; L=l[-1]
        if L<4: continue
        n=max(8,int(L/step)); t=np.linspace(0,L,n,endpoint=not cl); P=np.c_[np.interp(t,l,P[:,0]),np.interp(t,l,P[:,1])]
        k=int(rnd/step+.5)
        if k and cl and n>14:
            for _ in range(k): P=(np.roll(P,1,0)+2*P+np.roll(P,-1,0))/4
        s=BOIL[0]*131+ci*17+int(L)%7
        P=P+np.c_[_noise(n,s,9),_noise(n,s+1,9)]*amp
        out.addPoly([skia.Point(float(a),float(b)) for a,b in P],cl)
    out.setFillType(path.getFillType()); return out
LW=[3.4]
def shape(cv,path,fill,w=1.,sh=(7,5),shade=.30,rim=.30,amp=.55,ink=INK,rnd=5.,deco=None,shc=(96,60,120)):
    lw=LW[0]*w; p=rough(path,amp,rnd=rnd)
    if ink is INK: ink=tuple(.62*a+.24*b for a,b in zip(INK,fill))   # rangli kontur: chiziq shakl rangidan
    if w:
        q=skia.Path(p); q.offset(lw*.42,lw*.5); cv.drawPath(q,paint(ink)); cv.drawPath(q,paint(ink,w=lw*.75))
    cv.drawPath(p,paint(fill))
    cv.save(); cv.clipPath(p,skia.ClipOp.kIntersect,True)
    if deco: deco(cv)
    if shade:
        q=skia.Path(p); q.offset(-sh[0],-sh[1]); cv.save(); cv.clipPath(q,skia.ClipOp.kDifference,True); cv.drawPaint(paint(shc,shade,mode=MUL)); cv.restore()
    if rim:
        q=skia.Path(p); q.offset(sh[0]*.55,sh[1]*.4); cv.save(); cv.clipPath(q,skia.ClipOp.kDifference,True); cv.drawPaint(paint((255,226,150),rim)); cv.restore()
    cv.restore()
    if w: cv.drawPath(p,paint(ink,w=lw*.8))
    return p
def stroke(cv,P,w,c=INK,taper=True,a=1.):
    """uchi ingichkalashgan qalam chizig'i"""
    P=np.asarray(P,float); q=cr(P); n=len(q); q=q+np.c_[_noise(n,BOIL[0]*77+int(P[0][0]),7),_noise(n,BOIL[0]*77+9,7)]*.35
    t=np.linspace(0,1,n); wd=w*LW[0]*(.25+.75*np.sin(np.pi*t)**.6 if taper else np.ones(n))*.5
    d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True).clip(1e-6); N=np.c_[-d[:,1],d[:,0]]
    cv.drawPath(poly(np.r_[q+N*wd[:,None],(q-N*wd[:,None])[::-1]]),paint(c,a))
class Vol:
    """bosh hajmi: burilish burchagidan yangi kontur"""
    def __init__(s,c,yaw,pitch,roll,k,sx=1,sy=1):
        a,b,r=map(math.radians,(yaw,pitch,roll)); ca,sa,cb,sb=math.cos(a),math.sin(a),math.cos(b),math.sin(b)
        Y=np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]]); X=np.array([[1,0,0],[0,cb,sb],[0,-sb,cb]]); s.R=X@Y
        s.M=np.array([[math.cos(r),-math.sin(r)],[math.sin(r),math.cos(r)]])@np.diag([sx*k,sy*k]); s.c=np.array(c,float); s.k=k
    def p(s,q): return s.c+(np.atleast_2d(q)@s.R.T)[:,:2]@s.M.T
    def z(s,q): return float((s.R@np.asarray(q,float))[2])
    def e(s,c,r):
        A=s.R@np.diag(r); V=A@A.T; L=np.linalg.cholesky(V[:2,:2]+1e-6*np.eye(2)); a=np.linspace(0,2*math.pi,44,endpoint=False)
        return poly(((s.R@np.array(c,float))[:2]+np.c_[np.cos(a),np.sin(a)]@L.T)@s.M.T+s.c)
    def hull(s,q):
        h=cv2.convexHull(s.p(q).astype(np.float32))[:,0]; return poly(h)
def ik(S,H,a,b,bend,side=0):
    S=np.array(S,float);H=np.array(H,float); d=H-S; L=np.linalg.norm(d); 
    if L>a+b-1: H=S+d/L*(a+b-1); L=a+b-1
    L=max(L,abs(a-b)+1,1); x=(a*a-b*b+L*L)/(2*L); h=math.sqrt(max(a*a-x*x,0)); u=(H-S)/max(np.linalg.norm(H-S),1e-6)
    m=np.array([-u[1],u[0]])*h
    if side: q=m[1]+m[0]*side*1.1; bend=math.tanh(q/6.) if h>1 else 1   # tirsak pastga va tashqariga
    return S+u*x+m*bend, H
