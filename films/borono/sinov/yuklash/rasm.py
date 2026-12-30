"""Yuklanish ekrani rasmi: 0.5x (baliqko'z) keng plan. Ma'nosi: chapda vatan (Adlan, saf tortgan qo'shin), o'ngda dengizdan kelgan bosqin, oldinda sarkarda.
Dunyo yer tekisligida (X o'ng, Z uzoq) quriladi, personajlar o'yinning o'z chizmasi. python3 rasm.py <papka>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
OUT=sys.argv[1] if len(sys.argv)>1 else '.';sys.argv=sys.argv[:1]
from uslub import *
import oyin_yangi as Y
from jang import horse,banner,QC
from nayza import flier
from sets import cloud,hills
import maxluq as M
import qoshin as Q
from olam2 import fon,noise,fbm,alanga
import numpy as np,cv2
W,H=2560,1180            # telefon yotiq holatda (19.5:9)
FW,FH=3400,1640          # tekis chizma, keyin linza bilan egiladi
SS=float(os.environ.get('SS',1.5))   # chizish zichligi: 1.5 -> 3840x1770
CX,YH,F,CH=FW/2,662,1120,5.2     # ufq, fokus, kamera balandligi
PU=390.                  # personaj chizmasida 1 birlik = 390 piksel
SA=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def pr(X,Z,y=0.):return CX+F*X/Z, YH+F*(CH-y)/Z
def G(a,b,cs,pos=None):return skia.GradientShader.MakeLinear([skia.Point(*a),skia.Point(*b)],[skia.Color(*c) for c in cs],pos)
def RG(c,r,cs,pos=None):return skia.GradientShader.MakeRadial(skia.Point(*c),r,[skia.Color(*q) for q in cs],pos)
def fill(cv,sh,mode=None,rect=None):
    p=skia.Paint(AntiAlias=True,Shader=sh)
    if mode is not None:p.setBlendMode(mode)
    cv.drawRect(rect or skia.Rect(0,0,FW,FH),p)
# ---------------- tayyor bo'laklar (bir marta chiziladi)
TT=None;BAZA=None;STILL=set();SEKIN=set();LOOP=8.
def T_():return 0. if TT is None else TT
def to(n,ph=0.):return 0. if TT is None else math.sin(6.2831853*(n*TT)+ph)     # n: loop ichida necha tebranish
_S={};_R={}
def hajm(b,rim):
    """yassi chizmaga hajm: yuqoridan yorug', pastga soyalanadi, chetida rangli nur"""
    al=b[...,3].astype(np.float32)/255;h,w=al.shape;rgb=b[...,:3].astype(np.float32);k=max(6,int(min(h,w)*.035))
    def sh(dx,dy):return cv2.warpAffine(al,np.float32([[1,0,dx],[0,1,dy]]),(w,h))
    soya=cv2.GaussianBlur(np.clip(al-sh(-k*1.6*rim,-k*1.9),0,1),(0,0),k*.55)*al
    yorug=cv2.GaussianBlur(np.clip(al-sh(k*1.2*rim,k*1.4),0,1),(0,0),k*.45)*al
    col=np.array([255,236,180] if rim>0 else [255,120,40],np.float32);sc=np.array([40,34,110] if rim>0 else [44,4,40],np.float32)
    yy=np.linspace(0,1,h,dtype=np.float32)[:,None]
    a1=(soya*.62)[...,None];rgb=rgb*(1-a1)+(rgb*sc/255)*a1
    lum=rgb.mean(-1,keepdims=True)/255;rgb=rgb+(col*al[...,None]-rgb)*(yorug*.55)[...,None]*np.clip(lum*2.2,0,1)
    rgb*=(1.09-.30*yy**1.6)[...,None]
    edge=np.clip(al-sh(-7*rim,7),0,1)*.9;rgb=rgb*(1-edge[...,None])+col*(al*edge)[...,None]
    out=b.copy();out[...,:3]=np.clip(np.minimum(rgb,al[...,None]*255),0,255).astype(np.uint8);return out
def sprite(key,fn,w=2400,h=2000,ax=1200,ay=1650,rim=None):
    if key not in _S:
        sf=skia.Surface(w,h);c=sf.getCanvas();c.clear(0);c.translate(ax,ay);fn(c);a=sf.toarray(colorType=skia.kRGBA_8888_ColorType)
        ys,xs=np.where(a[...,3]>4);x0,y0=max(xs.min()-2,0),max(ys.min()-2,0);b=np.ascontiguousarray(a[y0:ys.max()+3,x0:xs.max()+3])
        if rim:b=hajm(b,rim)
        _S[key]=(b,ax-x0,ay-y0)
    return _S[key]
