"""So'nggi saltanat: osmon, toshbaqa, shahar, qo'ng'iroq, maydon va buyumlar."""
import sys,os;sys.path.insert(0,os.environ.get('STICK') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'engine'))
from anim import *
L='#1a1020'
NC=['#ff5d5d','#ffb52e','#3fd0c9','#ff7ac0','#8be04e','#5aa8ff']
R=lambda x,y,w,h:poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
def glow(cv,x,y,r,c,a):cv.drawPath(blob(ell(x,y,r*2,r*2,n=24)),fillp('#ffffff',a,0,skia.BlendMode.kScreen,rad((x,y),r*2,[(c,1.),(c,.35),(c,0.)],[0,.35,1])))
def O(cv,p,c,w=9,sh=None):
    cv.drawPath(p,fillp(c,shader=sh));cv.drawPath(p,strokep(w))
def cloud(cv,x,y,s,c='#fff0dc',a=.95,sh='#e59a86'):
    q=union(*[blob(ell(x+u*s,y+v*s,r*s,r*s*.72)) for u,v,r in((0,0,90),(95,14,66),(-95,16,70),(38,-46,66),(-42,-38,58),(160,30,40),(-160,32,42))])
    cv.drawPath(q,fillp(sh,a));cv.save();cv.clipPath(q,True);cv.translate(-8*s,-20*s);cv.drawPath(q,fillp(c,a));cv.restore()
def sky(cv,y0=-400,y1=1900,warm=True):
    cv.drawPath(R(-900,y0-300,3100,y1-y0+900),fillp('#ffffff',shader=lin((0,y0),(0,y1),['#1d2a63','#4b4f9c','#b3679f','#f29a72','#ffd48a'],[0,.3,.55,.78,1])))
    g=np.random.default_rng(3)
    for i in range(110):x,y=g.uniform(-800,1900),g.uniform(y0,y0+(y1-y0)*.42);r=g.uniform(1.4,4);cv.drawPath(blob(ell(x,y,r,r)),fillp('#fff6d8',g.uniform(.3,.95)))
def rock(cv,x,y,s,sd):
    P=[(x-90*s,y),(x-40*s,y-22*s),(x+40*s,y-20*s),(x+92*s,y),(x+50*s,y+60*s),(x+8*s,y+120*s),(x-34*s,y+70*s)];cv.drawPath(blob(P,.6),fillp('#ffffff',shader=lin((x,y-20*s),(x,y+120*s),['#7f8f6a','#6b4f6e','#3d2c50'])));rough(cv,P+[P[0]],6,L,sd)
def dome(cv,x,y,w,h,c1,c2,sd,fin=True):
    D=[(x-w/2,y),(x-w*.56,y-h*.36),(x-w*.36,y-h*.74),(x,y-h),(x+w*.36,y-h*.74),(x+w*.56,y-h*.36),(x+w/2,y)];p=curve(D,True,.8);cv.drawPath(p,fillp('#ffffff',shader=lin((x-w/2,0),(x+w/2,0),[mix(c1,'#ffffff',.25),c1,c2])))
    for k in(-.5,0,.5):rough(cv,[(x+k*w*.8,y-4),(x+k*w*.7,y-h*.45),(x,y-h)],max(2.5,w*.02),c2,sd+int(k*4)+9,True,.8)
    rough(cv,D+[D[0]],max(5,w*.035),L,sd)
    if fin:rough(cv,[(x,y-h),(x,y-h*1.28)],max(4,w*.03),L,sd+1);cv.drawPath(blob(ell(x,y-h*1.22,w*.05,w*.05)),fillp('#ffcf4a'))
def house(cv,x,y,w,h,c,sd,roof=None,lit_=True):
    p=R(x-w/2,y-h,w,h);cv.drawPath(p,fillp('#ffffff',shader=lin((x-w/2,0),(x+w/2,0),[mix(c,'#ffffff',.25),c,mix(c,'#2a1840',.45)])));rough(cv,[(x-w/2,y),(x-w/2,y-h),(x+w/2,y-h),(x+w/2,y)],max(5,w*.035),L,sd)
    g=np.random.default_rng(sd);nx=max(1,int(w/62));ny=max(1,int(h/95))
    for i in range(nx):
        for j in range(ny):
            X=x-w/2+w*(i+.5)/nx;Y=y-h+h*(j+.55)/ny;ww=min(26,w/nx*.42);q=[(X-ww/2,Y+ww),(X-ww/2,Y-ww*.4),(X,Y-ww),(X+ww/2,Y-ww*.4),(X+ww/2,Y+ww)];on=g.random()<.75
            cv.drawPath(poly(q),fillp('#ffd66b' if on else '#3a2b55'));rough(cv,q+[q[0]],max(3,ww*.16),L,sd+i*7+j)
    if roof:dome(cv,x,y-h,w*.86,w*.8,roof,mix(roof,'#1a1040',.5),sd+50)
