"""Yangi jangchilar: haqiqiy odam nisbati (bosh kichik, yelka keng, mushak), bo'g'imli gavda, soya va yorug' chet.
Hammasi o'ngga qaraydi; oyoq y=0 da, bo'yi ~600. Chapga: cv.scale(-1,1) va LX[0]=-1."""
from nayza import *
import nayza
LX=[1];W0=9
def V_(*p):return np.array(p,float)
def seg(a,b,w0,wm,w1,at=.36):
    """mushakli bo'lak: a dan b gacha"""
    a,b=V_(*a),V_(*b);d=b-a;L=max(np.hypot(*d),1);d/=L;n=V_(-d[1],d[0]);m=a+d*L*at
    return blob([a+n*w0/2,m+n*wm/2,b+n*w1/2,b+d*w1*.28,b-n*w1/2,m-n*wm/2,a-n*w0/2,a-d*w0*.28],.9)
def uni(*P):
    r=P[0]
    for p in P[1:]:
        q=skia.Op(r,p,skia.PathOp.kUnion_PathOp)
        if q is not None:r=q
    return r
def S(cv,p,c,w=W0,d=13,k=.36,rim=.30,shc='#2a1030'):
    """to'ldirish + soya bo'lagi + yorug' chet + kontur"""
    cv.drawPath(p,fillp(c));cv.save();cv.clipPath(p,True);l=LX[0]
    for dx,dy,cc,a in((d*l,-d*.5,shc,k),(-d*.55*l,d*.35,'#fff0c8',rim)):
        if a:
            q=skia.Path(p);q.offset(dx,dy);r=skia.Op(p,q,skia.PathOp.kDifference_PathOp)
            if r is not None:cv.drawPath(r,fillp(cc,a))
    cv.restore()
    if w:cv.drawPath(p,strokep(w))
def ln(cv,P,w=5,c=INK,a=1.):cv.drawPath(curve(P,False),strokep(w,c,a))
STEEL,RED2,LEA='#aebccb','#a3232c','#7a4a2a'
SKN='#f2cfae'
def JAV(cv):      # otiladigan nayza, +x tomonga
    ln(cv,[(-250,0),(200,0)],17);ln(cv,[(-250,0),(200,0)],9,'#a8743a');[ln(cv,[(x,-7),(x,7)],6,'#6a3a1c') for x in(-60,-40,-20,0,20)]
    S(cv,poly([(330,0),(236,-25),(196,-7),(196,7),(236,25)]),'#e2ebf2',7,6);ln(cv,[(206,0),(312,0)],3.5);S(cv,blob([(196,-12),(176,-15),(150,8),(128,34),(160,26),(190,12)],.7),'#d03a34',6,5)
def fist(cv,p,c,r=25):S(cv,blob([p+V_(-r,-r*.7),p+V_(0,-r),p+V_(r,-r*.6),p+V_(r*1.05,r*.5),p+V_(r*.2,r),p+V_(-r*.95,r*.75)],.8),c,7,7);[ln(cv,[p+V_(r*.1+0,-r*.35+i*r*.48),p+V_(r*.95,-r*.4+i*r*.48)],4) for i in range(3)]
def arm(cv,s,e,h,c,b,cuff=None,sleeve=None,grip=True):
    P=uni(seg(s,e,62*b,74*b,46*b,.45),seg(e,h,52*b,60*b,34*b,.3));S(cv,P,c)
    s,e,h=V_(*s),V_(*e),V_(*h);n=e-s;n/=np.hypot(*n);t=V_(-n[1],n[0]);ln(cv,[s+n*30+t*4,s+(e-s)*.55+t*16*b,s+(e-s)*.86+t*6],4,a=.55)
    if sleeve:S(cv,seg(s-n*4,s+(e-s)*.62,72*b,84*b,64*b,.5),sleeve)
    if cuff:
        d=h-e;L=np.hypot(*d);d/=L;S(cv,seg(e+d*L*.26,h-d*L*.10,58*b,56*b,42*b,.3),cuff);m=V_(-d[1],d[0])
        for u in(.4,.78):q=e+d*L*u;ln(cv,[q+m*25*b,q-m*25*b],8,GOLD if cuff!=LEA else '#4a2a18')
    if grip:fist(cv,h,c,25*b**.5)
