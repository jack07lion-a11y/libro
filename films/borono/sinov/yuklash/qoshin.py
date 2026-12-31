"""Borono tomoni: fil, manjaniq, minora, nog'ora, Adlan qasri. Hammasi O'NGGA qaraydi, (0,0) tagi; 390 = 1 birlik."""
from maxluq import *
from jang import QC,banner
import heroes
NAVY_,TILE,STONE,SAND='#2560b0','#2c9a98','#d8c09a','#f3e0b8'
def quyosh_(cv,x,y,r):
    for a in range(0,360,45):q=math.radians(a);L(cv,[(x+math.cos(q)*r*1.35,y+math.sin(q)*r*1.35),(x+math.cos(q)*r*2.05,y+math.sin(q)*r*2.05)],r*.5,GOLD)
    S(cv,blob(ell(x,y,r,r)),GOLD,max(5,r*.2),r*.3)
def askar(cv,x,y,s,w=SPEAR,a=74,cl=QC[0],i=0,po=None,**k):
    ch(cv,x,y,s,'askar%d'%(1+i%3),po or dict(al=(-80,110),ar=(160,0),lean=3,mouth='A'),w,a,1,cloth=cl,shw_=False,**k)
def kamonchi(cv,x,y,s,ang=-40):   # o'qni osmonga tortgan kamonchi
    A(cv,'kamonchi',x,y,s,al=(-60,-40),ar=(160,-120),hl='fist',hR='fist',turn=.6,gx=1,gy=-.5,eyes='angry',mouth='GRIT',foot=(-30,0,34,0),lean=-6)
    cv.save();cv.translate(x+118*s,y-400*s);cv.rotate(ang);cv.scale(s*1.05,s*1.05);cv.translate(-30,0);Y.oq(cv);Y.kamon(cv);cv.restore()