def city(cv,sd=0):
    """ustida markaz x=0, yer y=0; balandligi ~420"""
    for a in((-250,120,150,'#c98a6a','#2c8a96'),(-150,95,230,'#d9a27a','#c8553d'),(-60,150,190,'#c07a62','#3f6fae'),(70,110,300,'#e0b184','#2c8a96'),(170,130,180,'#c98a6a','#d9973a'),(268,100,120,'#d9a27a','#7a4fa0')):house(cv,a[0],0,a[1],a[2],a[3],int(a[0])+400+sd,a[4])
    for a in((-205,80,90,'#e8c69a',None),(-105,90,110,'#e2b58c','#d9973a'),(15,120,120,'#edcfa4','#c8553d'),(122,80,95,'#e8c69a',None),(222,84,80,'#e2b58c','#3f6fae')):house(cv,a[0],18,a[1],a[2],a[3],int(a[0])+700+sd,a[4])
    for x in(-310,-170,-20,95,190,320):cv.drawPath(blob(ell(x,8,34,30)),fillp('#5f8f52'));rough(cv,np.vstack([ell(x,8,34,30),ell(x,8,34,30)[:1]]),5,L,x+999,True)
_pic={}
def pic(k,fn):
    if k not in _pic:
        r=skia.PictureRecorder();fn(r.beginRecording(skia.Rect(-900,-900,900,900)));_pic[k]=r.finishRecordingAsPicture()
    return _pic[k]
TS1,TS2_='#7fa66a','#4f7a5e'
def turtle(cv,f):
    """toshbaqa markazi (0,0); chapga-o'ngga ~1000"""
    u=math.sin(f*.085)
    def flip(x,y,a,s,c,back=False):
        cv.save();cv.translate(x,y);cv.rotate(a);cv.scale(s,s);P=[(-40,-10),(40,-20),(78,90),(70,220),(24,330),(-22,300),(-46,170)];p=blob(P);O(cv,p,c,11);cv.save();cv.clipPath(p,True)
        for i,(a_,b) in enumerate(((0,60),(24,130),(-4,190),(20,250),(-16,120),(44,190))):cv.drawPath(blob(ell(a_,b,17,20)),fillp(mix(c,'#1d3b3a',.35)))
        cv.restore();cv.restore()
    flip(230,40,-38+u*16,.72,mix(TS2_,'#2a2050',.3));flip(-230,50,34+u*14,.66,mix(TS2_,'#2a2050',.3))
    P=[(330,10),(440,-46),(540,-60),(608,-10),(596,56),(520,88),(420,84),(320,90)];cv.save();cv.translate(0,u*6);O(cv,blob(P),TS1,11);cv.drawPath(curve([(528,2),(545,12),(566,8)],False),strokep(9));cv.drawPath(curve([(600,40),(566,50),(530,42)],False),strokep(7))
    for x,y in((430,20),(465,-14),(400,50),(470,48)):cv.drawPath(blob(ell(x,y,13,12)),fillp(mix(TS1,'#1d3b3a',.3)))
    cv.restore()
    O(cv,blob([(-330,40),(-420,66),(-470,110),(-400,104),(-320,96)]),TS1,10)
    cv.save();cv.translate(0,-150);cv.drawPicture(pic('city',city));cv.restore()
    B=[(-390,60),(-330,-60),(-200,-140),(0,-168),(200,-140),(330,-60),(390,60),(250,118),(0,138),(-250,118)];p=blob(B);O(cv,p,'#ffffff',12,lin((0,-170),(0,140),['#a7bf6c','#5e8a5a','#2f5560']));cv.save();cv.clipPath(p,True)
    for x in(-300,-150,0,150,300):
        for y,k in((-90,0),(20,75)):
            q=[(x+k-66,y),(x+k-34,y-58),(x+k+34,y-58),(x+k+66,y),(x+k+34,y+58),(x+k-34,y+58)];cv.drawPath(blob(q,.4),fillp('#d9c46a',.22));cv.drawPath(blob(q,.4),strokep(7,'#24443f'))
    cv.restore();cv.drawPath(curve([(-386,70),(-250,100),(0,118),(250,100),(386,70)],False),strokep(20));cv.drawPath(curve([(-380,68),(-250,98),(0,116),(250,98),(380,68)],False),strokep(10,'#d9b25a'))
    flip(180,96,-24-u*24,1.,TS1);flip(-210,96,22-u*20,.86,TS1)