def leg(cv,h,k,f,b,pant,boot,greave=None,toe=1):
    S(cv,uni(seg(h,k,84*b,86*b,56*b,.3),seg(k,f,58*b,64*b,40*b,.3)),pant);k,f=V_(*k),V_(*f);d=f-k;L=max(np.hypot(*d),1);d/=L
    S(cv,uni(seg(k+d*L*.42,f,58*b,56*b,46*b),blob([f+V_(-28*b,-20),f+V_(18*b,-22),f+V_(64*b*toe,2),f+V_(66*b*toe,20),f+V_(-28*b,20)],.5)),boot)
    if greave:S(cv,seg(k-d*8,k+d*L*.72,62*b,58*b,44*b,.2),greave);S(cv,blob(ell(*(k+V_(4,0)),27*b,25*b)),GOLD if greave==STEEL else mix(greave,'#ffffff',.2),7,6)
def sun(cv,x,y,r,c=GOLD):
    for a in range(0,360,45):t=math.radians(a);cv.drawPath(poly([(x+math.cos(t)*r*1.35,y+math.sin(t)*r*1.35),(x+math.cos(t)*r*2,y+math.sin(t)*r*2)],False),strokep(r*.42,c))
    S(cv,blob(ell(x,y,r,r)),c,5,4)
# ------------ boshlar (markaz 0,0)
def hhead(cv,kind,c=SKN,yell=False):
    """kind: sark (sarkarda), qalqon (himoyachi), yosh (beruvchi), askar"""
    F=blob([(-46,-40),(0,-60),(44,-46),(53,-12),(56,16),(48,44),(30,68),(4,74),(-24,58),(-44,26)],.7)
    if kind=='sark':S(cv,blob([(-16,-120),(-70,-168),(-150,-160),(-214,-96),(-232,-10),(-196,46),(-190,-14),(-160,-50),(-150,10),(-120,-40),(-92,-20),(-70,-70),(-30,-92)],.7),'#c0282c',9,16)
    if kind in('sark','qalqon','askar'):S(cv,blob([(-58,-20),(-30,-20),(-22,60),(-36,92),(-74,84),(-70,30)],.5),'#7d8a9a',8);[ln(cv,[(-66,y),(-30,y+4)],3,a=.5) for y in range(4,84,13)]
    if kind=='yosh':S(cv,blob([(-52,30),(-66,-20),(-58,-66),(-20,-92),(28,-86),(56,-52),(52,-22),(0,-36),(-30,-10),(-34,34)],.6),'#2a1814')
    S(cv,F,c,W0,11,.28)
    if kind in('sark','qalqon'):
        bc='#231310' if kind=='sark' else '#4a2a1c'
        cv.drawPath(blob([(-44,8),(-30,28),(0,32),(28,24),(54,24),(48,50),(32,(84 if kind=='sark' else 78)),(4,92 if kind=='sark' else 80),(-26,64)],.6),fillp(bc));ln(cv,[(-44,8),(-26,64),(4,90 if kind=='sark' else 78),(32,82 if kind=='sark' else 76),(50,46)],7)
        ln(cv,[(2,28),(26,20),(52,27)],13,bc)
    if yell:S(cv,blob([(10,34),(30,30),(48,36),(42,58),(16,58)],.7),'#5a1418',6,0,0,0);cv.drawPath(R(16,33,26,8),fillp('#ffffff'))
    else:ln(cv,[(10,46),(30,42),(47,45)],6,'#e8b89a' if kind in('sark','qalqon') else INK)
    ln(cv,[(32,-10),(46,14),(28,20)],6)
    for x,w in((4,15),(41,11)):cv.drawPath(blob([(x-w,-10),(x,-15),(x+w,-7),(x,0)],.6),fillp('#ffffff'));cv.drawPath(blob(ell(x+4,-8,5.5,6)),fillp(INK));ln(cv,[(x-w,-11),(x,-15),(x+w,-7)],5)
    for P in([(-17,-29),(4,-25),(22,-13)],[(30,-13),(42,-23),(56,-26)]):ln(cv,P,12,'#1a0e0c')
    if kind=='sark':ln(cv,[(48,-34),(38,2),(44,20)],4,'#b8685a')
    if kind=='yosh':
        ln(cv,[(-54,-40),(0,-50),(54,-42)],26);ln(cv,[(-54,-40),(0,-50),(54,-42)],17,'#c4473a');S(cv,blob([(-52,-48),(-96,-40),(-120,-4),(-86,-18),(-54,-28)],.6),'#c4473a',6,5)
    else:
        S(cv,blob([(-62,-24),(-60,-66),(-30,-104),(6,-116),(40,-100),(60,-64),(62,-26),(0,-36)],.7),STEEL,W0,14,.34,.5)
        ln(cv,[(8,-112),(12,-74),(12,-38)],5,a=.6);ln(cv,[(-62,-28),(0,-41),(63,-29)],24);ln(cv,[(-62,-28),(0,-41),(63,-29)],14,GOLD)
        S(cv,blob([(-62,-20),(-34,-26),(-26,6),(-22,34),(-40,48),(-60,20)],.4),STEEL,7,7)
        if kind=='sark':sun(cv,16,-58,11);S(cv,poly([(4,-114),(12,-150),(20,-112)]),GOLD,6,4);[S(cv,blob([(-52,-52),(-78,-76),(-112,-74),(-92,-50),(-62,-36)],.6),GOLD,6,5)]
        else:S(cv,poly([(-6,-110),(4,-146),(14,-110)]),GOLD,6,4);S(cv,blob([(4,-142),(-34,-158),(-74,-140),(-50,-128),(-6,-126)],.7),'#c4473a' if kind=='askar' else '#2a63a0',6,6)
