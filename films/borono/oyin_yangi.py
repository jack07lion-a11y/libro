"""O'yinning 1-bobi uchun yangi narsalar: 7 jirkanch, qurollar va 10 muhit. oyin_eksport.py ishlatadi."""
from sarkarda import *
import heroes
from heroes import J,HS
from olam import peak,pine
BJ={**J,'H':700,'heady':470,'shy':360,'shw':158,'hip':160,'leg':120,'hw':184,'hh':126,'U':150,'F':140,'aw':(110,92,76),'R':70}
def yangi(n,sk,hs,cfg=J,**k):person(n,'fat',**{**cfg,**dict(sleeve='short',pants='#2f2a34',shoe='#5a5a44',hair='none',top2='#5a5a5a'),**k});SK[n]=sk;HS[n]=hs
yangi('jqal','#86a8ae',[(-.78,64),(.78,64)],top='#4a5060')                                             # qalqondor
yangi('jsham','#b48cc4',[(-.8,70),(-.42,128),(0,160),(.42,128),(.8,70)],top='#2f5a4a',shoe='#4a5a4a')     # shaman
yangi('jsak','#dca04c',[(-.86,120),(.86,120)],top='#5a4a2a',pants='#4a3a22')                              # sakrovchi
yangi('jbom','#d87c5c',[(0,56)],top='#5a4430')                                                            # portlovchi
yangi('jyer','#a8906c',[(-.2,44),(.2,44)],top='#4a3c30',shoe='#7a6a50')                                   # yer osti
yangi('jtem','#8c98ac',[(-.8,110),(.8,110)],BJ,top='#3a4454',pants='#23283a',shoe='#4a4f5a')              # Temirbosh
yangi('jzug','#b04c58',[(-.86,170),(-.5,96),(.5,96),(.86,170)],BJ,top='#1f1a2c',pants='#15121f',shoe='#3a2a3a')   # Zug'um
YANGI=['jqal','jsham','jsak','jbom','jyer','jtem','jzug']
class Jir4(CLS['jir']):
    def head(s):
        super().head();w,h=s.c['hw'],s.c['hh'];q=lambda a,j=.6:s.Hd(s.w(a,j));n=s.who
        if n=='jqal':
            s.ink(blob(q([(-w*.86,-h*.44),(-w*.8,-h*.9),(-w*.3,-h*1.22),(w*.3,-h*1.22),(w*.8,-h*.9),(w*.88,-h*.44),(w*.3,-h*.62),(-w*.3,-h*.62)]),.4),'#8a94a4');s.line(q([(0,-h*1.2),(0,-h*.66)]),9);[s.ink(blob(q(ell(a*w,-h*.72,8,8))),'#e2a93f',5) for a in(-.6,-.3,.3,.6)]
        if n=='jsham':
            s.ink(blob(q([(-w*.7,-h*.72),(0,-h*.94),(w*.7,-h*.72),(w*.66,-h*.58),(0,-h*.78),(-w*.66,-h*.58)]),.4),'#e6d9b4');s.ink(blob(q(ell(0,-h*.84,20,22))),'#8dff7a',7);[s.ink(poly(q([(a*w-9,-h*.66),(a*w+9,-h*.66),(a*w,-h*.42)])),'#efe4c0',5) for a in(-.5,.5)]
        if n=='jsak':[s.line(q([(sg*w*.4,h*.1),(sg*w*.86,-h*.02)]),12,'#8a3a1a') for sg in(-1,1)];[s.line(q([(sg*w*.42,h*.26),(sg*w*.9,h*.2)]),12,'#8a3a1a') for sg in(-1,1)]
        if n=='jbom':
            s.ink(blob(q([(-w*.8,-h*.56),(-w*.5,-h*1.0),(w*.5,-h*1.0),(w*.84,-h*.56),(0,-h*.72)]),.4),'#6a4a30');s.line(q([(w*.1,-h*1.0),(w*.2,-h*1.36),(w*.42,-h*1.5)]),10,'#d8c8a0');s.ink(blob(q(ell(w*.44,-h*1.52,15,15))),'#ffb03a',6)
        if n=='jyer':
            s.ink(poly(q([(-34,-h*.9),(34,-h*.9),(0,-h*1.66)])),'#9aa2b0');[s.line(q([(-26+a*8,-h*(1.0+a*.16)),(26-a*8,-h*(1.08+a*.16))]),6) for a in(0,1,2)];s.ink(blob(q([(-w*.66,-h*.7),(0,-h*1.0),(w*.66,-h*.7),(w*.6,-h*.56),(-w*.6,-h*.56)]),.4),'#6a5a48')
        if n=='jzug':
            y=-h*.84;s.ink(poly(q([(-w*.74,y+30),(-w*.92,y-84),(-w*.5,y-26),(-w*.34,y-150),(-w*.12,y-44),(0,y-196),(w*.12,y-44),(w*.34,y-150),(w*.5,y-26),(w*.92,y-84),(w*.74,y+30),(0,y+8)])),'#e2a93f');[s.ink(blob(q(ell(a*w,y-12+abs(a)*14,14,17))),'#ff4a3a',6) for a in(-.46,0,.46)]
            s.line(q([(-w*.62,-h*.34),(-w*.12,h*.2)]),10,'#f0b0a8')
