"""NAYZAKASH: o'yinning tanlov kadri. Bitta o'yin holati, to'rt xil joy/plan.
python3 nayza.py <papka> [1 2 3 4]"""
import sys,heroes
from oyin import *
from heroes import person,CFG,CLS,Boron,Person
from sets import ship,ufo,spire,house
person('nayzakash','man',top='#8a2f2a',top2=GOLD,belt='#5a3a20',pants='#4a3a34',shoe='#5a3218',sleeve='short',hair='curly',haircol='#2a1814',brow='#2a1814',nose=.9)
person('nberuvchi','man',top='#c9a25a',top2='#fff0c8',belt='#6b3f22',pants='#5a4636',shoe='#5a3218',sleeve='short',hair='short',haircol='#3a2216',brow='#2a1814',nose=.8)
class Nay(Boron):
    def legs(s):Person.legs(s)
    def head(s):
        w=s.who;s.who='kamonchi'
        try:Boron.head(s)
        finally:s.who=w
CLS['nayzakash']=CLS['nberuvchi']=Nay
SL=.27
K=[1.]   # plan: 1 yaqin, kichik son uzoq
def rotp(draw,ang,front=False,k=.8):    # heroes.rotp kichik planda qurolni ikki marta kichraytiradi; bu yerda o'lcham to'g'ri
    def g(s,hc,fa,mir,st):
        if st!=int(front):return
        cv=s.cv;cv.save();cv.translate(*map(float,hc));cv.rotate(ang);cv.scale(k,k);draw(cv);cv.restore()
    return g
def sp(cv,x,y,a,k=SL):cv.save();cv.translate(x,y);cv.rotate(a);cv.scale(k,k);SPEAR(cv);cv.restore()
def PIKE(cv):     # himoyachining uzun, o'tkir uchli xodasi
    stick(cv,(0,330),(0,-760),20,'#8a5426');O(cv,poly([(0,-960),(34,-770),(-34,-770)]),'#dce6ee',LW);[stick(cv,(-15,y),(15,y),15,'#c4473a') for y in(-740,-700)]
def SHIELD(cv):
    O(cv,blob([(-120,-170),(0,-200),(120,-170),(128,20),(0,220),(-128,20)],.45),NAVY,LW*1.3);cv.drawPath(blob([(-88,-134),(0,-160),(88,-134),(94,8),(0,170),(-94,8)],.45),strokep(12,GOLD))
    for a in range(0,360,45):t=math.radians(a);cv.drawPath(poly([(math.cos(t)*46,math.sin(t)*46-10),(math.cos(t)*74,math.sin(t)*74-10)],False),strokep(12,GOLD))
    cv.drawPath(blob(ell(0,-10,32,32)),fillp(GOLD))
def AXE(cv):stick(cv,(0,110),(0,-260),16,'#5a3a28');O(cv,blob([(6,-250),(80,-310),(130,-210),(84,-110),(6,-160)],.6),'#8f96a6',LW)
def CLEAVER(cv):stick(cv,(0,60),(0,-20),18,'#4a2a26');O(cv,poly([(-14,-24),(-20,-330),(60,-300),(74,-40)]),'#a4abb8',LW)
def shadow(cv,x,y,w):cv.drawPath(blob(ell(x,y,w,w*.15)),fillp('#0c0610',.42,6))
def mini(cv,x,y,w,k,c):
    cv.drawPath(rr(x-w/2-3,y-3,w+6,15,7),fillp(DK));cv.drawPath(rr(x-w/2,y,w*k,9,4),fillp(c))
# ---- yangi jirkanchlar (chapga qaraydi, oyoqlari y=0 da)
def eyes3(cv,x,y,r):
    for dx,dy,q in((0,0,1),(r*2.3,-2,.9),(r*1.1,-r*1.7,.65)):E=blob(ell(x+dx,y+dy,r*q,r*q));cv.drawPath(E,fillp('#ffd93a'));cv.drawPath(E,strokep(7));cv.drawPath(blob(ell(x+dx-r*.3,y+dy,r*.2*q,r*.62*q)),fillp(INK))
def teeth(cv,P,L_):
    for i,(x,y) in enumerate(P):O(cv,poly([(x-9,y),(x+9,y),(x-2,y+L_*(1 if i%2 else .65))]),'#f1e6bd',5)