def ohead(cv,c='#7f9a4c',v=0,yell=True):
    """jirkanch boshi: uch ko'z, yirtiq quloq, so'yloq"""
    d=mix(c,'#1d1a20',.35);S(cv,blob([(-30,-30),(-86,-74),(-132,-78),(-104,-48),(-112,-22),(-70,-10),(-36,12)],.45),c)
    F=blob([(-56,-44),(-20,-74),(34,-70),(62,-38),(66,0),(84,34),(70,72),(26,86),(-22,76),(-56,36)],.7)
    if v==1:[S(cv,blob(P,.6),'#e6d9b4') for P in([(-40,-56),(-66,-104),(-52,-148),(-30,-106),(-10,-70)],[(24,-70),(44,-112),(84,-134),(70,-92),(54,-54)])]
    S(cv,F,c)
    for x,y,r in((-38,20,6),(-28,-34,7),(48,-44,5),(-14,58,5)):cv.drawPath(blob(ell(x,y,r,r)),fillp(d))
    if v==2:S(cv,blob([(-66,-28),(-58,-74),(-20,-100),(34,-94),(68,-56),(72,-26),(10,-38)],.6),'#6a6470');ln(cv,[(-64,-30),(10,-42),(72,-28)],9,'#c9743a');S(cv,poly([(4,-96),(14,-150),(28,-94)]),'#b9bdc9',7)
    if v==3:S(cv,poly([(-58,-44),(-66,-110),(-34,-78),(-18,-128),(8,-84),(34,-130),(44,-78),(74,-104),(66,-36),(6,-54)]),'#8a8fa3');S(cv,blob(ell(8,-62,11,11)),'#8dff7a',5,3)
    if v==0:[ln(cv,[(x,-66),(x-26,-104+abs(x)*.4),(x-52,-104)],10,'#1a1216') for x in(-20,0,20)]
    for x,y,r in((2,-14,15),(42,-12,13),(24,-38,9)):
        E=blob(ell(x,y,r,r*.85));cv.drawPath(E,fillp('#ffd93a'));cv.drawPath(blob(ell(x+4,y+1,r*.24,r*.62)),fillp(INK));cv.drawPath(E,strokep(6))
    for P in([(-20,-34),(4,-30),(20,-18)],[(32,-18),(46,-30),(66,-34)]):ln(cv,P,12,d);ln(cv,P,5)
    ln(cv,[(26,6),(34,14)],5);y=30;op=34 if yell else 12
    M=blob([(-26,y-4),(10,y+4),(48,y),(74,y+4),(62,y+op),(20,y+op+8),(-16,y+op-6)],.7);cv.drawPath(M,fillp('#4a1420'));cv.drawPath(M,strokep(7))
    for x,L_,u in((-10,16,1),(12,12,1),(34,14,1),(56,16,1),(0,26,-1),(50,30,-1),(24,12,-1)):yy=y+3 if u>0 else y+op;cv.drawPath(poly([(x-8,yy),(x+8,yy),(x+1,yy+u*L_)]),fillp('#f4ead0'));cv.drawPath(poly([(x-8,yy),(x+8,yy),(x+1,yy+u*L_)]),strokep(4))