for n in YANGI:CLS[n]=Jir4
def dubulga(cv):       # Temirboshning dubulg'asi: alohida bo'lak, sinib uchib ketadi. (0,0) bosh markazi
    w,h=184,126;S(cv,blob([(-w*1.02,h*.1),(-w*1.0,-h*.6),(-w*.6,-h*1.18),(0,-h*1.4),(w*.6,-h*1.18),(w*1.02,-h*.6),(w*1.04,h*.1),(w*.8,h*.3),(w*.72,-h*.44),(0,-h*.58),(-w*.72,-h*.44),(-w*.78,h*.3)],.35),'#7c879a',11,16)
    O(cv,poly([(-16,-h*1.36),(16,-h*1.36),(22,-h*.1),(0,h*.16),(-22,-h*.1)]),'#a8b2c2',9);[O(cv,poly([(a*w-20,-h*1.12+abs(a)*40),(a*w+20,-h*1.12+abs(a)*40),(a*w*1.12,-h*1.76+abs(a)*50)]),'#c8ced8',9) for a in(-.55,.55)]
    for a,b in((-.86,-.4),(.86,-.4),(-.5,-.94),(.5,-.94),(-.9,0),(.92,0)):O(cv,blob(ell(a*w,b*h,9,9)),'#e2a93f',5)
def kamon(cv,B=1.):
    P=[(-118,-300),(-78,-240),(0,-130),(12,-44),(0,0),(12,44),(0,130),(-78,240),(-118,300)];cv.drawPath(curve(P,False),strokep(42));cv.drawPath(curve(P,False),strokep(22,'#9a5a2a'));cv.drawPath(curve([(a-5,b) for a,b in P[1:4]],False),strokep(6,'#d89a5a'))
    for b in(-150,150):cv.drawPath(poly([(-14,b),(16,b)],False),strokep(20));cv.drawPath(poly([(-14,b),(16,b)],False),strokep(11,GOLD))
    cv.drawPath(poly([(8,-40),(8,40)],False),strokep(40));cv.drawPath(poly([(8,-34),(8,34)],False),strokep(24,CR2))
def kamon3(cv):
    kamon(cv);[O(cv,blob(ell(x,y,20,20)),c,7) for x,y,c in((-118,-300,'#3aa0ff'),(-118,300,'#3aa0ff'),(14,-88,'#3aa0ff'),(14,88,'#3aa0ff'))]