HZG,HZB=(176,218,220),(182,82,52)
def draw_(cv,sp,x,y,s,haze=0.,hz=HZG,rot=0,alpha=1.,sy=1.):
    """(x,y): tayanch nuqtasi; s: sprite pikseli -> sahna birligi. Nishon o'lchamiga bir marta, sifatli kichraytiriladi."""
    a,ax,ay=sp;k=s*SS;W_,H_=max(1,int(round(a.shape[1]*k))),max(1,int(round(a.shape[0]*k)))
    key=(id(a),W_,H_,int(haze*24),hz)
    if key not in _R:
        r=cv2.resize(a,(W_,H_),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
        if haze>0:
            h_=int(haze*24)/24;r=r.astype(np.float32);r[...,:3]=r[...,:3]*(1-h_)+np.array(hz,np.float32)*(r[...,3:]/255)*h_;r=np.clip(r,0,255).astype(np.uint8)
        _R[key]=skia.Image.fromarray(np.ascontiguousarray(r),colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
    cv.save();cv.resetMatrix();cv.translate(x*SS,y*SS);cv.rotate(rot);cv.scale(1,sy);p=skia.Paint(AntiAlias=True,Alphaf=alpha)
    cv.drawImage(_R[key],round(-ax*k),round(-ay*k),skia.SamplingOptions(skia.FilterMode.kLinear),p);cv.restore()
def put(cv,sp,X,Z,k=1.,y=0.,haze=None,shadow=.45,rot=0):
    x,gy=pr(X,Z);s=F/Z/PU*k
    if shadow:cv.drawPath(blob(ell(x+(-1 if X<0 else 1)*40*s,gy,300*s,56*s)),fillp('#0c140c' if X<0 else '#140408',shadow,max(1,22*s)))
    h=haze if haze is not None else min(.62,max(0,(Z-12)/85))
    ph=X*3.7+Z*1.9;sy=1.;dy=0.
    if id(sp[0]) not in STILL:
        big_=id(sp[0]) in SEKIN;sy=1+(.014 if big_ else .022)*to(3 if big_ else 7+int(abs(ph))%4,ph)
        if not big_:x+=to(2,ph*2)*14*s
    draw_(cv,sp,x,gy-F*y/Z+dy,s,h,HZG if X<0 else HZB,rot,sy=sy)
def bor(i,po,w,a,cl,rim=1,**k):
    who='askar%d'%(1+i%3)
    return sprite(f'b{i}{po}{cl}{a}{w and w.__name__}',lambda c:ch(c,0,0,1.2,who,po,w,a,1,cloth=QC[cl],shw_=False,**k),rim=rim)
def jirk(who,po,w,a,rim=-1,**k):return sprite(f'j{who}{po}{a}{w and w.__name__}',lambda c:ch(c,0,0,1.2,who,po,w,a,-1,shw_=False,**k),rim=rim)
# ---------------- manzara: chapda jannat, o'ngda yong'in
def tog(cv,x0,x1,top,c1,c2,qor=None,seed=1):
    g=np.random.default_rng(seed);P=[(x0,YH+8)]
    n=11
    for i in range(1,n):
        t=i/n;h=math.sin(t*math.pi)**.8*(YH-top)*(1 if i%2 else .66)*g.uniform(.85,1.1);P.append((x0+(x1-x0)*t+g.uniform(-20,20),YH-h))
    P.append((x1,YH+8));cv.drawPath(poly(P),fillp('#ffffff',shader=lin2((0,top),(0,YH),[c1,c2])))
    cv.save();cv.clipPath(poly(P),True)
    for i in range(1,len(P)-1):
        px,py=P[i];cv.drawPath(poly([(px,py),(px+(x1-x0)*.11,YH+8),(px+(x1-x0)*.012,YH+8),(px+14,py+(YH-py)*.45)]),fillp('#102040',.22))
        if qor and i%2:cv.drawPath(poly([(px,py-2),(px+46,py+54),(px+22,py+44),(px+6,py+70),(px-14,py+40),(px-40,py+52)]),fillp(qor,.95))
    cv.restore()
def daraxt(cv,x,y,s,tur,g):
    cv.save();cv.translate(x,y);cv.skew(.035*to(3,x*.02),0);cv.translate(-x,-y);_daraxt(cv,x,y,s,tur,g);cv.restore()
def _daraxt(cv,x,y,s,tur,g):
    cv.drawPath(blob(ell(x+18*s,y,74*s,15*s)),fillp('#06200c',.4,max(.5,5*s)))
    if tur==2:                                   # sarv
        P=blob([(x-30*s,y-20*s),(x-36*s,y-120*s),(x,y-260*s),(x+36*s,y-120*s),(x+30*s,y-20*s),(x,y-6*s)],.9)
        cv.drawPath(P,fillp('#ffffff',shader=lin2((x-30*s,0),(x+34*s,0),['#63b84e','#14502e'])));cv.drawPath(P,strokep(max(1,4*s),'#0e3020'));return
    cv.drawPath(poly([(x-12*s,y),(x-6*s,y-80*s),(x+6*s,y-80*s),(x+13*s,y)]),fillp('#5a3a22'))
    pal=[('#1f6a34','#4aa63c','#a8dc52'),('#c4507a','#f08aac','#ffd6e4'),('#177050','#36ac6c','#94e69c'),('#c88a10','#f2bc2c','#ffe682')][tur if tur!=2 else 0]
    for i in range(3):
        for j in range(9):
            a=g.uniform(0,6.283);r=g.uniform(0,52)*s;cx_,cy_=x+math.cos(a)*r*1.1-i*8*s,y-128*s+math.sin(a)*r*.75-i*11*s;R=(44-i*11)*s*g.uniform(.8,1.15)
            cv.drawCircle(cx_,cy_,R,fillp(pal[i]))
def jannat(cv):
    for x0,y0,h,w in((250,478,170,20),(770,520,128,13)):   # sharshara
        for i in range(5):cv.drawPath(curve([(x0+i*w*.25-w*.5,y0),(x0+i*w*.25-w*.4+6,y0+h*.5),(x0+i*w*.3-w*.6,y0+h)],False),strokep(w*.3,'#f4ffff',.85))
        for i in range(4):
            p=strokep(w*.16,'#ffffff',.95);p.setPathEffect(skia.DashPathEffect.Make([16,20],-T_()*36*22))
            cv.drawPath(curve([(x0+i*w*.28-w*.45,y0),(x0+i*w*.28-w*.36+6,y0+h*.5),(x0+i*w*.32-w*.55,y0+h)],False),p)
        cv.drawPath(blob(ell(x0,y0+h,w*(2.6+.3*to(9,x0)),w)),fillp('#ffffff',.85,8))
    g=np.random.default_rng(31)
    for x0,x1,yy,c in((-200,760,612,'#4c9c4a'),(500,1420,636,'#6cb454'),(-200,420,648,'#58a846')):
        cv.drawPath(blob([(x0,YH+30),(x0+(x1-x0)*.3,yy),(x0+(x1-x0)*.66,yy+18),(x1,YH+22)],.7),fillp(c))
    for i in range(150):                          # uzoq o'rmon
        x=g.uniform(-100,1350);y=g.uniform(YH-14,YH+34);s=.12+(y-YH+14)*.0026
        daraxt(cv,x,y,s,[0,0,0,2,1,3][int(g.integers(6))],g)
def olov(cv,x,y,s,g):
    cv.drawCircle(x,y-30*s,170*s,fillp('#ff5a08',.22,max(.5,70*s)))
    for i in range(int(g.integers(3,6))):
        n=int(g.integers(6));fr=(int(T_()*LOOP*24)+int(g.integers(24)))%24;key=f'al{n}_{fr}'
        if key not in _S:_S[key]=(alanga(n+1,p=fr/24),110,322)
        k=s*g.uniform(.55,1.25)*(1.25 if i==0 else .8)
        draw_(cv,_S[key],x+(0 if i==0 else g.uniform(-95,95)*s),y+g.uniform(-6,10)*s,k)
def tutun(cv,x,y,s,g,h=520):
    for i in range(26):
        t=(i/26+T_()*2)%1;ox,oy,q=g.uniform(-26,26),g.uniform(-26,26),g.uniform(.8,1.2)
        cx_=x+t*t*190*s+ox*s;cy_=y-t*h*s;r=(30+110*t)*s*q;al=min(1,t*9)*(1-t)**.55
        cv.drawCircle(cx_,cy_,r,fillp('#160a12',.58*al,max(.5,r*.3)))
        if t<.4:cv.drawCircle(cx_-r*.2,cy_+r*.35,r*.6,fillp('#ff5a14',.35*(1-t*2.4)*min(1,t*9),max(.5,r*.3)))
def quruq(cv,x,y,s,g):
    def shox(a,ang,l,w,d):
        b=(a[0]+math.sin(ang)*l,a[1]-math.cos(ang)*l);cv.drawPath(poly([a,b],False),strokep(max(1,w),'#120808'))
        if d:shox(b,ang-g.uniform(.4,.9),l*.68,w*.6,d-1);shox(b,ang+g.uniform(.3,.8),l*.62,w*.6,d-1)
    shox((x,y),g.uniform(-.15,.15),120*s,22*s,3)
def xaroba(cv,x,y,s,g):
    cv.drawPath(poly([(x-90*s,y),(x-96*s,y-150*s),(x-56*s,y-128*s),(x-38*s,y-186*s),(x-4*s,y-120*s),(x+30*s,y-142*s),(x+40*s,y-84*s),(x+92*s,y-96*s),(x+88*s,y)]),fillp('#1c0e10'))
    for k in(-56,6,50):cv.drawPath(blob(ell(x+k*s,y-60*s,14*s,24*s)),fillp('#ff8a1c',.95,max(.5,2*s)))
def dozax(cv):
    g=np.random.default_rng(41)
    vx,vy=2420,352                                 # otilayotgan vulqon
    cv.drawPath(blob([(2120,YH+8),(2280,500),(2372,vy+6),(2412,vy+24),(2452,vy),(2560,520),(2740,YH+8)],.35),fillp('#ffffff',shader=lin2((0,vy),(0,YH),['#14060e','#6a2420'])))
    tutun(cv,vx-6,vy,1.15,g,400);cv.drawCircle(vx-6,vy+4,84,fillp('#ffb030',.75,30))
    for dx,n in((-66,6),(50,5),(4,5),(110,6)):
        P=[(vx-6,vy+14)]
        for i in range(1,n):P.append((vx+dx*i/n*2+g.uniform(-34,34),vy+i*(YH-vy)/n))
        cv.drawPath(curve(P,False),strokep(26,'#ff3a08',.22));cv.drawPath(curve(P,False),strokep(7,'#f0540e',.9));cv.drawPath(curve(P,False),strokep(2,'#ffc850',.9))
    olov(cv,vx-6,vy+22,.55,g)
    for x,y,s in((1900,668,.42),(2120,690,.5),(2660,664,.36),(2900,680,.44),(3220,662,.4)):
        tutun(cv,x,y-60*s,s*1.3,g);xaroba(cv,x,y,s,g);olov(cv,x-30*s,y-20*s,s*.7,g);olov(cv,x+58*s,y,s*.55,g)
    def shox(P,w,d):
        cv.drawPath(poly(P,False),strokep(w*4.5,'#d850ff',.16));cv.drawPath(poly(P,False),strokep(w*2,'#ffc0f0',.55));cv.drawPath(poly(P,False),strokep(w*.7,'#ffffff'))
        if d:
            for i in(2,5):
                Q_=[P[i]]
                for k in range(4):Q_.append((Q_[-1][0]+g.uniform(-38,38)+(22 if i==5 else -22),Q_[-1][1]+g.uniform(10,34)))
                shox(Q_,w*.5,0)
    for j,(x,y) in enumerate(((2640,330),(3120,360),(2080,260))):   # chaqmoq
        d=(T_()-(.11,.47,.78)[j])%1;kor=TT is None or d<.022 or .034<d<.05
        P=[(x,y)]
        for i in range(12):P.append((P[-1][0]+g.uniform(-34,34),P[-1][1]+g.uniform(14,36)))
        cv.saveLayer(None,None)
        if kor:cv.drawCircle(x,y+10,90,fillp('#ffb0ff',.28,40))
        shox(P,5.5,1)
        if not kor:cv.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kClear))
        cv.restore()
        if TT is not None and kor:cv.drawCircle(x,y+160,560,fillp('#c890ff',.16,200))