# ------------ holatlar: hip, chest, head(x,y,burchak), n=yaqin, f=uzoq
P0=dict(
 otish=dict(hip=(-6,-262),ch=(-30,-414),hd=(12,-546,-4),nS=(-92,-452),nE=(-216,-540),nH=(-176,-694),fS=(48,-446),fE=(156,-470),fH=(262,-516),nK=(-92,-142),nF=(-168,-24),fK=(96,-168),fF=(132,-24)),
 chop=dict(hip=(0,-258),ch=(10,-404),hd=(44,-530,4),nS=(-54,-446),nE=(-70,-560),nH=(20,-640),fS=(76,-436),fE=(140,-370),fH=(196,-420),nK=(-66,-140),nF=(-130,-24),fK=(82,-152),fF=(110,-24)),
 sanch=dict(hip=(10,-240),ch=(44,-382),hd=(92,-500,8),nS=(-22,-420),nE=(-50,-312),nH=(66,-306),fS=(100,-410),fE=(168,-330),fH=(236,-336),nK=(-70,-140),nF=(-176,-24),fK=(126,-168),fF=(140,-24)),
 yugur=dict(hip=(0,-264),ch=(44,-404),hd=(92,-522,8),nS=(-16,-444),nE=(-104,-372),nH=(-24,-296),fS=(100,-434),fE=(190,-420),fH=(214,-524),nK=(90,-216),nF=(40,-92),fK=(-50,-160),fF=(-166,-106)),
 yur=dict(hip=(0,-266),ch=(8,-414),hd=(34,-540,0),nS=(-60,-452),nE=(-92,-346),nH=(4,-318),fS=(70,-442),fE=(116,-342),fH=(172,-372),nK=(-36,-146),nF=(-92,-24),fK=(62,-150),fF=(66,-24)),
 tur=dict(hip=(0,-268),ch=(0,-416),hd=(20,-544,0),nS=(-68,-452),nE=(-84,-340),nH=(20,-300),fS=(62,-446),fE=(100,-344),fH=(90,-250),nK=(-36,-146),nF=(-44,-24),fK=(40,-148),fF=(48,-24)),
 uzat=dict(hip=(-4,-256),ch=(28,-396),hd=(70,-516,6),nS=(-30,-432),nE=(56,-366),nH=(168,-420),fS=(88,-428),fE=(150,-400),fH=(214,-470),nK=(-56,-140),nF=(-104,-24),fK=(76,-150),fF=(96,-24)),
 tiz=dict(hip=(-24,-150),ch=(2,-292),hd=(38,-414,4),nS=(-62,-328),nE=(-92,-216),nH=(16,-188),fS=(66,-318),fE=(130,-250),fH=(140,-190),nK=(-6,-34),nF=(-138,-24),fK=(100,-156),fF=(104,-24)),
 yiqil=dict(hip=(0,-224),ch=(-58,-350),hd=(-116,-452,-26),nS=(-122,-372),nE=(-190,-300),nH=(-262,-362),fS=(-10,-394),fE=(60,-458),fH=(28,-560),nK=(56,-150),nF=(70,-24),fK=(110,-226),fF=(216,-186)),
 ot=dict(hip=(0,-262),ch=(16,-406),hd=(46,-530,2),nS=(-50,-446),nE=(-84,-352),nH=(28,-330),fS=(78,-436),fE=(124,-360),fH=(176,-330),nK=(74,-190),nF=(50,-80),fK=(80,-190),fF=(60,-90)),
)
FIT=dict(
 sark=dict(kind='sark',b=1.24,arm='#8f9fb2',trim=GOLD,cloth=RED2,pant='#3b2a34',boot='#4a2a1c',cuff=GOLD,greave=STEEL,cape='#8a1a24',pauld=True,bare=True),
 qalqon=dict(kind='qalqon',b=1.16,arm='#5f7288',trim=GOLD,cloth=NAVY,pant='#2f3448',boot='#3a241a',cuff=STEEL,greave=STEEL,pauld=True,bare=True),
 yosh=dict(kind='yosh',b=.92,arm='#8a5a34',trim='#d8b070',cloth='#c9a25a',pant='#5a4636',boot='#4a2a1c',cuff=LEA,bare=True),
 askar=dict(kind='askar',b=1.,arm='#7f90a4',trim=GOLD,cloth=NAVY,pant='#3b3440',boot='#4a2a1c',cuff=LEA,pauld=True,sleeve=NAVY),
 orc=dict(kind='orc',b=1.1,arm='#5a4448',trim='#c9743a',cloth='#4a2a30',pant='#2f2830',boot='#4a4438',cuff='#75798a',pauld=True,bare=True),
)
def qalqon(cv,x,y,w,h,c=NAVY):     # baland qalqon
    P=blob([(x-w*.5,y-h*.46),(x,y-h*.54),(x+w*.5,y-h*.46),(x+w*.52,y+h*.3),(x,y+h*.52),(x-w*.52,y+h*.3)],.35);S(cv,P,c,12,16);cv.save();cv.clipPath(P,True);cv.drawPath(P,strokep(46,GOLD));cv.restore();cv.drawPath(P,strokep(12))
    q=blob([(x-w*.38,y-h*.38),(x,y-h*.45),(x+w*.38,y-h*.38),(x+w*.40,y+h*.25),(x,y+h*.42),(x-w*.40,y+h*.25)],.35);cv.drawPath(q,strokep(6));sun(cv,x,y-h*.03,w*.15)
    for a,b in((-.44,-.40),(.44,-.40),(.45,.26),(-.45,.26)):cv.drawPath(blob(ell(x+a*w,y+b*h,6,6)),fillp(INK))