def oq(cv,c='#c4473a',h='#e0eaf2'):
    stick(cv,(20,0),(280,0),10,'#c99a5a');O(cv,poly([(330,0),(262,-24),(278,0),(262,24)]),h,8)
    for k in(-1,1):O(cv,poly([(26,k*3),(6,k*26),(70,k*26),(92,k*3)]),c,6)
def arbalet(cv):
    O(cv,blob([(-150,-14),(60,-22),(170,-16),(170,14),(60,16),(-60,20),(-110,56),(-160,46)],.4),'#7a4a26',10);cv.drawPath(curve([(96,-150),(150,-70),(166,0),(150,70),(96,150)],False),strokep(38));cv.drawPath(curve([(96,-150),(150,-70),(166,0),(150,70),(96,150)],False),strokep(20,'#8a94a4'))
    cv.drawPath(poly([(96,-150),(-30,-10),(96,150)],False),strokep(10));cv.drawPath(poly([(96,-150),(-30,-10),(96,150)],False),strokep(4,'#fff6dc'));O(cv,poly([(-40,-34),(-14,-34),(-10,2),(-44,2)]),GOLD,7)
def bolt(cv):stick(cv,(110,0),(270,0),16,'#5a4030');O(cv,poly([(330,0),(248,-32),(264,0),(248,32)]),'#c8ced8',9);[O(cv,poly([(112,k*4),(96,k*28),(160,k*28),(176,k*4)]),'#e2a93f',6) for k in(-1,1)]
def bolta(cv):
    stick(cv,(0,130),(0,-120),17,'#7a4a26');[cv.drawPath(poly([(-9,y),(9,y+8)],False),strokep(6,'#c4473a')) for y in(60,78,96)]
    for sg in(1,-1):S(cv,blob([(sg*6,-132),(sg*70,-176),(sg*112,-120),(sg*112,-70),(sg*70,-18),(sg*6,-62)],.35),'#b8c4d2',9,10)
    O(cv,blob(ell(0,-97,17,17)),GOLD,6)
def kozacha(cv):
    S(cv,blob([(-26,-62),(26,-62),(72,-14),(66,44),(28,74),(-28,74),(-66,44),(-72,-14)],.8),'#b0583a',10,14);O(cv,blob([(-34,-86),(34,-86),(30,-58),(-30,-58)],.3),'#8a4028',8);[cv.drawPath(curve([(-64,y),(0,y+14),(64,y)],False),strokep(7,'#ffd060')) for y in(-6,22)]
    for k,c in((1,'#e2492a'),(.62,'#ff9a30'),(.32,'#ffe37c')):cv.drawPath(blob([(-26*k,-80),(-34*k,-112*k-34),(-8,-190*k+20),(14*k,-128*k-20),(34*k,-150*k-10),(28*k,-80)],.8),fillp(c))
def zigzag(cv,c1,c2,w=1):
    P=[(-240,0),(-150,-16),(-140,10),(-40,-14),(-28,12),(80,-12),(92,12),(200,-6)];cv.drawPath(poly(P,False),strokep(44*w));cv.drawPath(poly(P,False),strokep(24*w,c1));cv.drawPath(poly(P,False),strokep(9*w,c2))
def chaqmoq(cv):zigzag(cv,'#3aa0ff','#e8fbff');S(cv,poly([(330,0),(226,-48),(252,-10),(180,0),(252,10),(226,48)]),'#aef0ff',9,8);O(cv,blob(ell(212,0,17,17)),'#fff27a',7)
def quyosh(cv):
    stick(cv,(-250,0),(210,0),19,'#e2a93f');[cv.drawPath(poly([(x,-10),(x+14,10)],False),strokep(8,'#b3262e')) for x in(-200,-150,-100,-20,30)]
    O(cv,poly([(190+math.cos(a)*r,math.sin(a)*r) for i in range(20) for a,r in((i*math.pi/10,66 if i%2 else 42),)]),'#ffd23a',9);S(cv,poly([(330,0),(216,-34),(180,0),(216,34)]),'#fff6c8',9,8);O(cv,blob(ell(190,0,21,21)),'#ff6a2a',7)