def fil(cv,cl=NAVY_,c='#8d8794',bolak=None):
    d=mix(c,'#1a1426',.4)
    def oyoq(x,cc):
        limb3(cv,[(x,-640),(x+14,-330),(x,-60)],[250,190,170],cc);S(cv,blob([(x-105,-90),(x+100,-90),(x+118,10),(x-122,10)],.5),cc,16,20)
        for k in(-72,-4,64):S(cv,blob(ell(x+k,-6,30,24)),BONE,8,7)
        S(cv,poly([(x-102,-240),(x+108,-240),(x+100,-170),(x-96,-170)]),IRON,12,14);[cv.drawPath(blob(ell(x+k,-205,13,13)),fillp(GOLD)) for k in(-60,0,60)]
    if bolak=='tana':
        S(cv,blob([(-560,-880),(-340,-1110),(120,-1130),(460,-1040),(580,-800),(470,-520),(100,-470),(-330,-500),(-540,-660)],.95),c,22,80)
        P=blob([(-420,-1100),(330,-1110),(400,-640),(300,-600),(240,-660),(120,-590),(0,-660),(-120,-590),(-250,-660),(-360,-600),(-440,-660)],.3);S(cv,P,cl,20,40)
        L(cv,[(-430,-700),(0,-690),(392,-690)],30,GOLD);[S(cv,poly([(x-24,-640),(x+24,-640),(x,-560)]),GOLD,8,6) for x in(-370,-250,-120,0,120,240,330)];quyosh_(cv,-40,-890,70)
        for x in(-280,210):quyosh_(cv,x,-800,34)
        return
    if bolak=='orqa':
        for x in(-330,300):L(cv,[(x,-1080),(x,-1560)],52);L(cv,[(x,-1080),(x,-1560)],32,WOOD)
        S(cv,poly([(-440,-1560),(-20,-1770),(420,-1570),(380,-1520),(-400,-1510)]),cl,18,30);L(cv,[(-420,-1540),(400,-1550)],26,GOLD)
        L(cv,[(-20,-1760),(-20,-2010)],34);L(cv,[(-20,-1760),(-20,-2010)],18,WOOD)
        askar(cv,470,-1000,.5,SPEAR,58,QC[2],2)     # fil haydovchi
        return
    if bolak=='old':
        S(cv,poly([(-380,-1330),(360,-1340),(340,-1100),(-360,-1090)]),WOOD,18,30)
        for x in range(-330,340,94):L(cv,[(x,-1320),(x+6,-1104)],8,'#4a2c18')
        for i,x in enumerate((-260,-20,220)):S(cv,blob(ell(x,-1210,74,80,n=18)),[NAVY_,'#a83238','#3f7a44'][i],12,16);quyosh_(cv,x,-1210,22)
        return
    if bolak=='bosh':
        S(cv,blob([(330,-1010),(520,-1100),(700,-990),(730,-770),(600,-650),(420,-690),(320,-850)],.95),c,22,50)
        S(cv,blob([(590,-690),(700,-560),(860,-540),(1000,-640),(920,-520),(760,-440),(630,-500),(560,-620)],.7),BONE,15,18);L(cv,[(660,-600),(710,-520)],30,GOLD)
        eye_x,eye_y=612,-900;S(cv,blob(ell(eye_x,eye_y,34,28)),'#fff6e0',9,6);cv.drawPath(blob(ell(eye_x+10,eye_y+2,14,18)),fillp(INK));L(cv,[(556,-960),(668,-928)],20)
        S(cv,blob([(480,-1110),(640,-1100),(730,-960),(690,-900),(620,-990),(500,-1010)],.6),IRON,14,18);S(cv,poly([(560,-1100),(600,-1230),(640,-1090)]),GOLD,10,8);quyosh_(cv,590,-1042,26)
        return
    if bolak=='quloq':
        S(cv,blob([(300,-1050),(470,-1000),(520,-800),(420,-590),(280,-650),(230,-870)],.8),d,20,30);S(cv,blob([(330,-980),(440,-940),(470,-800),(400,-660),(320,-700),(290,-860)],.8),'#b4788a',0,20)
        return
    oyoq(-280,d);oyoq(420,d)
    L(cv,[(-520,-860),(-640,-720),(-620,-500)],40);L(cv,[(-520,-860),(-640,-720),(-620,-500)],22,c);S(cv,blob(ell(-616,-470,44,60)),'#2a1c24',10,8)
    S(cv,blob([(-560,-880),(-340,-1110),(120,-1130),(460,-1040),(580,-800),(470,-520),(100,-470),(-330,-500),(-540,-660)],.95),c,22,80)
    oyoq(-410,c);oyoq(290,c)
    P=blob([(-420,-1100),(330,-1110),(400,-640),(300,-600),(240,-660),(120,-590),(0,-660),(-120,-590),(-250,-660),(-360,-600),(-440,-660)],.3);S(cv,P,cl,20,40)
    L(cv,[(-430,-700),(0,-690),(392,-690)],30,GOLD);[S(cv,poly([(x-24,-640),(x+24,-640),(x,-560)]),GOLD,8,6) for x in(-370,-250,-120,0,120,240,330)];quyosh_(cv,-40,-890,70)
    for x in(-280,210):quyosh_(cv,x,-800,34)
    # minora (howdah)
    for x in(-330,300):L(cv,[(x,-1080),(x,-1560)],52);L(cv,[(x,-1080),(x,-1560)],32,WOOD)
    for i,x in enumerate((-230,-20,190)):
        if i==1:askar(cv,x,-1180,.6,SPEAR,62,QC[1],i,dict(al=(-110,-60),ar=(170,-150),lean=-4,mouth='A'))
        else:kamonchi(cv,x,-1190,.56,-24)
    S(cv,poly([(-380,-1330),(360,-1340),(340,-1100),(-360,-1090)]),WOOD,18,30)
    for x in range(-330,340,94):L(cv,[(x,-1320),(x+6,-1104)],8,'#4a2c18')
    for i,x in enumerate((-260,-20,220)):S(cv,blob(ell(x,-1210,74,80,n=18)),[NAVY_,'#a83238','#3f7a44'][i],12,16);quyosh_(cv,x,-1210,22)
    S(cv,poly([(-440,-1560),(-20,-1770),(420,-1570),(380,-1520),(-400,-1510)]),cl,18,30);L(cv,[(-420,-1540),(400,-1550)],26,GOLD)
    L(cv,[(-20,-1760),(-20,-2010)],34);L(cv,[(-20,-1760),(-20,-2010)],18,WOOD);S(cv,poly([(-20,-2010),(-260,-1960),(-190,-1910),(-270,-1850),(-20,-1860)]),'#d8463a',12,10)
    askar(cv,470,-1000,.5,SPEAR,58,QC[2],2)     # fil haydovchi
    # bosh
    S(cv,blob([(330,-1010),(520,-1100),(700,-990),(730,-770),(600,-650),(420,-690),(320,-850)],.95),c,22,50)
    limb3(cv,[(660,-820),(800,-640),(800,-380),(900,-270),(980,-330)],[240,170,120,84,56],c)
    for y in(-640,-560,-480,-410):L(cv,[(735,y),(800,y+20),(862,y-4)],9,d)
    S(cv,blob([(590,-690),(700,-560),(860,-540),(1000,-640),(920,-520),(760,-440),(630,-500),(560,-620)],.7),BONE,15,18);L(cv,[(660,-600),(710,-520)],30,GOLD)
    S(cv,blob([(300,-1050),(470,-1000),(520,-800),(420,-590),(280,-650),(230,-870)],.8),d,20,30);S(cv,blob([(330,-980),(440,-940),(470,-800),(400,-660),(320,-700),(290,-860)],.8),'#b4788a',0,20)
    eye_x,eye_y=612,-900;S(cv,blob(ell(eye_x,eye_y,34,28)),'#fff6e0',9,6);cv.drawPath(blob(ell(eye_x+10,eye_y+2,14,18)),fillp(INK));L(cv,[(556,-960),(668,-928)],20)
    S(cv,blob([(480,-1110),(640,-1100),(730,-960),(690,-900),(620,-990),(500,-1010)],.6),IRON,14,18);S(cv,poly([(560,-1100),(600,-1230),(640,-1090)]),GOLD,10,8);quyosh_(cv,590,-1042,26)