def beast(cv,ph=0,c='#7a6a94'):
    """to'rt oyoqli yugurik"""
    d=mix(c,'#1d1a20',.4);F=[[(-110,-120),(-210,-100),(-270,-30)],[(120,-120),(200,-90),(290,-50)]] if ph==0 else [[(-110,-120),(-90,-60),(-20,-14)],[(120,-120),(90,-70),(20,-20)]]
    def leg(P,o,cc):
        a,b,e=[np.array(q,float)+o for q in P];O(cv,limb(a,b,e,64,30)[0],cc,13);[O(cv,poly([e+(k,-8),e+(k-24,16),e+(k+4,14)]),'#f1e6bd',5) for k in(-10,6)]
    [leg(P,(46,0),d) for P in F];O(cv,blob([(180,-190),(270,-240),(360,-220),(430,-270),(380,-190),(280,-170),(190,-140)],.8),d,13)
    O(cv,blob([(-190,-190),(-90,-240),(40,-215),(170,-225),(215,-160),(140,-95),(-20,-100),(-150,-90)],.9),c,15)
    for x in(-70,0,70,135):O(cv,poly([(x-20,-222),(x+24,-290),(x+30,-218)]),'#b9bdc9',9)
    [leg(P,(0,0),c) for P in F]
    O(cv,blob([(-150,-260),(-210,-300),(-300,-270),(-400,-215),(-410,-170),(-300,-150),(-190,-150),(-130,-190)],.8),c,15);O(cv,poly([(-180,-280),(-130,-370),(-140,-250)]),d,11)
    M=blob([(-400,-195),(-300,-190),(-215,-205),(-250,-130),(-350,-110)],.6);O(cv,M,'#4a1420',11);teeth(cv,[(-385,-192),(-350,-188),(-315,-188),(-280,-192),(-245,-198)],34);eyes3(cv,-292,-232,17)
def flier(cv,ph=0,c='#8a4a5e'):
    """uchar jirkanch"""
    d=mix(c,'#1d1a20',.35);u=-1 if ph==0 else .45
    for sg in(1,-1):
        P=[(sg*40,-20),(sg*150,130*u),(sg*330,110*u-30),(sg*300,40),(sg*230,20),(sg*190,80),(sg*120,40),(sg*50,60)];O(cv,blob(P,.35),d if sg>0 else mix(d,'#ff9a6a',.2),14);[cv.drawPath(poly([(sg*150,130*u),q],False),strokep(8)) for q in((sg*300,40),(sg*190,80))]
    for x in(-20,30):O(cv,limb(np.array((x,60.)),np.array((x+22,110.)),np.array((x-6,150.)),26,14)[0],c,10)
    O(cv,blob([(-90,-40),(-30,-84),(50,-66),(90,0),(50,76),(-40,80),(-96,30)],.9),c,14);[O(cv,poly([(x,-66),(x+dx,-150),(x+40,-62)]),'#e6d9b4',9) for x,dx in((-50,-20),(16,50))]
    O(cv,blob([(-92,18),(-20,14),(40,24),(0,66),(-66,62)],.6),'#4a1420',10);teeth(cv,[(-74,20),(-46,18),(-16,18),(14,22)],26);eyes3(cv,-50,-14,17)
def run(ph,k=1.):return [(-70*k,-34*k,62*k,0),(-10*k,0,66*k,-46*k),(56*k,-8*k,-50*k,-30*k)][ph]
def J(cv,who,x,y,s,w=None,ph=0,sx=1.,sy=1.,lean=8,al=(-130,30),ar=(215,-60),a=24,mouth='A',st=1.,light=None,hp=None,**k):
    """o'ngdan kelayotgan jirkanch: sx,sy gavdani o'zgartiradi"""
    s*=K[0];shadow(cv,x,y+4,120*s*sx*1.5);cv.save();cv.translate(x,y);cv.scale(-sx,sy)
    A(cv,who,0,0,s,al=al,ar=ar,hR='grip' if w else 'open',hl='open',pr=rotp(w,a,True,1.05) if w else None,mouth=mouth,eyes='angry',turn=.55,gx=1,lean=lean,foot=run(ph,st),light=light,**k);cv.restore()
    if hp is not None:mini(cv,x,y-CFG[who]['H']*s*sy*1.08-22,max(50,150*s*sx*1.3),hp,'#8ad03a')
def Bst(cv,x,y,s,ph,c,hp=.9):
    s*=K[0];shadow(cv,x,y+4,250*s);cv.save();cv.translate(x,y);cv.scale(s,s);beast(cv,ph,c);cv.restore();mini(cv,x-20*s,y-400*s,70,hp,'#8ad03a')
def Fly(cv,x,y,s,ph,c='#8a4a5e',gy=0,hp=.8):
    s*=K[0];shadow(cv,x,gy,90*s*1.4);cv.save();cv.translate(x,y);cv.rotate(-10);cv.scale(s,s);flier(cv,ph,c);cv.restore();mini(cv,x,y-190*s,64,hp,'#8ad03a')