def asa(cv):stick(cv,(0,240),(0,-250),17,'#4a3a2a');cv.drawPath(curve([(0,-240),(-52,-290),(-30,-360),(30,-370),(54,-330)],False),strokep(34));cv.drawPath(curve([(0,-240),(-52,-290),(-30,-360),(30,-370),(54,-330)],False),strokep(17,'#e6d9b4'));O(cv,blob([(0,-344),(24,-308),(0,-272),(-24,-308)],.2),'#8dff7a',9)
def bochka(cv):
    S(cv,blob([(-74,-96),(74,-96),(92,0),(74,96),(-74,96),(-92,0)],.5),'#8a4a2a',11,14);[cv.drawPath(curve([(-86,y),(0,y+16),(86,y)],False),strokep(26)) or cv.drawPath(curve([(-86,y),(0,y+16),(86,y)],False),strokep(13,'#8a94a4')) for y in(-54,42)]
    cv.drawPath(curve([(0,-96),(18,-140),(48,-150)],False),strokep(13));cv.drawPath(curve([(0,-96),(18,-140),(48,-150)],False),strokep(5,'#e8d8a0'));O(cv,blob(ell(52,-152,17,17)),'#ffd23a',7);O(cv,blob(ell(0,-6,26,30)),'#1c1018',0);O(cv,poly([(-14,-12),(14,-12),(0,14)]),'#ffd23a',0)
def jqalqon(cv):
    S(cv,blob([(-120,-190),(-20,-210),(116,-180),(128,0),(96,170),(0,216),(-104,164),(-130,0)],.3),'#6a5040',12,16);[cv.drawPath(poly([(x,-186),(x+4,182)],False),strokep(8)) for x in(-54,44)]
    for y in(-120,110):cv.drawPath(poly([(-122,y),(122,y+8)],False),strokep(40));cv.drawPath(poly([(-118,y),(118,y+8)],False),strokep(24,'#7c879a'))
    [O(cv,blob(ell(x,y,24,22)),'#ffd93a',8) or O(cv,blob(ell(x,y,6,17)),INK,0) for x,y in((-46,0),(46,0),(0,-52))]
def tosh(cv):S(cv,blob([(-90,30),(-80,-50),(-20,-92),(60,-74),(96,0),(66,66),(-10,86)],.5),'#8a7a74',12,18);[ln(cv,p,7) for p in([(-30,-60),(-6,-16),(-34,20)],[(30,10),(56,34)])]
def shar(cv):
    for r,c,a in((90,'#5adf4a',.28),(62,'#8dff7a',.55),(40,'#d8ffc8',1)):cv.drawPath(blob(ell(0,0,r,r,n=20)),fillp(c,a))
def pichoq(cv):SABER(cv);[O(cv,poly([(24+i*2,-120-i*56),(62+i*2,-138-i*56),(28+i*2,-152-i*56)]),'#c8ced8',7) for i in range(3)]
QUROL=dict(kamon=kamon,kamon3=kamon3,oq=oq,oq3=lambda c:oq(c,'#3a80ff','#bfe8ff'),arbalet=arbalet,bolt=bolt,bolta=bolta,kozacha=kozacha,chaqmoq=chaqmoq,quyosh=quyosh,asa=asa,bochka=bochka,jqalqon=jqalqon,tosh=tosh,shar=shar,pichoq=pichoq,dubulga=dubulga)
# ================================================================= 10 MUHIT. Tekisliklar: uzoq 540, o'rta 640, yaqin 752, oldingi 868
def wide(cv,fn):cv.save();cv.scale(1.25,1);fn(cv);cv.restore()
OLD={}      # yaqin daraxt va ustunlar: jangchilar ulardan orqada qolishi uchun alohida qatlam bo'lib ham chiqadi
def yer(cv,c,edge=None,rk='#8a6460',mid=None,near=None,mi=None):
    """to'rt qabat tekislik; c: 4 juft rang"""
    OLD['near']=near
    wide(cv,lambda q:plain(q,540,*c[0],1,10,90))
    if mid:mid(cv)
    wide(cv,lambda q:plain(q,640,*c[1],2,12,120))
    if mi:wide(cv,lambda q:mist(q,630,90,mi,.22))
    if near:near(cv)
    wide(cv,lambda q:(plain(q,752,*c[2],3,12,130),[rock(q,x,y,s,rk) for x,y,s in((490,806,.7),(1475,800,.8),(60,812,.6),(1040,815,.5))]))
    wide(cv,lambda q:(plain(q,868,*c[3],5,9,230,edge),[rock(q,x,y,s,rk) for x,y,s in((760,905,.4),(1180,1020,.9),(1730,1000,.8),(640,1035,.6))]))