def oqim(cv):
    g=np.random.default_rng(77)
    for i in range(130):
        Z=1/g.uniform(1/45,1/7.5);f=g.uniform(-.75,.75)
        Z2=Z-((T_()*3+g.random())%1)*1.6
        rc=-13.5+4.5*math.sin(Z2/9+.6);x,y=pr(rc+f*(1.15+Z2*.012),Z2);r2=-13.5+4.5*math.sin((Z2-.55)/9+.6);x2,y2=pr(r2+f*(1.15+Z2*.012),Z2-.55)
        cv.drawPath(poly([(x,y),(x2,y2)],False),strokep(max(1,F*.035/Z2),'#f0ffff',.75*math.sin(3.14159*((T_()*3+i*.137)%1))**.5 if TT is not None else .5))
def yer_narsa(cv):        # yerdagi daraxt, olov, xaroba: uzoqdan yaqinga
    g=np.random.default_rng(51);obj=[]
    for i in range(170):
        Z=1/g.uniform(1/70,1/9.5);X=-g.uniform(4.5,1.7*Z+10);rc=-13.5+4.5*math.sin(Z/9+.6)
        if abs(X-rc)<2.2 or(Z<40 and X>-19 and g.random()<.8):continue
        obj.append((Z,X,'d',int(g.integers(4))))
    for i in range(34):
        Z=1/g.uniform(1/70,1/8.0);X=g.uniform(3.5,1.5*Z+6);obj.append((Z,X,['o','q','q','x'][int(g.integers(4))],0))
    for Z,X,t,tur in sorted(obj,reverse=True):
        x,y=pr(X,Z);s=F/Z/PU
        if t=='d':daraxt(cv,x,y,s*3.4,tur,g)
        elif t=='o':tutun(cv,x,y,s*1.5,g,340);olov(cv,x,y,s*2.0,g)
        elif t=='q':
            quruq(cv,x,y,s*3.4,g)
            if g.random()<.5:olov(cv,x+10,y,s*.9,g)
        else:xaroba(cv,x,y,s*2.2,g);olov(cv,x,y-8,s*1.5,g)