def round_(cv,x,y,r,c):S(cv,blob(ell(x,y,r*.86,r,n=20)),c,10,12);cv.drawPath(blob(ell(x,y,r*.66,r*.78,n=20)),strokep(6));S(cv,blob(ell(x,y,r*.22,r*.25)),GOLD if c!='#4a3038' else '#8a8fa3',6,4)
def man(cv,x,y,s,pose,fit='askar',wp=None,wa=0,ws=.62,sh=None,flip=1,yell=False,skin=None,v=0,b=None,tr=None,cloth=None,wind=0,shadow_=True,pre=None,post=None):
    """pose: nomi yoki lug'at; wp: qurol (yaqin qo'lda), wa burchagi; sh: 'baland'|'dumaloq' qalqon; tr=(sx,sy) gavda cho'zish"""
    p=P0[pose] if isinstance(pose,str) else pose;f=dict(FIT[fit]);b=b or f['b'];orc=fit=='orc';c=skin or('#7f9a4c' if orc else SKN);cl=cloth or f['cloth'];g=lambda n:V_(*p[n][:2])
    old=LX[0];LX[0]=flip
    if shadow_:shadow(cv,x,y+2,150*s*(tr or(1,1))[0]*b)
    cv.save();cv.translate(x,y);cv.scale(s*flip*(tr or(1,1))[0],s*(tr or(1,1))[1])
    H,C_,hd=g('hip'),g('ch'),g('hd');up=(C_-H)/np.hypot(*(C_-H));sd=V_(-up[1],up[0]);T=lambda a,k:C_+sd*a*b+up*k   # tana o'qi: a yonga, k yuqoriga
    if pre:pre(cv)
    if 'cape' in f:
        q=[T(-54,52),T(40,58),T(6,-40),H+V_(-70,40),H+V_(-120-wind,150),H+V_(-190-wind,214),H+V_(-236-wind*1.3,150),H+V_(-262-wind*1.4,196),H+V_(-286-wind*1.4,96),H+V_(-212-wind,-40),T(-104,-20)]
        P=blob(q,.7);S(cv,P,f['cape'],10,22);cv.save();cv.clipPath(P,True);[ln(cv,[T(-50-i*12,30),H+V_(-90-i*34,20),H+V_(-140-i*42-wind,170)],6,a=.5) for i in range(3)];cv.restore()
    arm(cv,g('fS'),g('fE'),g('fH'),mix(c,'#2a1030',.16),b*.94,f.get('cuff'),f.get('sleeve') and cl)
    leg(cv,H+V_(26*b,6),g('fK'),g('fF'),b*.96,mix(f['pant'],'#0a0610',.22),f['boot'],f.get('greave'))
    leg(cv,H+V_(-24*b,6),g('nK'),g('nF'),b,f['pant'],f['boot'],f.get('greave'))
    # etak
    n=5;[S(cv,poly([H+V_((-62+i*31)*b-13,-18),H+V_((-62+i*31)*b+17,-18),H+V_((-66+i*33)*b+19,72+(i%2)*10),H+V_((-66+i*33)*b-15,72+(i%2)*10)]),cl if i%2 else mix(cl,'#0a0610',.25),7,7) for i in range(n)]
    # bo'yin va gavda
    S(cv,seg(T(4,40),hd+V_(-8,40),56*b,50*b,46*b),c,W0,8)
    B=blob([T(-88,44),T(-40,66),T(20,66),T(82,46),T(88,4),H+sd*56*b+up*36,H+sd*60*b-up*14,H-sd*60*b-up*14,H-sd*54*b+up*36,T(-90,-4)],.65)
    S(cv,B,f['arm'],10,20);cv.save();cv.clipPath(B,True)
    if fit in('sark','qalqon'):    # mushak shaklidagi zirh
        for P in([T(-70,2),T(-34,-16),T(8,-4),T(14,30)],[T(14,30),T(20,-4),T(52,-14),T(82,6)],[T(12,-6),T(8,-60),H+up*30],[T(-34,-52),T(8,-46),T(50,-50)],[T(-30,-84),T(8,-78),T(46,-82)]):ln(cv,P,6,a=.75)
        ln(cv,[T(-88,60),T(-20,44),T(40,44),T(90,60)],26);ln(cv,[T(-88,60),T(-20,44),T(40,44),T(90,60)],16,GOLD)
    elif orc:
        ln(cv,[T(-80,50),T(10,-10),H+sd*60*b],24);ln(cv,[T(-80,50),T(10,-10),H+sd*60*b],15,'#7a5a3a');[S(cv,poly([T(k-10,-34-j),T(k+12,-30-j),T(k+2,-58-j)]),'#e6d9b4',5,3) for k,j in((-34,10),(8,20),(44,6))]
    else:[ln(cv,[T(-90,k),T(0,k-10),T(90,k)],5,a=.6) for k in range(-110,50,22)];[ln(cv,[T(k,-100),T(k,30)],3,a=.35) for k in range(-70,80,20)]
    cv.restore()
    if fit in('sark','qalqon','askar'):sun(cv,*T(16,16),13 if fit!='askar' else 11)
    w=H+up*2;q=[w-sd*64*b,w-V_(0,-6),w+sd*64*b];ln(cv,q,34);ln(cv,q,22,LEA if fit!='sark' else '#5a1a1c');S(cv,blob(ell(*(w+V_(8,6)),19,19)),f['trim'],6,5)
    if fit=='sark':[S(cv,blob(ell(*(w+V_(k,4)),7,7)),GOLD,4,2) for k in(-52,-30,46)]
    # bosh
    cv.save();cv.translate(*hd);cv.rotate(p['hd'][2]);k=1.06 if not orc else 1.12;cv.scale(k,k);ohead(cv,c,v,yell) if orc else hhead(cv,f['kind'],c,yell);cv.restore()
    if sh:
        h=g('fH');qalqon(cv,h[0]+16,h[1]+10,190,330,cl) if sh=='baland' else round_(cv,h[0]+6,h[1],84,'#4a3038' if orc else cl)
    # yaqin qo'l va qurol
    h=g('nH')
    if wp:cv.save();cv.translate(*h);cv.rotate(wa);cv.scale(ws,ws);wp(cv);cv.restore()
    arm(cv,g('nS'),g('nE'),h,c,b,f.get('cuff'),f.get('sleeve') and cl)
    if f.get('pauld'):      # yelka zirhi: uch tangacha
        s_=g('nS');e=g('nE')-s_;e/=np.hypot(*e);m=V_(-e[1],e[0]);pc=f['arm'] if fit!='sark' else '#b8c6d4'
        for i in(2,1,0):o=s_+e*(i*19-10);S(cv,blob([o-m*52*b,o-m*30*b-e*26*b,o+m*30*b-e*26*b,o+m*52*b,o+m*36*b+e*20*b,o-m*36*b+e*20*b],.8),pc,7,8);
        if fit!='orc':S(cv,blob(ell(*(s_-e*10),13,13)),GOLD,5,4)
        else:S(cv,poly([s_-e*24-m*14,s_-e*78+m*2,s_-e*24+m*16]),'#b9bdc9',7,4)
    if post:post(cv)
    cv.restore();LX[0]=old
OC=['#7f9a4c','#8f84ab','#b87f70','#6f8f7a','#a89a4a']