def suv(cv,y,a):cv.drawPath(R(-20,y,2500,200),fillp('#ffffff',shader=lin2((0,y),(0,590),a)));cv.drawPath(R(-20,y-2,2500,4),fillp('#ffffff',.5))
def osmon(cv,cs,sx=None,sy=0,sc='#fff6d0',gc='#ffe0a0',r=70,y1=520):
    grad(cv,cs,0,y1)
    if sx:glow(cv,sx,sy+16,r*8,gc,.7);cv.drawPath(blob(ell(sx,sy,r,r,n=28)),fillp(sc))
def H_(cv,y,a,c0,c1,sd,st=170,sharp=False):wide(cv,lambda q:hills(q,y,a,c0,c1,sd,0,st,sharp))
def m0(cv):osmon(cv,['#33204a','#8a3a52','#ee7a48','#ffc878','#ffe6a8'],1450,420,r=76);H_(cv,440,34,'#b8607a','#8a4468',5);suv(cv,464,['#e8a088','#c07078','#8a4a64']);yer(cv,(('#e29a72','#c8805e'),('#d08a62','#b0705a'),('#b87650','#8a5240'),('#c08458','#4a2a2a')),'#ffd8a0',mi='#ffc890')
def m1(cv):      # baliqchilar qishlog'i, tong
    osmon(cv,['#3f80b4','#8cc8dc','#d8ecd8','#fff0c8'],560,400,'#fffbe0','#fff0b0',60);H_(cv,446,26,'#8ab4c4','#6a94ac',8);suv(cv,460,['#bfe8ea','#5fb0c0','#2f7a94']);
    for x,y,s in((160,556,.5),(400,560,.42),(980,556,.36),(2210,558,.5)):[house(cv,x+a*s,y+b*s,130*s,h*s,c,int(x+a),rf,.2) for a,b,h,c,rf in((-150,0,190,'#f0d8ae','#2c9a98'),(0,8,140,'#e8c79a',None),(140,4,230,'#f3dcb0','#c8553d'))]
    yer(cv,(('#e0d09a','#c0a870'),('#a8c078','#7e9a58'),('#cdb47a','#94804e'),('#e0c88c','#6a5a3a')),'#fff4c8','#8a8a86',near=lambda c:[(stick(c,(x,740),(x+6,560),9,'#7a5232'),stick(c,(x+120,744),(x+118,566),9,'#7a5232'),[ln(c,[(x+4,580+i*18),(x+60,604+i*18),(x+118,584+i*18)],3,'#4a4a3a') for i in range(5)],[ln(c,[(x+14+i*17,586),(x+14+i*17,664)],2.5,'#4a4a3a') for i in range(6)]) for x in(260,1760)])