def shahar(cv):
    sp=sprite('adlan',lambda c:(c.scale(.5,.5),Q.adlan_(c)),w=2600,h=2200,ax=1300,ay=2000,rim=1)
    draw_(cv,sp,CX-930,YH+132,.444)
def kemalar(cv):
    sh=sprite('kema',lambda c:(c.scale(.62,.62),M.kema(c)),rim=-1)
    sea=[pr(17,400),pr(2000,400),pr(70,15),pr(34,15),pr(27,26),pr(24,48),pr(21,90),pr(18,180)]
    P=poly(sea);cv.drawPath(P,fillp('#ffffff',shader=lin2((0,YH),(0,YH+380),['#b84a2a','#4a1428','#0e0616'])));cv.save();cv.clipPath(P,True)
    g=np.random.default_rng(3)
    for i in range(520):
        Z=1/g.uniform(1/220,1/15);X=g.uniform(17,70);x,y=pr(X,Z);x+=to(2,i)*F*.45/Z;w=F*g.uniform(.5,1.6)/Z;cv.drawPath(blob(ell(x,y,w,max(1.2,w*.09))),fillp(['#ffb050','#100418','#ff6a20','#100418'][i%4],.62,max(.5,w*.03)))
    cv.restore();cv.drawPath(poly(sea[2:],False),strokep(10,'#ffc890',.8))
    for X,Z,k in((26,210,3.4),(52,200,3.4),(80,215,3.4),(27,130,3.2),(56,135,3.2),(30,82,3.0),(58,88,3.0),(31,52,2.8),(31,34,2.7),(38,26,2.5)):
        put(cv,sh,X,Z,k,haze=min(.55,Z/330+.02),shadow=0,rot=1.6*to(2,X),y=.12*to(3,Z))