def manjaniq(cv,bolak=None):
    def yog(a,b,w,c=WOOD):L(cv,[a,b],w+22);L(cv,[a,b],w,c);L(cv,[(a[0]-w*.2,a[1]-w*.2),(b[0]-w*.2,b[1]-w*.2)],w*.14,'#c8904c')
    def gildirak(x,y,r,c):
        S(cv,blob(ell(x,y,r,r,n=24)),c,18,24);cv.drawPath(blob(ell(x,y,r*.74,r*.74,n=24)),fillp('#3a2418'))
        for a in range(0,180,30):q=math.radians(a);yog((x-math.cos(q)*r*.72,y-math.sin(q)*r*.72),(x+math.cos(q)*r*.72,y+math.sin(q)*r*.72),24)
        S(cv,blob(ell(x,y,r*.24,r*.24)),IRON,12,10)
    if bolak=='gildirak':
        gildirak(0,0,170,WOOD)
        return
    if bolak=='ramka':
        yog((-520,-210),(640,-210),90,'#6a4228');yog((-250,-240),(60,-1080),70);yog((420,-240),(60,-1080),70);yog((-140,-530),(310,-530),40)
        S(cv,blob(ell(60,-1080,56,56)),IRON,14,16)
        return
    if bolak=='dasta':
        yog((-420,-640),(620,-1420),56,'#a86c38')              # otish dastasi
        for x,y in((-380,-670),(-300,-730),(380,-1240),(520,-1345)):L(cv,[(x-30,y-40),(x+30,y+40)],30,IRON)
        return
    if bolak=='yuk':
        L(cv,[(-420,-640),(-440,-460)],30);S(cv,blob([(-600,-480),(-300,-500),(-300,-260),(-590,-250)],.25),STONE,18,34)
        for x,y in((-530,-420),(-440,-360),(-370,-440),(-520,-310),(-380,-300)):S(cv,blob(ell(x,y,48,38)),'#b09a80',9,10)
        return
    gildirak(-240,-150,140,'#6a4228');gildirak(520,-150,140,'#6a4228')
    yog((-520,-210),(640,-210),90,'#6a4228');yog((-250,-240),(60,-1080),70);yog((420,-240),(60,-1080),70);yog((-140,-530),(310,-530),40)
    yog((-420,-640),(620,-1420),56,'#a86c38')              # otish dastasi
    for x,y in((-380,-670),(-300,-730),(380,-1240),(520,-1345)):L(cv,[(x-30,y-40),(x+30,y+40)],30,IRON)
    L(cv,[(-420,-640),(-440,-460)],30);S(cv,blob([(-600,-480),(-300,-500),(-300,-260),(-590,-250)],.25),STONE,18,34)
    for x,y in((-530,-420),(-440,-360),(-370,-440),(-520,-310),(-380,-300)):S(cv,blob(ell(x,y,48,38)),'#b09a80',9,10)
    L(cv,[(620,-1420),(880,-1300),(960,-1140)],18,'#d8c890');L(cv,[(620,-1420),(760,-1180),(900,-1120)],18,'#d8c890')
    S(cv,blob([(860,-1200),(980,-1230),(1050,-1130),(980,-1040),(870,-1080)],.6),'#8a7a74',16,22);[cv.drawPath(blob(ell(x,y,r,r*1.2)),fillp(c,.9)) for x,y,r,c in((930,-1250,46,'#ff8a2a'),(1010,-1220,34,'#ffc83a'),(880,-1270,28,'#ffe37c'))]
    S(cv,blob(ell(60,-1080,56,56)),IRON,14,16)
    gildirak(-330,-130,170,WOOD);gildirak(420,-130,170,WOOD)
    askar(cv,-760,10,.78,CLUB,-20,QC[3],1,dict(al=(-60,-60),ar=(190,-90),lean=14,foot=(-60,-20,40,0),mouth='GRIT'))
    askar(cv,760,20,.78,None,0,QC[1],0,dict(al=(-150,-120),ar=(150,-140),lean=-4,mouth='A'))
    for i,(x,y) in enumerate(((150,-10),(250,-20),(205,-96),(330,-4))):S(cv,blob(ell(x,y,56,48)),'#8a7a74',14,18)