def m2(cv):      # bug'doyzor, peshin
    osmon(cv,['#2f86c4','#7cc4e4','#d4eef0'],1900,150,'#fffbe0','#fff4b0',66);H_(cv,470,50,'#a8c8a0','#7aa878',3,260);[(house(cv,x,520,70,60,'#f3dcb0',int(x),None,.1),tree(cv,x+90,536,.34,'#6fae4a',int(x))) for x in(300,1180,2020)];[tree(cv,x,548,s,'#5f9e44',int(x)) for x,s in((90,.4),(660,.34),(820,.42),(1520,.4),(1700,.32),(2300,.44))]
    yer(cv,(('#ecd070','#d0a840'),('#e8c258','#c89834'),('#dcb04a','#a87a2c'),('#e8c25c','#7a5424')),'#fff2a0','#9a8a78',mid=lambda c:0,near=lambda c:[tree(c,x,756,.62,'#6fae4a',int(x)) for x in(60,2330)])
    g=np.random.default_rng(4)
    for i in range(520):
        x=g.uniform(0,2400);y=g.choice([g.uniform(660,740),g.uniform(780,850),g.uniform(985,1080)],p=[.4,.3,.3]);h=(y-520)*.10;cv.drawPath(curve([(x,y),(x+2,y-h*.6),(x+h*.3,y-h)],False),strokep(max(1.6,h*.07),'#a8782a'));cv.drawPath(blob(ell(x+h*.32,y-h*1.08,h*.10,h*.24)),fillp('#f8e08a'))
def m3(cv):      # qora o'rmon
    osmon(cv,['#0e2426','#1f4a44','#5a8a68','#c0d49a'],1200,330,'#f4ffd8','#c8f0a0',52)
    g=np.random.default_rng(6)
    for y,s,c,n in((548,3.4,'#4a7a62',34),(560,4.6,'#2f5a4c',24)):
        for i in range(n):pine(cv,i*2500/n+g.uniform(-30,30),y,s*g.uniform(.8,1.3),c,i)
    yer(cv,(('#6a9060','#4a7050'),('#5a8052','#3a6044'),('#48704a','#284a38'),('#4e7448','#16281f')),'#a8d088','#5a6a64',mid=lambda c:wide(c,lambda q:mist(q,560,110,'#c8e8b0',.4)),near=lambda c:[pine(c,x,752,s,'#234a3c',int(x)) for x,s in((40,6),(330,4.6),(1130,4.),(1900,5),(2360,6.6))],mi='#b8e0a0')
    [(O(cv,blob([(x-26*s,y),(x-22*s,y-44*s),(x+22*s,y-44*s),(x+26*s,y)],.3),'#e8dcc0',6*s),S(cv,blob([(x-60*s,y-40*s),(x-40*s,y-92*s),(x+40*s,y-92*s),(x+60*s,y-40*s)],.6),'#c4473a',7*s,8*s)) for x,y,s in((700,1010,.8),(1700,1050,1.),(2120,960,.6))]
def suyak(cv,x,y,s,n=6):
    for i in range(n)[::-1]:
        h=(330-abs(i-n*.4)*36)*s;X=x+i*120*s
        for dx,c in((46*s,'#c8b090'),(0,'#f0e2c0')):
            P=[(X+dx,y+10),(X+dx-60*s,y-h*.5),(X+dx-20*s,y-h*.92),(X+dx+90*s,y-h)];cv.drawPath(curve(P,False),strokep(40*s));cv.drawPath(curve(P,False),strokep(24*s,c))
def m4(cv):      # suyak vodiysi
    osmon(cv,['#5a2a3a','#c0583a','#ff9a4a','#ffd890'],700,360,'#fff0b8','#ffc060',84);H_(cv,430,70,'#c86a4a','#a04a40',9,150,True);H_(cv,500,34,'#d88050','#b05a44',4,120,True)
    yer(cv,(('#eeb070','#d89058'),('#e6a060','#c07c4c'),('#d88e52','#a0603c'),('#e09c5c','#5a3024')),'#ffe0a0','#b08060',near=lambda c:(suyak(c,40,758,.62),suyak(c,1190,756,.46,4),suyak(c,1900,758,.6,5)))
    for x,y,s in((900,1010,.8),(2050,1040,1.)):S(cv,blob([(x-70*s,y),(x-84*s,y-60*s),(x-30*s,y-110*s),(x+50*s,y-104*s),(x+84*s,y-50*s),(x+60*s,y),(x+20*s,y+16*s)],.6),'#f0e2c0',8*s,12*s);[O(cv,blob(ell(x+a*s,y-54*s,17*s,20*s)),'#3a1c1c',0) for a in(-30,26)]