def bell(cv,a,s=1.):
    """osilish nuqtasi (0,0)"""
    cv.save();cv.rotate(a);cv.scale(s,s);cv.save();cv.translate(0,330);cv.rotate(-a*.7);O(cv,blob(ell(0,40,34,38)),'#6b4320',9);cv.restore()
    P=[(-46,40),(-92,86),(-112,190),(-136,290),(-186,350),(0,378),(186,350),(136,290),(112,190),(92,86),(46,40)];p=blob(P,.8);O(cv,p,'#ffffff',12,lin((-180,0),(180,0),['#ffe08a','#e0a238','#a8641e','#6b3a18'],[0,.35,.75,1]));cv.save();cv.clipPath(p,True)
    for y in(120,300):cv.drawPath(curve([(-200,y),(0,y+24),(200,y)],False),strokep(20));cv.drawPath(curve([(-200,y),(0,y+24),(200,y)],False),strokep(9,'#ffe9a8'))
    for x in(-78,-26,26,78):cv.drawPath(blob([(x,176),(x+16,210),(x,246),(x-16,210)]),fillp('#7a4318'))
    cv.drawPath(curve([(-74,110),(-92,190),(-108,270)],False),strokep(13,'#fff6cf'));cv.restore();cv.drawPath(p,strokep(12));O(cv,blob(ell(0,18,34,34)),'#8a5426',10);cv.restore()
def tower(cv):
    sky(cv,-200,1700);cloud(cv,180,980,1.5);cloud(cv,860,1190,1.8,'#ffe6c8');cloud(cv,560,620,.8,a=.8)
    cv.save();cv.translate(540,1560);cv.scale(1.5,1.5);cv.drawPicture(pic('city',city));cv.restore()
    for x,w in((-700,900),(880,900)):
        cv.drawPath(R(x,-300,w,2600),fillp('#ffffff',shader=lin((x,0),(x+w,0),['#5b3a52','#a8705c','#7a4a55'])))
    for k in range(15):
        y=-200+k*150
        for x0,x1 in((-700,200),(880,1780)):rough(cv,[(x0,y),(x1,y)],7,L,k+x0);[rough(cv,[(x,y),(x,y+150)],6,L,int(x)+k) for x in np.arange(x0+(k%2)*70,x1,140)]
    A=[(200,2200),(200,640),(250,380),(390,250),(540,205),(690,250),(830,380),(880,640),(880,2200)];top=skia.Op(R(-300,-500,1700,1300),poly(np.array([(200,800),(200,640),(250,380),(390,250),(540,205),(690,250),(830,380),(880,640),(880,800)])),skia.kDifference_PathOp)
    cv.save();cv.clipPath(top,True);cv.drawPath(R(200,-500,680,1300),fillp('#ffffff',shader=lin((200,0),(880,0),['#a8705c','#c98a6a','#7a4a55'])));cv.restore();rough(cv,A,30,'#e0b25a',4,True);rough(cv,[(a+(12 if a<540 else -12),b) for a,b in A],8,L,5,True);rough(cv,[(a+(-16 if a<540 else 16),b-14) for a,b in A],8,L,6,True)
    rough(cv,[(210,480),(870,480)],56,'#5a3420',7);rough(cv,[(210,452),(870,452)],8,L,8);rough(cv,[(210,508),(870,508)],8,L,9)
    for x in(-20,90,960,1050):
        for y in(560,900,1240):cv.drawPath(blob([(x,y-46),(x+30,y),(x,y+46),(x-30,y)],.4),fillp('#2c8a96'));cv.drawPath(blob(ell(x,y,11,11)),fillp('#ffcf4a'));rough(cv,[(x,y-46),(x+30,y),(x,y+46),(x-30,y),(x,y-46)],6,L,x+y)