def minora(cv):
    def yog(a,b,w):L(cv,[a,b],w+22);L(cv,[a,b],w,WOOD)
    for x0,x1 in((-380,-270),(380,270)):yog((x0,0),(x1,-1500),70)
    for y in(-200,-650,-1100):yog((-340,y),(340,y-360),34);yog((340,y),(-340,y-360),34);yog((-360,y),(360,y),44)
    for x in(-90,10):yog((x,0),(x,-1500),16)
    for y in range(-60,-1500,-90):yog((-90,y),(10,y),12)
    for i,x in enumerate((-260,-60,150,300)):
        if i%2:kamonchi(cv,x,-1540,.7,-34)
        else:askar(cv,x,-1530,.72,SPEAR,56,QC[i%3],i,dict(al=(-110,-40),ar=(170,-150),lean=-4,mouth='A'))
    S(cv,poly([(-440,-1600),(450,-1620),(430,-1500),(-430,-1490)]),WOOD,18,22)
    for x in range(-410,440,120):S(cv,poly([(x,-1720),(x+64,-1722),(x+66,-1590),(x+2,-1588)]),'#a86c38',13,16)
    for x in(-400,410):yog((x,-1600),(x,-2000),34)
    S(cv,poly([(-520,-1960),(0,-2300),(530,-1980),(470,-1930),(-470,-1910)]),'#a83238',20,44)
    for k in range(-3,4):L(cv,[(k*130,-1945),(0,-2280)],9,'#6a1820')
    L(cv,[(0,-2290),(0,-2560)],28);S(cv,poly([(0,-2560),(330,-2500),(240,-2450),(340,-2380),(0,-2400)]),NAVY_,12,12);quyosh_(cv,130,-2475,30)