# ---------------- qo'shinlar
def katta(key,fn,sc=.6,rim=-1):return sprite(key,lambda c:(c.scale(sc,sc),fn(c)),w=2600,h=2600,ax=1300,ay=2250,rim=rim),1/sc
def lashkarlar(cv):
    g=np.random.default_rng(12);obj=[]
    def add(sp,X,Z,k=1.,y=0.,sh=.4):obj.append((Z,sp,X,k,y,sh))
    def big(key,fn,X,Z,k=1.,y=0.,sh=.45,sc=.6,rim=-1):
        sp,m=katta(key,fn,sc,rim);add(sp,X,Z,k*m,y,sh)
        if key in('manj','minora'):STILL.add(id(sp[0]))
        elif key[:3] in('fil','vel','zug','org'):SEKIN.add(id(sp[0]))
    def qism(X0,Z0,cl,turi,qator=3,ustun=4):   # bir o'lka bo'linmasi: bayroq, sardor, saf
        for r in range(qator):
            for c in range(ustun):
                i=int(g.integers(3));X,Z=X0+c*1.25+g.uniform(-.1,.1),Z0+r*2.1+g.uniform(-.2,.2)
                if turi=='nayza':sp=bor(i,['sanch','tur'][r%2],PIKE if r==0 else SPEAR,[80,8,70][int(g.integers(3))],cl,sh='baland')
                elif turi=='qilich':sp=bor(i,['chop','yur','yugur'][int(g.integers(3))],[SABER,AXE,CLEAVER][int(g.integers(3))],[26,-10,44][int(g.integers(3))],cl,sh='dumaloq')
                else:sp=sprite(f'kam{cl}{c%2}',lambda cv_:(cv_.scale(1.2,1.2),Q.kamonchi(cv_,0,0,.96,-40+8*(c%2))),rim=1)
                if any((X-a)**2+((Z-b)*.45)**2<c*c for a,b,c in CHAP):continue
                add(sp,X,Z)
        add(sprite(f'bn{cl}',lambda c:banner(c,0,0,1.9,QC[cl]),rim=1),X0+ustun*.5,Z0+qator*1.8+.3)
    CHAP=[(-6.4,14.5,2.1),(-11.5,13.8,2.2),(-13,24,2.6),(-17,55,3.0),(-18.5,17,1.8),(-22,33,3.0),(-9.6,11,1.8)]
    # ---- Borono: chapda, har o'lka o'z qurolida
    for X0,Z0,cl,t in((-7.6,12.6,0,'nayza'),(-8.8,19.5,2,'kamon'),(-7.6,27,4,'nayza'),(-16,31,5,'kamon'),(-24,34,0,'nayza'),(-8.6,38,1,'qilich'),(-18,45,2,'nayza'),(-10,52,4,'kamon'),(-24,62,5,'nayza'),(-9,64,0,'qilich')):
        qism(X0,Z0,cl,t)
    for X,Z,k in((-6.4,14.5,1.12),(-13,24,1.15),(-17,55,1.15)):big('fil',Q.fil,X,Z,k,rim=1)
    for X,Z in((-11.5,13.8),(-22,33),(-31,46)):big('manj',Q.manjaniq,X,Z,.92,rim=1)
    for X,Z in((-18.5,17),(-29,38),(-13,66)):big('minora',Q.minora,X,Z,1.08,rim=1,sc=.55)
    big('nog',Q.nogora,-9.2,10.9,.95,rim=1,sc=1.);big('karn',Q.karnay,-10.9,10.0,.98,rim=1,sc=1.)
    for X,Z,cl,col,ph in((-3.2,15.5,0,'#8a5230',0),(-2.9,19.5,1,'#c8a070',1),(-3.5,23.5,2,'#4a3024',0),(-3.0,28,4,'#e8dcc8',1),(-3.6,34,5,'#6a3c24',0),(-3.1,41,3,'#4a3024',1)):
        add(sprite(f'ot{cl}',lambda c:(c.scale(1.2,1.2),horse(c,0,0,.95,col,ph,lambda q:ch(q,-10,-175,.86,'askar1',dict(al=(-50,60),ar=(170,-30),lean=8),SPEAR,74,cloth=QC[cl],shw_=False),QC[cl])),rim=1),X,Z)
    # ---- Jirkanchlar: o'ngda, katta maxluqlar va ularning malaylari
    J_=[('jir','chop',AXE,20),('jir3','yugur',CLEAVER,40),('jir2','sanch',SPEAR,74),('jir','yur',CLUB,24),('jir3','chop',CLUB,30),('jir2','yugur',CLEAVER,30),('jir','yugur',SPEAR,60),('jir3','yur',HAMMER,20)]
    BOSH=[(14.5,26,4.2),(28,50,5.0),(6.8,20,2.2),(9.2,11.6,2.4),(12.5,16,2.6),(12,37,2.8),(5.3,12.6,1.5),(6.2,16,1.5),(21,30,3.0)]
    n=0
    while n<230:
        Z=1/g.uniform(1/80,1/11.5);X=g.uniform(2.9+Z*.035,6.5+Z*.2)
        if any((X-a)**2+((Z-b)*.55)**2<c*c for a,b,c in BOSH):continue
        w,po,wp,a=J_[int(g.integers(len(J_)))];add(jirk(w,po,wp,a),X,Z,float(g.uniform(.8,1.16)));n+=1
    big('vel',M.velikan,14.8,25.5,1.55,sc=.55);big('vel',M.velikan,29,50,1.5,sc=.55);big('vel',M.velikan,19,88,1.6,sc=.55)
    big('zug',lambda c:ch(c,0,0,1.2,'jzug',dict(al=(-190,-30),ar=(150,-190),lean=6,foot=(-40,0,46,0),mouth='A'),HAMMER,-18,-1,shw_=False),6.8,20,2.25,sc=1.)
    big('orgR',lambda c:M.orgimchak(c,chavandoz=True),9.6,11.4,1.42,sc=.8)
    big('org2',lambda c:M.orgimchak(c,'#3f4a6a','#e0a030'),12.6,16,1.6,sc=.8)
    big('org3',lambda c:M.orgimchak(c,'#6a3448','#f0d060',chavandoz=True),11.5,37,2.1,sc=.8)
    big('org2',lambda c:None,24,66,2.0,sc=.8)
    big('it0',lambda c:M.it(c),5.2,12.4,1.22,sc=.9);big('it1',lambda c:M.it(c,'#5a5468',1),7.1,9.4,1.05,sc=.9);big('it1',lambda c:None,5.9,16,1.25,sc=.9);big('it0',lambda c:None,5.0,24,1.05,sc=.9)
    big('itboqar',lambda c:ch(c,0,0,1.2,'jbosh',dict(al=(-190,-40),ar=(150,-190),lean=-8,mouth='A'),CLUB,-20,-1,shw_=False),7.0,13.4,1.15,sc=1.)
    for Z,sp,X,k,y,sh in sorted(obj,key=lambda o:-o[0]):
        put(cv,sp,X,Z,k,y=y,shadow=sh)