# ---- orqa qabatlar: botlar o'zaro urushadi
def lay(cv,fn,c,a,blur=0):
    p=skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur,blur)) if blur else None
    cv.saveLayer(None,p);fn(cv);cv.drawPaint(fillp(c,a,0,skia.BlendMode.kSrcATop));cv.restore()
def duel(cv,x,y,s,k,g):
    """bitta juftlik: boron chapda, jirkanch o'ngda"""
    B=[('posbon',SABER,(150,-160),25),('posbon2',SPEAR,(170,-10),74),('qabila',AXE,(130,-190),10),('kamonchi',SABER,(170,-40),60)][k%4];E=[('jir',CLUB,(140,-170),20),('jir2',CLEAVER,(150,-60),50),('jir3',AXE,(130,-190),0),('jir',SPEAR,(160,0),72)][(k*3+1)%4]
    D=150*s+36*s;A(cv,B[0],x-D,y,s,al=(-90,30),ar=B[2],hR='grip',fr=2,pr=rotp(B[1],B[3],True),turn=.6,gx=1,eyes='angry',mouth='A',lean=10,foot=run(k%3))
    dead=k%5==3
    if dead:body(cv,E[0],x+D*1.7,y,s,-80);splat(cv,x+D*.9,y-60*s,60*s,k,GRN)
    else:cv.save();cv.translate(x+D,y);cv.scale(-1,1);A(cv,E[0],0,0,s*.95,al=(-100,40),ar=E[2],hR='grip',pr=rotp(E[1],E[3],True),turn=.55,gx=1,eyes='angry',mouth='A',lean=8,foot=run((k+1)%3));cv.restore()
    if k%4==1:splat(cv,x+D*.2,y-230*s,44*s,k,GRN)
def war(cv,y,s,n,sd,x0=60,x1=1900,riders=()):
    g=np.random.default_rng(sd);L_=[(x0+(x1-x0)*(i+.5)/n+g.uniform(-34,34),y+g.uniform(-22,22)) for i in range(n)]
    for i,(x,v) in sorted(enumerate(L_),key=lambda q:q[1][1]):duel(cv,x,v,s,i+sd,g)
    for x,v,k in riders:horse(cv,x,v,k,['#8a5230','#c8a070','#4a3024'][int(x)%3],int(x)%2,lambda q:A(q,'posbon',-10,-190,.86,al=(-50,60),ar=(170,-30),hR='grip',fr=2,pr=rotp(SPEAR,74),mouth='A',eyes='angry',turn=.6,gx=1,lean=8),QC[int(x)%5])
def volley(cv,x0,y0,x1,y1,n,sd,h=120,w=3):
    g=np.random.default_rng(sd)
    for i in range(n):
        u=g.uniform(.08,.95);ox,oy=g.uniform(-90,90),g.uniform(-12,12);f=lambda q:np.array((x0+(x1-x0)*q+ox,y0+(y1-y0)*q+oy-4*h*q*(1-q)));a,b=f(u),f(u+.028);cv.drawPath(poly([tuple(a),tuple(b)],False),strokep(w,'#1c1016'))
def tiny(cv,y,rows,c0,c1,sd,split=960):
    """eng uzoqdagi sanoqsiz ikki lashkar"""
    g=np.random.default_rng(sd)
    for r in range(rows):
        k=5+r*1.7;x=-20
        while x<1950:
            e=x>split+g.normal(0,70);c=c1 if e else mix(QC[int(x/180)%7],c0,.3);v=y+r*k*1.35+g.uniform(-2,2);cv.drawPath(poly([(x+k,v+k),(x+k*(1.1 if e else 1.7),v-k*2.6)],False),strokep(max(1.4,k*.22),'#1c1016'));P=blob([(x-k,v+k*1.4),(x-k*.8,v-k*.3),(x,v-k),(x+k*.8,v-k*.3),(x+k,v+k*1.4)],.7);cv.drawPath(P,fillp(c));cv.drawPath(P,strokep(max(1.2,k*.2),'#1c1016'));h=blob(ell(x,v-k*.9,k*.72,k*.66));cv.drawPath(h,fillp('#8a9a58' if e else '#d8dfe6'));cv.drawPath(h,strokep(max(1.2,k*.2),'#1c1016'));x+=k*2.4+g.uniform(0,k)