def plaza(cv):
    sky(cv,-300,1500);cloud(cv,-250,620,1.4);cloud(cv,560,360,1.1,a=.9);cloud(cv,1240,900,1.7);cloud(cv,420,1010,1.9,'#ffe6c8');rock(cv,720,560,.8,3);rock(cv,1560,470,1.1,4);rock(cv,-60,330,.7,5)
    glow(cv,900,1180,420,'#ffd48a',.5)
    for a in((-560,240,520,'#a8705c','#2c8a96'),(-300,170,700,'#c98a6a','#c8553d'),(-60,210,430,'#b87a66','#3f6fae'),(170,150,600,'#d09a72','#d9973a'),(1480,220,640,'#c98a6a','#2c8a96'),(1730,200,470,'#b87a66','#c8553d'),(960,120,360,'#a8705c','#7a4fa0'),(1090,150,250,'#c08066','#2c8a96')):house(cv,a[0],1330,a[1],a[2],a[3],int(a[0])+2000,a[4])
    for a in((-420,190,250,'#e2b58c','#d9973a'),(50,150,210,'#edcfa4',None),(1330,170,230,'#e8c69a','#7a4fa0'),(1620,150,200,'#edcfa4',None)):house(cv,a[0],1345,a[1],a[2],a[3],int(a[0])+3000,a[4])
    # panjara
    cv.drawPath(R(-900,1290,3100,60),fillp('#ffffff',shader=lin((0,1290),(0,1350),['#f0c98e','#a8705c'])));rough(cv,[(-900,1290),(2200,1290)],10,L,1)
    for x in range(-880,2200,74):
        q=[(x-13,1350),(x-20,1390),(x-9,1426),(x+9,1426),(x+20,1390),(x+13,1350)];cv.drawPath(blob(q,.7),fillp('#e0b184'));rough(cv,q+[q[0]],6,L,x+5000,True)
    # pol: yulduzli koshin
    cv.drawPath(R(-900,1426,3100,1100),fillp('#ffffff',shader=lin((0,1426),(0,2000),['#d49a74','#a86a66','#5b3a5c'])));rough(cv,[(-900,1426),(2200,1426)],13,L,2)
    ys=[1426,1466,1520,1592,1690,1820,1990]
    for i,(a,b) in enumerate(zip(ys[:-1],ys[1:])):
        rough(cv,[(-900,b),(2200,b)],6,L,40+i,a=.75);w=(b-a)*2.6;m=(a+b)/2
        for j,x in enumerate(np.arange(-900+(i%2)*w/2,2200,w)):
            c=['#2c8a96','#e0b25a','#c8553d'][(i+j)%3];h=(b-a)*.36;cv.drawPath(blob([(x+w/2,m-h),(x+w/2+w*.3,m),(x+w/2,m+h),(x+w/2-w*.3,m)],.3),fillp(c,.62));rough(cv,[(x,a),(x-(540-x)*.03,b)],5,L,int(x)+i*99,a=.6)
    for x in(-140,860,1560):   # chiroq ustunlari
        rough(cv,[(x,1440),(x,1110)],20,'#4a2f4e',x+77);rough(cv,[(x-34,1440),(x+34,1440)],18,'#4a2f4e',x+78);glow(cv,x,1080,110,'#ffc45a',.7);q=[(x-26,1112),(x-34,1062),(x,1030),(x+34,1062),(x+26,1112)];cv.drawPath(blob(q,.5),fillp('#fff0b0'));rough(cv,q+[q[0]],8,L,x+79)
def note(cv,x,y,s,c,rot=0,w=9):
    cv.save();cv.translate(x,y);cv.rotate(rot);cv.scale(s,s);p=union(blob(ell(-12,34,25,18,-18)),poly([(4,-52),(15,-52),(15,34),(4,34)]),blob([(4,-54),(38,-34),(46,2),(34,-6),(14,-22)]));cv.drawPath(p,strokep(w*2));cv.drawPath(p,fillp(c));cv.restore()
def jar(cv,x,y,s,c,rot=0,full=True):
    cv.save();cv.translate(x,y);cv.rotate(rot);cv.scale(s,s)
    if full:glow(cv,0,20,64,c,.75)
    p=blob([(-30,-52),(-34,-30),(-58,-4),(-60,58),(-40,82),(0,86),(40,82),(60,58),(58,-4),(34,-30),(30,-52)],.75);cv.drawPath(p,fillp('#d8f2ff',.34))
    if full:note(cv,0,24,.62,c,-8,7)
    cv.drawPath(p,strokep(9));cv.drawPath(curve([(-42,2),(-45,30),(-40,54)],False),strokep(8,'#ffffff',.9));q=blob([(-27,-50),(-30,-78),(30,-78),(27,-50)],.5);O(cv,q,'#b98450',8);cv.restore()
def shard(cv,x,y,s,rot,c='#c8ecff'):
    cv.save();cv.translate(x,y);cv.rotate(rot);cv.scale(s,s);O(cv,poly([(-20,14),(4,-26),(24,10)]),c,7);cv.restore()