# ---------------- o'qlar, manjaniq toshlari va uchar jirkanchlar
def oqlar(cv):
    g=np.random.default_rng(21);oq_=sprite('oq',lambda c:(c.scale(2,2),c.translate(-170,0),Y.oq(c)),ax=1200,ay=1000)
    for i in range(46):
        u=g.uniform(.2,.88);Z=g.uniform(18,44);X0,X1=-9+g.uniform(-3,3),9+g.uniform(-3,4);peak=g.uniform(3.6,6.4)
        al=1.
        if TT is not None:u=(u+TT*3)%1;al=min(1,u*9,(1-u)*9)
        def at(t):return np.array(pr(X0+(X1-X0)*t,Z,1.6+4*peak*t*(1-t)))
        a,b=at(u),at(u+.015);ang=math.degrees(math.atan2(*(b-a)[::-1]));s=F/Z/390*1.05
        cv.drawPath(poly([tuple(at(max(0,u-.06))),tuple(a)],False),strokep(max(1.2,6*s),'#fff0d0',.35*al))
        draw_(cv,oq_,a[0],a[1],s,rot=ang,alpha=al)
    for j,(P,r) in enumerate((([(CX-540,520),(CX-250,230),(CX+80,300),(CX+260,420)],26),([(CX-900,600),(CX-600,300),(CX-380,330)],19),([(CX-80,560),(CX+260,350),(CX+560,520)],16))):
        p0,p1,p2=np.array(P[0],float),np.array(P[-2],float)+(0,-80),np.array(P[-1],float)
        def bz(t):return (1-t)**2*p0+2*t*(1-t)*p1+t*t*p2
        u=1. if TT is None else (TT*2+j*.37)%1;al=1 if TT is None else min(1,u*8,(1-u)*8);x,y=bz(u)
        for i in range(22):
            t=max(0,u-.34+.34*i/22);q=bz(t);a_=i/22
            cv.drawPath(blob(ell(q[0]+g.uniform(-7,7),q[1]+g.uniform(-7,7),r*(.2+.55*a_),r*(.18+.5*a_))),fillp('#ffb060' if a_>.72 else '#6a4a68',(.12+.45*a_)*al,3+6*(1-a_)))
        cv.drawPath(blob(ell(x,y,r*2,r*2)),fillp('#ff8a20',.5*al,r))
        cv.drawPath(blob([(x-r,y),(x-r*.5,y-r*.9),(x+r*.6,y-r*.7),(x+r,y+r*.2),(x+r*.3,y+r*.9),(x-r*.6,y+r*.7)],.4),fillp('#8a5a50',al));cv.drawPath(blob(ell(x+r*.3,y-r*.25,r*.45,r*.4)),fillp('#ffd050',al))