def dirt(cv,y,c0,c1,sd,amp=14,stones=True):
    g=np.random.default_rng(sd);P=[(-60,1200)]+[(x,y+g.uniform(-amp,amp)) for x in range(-60,2100,150)]+[(2060,1200)];O(cv,blob(P,.5),'#ffffff',8,lin2((0,y),(0,y+300),[c0,c1]))
    for i in range(46):x,v=g.uniform(0,1920),y+26+g.uniform(0,1)**1.4*260;rough(cv,[(x,v),(x+g.uniform(16,60),v+g.uniform(-3,3))],3.4,mix(c1,'#0a0610',.45),i,a=.45)
# ---- asosiy qabat
def team(cv,gy,L,k=1.):
    """k: plan (kichik = uzoqroq)"""
    X=lambda x:x*k;s=.40*k
    # nayza g'aramlari
    for i in range(7):sp(cv,X(34+i*13),gy-116*k+(i%2)*6,-5+i*2.2,SL*k)
    O(cv,R(X(14),gy-92*k,X(112),24*k),'#7a4a24',7);O(cv,R(X(14),gy-30*k,X(112),24*k),'#7a4a24',7)
    for x,dy,al_,ar_,an in((108,-22,(-90,120),(180,-90),62),(196,10,(-90,60),(190,-60),70)):
        shadow(cv,X(x),gy+dy*k,62*k);A(cv,'nberuvchi',X(x),gy+dy*k,s*.94,al=al_,ar=ar_,hl='fist',hR='grip',fr=2,pr=rotp(SPEAR,an) if x==196 else rotp(SPEAR,8),turn=.6,gx=1,eyes='wide' if 0 else 'angry',mouth='A' if x==196 else 'E',foot=(-10,0,18,0),light=L)
    shadow(cv,X(350),gy+4,72*k);cv.save();A(cv,'nayzakash',X(350),gy,s*1.1,al=(-105,-165),ar=(190,-70),hl='grip',hR='open',fr=2,pl=rotp(SPEAR,63,True,.95),turn=.6,gx=1,gy=-.1,eyes='angry',mouth='GRIT',lean=-7,foot=(-46,0,52,0),light=L);cv.restore()
    for x,dy,q in((535,-24,.0),(600,16,1.)):
        shadow(cv,X(x),gy+dy*k,84*k);A(cv,'posbon' if q else 'posbon2',X(x),gy+dy*k,s*1.24,al=(150,64),ar=(190,20) if q else(190,-20),hl='fist',hR='grip',fr=2,pr=rotp(PIKE,80 if q else 73,True),turn=.62,gx=1,eyes='angry',mouth='GRIT' if q else 'A',lean=6,foot=(-40,0,44,0),light=L)
        cv.save();cv.translate(X(x)+34*k,gy+dy*k-112*k);cv.scale(.40*k,.40*k);SHIELD(cv);cv.restore()
    for x,h,v,c in((350,372,.82,'#ff4a4a'),(535,410,.45,'#4ab0ff'),(600,372,.9,'#4ab0ff')):mini(cv,X(x),gy-h*k,86*k,v,c)
def hit(cv,x,y,s,L,who='jir2',dmg='-60'):
    """nayza tekkan jirkanch: nayza tanadan o'tib, orqadan chiqadi"""
    k=K[0];s*=k;T(cv,dmg,x-10,y-690*s,54*max(k,.8),'#ffe04a',.5);T(cv,'+15',x+92*k+20,y-600*s,38*max(k,.8),GOLD,.5);q=(x,y-215*s);an=97;sp(cv,q[0]-10*k,q[1],an,SL*k);cv.save();cv.translate(x,y);cv.scale(-1,1);A(cv,who,0,0,s,al=(-170,-90),ar=(150,-150),hl='open',hR='open',turn=.4,gx=-.6,gy=-1,eyes='tiny',mouth='A',lean=-20,foot=(-30,0,70,-40),light=L);cv.restore()
    cv.save();cv.clipPath(R(q[0]-400,q[1]-200,400,400),True);sp(cv,q[0]-10*k,q[1],an,SL*k);cv.restore()
    blood(cv,.20,[jet((q[0]+36*s,q[1]+8),-14,820*k,n=90,spread=15,r=9*k,seed=4),jet((q[0]-20*s,q[1]),200,420*k,n=50,spread=24,r=8*k,seed=8)],y,JIR,sig=3.6)
def flying(cv,P,k=1.):
    for x,y,a in P:
        t=math.radians(a-90);d=np.array((math.cos(t),math.sin(t)));p=np.array((x,y));cv.drawPath(poly([tuple(p-d*330*k),tuple(p-d*70*k)],False),strokep(9*k,'#ffffff',.35));sp(cv,x,y,a,SL*k)