def head_big(cv,f,op,mouth):
    """toshbaqa yuzi yirik planda; op 0..1 ko'z ochilishi; mouth: 0..1"""
    b=math.sin(f*.09)*5;cv.save();cv.translate(0,b)
    N=[(-300,2300),(-260,1500),(-120,1180),(200,1120),(700,1260),(900,1700),(960,2300)];O(cv,blob(N),'#ffffff',16,lin((0,1100),(0,2200),['#6f9a66','#3c6358']))
    for x,y,r in((40,1640,60),(-80,1500,46),(150,1780,54),(300,1700,40),(520,1800,58),(-60,1770,50),(680,1640,44)):cv.drawPath(blob(ell(x,y,r,r*.86)),fillp('#2f5650',.7))
    m=mouth*190
    J=[(190,1400),(330,1450+m),(620,1476+m),(900,1430+m*.8),(960,1370),(700,1360),(400,1360)]
    if mouth>.02:cv.drawPath(blob([(230,1370),(420,1420+m*.7),(700,1440+m*.7),(940,1370),(700,1330),(400,1330)]),fillp('#3a1420'));cv.drawPath(blob([(420,1420+m*.6),(560,1396+m*.5),(720,1424+m*.6),(570,1450+m*.8)]),fillp('#d0645e'))
    O(cv,skia.Op(blob(J),blob([(200,1340),(420,1378+m*.55),(700,1390+m*.55),(960,1330),(700,1250),(400,1250)]),skia.kDifference_PathOp),'#84ac6e',15)
    H_=[(110,1250),(130,960),(300,760),(560,690),(820,760),(990,960),(1030,1190),(980,1350),(760,1396),(470,1390),(220,1360)];p=blob(H_);O(cv,p,'#ffffff',17,lin((0,690),(0,1400),['#a9cb84','#86ad6c','#658f63']));cv.save();cv.clipPath(p,True)
    for x,y,r in((300,860,44),(420,790,34),(540,762,40),(690,790,36),(820,850,42),(250,1000,34),(920,1000,34)):cv.drawPath(blob(ell(x,y,r,r*.8)),fillp('#4f7a5e',.6))
    cv.restore();cv.drawPath(p,strokep(17))
    for x in(560,690):cv.drawPath(blob(ell(x,1196,13,19)),fillp(INK))
    for sx,x in((-1,370),(1,840)):
        ry=104*max(op,.02)
        if op>.05:
            e=blob(ell(x,1060,96,ry));cv.drawPath(e,fillp('#fff8e2'));cv.save();cv.clipPath(e,True);gx=math.sin(f*.12)*10 if op>=1 else 0;cv.drawPath(blob(ell(x+gx,1064,62,70)),fillp('#ffffff',shader=rad((x+gx,1064),70,['#ffe27a','#f0a52a','#a85a14'])));cv.drawPath(blob(ell(x+gx,1064,22,52)),fillp(INK));cv.drawPath(blob(ell(x+gx-22,1034,14,14)),fillp('#ffffff'));cv.restore();cv.drawPath(e,strokep(15))
        else:cv.drawPath(curve([(x-92,1056),(x-40,1096),(x+40,1096),(x+92,1056)],False),strokep(17))
        cv.drawPath(curve([(x-104,1000-40*op),(x,950-56*op),(x+104,1000-40*op)],False),strokep(13));cv.drawPath(curve([(x-80,1190),(x,1214),(x+76,1190)],False),strokep(9))
    cv.restore()
def skyset(cv):sky(cv,-200,1750);cloud(cv,120,520,1.1,a=.9);cloud(cv,930,330,1.,a=.85);cloud(cv,-40,1560,2.);cloud(cv,640,1700,2.3,'#ffe6c8');cloud(cv,1150,1500,1.6);rock(cv,170,820,.6,8);rock(cv,960,1330,.7,9)
def faceset(cv):
    sky(cv,-200,1750);cloud(cv,960,300,1.2);cloud(cv,1000,1500,1.6)
    P=[(-700,2200),(-600,900),(-300,640),(60,590),(420,700),(640,960),(700,2200)];cv.save();cv.translate(-20,650);cv.scale(1.15,1.15);cv.drawPicture(pic('city',city));cv.restore();cv.drawPath(blob(P),fillp('#ffffff',shader=lin((0,600),(0,1600),['#a7bf6c','#5e8a5a','#2f5560'])));rough(cv,P,16,L,3,True)
    for x,y in((-120,860),(120,800),(40,1010),(-60,1150)):q=[(x-100,y),(x-50,y-86),(x+50,y-86),(x+100,y),(x+50,y+86),(x-50,y+86)];cv.drawPath(blob(q,.4),fillp('#d9c46a',.22));rough(cv,q+[q[0]],9,'#24443f',x+y)