def uchar(cv):
    def q(key,x,y,sc,fn,haze=0.,rim=-1,n=0,ph=0.):
        if n is None:                     # qanot qoqadi: 6 holat
            u=int(round((to(int(9),ph)*.5+.5)*5));key=f'{key}_{u}';f2=fn;fn=lambda c:f2(c,.1+.8*u/5)
        sp=sprite(key,lambda c:(c.scale(.7,.7),fn(c)),w=1800,h=1600,ax=900,ay=700,rim=rim)
        draw_(cv,sp,x+to(1,ph)*sc*130,y+to(2,ph*1.7)*sc*110,sc/.7,haze,HZB,rot=to(2,ph)*4)
    q('k1',CX+1130,330,.33,lambda c,u:M.korshapalak(c,u),n=None,ph=0);q('k2',CX+700,250,.17,lambda c,u:M.korshapalak(c,u,'#6a4a7a'),.2,n=None,ph=2);q('k3',CX+1420,560,.19,lambda c,u:M.korshapalak(c,u,'#7a3a4a'),.1,n=None,ph=4)
    q('a1',CX+470,470,.16,lambda c,u:M.ajdar(c,u),.15,n=None,ph=1);q('a2',CX+1470,160,.12,lambda c,u:M.ajdar(c,u,'#6a5a86'),.1,n=None,ph=3)
    q('p1',CX+330,530,.14,M.pufak,ph=1.3);q('p2',CX+1190,520,.12,lambda c:M.pufak(c,'#8a6ab0'),.15,ph=3.1)
    for i,(x,y,s) in enumerate(((CX+300,370,.045),(CX+380,320,.032),(CX+940,520,.055),(CX+1540,380,.06),(CX+880,120,.04))):
        q(f'kk{i%2}',x,y,s,lambda c,u:M.korshapalak(c,u,'#3a1a40',False),.1,n=None,ph=i*1.7)
    g=np.random.default_rng(8)                                  # jannat tomonda oq kaptarlar
    for i in range(16):
        x,y=CX-g.uniform(150,620),g.uniform(130,470);s=g.uniform(7,17);al=1.
        if TT is not None:
            f=((CX-150-x)/470+TT)%1;x=CX-620+470*f;al=min(1,f*7,(1-f)*7);y+=8*to(2,i)
        w=to(14,i*2.1)*s*1.1
        cv.drawPath(blob([(x-s*2,y-s*.7+w),(x-s*.4,y-s*.1),(x,y+s*.2),(x+s*.5,y-s*.2),(x+s*2,y-s+w),(x+s*.6,y+s*.35),(x,y+s*.6),(x-s*.6,y+s*.35)],.5),fillp('#ffffff',al))
# ---------------- oldingi plan: sarkarda va uning safi (o'yindagi tartib)
def oldi(cv):
    kid=sprite('kid',lambda c:ch(c,0,0,1.2,'nberuvchi',dict(al=(-60,90),ar=(200,-60),lean=8,foot=(-20,0,24,0)),JV(-70),0,1,k=1.,shw_=False),rim=1)
    kid2=sprite('kid2',lambda c:ch(c,0,0,1.2,'nberuvchi2','tur',JV(-80),0,1,k=1.,shw_=False),rim=1)
    sark=sprite('sark',lambda c:ch(c,0,0,1.2,'sarkarda',dict(al=(-128,-196),ar=(214,-60),lean=-6,foot=(-60,0,56,0),hl='grip',hR='open',mouth='A',pl=rotp(JV(-17,1.55,200),0,False,1.)),wind=90,shw_=False),rim=1)
    hm=sprite('him',lambda c:ch(c,0,0,1.2,'himoyachi',dict(al=(-90,100),ar=(170,60),lean=3),PIKE,77,1,sh='baland',k=.8,shw_=False),rim=1)
    put(cv,kid,-4.7,10.4,1.0,haze=0);put(cv,kid2,-4.25,8.9,.95,haze=0)
    put(cv,hm,-1.6,10.3,1.02,haze=0);put(cv,sark,-2.85,8.7,1.16,haze=0);put(cv,hm,-1.05,8.5,1.02,haze=0)
    for X,Z,w,po,wp,a,k in((4.2,10.2,'jir2','sanch',SPEAR,76,1.0),(2.5,10.8,'jir3','yugur',CLEAVER,40,.98),(4.9,8.9,'jir','chop',AXE,20,1.04),(3.1,8.8,'jir','yugur',CLUB,28,.92),(1.9,9.6,'jir3','chop',CLUB,30,.86)):
        put(cv,jirk(w,po,wp,a),X,Z,k,haze=0)