def swipe(cv,P):
    """barmoq sidirgan iz + barmoq"""
    q=np.array([np.array(P[0])*(1-u)**2+2*np.array(P[1])*u*(1-u)+np.array(P[2])*u*u for u in np.linspace(0,1,26)])
    for i in range(25):cv.drawPath(poly([tuple(q[i]),tuple(q[i+1])],False),strokep(4+i*.9,'#ffffff',.10+.028*i))
    x,y=q[-1];cv.drawPath(blob(ell(x,y,40,40)),strokep(6,'#ffffff',.8));cv.save();cv.translate(x,y);cv.rotate(-18);cv.scale(.56,.56);O(cv,blob([(-17,4),(-15,-14),(0,-22),(15,-14),(17,4),(20,74),(62,86),(74,120),(58,190),(-24,190),(-52,130),(-58,96),(-38,92),(-19,112)],.55),'#ffe6cc',8);cv.restore()
def ui(cv,wave,coin,hp,g1,g2,n,left,place):
    face(cv,'nayzakash',84,84,64,'#4a7aa8');bar(cv,160,40,420,40,hp,'#e03a3a');T(cv,f'{int(hp*100)}',372,71,29,al=.5);T(cv,'NAYZAKASH',164,30,22)
    for i,v in enumerate((g1,g2)):x=164+i*214;cv.save();cv.translate(x+16,114);cv.scale(.42,.42);i_shield(cv);cv.restore();bar(cv,x+42,102,152,24,v,'#4ab0ff')
    panel(cv,730,16,460,104,'#3a1420','#ff9a5a');T(cv,f"{wave}-TO'LQIN",960,62,38,'#ffe0b0',.5,False);bar(cv,770,80,380,20,left,'#ff7a3a')
    T(cv,place,960,152,24,'#fff3d6',.5)
    panel(cv,1636,16,264,74);O(cv,blob(ell(1680,53,24,24)),GOLD,7);T(cv,'B',1680,63,28,'#8a5a1a',.5,False);T(cv,coin,1722,66,40,'#ffe6a8',ink=False)
    btn(cv,1580,53,34,'#4a3a5a',lambda c:[c.drawPath(R(x,-26,16,52),fillp(CR)) for x in(-24,8)])
    # pastda: nayza zaxirasi va yangi himoyachi
    panel(cv,24,958,310,100);[sp(cv,66+i*30,1012,12,.105) for i in range(n)];T(cv,'NAYZA',318,1000,22,'#ffd98a',1,False);T(cv,f'{n}/6',318,1040,34,al=1,ink=False)
    panel(cv,356,958,336,100,'#24507f','#7dffa0');cv.save();cv.translate(408,1008);cv.scale(.85,.85);i_shield(cv);cv.restore();T(cv,'YANGI HIMOYACHI',456,1000,22,ink=False);O(cv,blob(ell(474,1030,15,15)),GOLD,5);T(cv,'50',498,1042,34,'#ffe6a8',ink=False)
def fgr(cv,c,k=1):    # eng oldingi qabat: xira
    g=np.random.default_rng(5);cv.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(9,9)))
    for i in range(16):x=760+i*82+g.uniform(-20,20);cv.drawPath(blob([(x-16,1130),(x-10,1060-g.uniform(0,40)),(x+g.uniform(-30,30),1010-g.uniform(0,50)),(x+12,1130)],.5),fillp(c))
    cv.restore()
