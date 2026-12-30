"""Yuklanish ekrani rasmi: 0.5x (baliqko'z) keng plan. Ma'nosi: chapda vatan (Adlan, saf tortgan qo'shin), o'ngda dengizdan kelgan bosqin, oldinda sarkarda.
Dunyo yer tekisligida (X o'ng, Z uzoq) quriladi, personajlar o'yinning o'z chizmasi. python3 rasm.py <papka>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
OUT=sys.argv[1];sys.argv=sys.argv[:1]
from uslub import *
import oyin_yangi as Y
from jang import horse,banner,QC
from nayza import flier
from sets import cloud,hills,adlan,ship
import numpy as np,cv2
W,H=2560,1180            # telefon yotiq holatda (19.5:9)
FW,FH=3400,1640          # tekis chizma, keyin linza bilan egiladi
CX,YH,F,CH=FW/2,662,1120,4.3     # ufq, fokus, kamera balandligi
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
_S={}
def sprite(key,fn,w=2400,h=2000,ax=1200,ay=1650,rim=None):
    if key not in _S:
        sf=skia.Surface(w,h);c=sf.getCanvas();c.clear(0);c.translate(ax,ay);fn(c);a=sf.toarray(colorType=skia.kRGBA_8888_ColorType)
        ys,xs=np.where(a[...,3]>4);x0,y0=max(xs.min()-2,0),max(ys.min()-2,0);b=np.ascontiguousarray(a[y0:ys.max()+3,x0:xs.max()+3])
        if rim:          # orqadagi quyoshdan yorug' hoshiya (rim: qaysi tomonda)
            al=b[...,3].astype(np.float32)/255;sh=np.roll(np.roll(al,7,0),-7*rim,1);e=np.clip(al-sh,0,1)[...,None]*.8;col=np.array([255,214,130],np.float32)
            rgb=b[...,:3].astype(np.float32);b[...,:3]=np.clip(rgb*(1-e)+col*al[...,None]*e,0,255).astype(np.uint8)
        im=skia.Image.fromarray(b,colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType).withDefaultMipmaps()
        _S[key]=(im,ax-x0,ay-y0)
    return _S[key]
HZ=(236,150,120)
def put(cv,sp,X,Z,k=1.,y=0.,haze=None,shadow=.45,rot=0):
    im,ax,ay=sp;x,gy=pr(X,Z);s=F/Z/PU*k
    if shadow:cv.drawPath(blob(ell(x,gy,260*s,46*s)),fillp('#1c0a1c',shadow,max(1,12*s)))
    h=haze if haze is not None else min(.62,max(0,(Z-9)/75))
    p=skia.Paint(AntiAlias=True)
    if h>0:p.setColorFilter(skia.ColorFilters.Blend(skia.Color(*HZ,int(h*255)),skia.BlendMode.kSrcATop))
    cv.save();cv.translate(x,gy-F*y/Z);cv.rotate(rot);cv.scale(s,s);cv.drawImage(im,-ax,-ay,SA,p);cv.restore()
def bor(i,po,w,a,cl,rim=1,**k):
    who='askar%d'%(1+i%3)
    return sprite(f'b{i}{po}{cl}{a}',lambda c:ch(c,0,0,1.2,who,po,w,a,1,cloth=QC[cl],shw_=False,**k),rim=rim)
def jirk(who,po,w,a,rim=-1,**k):return sprite(f'j{who}{po}{a}',lambda c:ch(c,0,0,1.2,who,po,w,a,-1,shw_=False,**k),rim=rim)
# ---------------- osmon, ufq, yer
def osmon(cv):
    fill(cv,G((0,0),(0,YH),[(34,28,84,255),(84,66,140,255),(186,98,140,255),(255,166,96,255),(255,232,160,255)],[0,.3,.58,.82,1]))
    sx=CX+40
    for i in range(26):
        a=i*2*math.pi/26+.05;cv.drawPath(poly([(sx,YH),(sx+2600*math.cos(a-.035),YH+2600*math.sin(a-.035)),(sx+2600*math.cos(a+.035),YH+2600*math.sin(a+.035))]),fillp('#ffe8a8',.085))
    fill(cv,RG((sx,YH),760,[(255,252,224,255),(255,216,124,205),(255,170,90,0)],[0,.3,1]),skia.BlendMode.kScreen)
    cv.drawPath(blob(ell(sx,YH-20,120,120,n=28)),fillp('#fffbe0'))
    for x,y,s,c,sh,a in((3320,120,1.6,'#3a2a60','#8a4a70',.9),(420,200,1.7,'#9c70aa','#f29a80',.9),(900,330,.9,'#d0849a','#ffc890',.8),(1220,120,1.0,'#70549a','#c87a94',.7),(2130,310,.9,'#c87c98','#ffb888',.8),(2640,190,1.9,'#4a3470','#b05c80',.95),(2990,330,1.3,'#3a2a60','#8a4a70',.9),(1850,90,.8,'#6a4a90','#c8708c',.6)):cloud(cv,x,y,s,c,sh,a)
def yer(cv):
    hills(cv,YH-14,22,'#a8627c','#8a4a68',11,0,210,True) if False else None
    for x0,x1,hh,c in((-200,620,120,'#8a5a80'),(330,1150,78,'#a86c84'),(900,1420,40,'#c4808a')):
        cv.drawPath(blob([(x0,YH+10),(x0+(x1-x0)*.28,YH-hh*.7),(x0+(x1-x0)*.5,YH-hh),(x0+(x1-x0)*.74,YH-hh*.55),(x1,YH+10)],.5),fillp(c))
    fill(cv,G((0,YH),(0,FH),[(226,160,118,255),(188,122,88,255),(132,76,66,255),(70,36,48,255)],[0,.16,.52,1]),rect=skia.Rect(0,YH,FW,FH))
    # dengiz (o'ngda)
    sea=[pr(7,400),pr(2000,400),pr(70,14),pr(30,14),pr(23,24),pr(18,45),pr(12,90),pr(8,180)]
    P=poly(sea);cv.drawPath(P,fillp('#ffffff',shader=lin2((0,YH),(0,YH+420),['#f4c496','#8a6a94','#35386c'])));cv.save();cv.clipPath(P,True)
    g=np.random.default_rng(3)
    for i in range(420):
        Z=1/g.uniform(1/220,1/14);X=g.uniform(8,70);x,y=pr(X,Z);w=F*g.uniform(.5,1.6)/Z;cv.drawPath(blob(ell(x,y,w,max(1.2,w*.06))),fillp('#ffe0b0' if i%3 else '#2a2a58',.5))
    cv.restore();cv.drawPath(poly(sea[2:],False),strokep(14,'#fff0d8',.85))
    # o'rtadagi ochiq yo'lak va yer to'qimasi: perspektivani ko'rsatadi
    road=[pr(-.5,300),pr(.5,300),pr(2.6,4),pr(-2.6,4)];cv.drawPath(poly(road),fillp('#ffd9a0',.20,18))
    for i in range(900):
        Z=1/g.uniform(1/90,1/4);X=g.uniform(-26,20);x,y=pr(X,Z);w=F*g.uniform(.05,.3)/Z
        if X>10+Z*.2 and Z>14:continue
        cv.drawPath(blob(ell(x,y,w,w*.14)),fillp('#3a1c2c' if i%2 else '#f0b888',.30))
    for i in range(520):
        Z=g.uniform(4.6,26);X=g.uniform(-18,13);x,y=pr(X,Z);s=F/Z
        for d in(-1,0,1):cv.drawPath(poly([(x+d*.03*s,y),(x+d*.09*s,y-s*g.uniform(.12,.26))],False),strokep(max(1,s*.016),'#4a2a2c',.75))
def shahar(cv):
    x,y=pr(-43,90);cv.saveLayer(None,None);adlan(cv,x,y,.62,.55);cv.drawPaint(fillp('#e89880',.30,0,skia.BlendMode.kSrcATop));cv.restore()
def kemalar(cv):
    sh=[sprite('ship',lambda c:ship(c,0,0,1.6,sail='#7a2030',flip=-1),rim=-1)]
    for X,Z,k in((20,190,3.0),(36,200,3.0),(62,170,3.0),(15,120,2.6),(31,105,2.6),(54,100,2.6),(84,110,2.6),(24,66,2.4),(46,60,2.4),(27,38,2.0),(33,27,1.8)):
        put(cv,sh[0],X,Z,k,haze=min(.6,Z/300+.04),shadow=0)
# ---------------- qo'shinlar
def lashkarlar(cv):
    g=np.random.default_rng(12);obj=[]
    # Borono: tartibli saflar, har o'lka o'z rangi va bayrog'i bilan
    for bi,(X0,Z0,cl,kind) in enumerate(((-9.5,11,0,0),(-16,13,1,1),(-9,19,2,1),(-18,23,3,0),(-8,30,4,0),(-19,37,5,1),(-9,46,1,0),(-22,56,0,1),(-10,66,2,0),(-30,30,4,1),(-27,15,5,0))):
        for r in range(3):
            for c in range(5):
                X,Z=X0+c*1.15+g.uniform(-.08,.08),Z0+r*1.9
                sp=bor(c%3,'tur' if kind else 'sanch',SPEAR,6 if kind else 80,cl,sh='dumaloq' if kind else 'baland') if True else None
                obj.append((Z,sp,X,1.0))
        bn=sprite(f'bn{cl}',lambda cv_:banner(cv_,0,0,1.9,QC[cl]),rim=1);obj.append((Z0+5.8,bn,X0+2.3,1.0))
    # Jirkanchlar: tartibsiz to'da, qirg'oqdan bostirib kelyapti
    J_=[('jir','chop',AXE,20),('jir3','yugur',CLEAVER,40),('jir2','sanch',SPEAR,74),('jir','yur',CLUB,24),('jir3','chop',CLUB,30),('jir2','yugur',CLEAVER,30)]
    for i in range(360):
        Z=1/g.uniform(1/78,1/10.5);X=g.uniform(3.2+Z*.04,8.6+Z*.13)
        if 7.0<X<14.5 and 17<Z<30:continue          # Zug'um atrofi ochiq
        w,po,wp,a=J_[int(g.integers(len(J_)))];obj.append((Z,jirk(w,po,wp,a),X,float(g.uniform(.82,1.15))))
    # otliqlar oldingi safda hujumda
    for X,Z,cl,col,ph in((-4.6,15,0,'#8a5230',0),(-4.0,21,1,'#c8a070',1),(-5.0,28,2,'#4a3024',0)):
        sp=sprite(f'ot{cl}',lambda c:(c.scale(1.2,1.2),horse(c,0,0,.95,col,ph,lambda q:ch(q,-10,-175,.86,'askar1',dict(al=(-50,60),ar=(170,-30),lean=8),SPEAR,74,cloth=QC[cl],shw_=False),QC[cl])),rim=1);obj.append((Z,sp,X,1.0))
    obj.append((22.5,sprite('zug',lambda c:ch(c,0,0,1.2,'jzug',dict(al=(-190,-30),ar=(150,-190),lean=6,foot=(-40,0,46,0),mouth='A'),HAMMER,-18,-1,shw_=False),rim=-1),10.6,2.9))
    obj.append((11.6,jirk('jbosh','yur',HAMMER,26),7.6,1.05))
    for Z,sp,X,k in sorted(obj,key=lambda o:-o[0]):
        put(cv,sp,X,Z,k,haze=(0.03 if sp is _S.get('zug') else None),shadow=.4)
# ---------------- o'qlar va uchar jirkanchlar
def oqlar(cv):
    g=np.random.default_rng(21);oq_=sprite('oq',lambda c:(c.scale(2,2),c.translate(-170,0),Y.oq(c)),ax=1200,ay=1000)
    for i in range(34):
        u=g.uniform(.12,.9);Z=g.uniform(14,34);X0,X1=-13+g.uniform(-3,3),8+g.uniform(-3,3);peak=g.uniform(4.2,6.2)
        def at(t):return np.array(pr(X0+(X1-X0)*t,Z,1.5+4*peak*t*(1-t)))
        a,b=at(u),at(u+.015);ang=math.degrees(math.atan2(*(b-a)[::-1]));s=F/Z/390*1.1
        cv.drawPath(poly([tuple(at(u-.05)),tuple(a)],False),strokep(max(1.2,6*s),'#fff0d0',.35))
        cv.save();cv.translate(*a);cv.rotate(ang);cv.scale(s,s);cv.drawImage(oq_[0],-oq_[1],-oq_[2],SA);cv.restore()
def uchar(cv):
    for i,(x,y,s,ph,c) in enumerate(((CX+880,250,.36,0,'#8a4a5e'),(CX+640,400,.22,1,'#7a5a8e'),(CX+430,500,.14,0,'#8a4a5e'),(CX+1180,200,.22,1,'#7a5a8e'),(CX+1050,450,.14,1,'#7a5a8e'))):
        cv.save();cv.translate(x,y);cv.scale(s,s);flier(cv,ph,c);cv.restore()
# ---------------- oldingi plan: sarkarda va uning safi (o'yindagi tartib)
def oldi(cv):
    kid=sprite('kid',lambda c:ch(c,0,0,1.2,'nberuvchi',dict(al=(-60,90),ar=(200,-60),lean=8,foot=(-20,0,24,0)),JV(-70),0,1,k=1.,shw_=False),rim=1)
    kid2=sprite('kid2',lambda c:ch(c,0,0,1.2,'nberuvchi2','tur',JV(-80),0,1,k=1.,shw_=False),rim=1)
    sark=sprite('sark',lambda c:ch(c,0,0,1.2,'sarkarda',dict(al=(-128,-196),ar=(214,-60),lean=-6,foot=(-60,0,56,0),hl='grip',hR='open',mouth='A',pl=rotp(JV(-17,1.55,200),0,False,1.)),wind=90,shw_=False),rim=1)
    hm=sprite('him',lambda c:ch(c,0,0,1.2,'himoyachi',dict(al=(-90,100),ar=(170,60),lean=3),PIKE,77,1,sh='baland',k=.8,shw_=False),rim=1)
    put(cv,kid,-5.0,9.0,1.0,haze=0);put(cv,kid2,-4.55,7.5,.95,haze=0)
    put(cv,hm,-1.85,8.9,1.02,haze=0);put(cv,sark,-3.1,7.3,1.14,haze=0);put(cv,hm,-1.3,7.15,1.02,haze=0)
    for X,Z,w,po,wp,a,k in((5.4,10.0,'jir2','sanch',SPEAR,76,1.0),(3.1,9.2,'jir3','yugur',CLEAVER,40,.98),(4.6,7.6,'jir','chop',AXE,20,1.08),(2.4,7.5,'jir','yugur',CLUB,28,.9)):
        put(cv,jirk(w,po,wp,a),X,Z,k,haze=0)
def chang_(cv):
    g=np.random.default_rng(9)
    for i in range(130):
        Z=1/g.uniform(1/60,1/9);X=g.uniform(2,9+Z*.2) if i%3 else g.uniform(-14,-4);x,y=pr(X,Z,g.uniform(0,.5));r=F*g.uniform(.4,1.0)/Z
        cv.drawPath(blob(ell(x,y,r,r*.55)),fillp('#ffd0a0',.17,r*.35))
    for i in range(150):
        x,y,r=g.uniform(0,FW),g.uniform(150,FH),g.uniform(2,6);cv.drawPath(blob(ell(x,y,r*3,r*3)),fillp('#ffb040',.28,r*1.6));cv.drawPath(blob(ell(x,y,r,r*1.3)),fillp('#fff2b0',g.uniform(.5,1)))
def tekis():
    sf=skia.Surface(FW,FH);cv=sf.getCanvas()
    osmon(cv);yer(cv);shahar(cv);kemalar(cv);lashkarlar(cv);chang_(cv);oqlar(cv);uchar(cv);oldi(cv)
    fill(cv,RG((CX,YH+40),700,[(255,214,140,60),(255,190,120,0)]),skia.BlendMode.kScreen)
    return sf.toarray(colorType=skia.kRGBA_8888_ColorType)
def linza(a,k=.30):      # 0.5x: baliqko'z egilishi va chetlarda xiyol soya
    u,v=np.meshgrid((np.arange(W)-W/2+.5)/(W/2),(np.arange(H)-H/2+.5)/(W/2));r2=u*u+v*v;m=1+k*(r2-.3)
    b=cv2.remap(a,(FW/2+u*m*W/2).astype(np.float32),(FH/2+v*m*W/2-95*(u*u-.25)).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    d=np.clip((r2-.45)/.75,0,1)[...,None];b[...,:3]=b[...,:3]*(1-d*.55)+np.array([30,8,44])*d*.55;b[...,3]=255
    return np.clip(b,0,255).astype(np.uint8)
def img(a):return skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kRGBA_8888_ColorType)
def yozuv(a,foiz=.64):   # ko'rinish: nom va yuklanish chizig'i
    sf=skia.Surface(W,H);cv=sf.getCanvas();cv.drawImage(img(a),0,0)
    tf=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf')
    def mat(t,x,y,sz,col,sp=0,st=0):
        f=skia.Font(tf,sz);f.setEdging(skia.Font.Edging.kAntiAlias);ws=[f.measureText(c) for c in t];X=x-(sum(ws)+sp*(len(t)-1))/2
        for c,w in zip(t,ws):
            if st:cv.drawString(c,X,y,f,strokep(st,'#2a1030'))
            cv.drawString(c,X,y,f,fillp(col));X+=w+sp
    fill(cv,G((0,H-260),(0,H),[(24,8,32,0),(24,8,32,215)]),rect=skia.Rect(0,H-260,W,H))
    mat('BORONO',W/2,178,142,'#ffe6a0',22,18);mat('VATAN UCHUN',W/2,236,34,'#fff6e0',12,8)
    x0,x1,y=W/2-520,W/2+520,H-86
    R_=lambda w:skia.RRect.MakeRectXY(skia.Rect(x0,y,x0+w,y+34),17,17)
    cv.drawRRect(R_(x1-x0),fillp('#241028'));cv.save();cv.clipRRect(R_((x1-x0)*foiz),True);fill(cv,G((0,y),(0,y+34),[(255,226,130,255),(246,168,40,255),(206,104,26,255)]),rect=skia.Rect(x0,y,x1,y+34));cv.drawRect(skia.Rect(x0,y+5,x1,y+11),fillp('#ffffff',.45));cv.restore()
    cv.drawRRect(R_(x1-x0),strokep(8,'#0e0810'));o=strokep(3,'#e2a93f');cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0-7,y-7,x1+7,y+41),24,24),o)
    mat(f'{int(foiz*100)}%',W/2,H-30,34,'#fff0c8',2,7)
    return sf.makeImageSnapshot()
if __name__=='__main__':
    a=linza(tekis());img(a).save(OUT+'/rasm.png',skia.kPNG);yozuv(a).save(OUT+'/ekran.png',skia.kPNG)