def quruq(cv,x,y,s,c='#2a2a2c',f=1):
    for P,w in(([(0,0),(-10,-120),(14,-240),(0,-340)],34),([(4,-190),(80,-260),(110,-340)],18),([(-4,-140),(-90,-210),(-130,-300)],20),([(6,-280),(60,-360),(50,-430)],13),([(-70,-196),(-140,-200)],10),([(66,-248),(140,-270)],10)):cv.drawPath(curve([(x+a*s*f,y+b*s) for a,b in P],False),strokep(w*s,c))
def m5(cv):      # botqoq, oy nuri
    osmon(cv,['#141c2c','#2a4650','#5f8a74','#b0c48a'],1650,220,'#f0ffd0','#a8e0a0',60);H_(cv,480,30,'#4a6e62','#3a5a54',7);[quruq(cv,x,552,s,'#33524c',f) for x,s,f in((200,.5,1),(560,.42,-1),(980,.5,1),(1420,.44,-1),(1880,.5,1),(2250,.56,-1))]
    yer(cv,(('#7a9068','#5a7254'),('#6a825a','#48624a'),('#5a7050','#34503f'),('#5e7450','#1c2c26')),'#b8d090','#5a645c',near=lambda c:[quruq(c,x,756,s,'#24302e',f) for x,s,f in((80,1.0,1),(1240,.7,-1),(2320,1.1,-1))],mi='#a8e0a0')
    for x,y,w in((520,690,150),(1500,700,190),(2080,690,120),(860,806,170),(1700,812,210),(1360,1010,230),(560,1050,190),(2200,1030,190)):cv.drawPath(blob(ell(x,y,w,w*.13)),fillp('#1f3a3c'));cv.drawPath(blob(ell(x,y-2,w*.9,w*.10)),fillp('#4a8a80'));cv.drawPath(blob(ell(x-w*.3,y-w*.03,w*.3,w*.02)),fillp('#c8f0c0',.6))
def m6(cv):      # qorli dara
    osmon(cv,['#3a5a94','#8ab0d8','#dcecf4','#fff0dc'],1500,330,'#fffdf0','#fff0d0',52);[peak(cv,x,556,w,h,c,True,int(x)) for x,w,h,c in((250,760,330,'#8a9cc4'),(1000,680,270,'#94a6cc'),(1720,820,380,'#7f92bc'),(2300,620,300,'#8a9cc4'),(620,560,210,'#a0b0d2'))]
    yer(cv,(('#e8f0f8','#c4d4e8'),('#f0f6fc','#bccee4'),('#e4edf7','#a4b8d4'),('#f4f8fd','#6a84a8')),'#ffffff','#8a98b0',mid=lambda c:[pine(c,x,566,2.6,'#4f7a80',int(x),1) for x in range(40,2400,130)],near=lambda c:[pine(c,x,756,s,'#3f6a74',int(x),1) for x,s in((50,5),(260,3.8),(1180,3.4),(2130,4),(2340,5.4))])