# ==== 1. SOHIL, shom
def N1(cv):
    L=('#ffb060',1,.26);grad(cv,['#2a1830','#a8402e','#ffb060'],0,560);glow(cv,1240,400,460,'#ffd890',.85);[smoke(cv,x,360,s,'#1a1018',.75) for x,s in((420,1.2),(1650,1.6))];sea(cv,430,'#8a4a58','#3a2438','#ffc890',4,60,.7)
    [sil(cv,lambda c,x=x,s=s:ship(c,x,470,s,det=False,flip=-1),'#3a1a2c') for x,s in((760,.3),(980,.4),(1230,.52),(1500,.6),(1780,.5))];fires(cv,((1240,440,.45),(1790,450,.4)))
    lay(cv,lambda c:(dirt(c,488,'#c08058','#8a5a48',1,6),tiny(c,492,6,'#d8a080','#3a2434',3,1050),volley(c,300,480,1500,480,60,2,110,2.4)),'#e08a58',.36,1.)
    lay(cv,lambda c:(dirt(c,590,'#b87850','#7a4a3a',2,8),banner(c,210,640,.3,QC[2]),banner(c,900,630,.28,QC[4]),war(c,654,.17,11,3,riders=((420,668,.17),(1010,672,.17)))),'#d07848',.26,.8)
    lay(cv,lambda c:(dirt(c,706,'#a86a44','#6a3e32',3,10),war(c,782,.245,7,1,120,1990)),'#8a4030',.20)
    mist(cv,690,190,'#ffb070',.30);dirt(cv,836,'#b8784a','#4a2a26',5);G=915;K[0]=k=.74
    team(cv,G,L,k)
    J(cv,'jir3',1010,G-14,.25,CLEAVER,0,lean=16,st=1.2,light=L,hp=.7);J(cv,'jir',1100,G+16,.23,AXE,2,sx=1.,lean=18,st=1.2,light=L,hp=1.)
    hit(cv,1240,G-4,.40,L);Bst(cv,1420,G+14,.44,0,'#7a6a94');J(cv,'jir2',1560,G-20,.36,SPEAR,1,sx=.78,sy=1.3,lean=6,ar=(200,0),a=64,light=L,hp=.9)
    J(cv,'jbosh',1760,G+6,.62,HAMMER,1,lean=5,ar=(230,-90),a=16,st=.7,light=L,hp=.95);Fly(cv,1130,560,.42,0,gy=G);Fly(cv,1480,500,.34,1,'#5a6a8a',G)
    flying(cv,((640,640,66),(860,600,92),(1060,680,112)),k);swipe(cv,((330,640),(460,480),(700,440)))
    parts(cv,1.2,60,'#ffb050',5,.6,(2,6),-160);fgr(cv,'#1a0c10');
    ui(cv,3,'240',.82,.45,.9,5,.45,"TETIS SOHILI")