def nogora(cv):
    S(cv,blob([(-150,-260),(150,-260),(120,-40),(0,10),(-120,-40)],.6),'#8a2a30',16,26);S(cv,blob(ell(0,-262,152,44)),'#f0dcb0',14,12)
    for x in(-110,-40,40,110):L(cv,[(x,-236),(x*.66,-54)],10,GOLD)
    askar(cv,-200,30,.72,CLUB,30,QC[1],1,dict(al=(-30,-90),ar=(190,-60),lean=10,mouth='A'))
def karnay(cv):
    askar(cv,0,0,.86,None,0,QC[4],2,dict(al=(60,-60),ar=(150,-90),lean=-8,mouth='O'))
    L(cv,[(50,-440),(560,-660)],56);L(cv,[(50,-440),(560,-660)],34,GOLD);S(cv,blob([(520,-720),(650,-760),(620,-590),(540,-600)],.4),GOLD,14,18);S(cv,poly([(300,-548),(470,-624),(440,-460),(320,-470)]),NAVY_,11,12);quyosh_(cv,380,-525,22)
# ------------------------------------------------ Adlan: poytaxt qasri (kengligi ~3600)
def gumbaz(cv,x,y,w,h,c,qovurga=7,uch=True):
    P=blob([(x-w*.44,y,),(x-w*.56,y-h*.3),(x-w*.46,y-h*.66),(x-w*.16,y-h*.9),(x,y-h*1.04),(x+w*.16,y-h*.9),(x+w*.46,y-h*.66),(x+w*.56,y-h*.3),(x+w*.44,y)],.7);S(cv,P,c,12,w*.14)
    for i in range(qovurga):u=(i+.5)/qovurga*2-1;L(cv,[(x+u*w*.44,y-4),(x+u*w*.5,y-h*.45),(x+u*w*.08,y-h*.95)],max(4,w*.016),mix(c,'#1a1030',.45),.8)
    L(cv,[(x-w*.36,y-h*.5),(x-w*.2,y-h*.82)],max(5,w*.045),'#ffffff',.55);S(cv,poly([(x-w*.48,y-2),(x+w*.48,y-2),(x+w*.46,y+h*.09),(x-w*.46,y+h*.09)]),GOLD,8,8)
    if uch:L(cv,[(x,y-h),(x,y-h*1.3)],max(8,w*.035));S(cv,blob(ell(x,y-h*1.18,w*.05,w*.05)),GOLD,5,4);S(cv,blob(ell(x,y-h*1.32,w*.033,w*.033)),GOLD,4,3)
def ravoq(cv,x,y,w,h,fon='#3a2030',chiroq=False):
    P=blob([(x-w/2,y),(x-w/2,y-h*.62),(x-w*.28,y-h*.9),(x,y-h),(x+w*.28,y-h*.9),(x+w/2,y-h*.62),(x+w/2,y)],.25);S(cv,P,'#ffd06a' if chiroq else fon,max(5,w*.12),w*.14)
    if w>70:L(cv,[(x,y-h*.9),(x,y)],6,INK,.7);L(cv,[(x-w/2,y-h*.45),(x+w/2,y-h*.45)],6,INK,.7)