def chang_(cv):
    g=np.random.default_rng(9)
    for i in range(90):
        Z=1/g.uniform(1/60,1/11);X=g.uniform(2,9+Z*.2) if i%3 else g.uniform(-12,-3);x,y=pr(X,Z,g.uniform(0,.5));r=F*g.uniform(.4,1.0)/Z
        cv.drawPath(blob(ell(x,y,r,r*.55)),fillp('#e8f4c8' if X<0 else '#ff9a5a',.11,r*.4))
    for i in range(260):                                          # o'ngda cho'g', chapda nur zarrasi va gulbarg
        L_=i%3==0
        x=g.uniform(0,CX) if L_ else g.uniform(CX,FW);y=g.uniform(120,FH-100);r=g.uniform(2,5.5)
        if TT is not None:
            y=120+((y-120)+(1 if L_ else -1)*TT*(FH-220))%(FH-220);x+=26*to(3 if L_ else 5,i)
        cv.drawCircle(x,y,r*3,fillp('#fff0a0' if L_ else '#ff5a10',.25,r*1.6))
        cv.drawPath(blob(ell(x,y,r*(1.5 if i%2 else 1),r*.8)),fillp(('#ffd0e0' if i%2 else '#fffbe0') if L_ else '#ffd860',g.uniform(.6,1)))
def tekis():
    a=fon(FW,FH,SS,CX,YH,F,CH) if BAZA is None else BAZA();sf=skia.Surface(a,colorType=skia.kRGBA_8888_ColorType);cv=sf.getCanvas();cv.scale(SS,SS)
    jannat(cv);dozax(cv);kemalar(cv);shahar(cv);oqim(cv);yer_narsa(cv);lashkarlar(cv);chang_(cv);oqlar(cv);uchar(cv);oldi(cv)
    sf.flushAndSubmit();del cv,sf
    return a
def linza(a,k=.30,zum=0.):      # 0.5x: baliqko'z egilishi, nur taralishi va chetlarda soya
    Wo,Ho=int(W*SS),int(H*SS)
    u,v=np.meshgrid((np.arange(Wo,dtype=np.float32)-Wo/2+.5)/(Wo/2),(np.arange(Ho,dtype=np.float32)-Ho/2+.5)/(Wo/2));r2=u*u+v*v;m=(1+k*(r2-.3))*(1-zum)
    b=cv2.remap(a,((FW/2+u*m*W/2)*SS).astype(np.float32),((FH/2+v*m*W/2-95*(u*u-.25))*SS).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)[...,:3].astype(np.float32)
    sm_=cv2.resize(b,(Wo//6,Ho//6),interpolation=cv2.INTER_AREA);br=sm_*np.clip((sm_.max(-1,keepdims=True)-205)/50,0,1)
    gl=cv2.resize(cv2.GaussianBlur(br,(0,0),7),(Wo,Ho))*.55;b=255-(255-b)*(255-np.clip(gl,0,255))/255
    bl=cv2.GaussianBlur(b,(0,0),1.6);b=b+(b-bl)*.45                              # o'tkirlik
    lum=b.mean(-1,keepdims=True);b=lum+(b-lum)*1.09;b=(b-128)*1.05+128
    d=np.clip((r2-.55)/.75,0,1)[...,None];b=b*(1-d*.5)+np.array([16,8,30],np.float32)*d*.5
    out=np.full((Ho,Wo,4),255,np.uint8);out[...,:3]=np.clip(b,0,255);return out
def img(a):return skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kRGBA_8888_ColorType)
def yozuv(a,foiz=.64):   # ko'rinish: nom va yuklanish chizig'i
    sf=skia.Surface(int(W*SS),int(H*SS));cv=sf.getCanvas();cv.drawImage(img(a),0,0);cv.scale(SS,SS)
    tf=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf')
    def mat(t,x,y,sz,col,sp=0,st=0):
        f=skia.Font(tf,sz);f.setEdging(skia.Font.Edging.kAntiAlias);ws=[f.measureText(c) for c in t];X=x-(sum(ws)+sp*(len(t)-1))/2
        for c,w in zip(t,ws):
            if st:cv.drawString(c,X,y,f,strokep(st,'#2a1030'))
            cv.drawString(c,X,y,f,fillp(col));X+=w+sp
    fill(cv,G((0,H-260),(0,H),[(24,8,32,0),(24,8,32,215)]),rect=skia.Rect(0,H-260,W,H))
    mat('BORONO',W/2,178,142,'#ffe6a0',22,18);pass
    x0,x1,y=W/2-520,W/2+520,H-86
    R_=lambda w:skia.RRect.MakeRectXY(skia.Rect(x0,y,x0+w,y+34),17,17)
    cv.drawRRect(R_(x1-x0),fillp('#241028'));cv.save();cv.clipRRect(R_((x1-x0)*foiz),True);fill(cv,G((0,y),(0,y+34),[(255,226,130,255),(246,168,40,255),(206,104,26,255)]),rect=skia.Rect(x0,y,x1,y+34));cv.drawRect(skia.Rect(x0,y+5,x1,y+11),fillp('#ffffff',.45));cv.restore()
    cv.drawRRect(R_(x1-x0),strokep(8,'#0e0810'));o=strokep(3,'#e2a93f');cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0-7,y-7,x1+7,y+41),24,24),o)
    mat(f'{int(foiz*100)}%',W/2,H-30,34,'#fff0c8',2,7)
    return sf.makeImageSnapshot()
if __name__=='__main__':
    a=linza(tekis());img(a).save(OUT+'/rasm.png',skia.kPNG);yozuv(a).save(OUT+'/ekran.png',skia.kPNG)