def m7(cv):      # vulqon etagi
    osmon(cv,['#160a14','#4a1420','#b8361f','#ff8a3a'],None);[cloud(cv,x,y,s,'#4a2028','#1c0c14',.8) for x,y,s in((300,120,1.8),(980,60,2),(1750,150,2.1),(2250,70,1.6))]
    cv.drawPath(poly([(880,560),(1120,330),(1210,200),(1290,176),(1420,180),(1490,206),(1590,340),(1840,560)]),fillp('#ffffff',shader=lin2((0,180),(0,560),['#5a2a30','#2a141c'])));glow(cv,1350,180,300,'#ff7a2a',.9)
    for P,w in(([(1330,184),(1310,280),(1350,360),(1290,470),(1320,560)],26),([(1400,186),(1450,290),(1420,380),(1500,560)],17),([(1290,470),(1220,560)],13)):cv.drawPath(curve(P,False),strokep(w,'#e2492a'));cv.drawPath(curve(P,False),strokep(w*.45,'#ffd060'))
    H_(cv,500,30,'#4a2028','#30141c',5,130,True)
    yer(cv,(('#7a4440','#5a3034'),('#70403c','#4c282e'),('#623834','#3c2028'),('#6e403a','#1c0e14')),'#ff9a5a','#3c2a30')
    g=np.random.default_rng(3)
    for y0,n,k in((680,9,.6),(796,8,.8),(1020,9,1.2)):
        for i in range(n):
            x=(i+g.uniform(.1,.9))*2400/n;P=[(x+j*40*k,y0+g.uniform(-9,9)*k+j*5*k) for j in range(5)];cv.drawPath(curve(P,False),strokep(11*k,'#2a0c10'));cv.drawPath(curve(P,False),strokep(6*k,'#ff6a2a'));cv.drawPath(curve(P,False),strokep(2.4*k,'#ffe08a'))
def m8(cv):      # Adlan darvozasi, tun
    osmon(cv,['#0c1230','#26305e','#5a5a8a','#d09a7a'],1750,150,'#fdf6e0','#a8b8f0',58);cv.save();cv.scale(1.25,1);stars(cv,150,360,3);cv.restore();H_(cv,480,34,'#4a4a7a','#34386a',5);adlan(cv,430,552,.72,.75);glow(cv,430,470,420,'#ffb050',.35);[tree(cv,x,552,.36,'#4a7a6a',int(x)) for x in(960,1110,1640,2060,2300)]
    yer(cv,(('#6a7a8a','#4c5a74'),('#5c7078','#40526a'),('#4e6268','#2c3c50'),('#5a6c6c','#141c2c')),'#c8d8c8','#5a6478',near=lambda c:[(stick(c,(x,752),(x,600),13,'#4a3a34'),flame(c,x,596,.42,int(x)),glow(c,x,570,150,'#ff9a3a',.5)) for x in(100,900,1620,2300)])
def m9(cv):      # Zug'um qarorgohi
    osmon(cv,['#120820','#3a1448','#8a2a5a','#e86a5a'],1200,300,'#ffd8c0','#ff5a7a',90);[spire(cv,x,566,w,h,int(x),'#2e1a3a') for x,w,h in((150,120,230),(420,150,310),(760,110,190),(1660,130,250),(1960,170,350),(2270,130,240))];ufo(cv,1180,470,.95,-9,0,True,True)
    yer(cv,(('#7a4a6a','#5c3658'),('#6e4260','#4c2c4c'),('#5e3854','#382040'),('#6a4058','#180c1c')),'#ff9ab0','#4a3450',near=lambda c:[(stick(c,(x,752),(x,560),13,'#3a2a3a'),O(c,blob(ell(x,548,34,30)),'#e6d9b4',8),[O(c,blob(ell(x+a,546,8,9)),'#1c1018',0) for a in(-12,12)]) for x in(110,980,1500,2290)],mi='#ff8aa0')
    [(cv.drawPath(blob(ell(x,y,w,w*.12)),fillp('#1c3a20')),cv.drawPath(blob(ell(x,y-2,w*.86,w*.09)),fillp('#6adf4a'))) for x,y,w in((600,1035,140),(1500,1050,190),(2050,690,110),(1350,806,150))]
MUHIT=[m0,m1,m2,m3,m4,m5,m6,m7,m8,m9]