def bino(cv,x,y,w,h,c,oyna=3,qavat=2,naqsh=TILE,sd=1):
    S(cv,poly([(x-w/2,y),(x-w/2,y-h),(x+w/2,y-h),(x+w/2,y)]),c,11,w*.11)
    S(cv,poly([(x-w*.54,y-h),(x+w*.54,y-h),(x+w*.54,y-h-34),(x-w*.54,y-h-34)]),naqsh,9,8)
    for i in range(int(w//56)):S(cv,poly([(x-w*.52+i*56,y-h-34),(x-w*.52+i*56+34,y-h-34),(x-w*.52+i*56+17,y-h-74)]),c,7,5)
    g=np.random.default_rng(sd)
    for q in range(qavat):
        yy=y-h*.08-q*h*.9/qavat
        for i in range(oyna):ravoq(cv,x-w/2+w*(i+.5)/oyna,yy,w/oyna*.46,h*.62/qavat,chiroq=g.random()<.35)
        L(cv,[(x-w/2+10,yy-h*.74/qavat),(x+w/2-10,yy-h*.74/qavat)],9,naqsh)
def burj(cv,x,y,w,h,c,top,sd=1):
    S(cv,poly([(x-w/2,y),(x-w*.44,y-h),(x+w*.44,y-h),(x+w/2,y)]),c,12,w*.2)
    for q in(.3,.6):ravoq(cv,x,y-h*q,w*.26,w*.5,chiroq=q>.5)
    for q in(.18,.46,.76):L(cv,[(x-w*.46,y-h*q),(x+w*.46,y-h*q)],8,'#a8845c')
    S(cv,poly([(x-w*.62,y-h),(x+w*.62,y-h),(x+w*.56,y-h-60),(x-w*.56,y-h-60)]),SAND,10,12)
    for k in(-.46,-.15,.16,.47):S(cv,poly([(x+k*w-22,y-h-60),(x+k*w+22,y-h-60),(x+k*w+22,y-h-112),(x+k*w-22,y-h-112)]),SAND,8,7)
    gumbaz(cv,x,y-h-112,w*.9,w*.82,top,5)
    L(cv,[(x,y-h-112-w*1.05),(x,y-h-112-w*1.6)],12);S(cv,poly([(x,y-h-112-w*1.6),(x+w*.6,y-h-112-w*1.5),(x+w*.4,y-h-112-w*1.42),(x+w*.62,y-h-112-w*1.3),(x,y-h-112-w*1.34)]),['#d8463a',NAVY_][sd%2],8,6)
def daraxt(cv,x,y,s):
    L(cv,[(x,y),(x,y-90*s)],26*s);S(cv,blob([(x-60*s,y-60*s),(x-46*s,y-200*s),(x,y-300*s),(x+46*s,y-200*s),(x+60*s,y-60*s)],.8),'#3f7a4a',9,18*s)
def adlan_(cv):
    # tepalik va zinapoya
    S(cv,blob([(-2300,60),(-1900,-240),(-1000,-420),(0,-470),(1000,-420),(1900,-240),(2300,60)],.6),'#9a6a62',16,70)
    for i in range(90):g=np.random.default_rng(i);x=g.uniform(-2000,2000);y=g.uniform(-240,0);L(cv,[(x,y),(x+g.uniform(40,110),y+g.uniform(-10,10))],9,'#6a4448',.8)
    # orqa shahar
    for i,x in enumerate(range(-1650,1700,230)):
        g=np.random.default_rng(i+40);h=g.uniform(300,520);bino(cv,x,-520,210,h,['#f0d8ae','#e8c69a','#f7e6c2'][i%3],2,2,['#c8553d',TILE][i%2],i)
        if i%2:gumbaz(cv,x,-520-h-60,170,140,[TILE,'#c8553d',GOLD][i%3],5)
    # markaziy saroy
    bino(cv,0,-700,1200,520,'#f7e8c6',7,2,TILE,5);bino(cv,0,-1290,760,330,'#f3dcb0',5,1,'#c8553d',6)
    S(cv,poly([(-300,-1660),(300,-1660),(280,-1860),(-280,-1860)]),SAND,14,50)
    for x in(-200,-70,70,200):ravoq(cv,x,-1690,74,140,chiroq=True)
    gumbaz(cv,0,-1870,720,620,GOLD,11)
    for x in(-480,480):gumbaz(cv,x,-1260,300,260,TILE,7)
    for x,h,top,sd in((-760,1500,TILE,0),(760,1500,TILE,1),(-440,1760,'#c8553d',1),(440,1760,'#c8553d',0)):burj(cv,x,-700,150,h,'#f0d8ae',top,sd)
    for x in(-330,330):
        P=poly([(x-70,-1200),(x+70,-1200),(x+70,-800),(x,-860),(x-70,-800)]);S(cv,P,NAVY_,12,16);quyosh_(cv,x,-1060,30)
    # mustahkam devor, burjlar, darvoza
    S(cv,poly([(-1800,-260),(-1800,-700),(1800,-700),(1800,-260)]),STONE,16,60)
    for r_,y in enumerate(range(-650,-270,72)):
        L(cv,[(-1795,y),(1795,y)],6,'#a8845c',.8)
        for x in range(-1760+(r_%2)*70,1780,140):L(cv,[(x,y),(x,y+66)],6,'#a8845c',.8)
    for x in range(-1780,1760,130):S(cv,poly([(x,-700),(x,-790),(x+36,-820),(x+72,-790),(x+72,-700)]),SAND,9,10)
    for i,x in enumerate(range(-1600,1700,330)):                   # devor ustidagi nayzakashlar
        if abs(x)<520:continue
        if i%3==1:kamonchi(cv,x,-690,.5,-24)
        else:askar(cv,x,-690,.5,SPEAR,82,QC[i%6],i)
    for x,h,top,sd in((-1800,760,'#c8553d',1),(-1180,620,TILE,0),(1180,620,TILE,1),(1800,760,'#c8553d',0)):burj(cv,x,-260,300,h,'#e8c99a',top,sd)
    burj(cv,-390,-260,250,700,SAND,TILE,0);burj(cv,390,-260,250,700,SAND,TILE,1)
    S(cv,poly([(-280,-260),(-280,-880),(280,-880),(280,-260)]),'#f7e8c6',16,40);S(cv,poly([(-310,-880),(310,-880),(310,-940),(-310,-940)]),TILE,12,10)
    for x in range(-260,270,104):S(cv,poly([(x-30,-940),(x+30,-940),(x+30,-1000),(x-30,-1000)]),SAND,8,8)
    quyosh_(cv,0,-800,52)
    ravoq(cv,0,-260,330,480,'#3a2018');S(cv,poly([(-150,-260),(-150,-520),(-30,-600),(-30,-260)]),'#7a4a24',11,20);S(cv,poly([(150,-260),(150,-520),(30,-600),(30,-260)]),'#7a4a24',11,20)
    for x in(-118,-70,70,118):[cv.drawPath(blob(ell(x,y,11,11)),fillp(GOLD)) for y in(-480,-400,-320)]
    for i in range(7):S(cv,poly([(-200-i*46,-260+i*46),(200+i*46,-260+i*46),(226+i*46,-214+i*46),(-226-i*46,-214+i*46)]),'#e0c8a0' if i%2 else '#c8ac86',8,8)
    for i in range(9):                                             # darvozaga kirayotgan xalq
        x=-90+(i*67)%190-i*14;y=-226+i*34;A(cv,['dehqon','qiz2','qabila','posbon2'][i%4] if False else ['qabila','qiz2'][i%2],x,y,.22+i*.012,al=(-40,120),ar=(60,110),turn=.1,gx=0,eyes='dot' if False else 'angry',mouth='M')
    for x in(-1500,-1380,-980,-860,860,980,1380,1500,-620,620):daraxt(cv,x,-230,1.0+(x%7)*.06)