# ==== 2. ADLAN DARVOZASI, kunduz, eng uzoq plan
def N2(cv):
    L=('#fff0c0',1,.16);grad(cv,['#4a9ac8','#a8d8e0','#ffe8b8'],0,560);[cloud(cv,x,y,s,'#ffffff','#c8d8e8',.95) for x,y,s in((500,190,1.),(1180,240,.8),(1720,180,1.1))];hills(cv,430,36,'#a8c0b8','#88a8a0',5,5,150)
    tint(cv,lambda c:([town(c,x,y,s,int(x),7,False) for x,y,s in((900,470,.42),(1400,474,.36))],fires(c,((1420,452,.4),)),smoke(c,1420,400,.9,'#4a4048',.7)),'#c8dcd8',.25)
    lay(cv,lambda c:(dirt(c,470,'#a8bc78','#7a9a58',1,6),tiny(c,478,7,'#c8d8b0','#4a3a4a',5,1000),volley(c,250,470,1450,470,70,4,130,2.2)),'#c8dcc0',.32,.9)
    lay(cv,lambda c:(dirt(c,580,'#9ab068','#6a8a4a',2,8),[tree(c,x,618,.3,'#7aa04a',int(x)) for x in(840,1330,1850)],war(c,640,.15,12,2,300,1960,riders=((560,652,.15),(700,660,.16),(850,650,.15)))),'#b8cc98',.22,.6)
    lay(cv,lambda c:(dirt(c,690,'#8aa058','#5a7a40',3,10),war(c,764,.215,8,4,330,1980)),'#8a9a58',.13)
    adlan(cv,150,770,.62,.3) if 0 else None
    # darvoza va devor: chapda
    O(cv,R(-60,430,330,440),'#ffffff',12,lin2((0,430),(0,870),['#f3e0b8','#b8905f']));[O(cv,R(-60+i*66,392,44,42),'#f0d8ae',9) for i in range(5)];[rough(cv,[(x,y),(x+42,y)],4,'#a07a4a',x+y,a=.7) for y in range(480,840,44) for x in range(-30+(y//44%2)*30,230,78)]
    O(cv,poly([(40,870),(40,660),(78,596),(136,570),(194,596),(232,660),(232,870)]),'#6b4020',11);rough(cv,[(136,574),(136,866)],7,INK2,3);banner(cv,36,420,.34,QC[3]);banner(cv,226,420,.34,QC[0])
    [A(cv,'kamonchi',x,452,.17,al=(110,-10),ar=(170,-20),hl='fist',turn=.6,gx=1,eyes='angry',mouth='M') for x in(90,170)];cv.drawPath(R(-60,430,330,26),fillp('#f3e0b8'));cv.drawPath(poly([(-60,432),(270,432)],False),strokep(8))
    mist(cv,690,160,'#fff0c0',.25);dirt(cv,838,'#c8b06a','#7a7a3a',5);G=912;K[0]=k=.62;team(cv,G,L,k)
    X=[('jir',770,-6,.2,AXE,0,1,1,18),('jir3',850,18,.2,CLEAVER,2,1,1,18),('jir',930,-14,.19,CLUB,1,1,1,18)]
    for w,x,d,s,p,h,a,b,l in X:J(cv,w,x,G+d,s,p,h,a,b,l,st=1.2,light=L,hp=.8)
    hit(cv,1050,G,.32,L,'jir');Bst(cv,1180,G+16,.34,0,'#8a6a5a');Bst(cv,1330,G-14,.32,1,'#6a7a94');J(cv,'jir2',1440,G+8,.29,SPEAR,1,.76,1.35,6,ar=(200,0),a=64,light=L,hp=1)
    J(cv,'jir3',1560,G-10,.34,CLUB,0,1.35,.95,4,st=.7,light=L,hp=.9);J(cv,'jbosh',1760,G+10,.66,HAMMER,1,lean=5,ar=(230,-90),a=16,st=.7,light=L,hp=.95)
    Fly(cv,980,600,.33,0,gy=G);Fly(cv,1260,540,.3,1,'#5a6a8a',G);Fly(cv,1520,610,.3,0,'#7a8a4a',G)
    flying(cv,((600,680,70),(780,640,88),(930,690,108)),k);swipe(cv,((300,660),(430,520),(640,470)));fgr(cv,'#3a4a20');
    ui(cv,5,'385',.64,.8,.3,4,.7,"ADLAN DARVOZASI")
# ==== 3. TUN, yomg'ir, osmon mashinalari
def N3(cv):
    L=('#ffa050',-1,.30);grad(cv,['#070a1c','#16244a','#3a4a78'],0,560);stars(cv,60,260,5);[cloud(cv,x,y,s,'#1c2444','#0c1028') for x,y,s in((300,170,1.7),(900,130,1.5),(1600,190,1.9))]
    P=[(1330,60),(1290,170),(1350,190),(1300,330),(1345,345),(1290,470)];cv.drawPath(poly(P,False),strokep(26,'#a8c8ff',.35));cv.drawPath(poly(P,False),strokep(8,'#ffffff'));glow(cv,1310,240,420,'#a8c8ff',.5)
    hills(cv,440,40,'#1c2648','#121a36',5,5,150)
    for x,y,s in((1050,470,.46),(1640,480,.6)):tint(cv,lambda c:ufo(c,x,y-150*s,s,0,legs=True),'#141a38',.45);cv.drawPath(poly([(x-10,y-120*s),(x+10,y-120*s),(x-170,y+70),(x-330,y+70)]),fillp('#7dff8a',.25,8,skia.BlendMode.kScreen));glow(cv,x-250,y+60,90,'#7dff6a',.7)
    lay(cv,lambda c:(dirt(c,484,'#2a3458','#1c2444',1,6),tiny(c,490,6,'#5a6a98','#141428',6,950),volley(c,250,480,1450,480,60,4,120,2.2)),'#1c2a58',.42,.9);fires(cv,((420,520,.26),(860,530,.3),(1500,530,.32)))
    lay(cv,lambda c:(dirt(c,590,'#2c3454','#1a2040',2,8),war(c,654,.17,11,6,riders=((330,668,.17),(640,672,.17)))),'#16224e',.42,.7);fires(cv,((700,660,.42),(1330,664,.45)))
    lay(cv,lambda c:(dirt(c,706,'#30344e','#1a1c34',3,10),war(c,782,.245,7,2,120,1990)),'#101a40',.34);fires(cv,((760,800,.4),(1650,806,.45)))
    dirt(cv,836,'#4a4458','#1a1626',5);G=915;K[0]=k=.74
    glow(cv,200,G-90,300,'#ff9a4a',.38);team(cv,G,L,k);O(cv,poly([(186,G-8),(216,G-8),(210,G+26),(192,G+26)]),'#4a4654',7);flame(cv,201,G-4,.3,4)
    kk=dict(light=('#8aff9a',-1,.22),dark=.10);Bst(cv,930,G+12,.42,0,'#4a5a7a',.5);Bst(cv,1110,G-18,.36,1,'#6a4a6a')
    hit(cv,1290,G,.42,L,'jir3','-90');J(cv,'jir2',1450,G+16,.36,CLEAVER,0,.76,1.35,8,hp=.8,**kk);J(cv,'jir',1570,G-16,.42,CLUB,1,1.3,.95,4,st=.7,hp=1,**kk);J(cv,'jbosh',1780,G+8,.62,TORCH,1,lean=5,ar=(230,-90),a=14,st=.7,hp=.95,**kk)
    Fly(cv,1090,570,.42,1,'#5a4a7a',G);Fly(cv,1400,500,.36,0,'#7a4a5e',G)
    for x,y,a in((640,640,66),(860,600,92),(1060,680,112)):t=math.radians(a-90);X,Y_=x+math.cos(t)*110,y+math.sin(t)*110;flying(cv,((x,y,a),),k);cv.save();cv.translate(X,Y_);cv.rotate(-90+a-90);flame(cv,0,6,.3,int(x));cv.restore()
    g=np.random.default_rng(9);[cv.drawPath(poly([(x,y),(x-13,y+l)],False),strokep(2.6,'#b8d0ff',a)) for x,y,l,a in zip(g.uniform(0,1960,330),g.uniform(-40,1060,330),g.uniform(26,64,330),g.uniform(.12,.42,330))]
    swipe(cv,((330,640),(460,480),(700,440)));fgr(cv,'#04060e');ui(cv,7,'120',.38,.95,.6,3,.3,"TUNGI HUJUM: OLOVLI NAYZA")
# ==== 4. QORLI DARA, yaqinroq plan
def N4(cv):
    L=('#e8f4ff',1,.18);grad(cv,['#5a7aa8','#a8c0dc','#f0e4e0'],0,560)
    [peak(cv,x,520,w,h,c,True,x) for x,w,h,c in((260,560,360,'#7a88a8'),(820,520,300,'#8a96b4'),(1420,640,400,'#74829f'),(1820,440,300,'#8490ac'))]
    lay(cv,lambda c:(dirt(c,478,'#e4ecf6','#b8c8dc',1,6),tiny(c,484,6,'#d8e0ec','#3a3a50',8,980),volley(c,250,474,1450,474,60,4,120,2.2),[pinef(c,x,500,.5,int(x)) for x in(90,640,1240,1880)]),'#c8d8ec',.36,.9)
    lay(cv,lambda c:(dirt(c,588,'#dce6f2','#a8bcd4',2,8),war(c,654,.18,10,5,riders=((480,668,.18),(1190,672,.18)))),'#b8cce4',.27,.6)
    lay(cv,lambda c:(dirt(c,706,'#d4e0ee','#98aec8',3,10),[pinef(c,x,736,.9,int(x)) for x in(1010,1500)],war(c,786,.26,6,0,140,1990)),'#90a8c8',.16)
    dirt(cv,842,'#eef4fa','#98aec8',5);G=922;K[0]=k=.88;team(cv,G,L,k)
    J(cv,'jir',930,G-12,.27,AXE,0,lean=18,st=1.2,light=L,hp=.6);J(cv,'jir3',1030,G+18,.27,CLEAVER,2,lean=18,st=1.2,light=L,hp=1.)
    hit(cv,1200,G,.46,L,'jir2');Bst(cv,1400,G+14,.5,1,'#c0c8d8');J(cv,'jir3',1590,G-14,.46,CLUB,1,1.3,.95,4,st=.7,light=L,hp=.85)
    # ulkan: ekrandan chiqib turadi
    J(cv,'jbosh',1810,G+10,.86,HAMMER,0,lean=6,ar=(230,-80),a=18,st=.8,light=L);mini(cv,1780,312,230,.97,'#ff5a3a');T(cv,'ULKAN',1780,300,30,'#ffb090',.5)
    Fly(cv,1090,560,.44,0,'#6a7a9a',G);flying(cv,((760,610,68),(985,548,86)),k);swipe(cv,((400,590),(540,430),(780,390)))
    g=np.random.default_rng(9);[cv.drawPath(blob(ell(x,y,r,r)),fillp('#ffffff',a)) for x,y,r,a in zip(g.uniform(0,1920,240),g.uniform(0,1080,240),g.uniform(2,7,240),g.uniform(.4,.95,240))]
    fgr(cv,'#6a80a0');ui(cv,10,'510',.9,.7,.55,6,.15,"QORLI DARA: ULKAN KELDI")
def pinef(cv,x,y,s,sd):
    from olam import pine;pine(cv,x,y,s,'#4a6a64',sd,1)
def go4(a):
    o,n=a;sf=skia.Surface(1920,1080);cv=sf.getCanvas();globals()['N'+n](cv);sf.makeImageSnapshot().save(f'{o}/nayza_{n}.png',skia.kPNG);return n
if __name__=='__main__':
    with Pool(4) as p:print(p.map(go4,[(sys.argv[1],n) for n in(sys.argv[2:] or list('1234'))],1))
