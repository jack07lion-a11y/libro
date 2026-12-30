"""BORONO treyleri: 4-qism kadrlar: ulkan ochiq dunyo va jirkanchlar tarixi."""
from qon import *
from scipy.interpolate import CubicSpline,PchipInterpolator
class Cam3:
    """yer tekisligining haqiqiy perspektivasi: X chap-o'ng, Z uzoqlik"""
    def __init__(s,y0,H,F=900):s.y0,s.H,s.F=y0,H,F
    def __call__(s,X,Z):return 960+X/Z*s.F,s.y0+s.H/Z
def strip(cv,c,P,w,fill,ink=0,sd=0):
    """perspektivadagi yo'l yoki daryo"""
    P=np.array(P,float);T_=np.linspace(0,len(P)-1,len(P)*18);iz=1/P[:,1];zz=1/PchipInterpolator(range(len(P)),iz)(T_);Q=np.c_[CubicSpline(range(len(P)),P[:,0]*iz)(T_)*zz,zz]
    Lf=[c(x-w/2*(1+.25*math.sin(z*1.3)),z) for x,z in Q];Rt=[c(x+w/2,z) for x,z in Q];p=poly(Lf+Rt[::-1]);cv.drawPath(p,fill if isinstance(fill,skia.Paint) else fillp(fill))
    if ink:
        for L_ in(Lf,Rt):
            for a in range(0,len(L_)-6,6):rough(cv,L_[a:a+7],max(1.4,ink*3/Q[a][1]),INK2,sd+a,True)
    return Q
def peak(cv,x,y,w,h,c,snow,sd):
    g=np.random.default_rng(sd);L_=[(x-w/2,y),(x-w*.33,y-h*.36),(x-w*.22,y-h*.44),(x-w*.10,y-h*.82),(x,y-h)];Rr=[(x+w*.09,y-h*.78),(x+w*.17,y-h*.62),(x+w*.30,y-h*.34),(x+w/2,y)];p=poly(L_+Rr);cv.drawPath(p,fillp('#ffffff',shader=lin2((x-w/2,0),(x+w/2,0),[mix(c,'#fff0d0',.35),c,mix(c,'#1a1840',.45)])))
    M=[(x,y-h),(x+w*.03,y-h*.72),(x-w*.03,y-h*.5),(x+w*.05,y-h*.26),(x,y)];cv.drawPath(poly(M+Rr[::-1]),fillp('#1a1840',.26))
    if snow:cv.drawPath(poly([(x,y-h),(x-w*.10,y-h*.80),(x-w*.17,y-h*.60),(x-w*.10,y-h*.66),(x-w*.06,y-h*.54),(x,y-h*.66),(x+w*.05,y-h*.52),(x+w*.09,y-h*.64),(x+w*.17,y-h*.60),(x+w*.09,y-h*.79)]),fillp('#ffffff',.92))
    lw=max(1.8,w*.012);rough(cv,L_+Rr,lw*1.4,INK2,sd);rough(cv,M[1:],lw*.8,INK2,sd+1)
    for i in range(int(8+w*.03)):k=g.uniform(.12,.8);s_=g.choice((-1,1));a=x+s_*w*.42*(1-k)*g.uniform(.2,.9);b=y-h*k*.8;rough(cv,[(a,b),(a+s_*w*.03,b+h*.07),(a+s_*w*.05,b+h*.13)],lw*.6,INK2,i+sd,a=.6)
def tuft(cv,x,y,s,c,sd):    # uzoqdagi daraxt: arzon
    p=blob(ell(x,y-24*s,17*s,20*s));cv.drawPath(poly([(x,y),(x,y-14*s)],False),strokep(max(1,5*s),'#4a2f1c'));cv.drawPath(p,fillp(c));cv.drawPath(blob(ell(x-5*s,y-30*s,8*s,8*s)),fillp(mix(c,'#fff0a0',.35)));cv.drawPath(p,strokep(max(1.1,3.4*s),INK2))
def pine(cv,x,y,s,c,sd,snow=0):
    for k in(0,1,2):q=poly([(x-(20-k*5)*s,y-(6+k*16)*s),(x,y-(36+k*16)*s),(x+(20-k*5)*s,y-(6+k*16)*s)]);cv.drawPath(q,fillp(mix(c,'#ffffff',.55*snow if k else .25*snow)));cv.drawPath(q,strokep(max(1.1,3*s),INK2))
def town(cv,x,y,s,sd,n=9,walls=True,on=.4):
    if s<.55:cv.save();cv.translate(x,y);cv.scale(s/.55,s/.55);town(cv,0,0,.55,sd,n,walls,on);cv.restore();return
    g=np.random.default_rng(sd);B=sorted([(g.uniform(-190,190),g.uniform(-34,24)) for _ in range(n)],key=lambda q:q[1])
    for i,(a,b) in enumerate(B):h=g.uniform(50,120);house(cv,x+a*s,y+b*s,g.uniform(50,84)*s,h*s,['#f0d8ae','#e8c79a','#f3dcb0'][i%3],sd+i,[None,'#2c9a98','#c8553d',GOLD][i%4],on)
    if walls:
        cv.drawPath(R(x-235*s,y+8*s,470*s,44*s),fillp('#d8b88a'));rough(cv,[(x-235*s,y+52*s),(x-235*s,y+8*s),(x+235*s,y+8*s),(x+235*s,y+52*s)],max(1.5,7*s),INK2,sd)
        for a in range(-4,5):O(cv,R(x+(a*54-10)*s,y-6*s,22*s,16*s),'#e8cc9a',max(1,4*s))
BIO=dict(yashil=dict(sky=['#4a8ac0','#c8dce0','#ffe8b8'],g=('#c8d08a','#5f8a40'),f=['#d8c468','#8ab050','#b8c860','#a87a40','#6f9a48'],m='#8a98b8',haze='#e8ead8',tr='#5f9447'),
 qor=dict(sky=['#5a7ab0','#c0d0e4','#fbeee0'],g=('#eef4fa','#a8c0dc'),f=['#dfeaf4','#ffffff','#cddcec','#e8f0f8','#d4e2f0'],m='#8a9cc4',haze='#eef2fa',tr='#3f6a68'),
 sahro=dict(sky=['#4a90b8','#ffd8a0','#ffc070'],g=('#f4cc80','#c8803c'),f=['#f8d890','#e8b060','#dca050','#f0c070','#d89048'],m='#c08a6a',haze='#ffe0b0',tr='#7a9a48'),
 port=dict(sky=['#3f86b8','#bfe0e4','#fff0c8'],g=('#c8d490','#6a9048'),f=['#d8c468','#8ab050','#b8c860','#c89a50','#6f9a48'],m='#8aa0b8',haze='#e4f0ec',tr='#4f8f50'))
def olam(cv,b,sd=1,y0=330,H=760,part='all',forest=170):
    """ochiq dunyo: tog'lar, dalalar, daryo, yo'l, o'rmon, shahar va qishloqlar, karvon"""
    q=BIO[b];g=np.random.default_rng(sd);c=Cam3(y0,H)
    if part in('all','sky'):
        grad(cv,q['sky'],-60,y0+30);glow(cv,1380,190,420,'#fff4d0',.8);[cloud(cv,g.uniform(-60,1980),g.uniform(-20,220),g.uniform(.5,1.7),'#ffffff','#d8c8d0',.92) for _ in range(9)]
        for k,(n,h) in enumerate(((13,120),(10,190),(8,270))):
            for i in range(n):x=-160+i*2240/(n-1)+g.uniform(-50,50);peak(cv,x,y0+20+k*8,h*g.uniform(1.5,2.3),h*g.uniform(.6,1.15),mix(q['m'],q['haze'],.62-.24*k),b!='sahro',int(g.integers(9999)))
            mist(cv,y0-90+k*20,150,q['haze'],.5)
    if part=='sky':return
    cv.drawPath(R(-400,y0+12,2800,1500),fillp('#ffffff',shader=lin2((0,y0),(0,1080),q['g'])))
    for i in sorted(range(110),key=lambda i:-(1.1+22*((i*.618)%1)**1.7)):      # dalalar
        Z=1.1+22*((i*.618)%1)**1.7;X=g.uniform(-1.25,1.25)*Z;w=g.uniform(.10,.24)*Z**.7;d=g.uniform(.10,.22)*Z;a=g.uniform(-.25,.25)*w;C=q['f'][i%5];C=mix(C,q['haze'],min(.6,Z*.035));P=[c(X-w,Z),c(X+w,Z),c(X+w+a,Z+d),c(X-w+a,Z+d)];cv.drawPath(poly(P),fillp(C));rough(cv,P+[P[0]],max(1.2,5/Z),mix(C,'#2a1a20',.6),i)
        for k in range(1,6):e=k/6;p0=c(X-w+2*w*e,Z);p1=c(X-w+a+2*w*e,Z+d);cv.drawPath(poly([p0,p1],False),strokep(max(.8,3/Z),mix(C,'#2a1a20',.4),.7))
    for i in range(420):Z=1.02+6*g.random()**2;x,y=c(g.uniform(-1.2,1.2)*Z,Z);w=26/Z;rough(cv,[(x,y),(x+w*.4,y-w*.6)],max(1,4/Z),mix(q['g'][1],'#000000',.35),i,a=.7)
    riv=[(.6,.9),(.1,1.5),(.9,2.4),(-.5,4),(1.6,7),(-1.,12),(2.,22)];W_=.34
    if b=='port':
        cv.drawPath(poly([c(.35,.8),c(.5,1.6),c(1.,3),c(1.2,6),c(6,24),(2500,y0+16),(2500,1500)]),fillp('#ffffff',shader=lin2((0,y0),(0,1080),['#a8dce0','#2f8a9a','#1f5a80'])));[rough(cv,[(x,y),(x+w,y-w*.12),(x+2*w,y)],max(1.4,w*.08),'#e0f8f4',i,True,.7) for i,(x,y,w) in enumerate([(c(X*Z,Z)+(50/Z,)) for X,Z in zip(g.uniform(.7,1.4,130),1+14*g.random(130)**2)])]
        rough(cv,[c(.35,.8),c(.5,1.6),c(1.,3),c(1.2,6),c(6,24)],8,INK2,1,True)
    elif b!='sahro':strip(cv,c,riv,W_,fillp('#ffffff',shader=lin2((0,y0),(0,1080),['#c8ecf0','#4aa0b8','#2a7aa0'])),7,3)
    RD=strip(cv,c,[(-.9,.9),(-.5,1.5),(-1.1,2.6),(.3,4.6),(-.6,8),(.4,14)],.11,mix('#e8cc98',q['haze'],.2),4,9)
    IT=[]
    for i in range(forest):
        k=i%7;cx,cz=[(-1.0,1.8),(1.05,1.9),(-1.2,3.6),(.7,4.4),(1.8,6.5),(-2.4,8),(2.2,12)][k];IT.append((cz*g.uniform(.85,1.2),cx+g.normal(0,.13)*cz,'t'))
    IT+=[(2.7,-.62,'v'),(3.4,1.35,'v'),(6.2,-2.6,'v'),(7.5,2.4,'v'),(11,-4.4,'v'),(13,3.8,'v'),(5.2,.15,'C')]
    if b in('qor','sahro'):IT+=[(z,x,'m') for z,x in((3.2,-2.0),(4.2,2.4),(8.,-4.6),(9.,5.))]
    if b=='port':IT=[u for u in IT if u[1]<.28*u[0] or u[2]=='C']+[(z,x,'s') for z,x in((2.9,1.75),(2.2,1.75),(3.6,1.9),(4.4,3.0),(6,3.2),(9,4.9))]
    for i,(Z,X,k) in enumerate(sorted(IT,key=lambda u:-u[0])):
        x,y=c(X,Z);s=1/Z
        if not -500<x<2400:continue
        if k=='t':(pine if b=='qor' or i%4==0 else tuft)(cv,x,y,s*3.4*g.uniform(.8,1.25),mix(q['tr'],q['haze'],min(.5,Z*.05)) if b!='sahro' or i%3 else '#a89a58',i,*((1,) if b=='qor' else ()))
        elif k=='v':town(cv,x,y,s*1.5,i,8,True)
        elif k=='C':adlan(cv,x,y,s*1.55*(1 if b=='yashil' else .8),.4)
        elif k=='m':peak(cv,x,y,900*s,720*s,mix(q['m'],q['g'][1],.25),b=='qor',i+40)
        elif k=='s':ship(cv,x,y,s*.62,sail='#fff0d0',hull='#8a5a34',det=False,flip=-1 if i%2 else 1)
    for i in range(9)[::-1]:X,Z=RD[np.argmin(abs(RD[:,1]-(1.12+i*.085)))];x,y=c(X,Z);horse(cv,x,y,.155/Z,['#8a5230','#c8a070','#4a3024'][i%3],i%2,None,QC[i%7])     # karvon
    for _ in range(10):bird(cv,g.uniform(100,1800),g.uniform(60,y0),g.uniform(.3,.8))
def chavandoz(cv,x,y,s,who='kamonchi',flip=1):
    cv.save();cv.translate(x,y);cv.scale(flip,1);horse(cv,0,0,s,'#7a4226',0,lambda q:A(q,who,-20,-200,.98,al=(-60,60),ar=(120,20),hR='fist',fr=2,turn=.6,gx=1));cv.restore()
def cliff(P):
    def d(cv):
        p=poly(P);cv.drawPath(p,fillp('#000000'))
    return d
# ================================================================= DUNYO
@shot(7.5,'II. DUNYO',"Yosh dunyo","QUSH PARVOZI: bulut ostidan uchib chiqamiz, ufqqacha dunyo ochiladi. Hamma ko'ringan joyga borsa bo'ladi.","Kattalik. Tomoshabin «men bu yerda yashagim keladi» deydi.","Shamol, uzoq qushlar, bitta past tor cholg'u.",.6)
def f():return [Y(lambda c:olam(c,'yashil',3,part='sky'),(0,-30,1.02),(0,10,1.03)),Y(lambda c:olam(c,'yashil',3,part='land'),(0,10,1.02),(0,40,1.12)),Y(lambda c:[cloud(c,x,y,s,'#ffffff','#e0d0d8',.95) for x,y,s in((-60,900,3.4),(1960,960,3.8),(1000,1330,4))],(0,-60,1.),(0,460,1.7),blur=12)],lambda cv,t:(ray(cv,1380,190,'#fff0c0',.05,[i*30+t*2 for i in range(12)]),flash(cv,1-t/.9,'#050308'))
def _o(b,sd,nm,cam,his,tov,P,rx,ry,s,key=.6,fl=1,sec=2.):
    @shot(sec,'II. DUNYO',nm,cam,his,tov,key)
    def f():return [Y(lambda c:olam(c,b,sd,part='sky'),(-10,0,1.02),(10,0,1.02)),Y(lambda c:olam(c,b,sd,part='land'),(-16,0,1.02),(16,0,1.05)),Y(lambda c:(sil(c,lambda q:(cliff(P)(q),chavandoz(q,rx,ry,s,flip=fl)),'#1a1422','#ffe0a0',(5,-6))),(-60,0,1.),(60,0,1.06))]
_o('qor',5,"Qorli cho'qqilar","KENG: mitti chavandoz qoya labida. Pastda muz daryo va shaharlar.","Yolg'izlik va erkinlik.","Sovuq shamol.",[(-400,820),(260,800),(520,830),(700,900),(760,1010),(900,1500),(-400,1500)],420,815,.3)
_o('sahro',9,"Oltin sahro","KENG: xuddi shu chavandoz, boshqa o'lka. Karvon yo'li ufqqa ketadi.","Yo'l uzoq. Dunyo juda katta.","Tuyoq, qum shivirlashi.",[(2400,790),(1700,800),(1420,840),(1260,930),(1160,1080),(1100,1500),(2400,1500)],1580,808,.3,fl=-1)
_o('port',7,"Port o'lkasi","KENG: dengiz, savdo kemalari, qirg'oq bo'ylab shaharlar.","Boylik va tinchlik.","Chaykalar, to'lqin.",[(-400,850),(200,830),(420,860),(560,960),(620,1500),(-400,1500)],260,838,.3)
# ================================================================= JIRKANCHLAR TARIXI
@shot(6.6,'III. BEGONALAR',"Osmon yorildi","JUDA KENG: osmonni yuzlab kema qoplaydi. Pastda qirg'oqda nuqtadek odamlar va gulxanlar.","Ular jang qilgani kelmagan. Ular shunchaki hamma narsani olgani kelgan.","Past, tanani titratadigan gumburlash. Momaqaldiroq.",.5)
def f():
    def sky(cv):
        grad(cv,['#0a0a1c','#2a2440','#7a3a3a','#ffa050'],-60,760);glow(cv,960,60,760,'#ffb060',.55);g=np.random.default_rng(5);[cloud(cv,g.uniform(-100,2000),g.uniform(-60,330),g.uniform(1.4,3),'#3a3048','#1a1428',.9) for _ in range(16)];cv.drawPath(blob([(520,-200),(760,60),(960,130),(1180,50),(1420,-200)],.8),fillp('#ffe6b0',.85,30))
    def sh(n,a,b,sd,dk):
        def d(cv):
            g=np.random.default_rng(sd)
            for i in range(n):s=g.uniform(a,b);x=g.uniform(-80,2000);y=80+g.uniform(0,1)*(520-300*(s/.6))+60*s;tint(cv,lambda c:ufo(c,x,y,s,g.uniform(-8,8),.5*(i%3==0),False,i%2==0),'#3a1c28',dk)
        return d
    def land(cv):
        c=Cam3(640,420);cv.drawPath(R(-400,650,2800,900),fillp('#ffffff',shader=lin2((0,650),(0,1080),['#6a4a4a','#1a1220'])));strip(cv,c,[(.9,.9),(.4,1.5),(1.6,3),(0,7),(3,20)],.6,fillp('#ffffff',shader=lin2((0,650),(0,1080),['#ff9a5a','#3a3a68'])),6,2);g=np.random.default_rng(8)
        for i,(Z,X) in enumerate(sorted([(1.3+9*g.random()**1.6,g.uniform(-1.05,.12)) for _ in range(46)],reverse=True)):x,y=c(X*Z,Z);s=1.1/Z;O(cv,poly([(x-70*s,y),(x-6*s,y-130*s),(x+6*s,y-130*s),(x+70*s,y)]),mix('#7a5038','#3a2430',min(1,Z/12)),max(1.4,7*s));i%3==0 and (glow(cv,x+100*s,y-10*s,90*s,'#ff9a4a',.7),flame(cv,x+100*s,y,.22*s,i));sil(cv,lambda q:A(q,'qabila',x-110*s,y+10*s,.19*s,al=(-60,-160),ar=(60,-160),hl='open',hR='open'),'#120a14')
    def fx(cv,t):
        for x,y,w in((420,330,90),(1130,280,120),(1610,360,80)):k=.5+.5*math.sin(t*3+x);cv.drawPath(poly([(x-14,y),(x+14,y),(x+w*1.5,820),(x-w*1.5,820)]),fillp('#b8ff9a',.16+.10*k,10,skia.BlendMode.kScreen))
        for t0,x in((.8,300),(2.6,1500),(4.0,760)):
            if 0<t-t0<.16:
                g=np.random.default_rng(int(x));P=[(x,-20)]
                for _ in range(9):P.append((P[-1][0]+g.uniform(-60,60),P[-1][1]+62))
                cv.drawPath(poly(P,False),strokep(15,'#c8d8ff',.5));cv.drawPath(poly(P,False),strokep(6,'#ffffff'));flash(cv,.25,'#c8d8ff')
        parts(cv,t,50,'#ffb060',4,-.4,(2,6),60)
    return [Y(sky,(0,-20,1.02),(0,0,1.05)),Y(sh(120,.05,.12,1,.55),(0,-130,1.),(0,20,1.02)),Y(sh(26,.18,.34,2,.4),(0,-240,1.),(0,20,1.05)),Y(land,(0,30,1.),(0,0,1.03)),Y(sh(4,.62,.9,4,.6),(0,-420,1.),(0,-30,1.1),blur=4)],fx,((0,5,.1),)
def wreck(cv,x,y,s,r=14):tint(cv,lambda c:ufo(c,x,y,s,r,0,True,True),'#2a2030',.35)
@shot(5.2,'III. BEGONALAR',"Qabila qabilaga","OLOMON ICHIDA: qizil va ko'k qabilalar bir-birini chopadi. Ortda o'z kemalari yonmoqda.","Beaql kuch. O'ldirishga odam qolmagach, o'zini yeydi. Kulgili va dahshatli.","Bo'kirish, temir, portlash.",.62)
def f():
    th=2.2
    def bg(cv):
        grad(cv,['#0e0a18','#3a1a30','#a83a2a','#ff8a3a'],-60,760);[smoke(cv,x,560,1.9,'#120a14') for x in(300,1080,1700)];wreck(cv,360,560,1.0,-14);wreck(cv,1560,520,1.25,16);fires(cv,((300,560,1.),(1480,500,1.3),(1720,560,.8)));cv.drawPath(R(-400,690,2800,900),fillp('#3a1a20'));g=np.random.default_rng(3)
        for row in range(5):
            for i in range(22-row*3):
                n=22-row*3;x=-60+i*2040/n+g.uniform(-22,22);y=720+row*34;j=i%2;s=.17+.055*row;A(cv,'jir3' if j else 'jir',x,y,s,al=(-110,g.uniform(-150,40)),ar=(120,g.uniform(-170,20)),hR='grip',pr=rotp((CLUB,SABER)[i%3>0],g.uniform(-60,60)),mouth='A',turn=-.5 if j else .5,lean=g.uniform(-9,9),dark=.45-.06*row,light=('#ff8a3a',1 if i%2 else -1,.3))
    def fx(cv,t):
        u=slow(t,th,.07,.6,.9);hit=u>=0;r=1-math.exp(-max(u,0)*7);k=smooth((t-th+.16)/.2);y=715;ent=1170+30*r;tx=900+max(0,k)*560
        def sc(c):
            spearline(c,(420,y+20),(tx,y),16,(tx-ent) if hit else None,JIR);draw(fig(c,'jir3',1290+40*r,1030,1.25,al=L2((-140,20),(-165,-90),r),ar=L2((150,-120),(165,-60),r),hl='open',hR='grip',pr=rotp(CLUB,30),mouth='A',eyes='tiny' if hit else 'dot',turn=-.4,gx=-1,lean=.02+.22*r,hr=10*r))
            if hit:gash(c,ent+12,y,24,38,0,JIR);c.save();c.clipPath(half((ent+16,y),(-1,0)),True);spearline(c,(420,y+20),(tx,y),16);c.restore()
            A(c,'jir',520+70*k,1030,1.25,al=(20,70),ar=(200,62),hl='grip',hR='grip',fl=2,fr=2,mouth='GRIN',turn=.6,gx=1,lean=5+8*k)
        lit_(cv,sc,900,1030,1700,FLX,.05)
        if hit:blood(cv,u,[jet((1450+40*r,y),-20,980,0,1.5,150,10,15,2.4,1),jet((ent,y),198,480,.02,1.1,70,18,11,2.4,2)],1030,JIR,[(1300,260,.55)],[(ent+4,y+34,170,.1,18),(ent+26,y+28,110,.3,14)])
        parts(cv,t,60,'#ff9a3a',4,1.,(2,8),130)
    FLX=('#ff9a4a',1,.32)
    return [Y(bg,(0,0,1.02),(-30,0,1.07),blur=3),Y(lambda c:ground(c,880,'#4a2024','#160a10',5,True))],fx,((th,18,6),)
@shot(5.4,'III. BEGONALAR',"Oxirgi olim","O'RTA, PASTDAN: olim yolg'iz chirog'ini qo'llari bilan to'sadi. Ustiga gurzi soyasi tushadi. Chiroq o'chadi.","Dushmanga ham rahming keladi. Aql qanday o'ldirilishini ko'ramiz.","Asbobning mayin kuyi. Zarba. Kuy uziladi.",.5)
def f():
    def bg(cv):
        grad(cv,['#0a141c','#14303a','#0a1418'],0,1000);[O(cv,R(x,120,150,760),'#24404a',10) for x in(60,300,1480,1720)]
        for x in(60,300,1480,1720):
            for j in range(5):O(cv,R(x+22,160+j*138,106,86),'#0e2028',7);[rough(cv,[(x+34,190+j*138+k*16),(x+34+(j*37+k*29+x)%70,190+j*138+k*16)],5,'#7affc0' if (j+k)%3 else '#ffd060',k) for k in range(3)]
        for i in range(9):cv.drawPath(curve([(200+i*190,-100),(260+i*180,180+(i*53)%120),(330+i*170,-100)],False),strokep(16,'#0a1216'))
    def ob(cv):
        ground(cv,870,'#1f3a40','#08121a',4,False);O(cv,poly([(660,820),(1260,820),(1320,1130),(600,1130)]),'#3a5a64',14);[O(cv,blob(ell(720+i*96,900,20,20)),['#7affc0','#ffd060','#ff6a5a'][i%3],8) for i in range(6)];[rough(cv,[(660+i*70,960),(690+i*70,1080)],6,'#1a3038',i) for i in range(9)]
    ol=lambda **k:(lambda c:A(c,'jolim',960,960,1.05,al=(-90,110),ar=(90,110),hl='open',hR='open',light=('#9affd0',1,.12),**k))
    def shd(cv):sil(cv,lambda c:A(c,'jir2',1180,1240,1.9,al=(-150,60),ar=(150,-230),hR='grip',pr=rotp(CLUB,-24)),'#02060a')
    def fx(cv,t):
        on=t<3.6
        if on:
            k=.8+.2*math.sin(t*5);glow(cv,960,820,300*k,'#7affc0',.7);O(cv,blob(ell(960,812,46,46)),'#eafff4',9)
            for r_,a in((92,t*50),(128,-t*36)):cv.save();cv.translate(960,812);cv.rotate(a);cv.scale(1,.42);cv.drawPath(blob(ell(0,0,r_,r_,n=24)),strokep(8,'#b8ffe0'));cv.drawPath(blob(ell(r_,0,13,22)),fillp('#ffd060'));cv.restore()
        else:
            u=t-3.6;cv.drawPaint(fillp('#020408',min(.93,.6+u)));g=np.random.default_rng(2)
            for i in range(50):a=g.uniform(-3.1,0);v=g.uniform(200,900);x,y=960+math.cos(a)*v*u,812+math.sin(a)*v*u+800*u*u;cv.drawPath(poly([(x,y),(x+14,y+9),(x+3,y+17)]),fillp('#b8ffe0',max(0,1-u*.8)))
            flash(cv,.9-u*8,'#d8fff0')
    return [Y(bg,(0,0,1.),(0,0,1.08),blur=5),Y(ol(mouth='SMILE',eyes='dot',pitch=.4,gy=.8),(0,20,1.),(0,0,1.1),op=lambda t:1. if t<2.2 else 0.),Y(ol(mouth='O',eyes='tiny',pitch=-.6,gy=-1,gx=.6),(0,20,1.),(0,0,1.1),op=lambda t:1. if t>=2.2 else 0.),Y(ob,(0,20,1.),(0,0,1.1)),Y(shd,(300,-60,1.),(80,-20,1.06),blur=7,op=lambda t:.9*smooth((t-1.4)/.8))],fx,((3.6,36,4),)
@shot(4.6,'III. BEGONALAR',"Tosh va tayoq","QO'ZG'ALMAS: ulkan yulduz kemasini o't bosgan. Oldida jirkanch uning bo'lagini qalqon qilib, tayoqqa tosh bog'layapti.","Yulduzlarni kezgan xalq o'chirish tugmasini ham unutdi. Achchiq hazil.","Shamol, tosh tiqillashi.",.55)
def f():
    def bg(cv):grad(cv,['#5a6a7a','#b8a898','#e8c8a0'],0,700);[peak(cv,x,640,w,h,'#7a7a88',False,x) for x,w,h in((200,600,260),(760,520,200),(1500,700,300))];mist(cv,470,260,'#e8d8c0',.7)
    def mid(cv):
        ufo(cv,1130,560,2.1,12,0,True,True);g=np.random.default_rng(4)
        for i in range(34):x=g.uniform(640,1640);y=420+abs(x-1130)*.22+g.uniform(0,150);rough(cv,[(x,y),(x+g.uniform(-20,20),y+60),(x+g.uniform(-30,30),y+g.uniform(100,190))],8,['#4a6a3a','#6a8a48','#3a5a34'][i%3],i,True)
        ground(cv,770,'#8a8a58','#3a3a2c',5,True);grass(cv,790,1060,'#4a5a30',160,3);[tree(cv,x,800,s,'#6a8a48',int(x)) for x,s in((120,.7),(1790,.9))]
    def j(cv):
        A(cv,'jir',560,1010,1.05,al=(30,96),ar=(60,60),hl='grip',hR='grip',fl=2,fr=2,mouth='M',eyes='dot',turn=.2,pitch=.5,gy=1);stick(cv,(500,1000),(760,690),22,'#7a5232');O(cv,blob([(720,700),(740,640),(800,620),(836,660),(810,720),(750,736)],.7),'#9a94a0',12);[rough(cv,[(728,716-i*13),(800,694-i*13)],7,'#c8a070',i) for i in range(4)]
        A(cv,'jir2',1230,1000,.95,al=(-150,-40),ar=(60,60),hl='grip',hR='fist',turn=-.5,gx=-1,mouth='A',eyes='dot');O(cv,blob([(980,560),(1120,580),(1140,760),(1060,850),(960,790),(940,650)],.6),'#6b7086',14);[cv.drawPath(blob(ell(1040,y,15,13)),fillp('#33344a')) for y in(640,700,760)]
    return [Y(bg),Y(mid,(0,0,1.),(0,0,1.03)),Y(j,(0,0,1.),(0,0,1.05))],lambda cv,t:parts(cv,t,40,'#fff0c8',5,.2,(2,6),60)
@shot(6.6,'III. BEGONALAR',"Zug'um","PASTDAN YUQORIGA: qulagan kema ustida bittasi turibdi. Atrofida qabila boshliqlari birin-ketin tiz cho'kadi.","Tartibsizlikdan ko'ra qo'rqinchliroq narsa bor: tartibga tushgan yovuzlik.","Yomg'ir. Bitta zarba, bitta tiz. Yana biri. Yana biri.",.68)
def f():
    def sky(cv):grad(cv,['#0a0c18','#1f2a40','#4a5a6a','#a8b0a0'],-60,760);g=np.random.default_rng(5);[cloud(cv,g.uniform(-100,2000),g.uniform(-60,260),g.uniform(1.5,3),'#2a3448','#121828',.95) for _ in range(12)];glow(cv,960,330,420,'#d8ffd0',.5)
    def hill(cv):cv.drawPath(blob([(-400,980),(300,900),(700,800),(960,770),(1220,800),(1620,900),(2400,980),(2400,1500),(-400,1500)],.8),fillp('#141620'));ufo(cv,960,760,1.55,-6,0,True)
    def zg(cv):A(cv,'jbosh',960,672,.82,al=(-150,-170),ar=(170,40),hl='fist',hR='grip',pr=rotp(HAMMER,150),mouth='A',eyes='angry',light=('#d8ffd0',1,.34),dark=.12)
    KN=[(300,1000,.74,'jir'),(620,1040,.78,'jir3'),(1330,1040,.78,'jir2'),(1650,1000,.74,'jir3'),(60,1060,.86,'jir2'),(1880,1060,.86,'jir')]
    def kn(i,dn):
        x,y,s,w=KN[i];return lambda c:(c.save(),c.clipPath(R(-400,-400,2800,1400+400)),A(c,w,x,y+(96 if dn else 0)*s,s,al=(-20,150) if dn else (-90,120),ar=(20,150) if dn else (110,-60),hl='flat' if dn else 'fist',hR='fist' if dn else 'grip',pr=None if dn else rotp(CLUB,10),eyes='shut' if dn else 'dot',mouth='M',pitch=1. if dn else -.4,hy=60 if dn else 0,turn=(.4 if x<960 else -.4),dark=.42,light=('#c8e8d0',1 if x<960 else -1,.3)),c.restore())
    def army(cv):
        g=np.random.default_rng(3)
        for row in range(4):
            for i in range(26-row*4):x=-60+i*2040/(26-row*4)+g.uniform(-14,14);y=880+row*26+abs(x-960)*.05;sil(cv,lambda c:A(c,('jir','jir2','jir3')[i%3],x,y,.20+.04*row),'#0c0e16','#7a9a90',(2,-3))
    T0=[1.2,1.8,2.4,3.0,3.5,3.9];L=[Y(sky,(0,-30,1.02),(0,0,1.04)),Y(hill,(0,40,1.),(0,0,1.04)),Y(zg,(0,40,1.),(0,0,1.07)),Y(army,(0,40,1.),(0,0,1.05))]
    for i in range(6):L+=[Y(kn(i,0),(0,40,1.),(0,0,1.1),op=lambda t,a=T0[i]:1. if t<a else 0.),Y(kn(i,1),(0,40,1.),(0,0,1.1),op=lambda t,a=T0[i]:1. if t>=a else 0.)]
    def fx(cv,t):
        g=np.random.default_rng(1)
        for i in range(170):x=g.uniform(-100,2000);y=(g.uniform(0,1300)+t*1700)%1300-100;cv.drawPath(poly([(x,y),(x-12,y+46)],False),strokep(3,'#c8d8e8',.4))
    return L,fx,tuple((a,6,9) for a in T0)
@shot(6.,'III. BEGONALAR',"Yuz yil","JUDA KENG, KAMERA CHAPDAN O'NGGA: o'choqlar, minoralar, qurilayotgan yuzlab kema. Har qatlamda mitti ishchilar.","Ko'lam bosadi. Ular endi to'da emas, davlat.","Minglab bolg'a bir ritmda.",.6)
def f():
    def sky(cv):grad(cv,['#0a0810','#2a1420','#8a2e20','#ff8a3a'],-60,600);[smoke(cv,x,430,2.2,'#120c14',.8) for x in(160,620,1130,1720)]
    def far(cv):
        g=np.random.default_rng(7);[spire(cv,x,560,g.uniform(60,130),g.uniform(160,380),i,mix('#2a1a26','#7a3a2a',.35)) for i,x in enumerate(range(-100,2100,105))];mist(cv,400,240,'#ff8a4a',.4)
    c=Cam3(520,560)
    def yard(cv):
        cv.drawPath(R(-400,535,2800,1100),fillp('#ffffff',shader=lin2((0,535),(0,1080),['#8a3e28','#1c0e14'])));g=np.random.default_rng(9);strip(cv,c,[(1.0,.9),(.7,2),(1.5,4),(1.,9),(3,20)],.8,fillp('#ffffff',shader=lin2((0,540),(0,1080),['#ff9a5a','#2a2a4a'])),6,2);IT=[]
        for Z in(9,7,5.4,4.2,3.2,2.4):
            for X in np.arange(-1.15,1.2,.21 if Z>4 else .34):IT.append((Z*g.uniform(.95,1.05),X*Z,g.integers(4)))
        for i,(Z,X,k) in enumerate(sorted(IT,key=lambda u:-u[0])):
            x,y=c(X,Z);s=1/Z
            if k<2:
                ship(cv,x,y,s*.9,det=False,sail='#7a2430') if k==0 else (O(cv,blob([(x-250*s,y-90*s),(x-170*s,y+40*s),(x+170*s,y+40*s),(x+280*s,y-120*s),(x+170*s,y-60*s),(x-190*s,y-60*s)],.6),'#5a3428',max(1.4,9*s)),[rough(cv,[(x+a*s,y+30*s),(x+a*1.1*s,y-170*s)],max(1.4,12*s),'#3a2018',i) for a in range(-200,240,70)])
                [rough(cv,q,max(1.3,9*s),'#2a1614',i) for q in([(x-300*s,y+60*s),(x-300*s,y-330*s)],[(x-340*s,y-320*s),(x+120*s,y-350*s)],[(x+90*s,y-346*s),(x+90*s,y-210*s)])]
            elif k==2:O(cv,poly([(x-120*s,y),(x-90*s,y-230*s),(x-50*s,y-250*s),(x-46*s,y-380*s),(x+46*s,y-380*s),(x+50*s,y-250*s),(x+90*s,y-230*s),(x+120*s,y)]),'#3a2228',max(1.4,9*s));O(cv,blob([(x-54*s,y),(x-50*s,y-80*s),(x,y-120*s),(x+50*s,y-80*s),(x+54*s,y)],.7),'#ffb040',max(1.2,7*s));glow(cv,x,y-50*s,190*s,'#ff8a2a',.6);glow(cv,x,y-390*s,120*s,'#ff6a2a',.5)
            else:town_j(cv,x,y,s,i)
            for q in range(5):a=x+g.uniform(-330,330)*s;b=y+g.uniform(10,70)*s;cv.drawPath(blob(ell(a,b-16*s,13*s,15*s)),fillp('#120a10'));cv.drawPath(blob(ell(a,b-38*s,14*s,11*s)),fillp('#4a5a2a'))
    def town_j(cv,x,y,s,i):[spire(cv,x+a*s,y,90*s,h*s,i+j,'#2a1a24',Z_:=s>.2) for j,(a,h) in enumerate(((-90,260),(20,360),(120,220)))]
    def fg(cv):sil(cv,lambda q:(q.drawPath(blob([(-400,980),(300,900),(620,960),(760,1100),(700,1500),(-400,1500)],.6),fillp('#000000')),A(q,'jir2',330,960,.62,al=(-40,150),ar=(150,-20),hR='point'),A(q,'jbosh',120,960,.7)),'#060308','#ff9a4a',(5,-6))
    return [Y(sky,(0,0,1.03),(0,0,1.03)),Y(far,(30,0,1.03),(-30,0,1.03)),Y(yard,(80,0,1.05),(-80,0,1.05)),Y(fg,(120,20,1.),(-160,0,1.05),blur=2)],lambda cv,t:parts(cv,t,90,'#ff9a3a',4,1.2,(2,7),60)
# ================================================================= JANG XARITASI
@shot(5.2,'VIII. JANG',"Qush ko'zi","JUDA BALAND: butun jang maydoni bitta kadrda. Har o'lka qo'shini o'z vazifasida: kamonchilar tepada, otliqlar qanotda, piyodalar ko'prikda.","Mana o'yin taxtasi. Tomoshabin strategiyani bir qarashda tushunadi.","Yuqoridagi shamol. Jang ovozi pastdan, uzoqdan.",.6)
def f():
    c=Cam3(60,1500,1150);PW=lambda X,Z:c(X,Z)
    def land(cv):
        cv.drawPath(R(-400,-400,2800,2000),fillp('#ffffff',shader=lin2((0,60),(0,1080),['#d8b080','#7a8a48','#4a5a34'])));g=np.random.default_rng(4)
        for i in range(90):Z=1.3+7*(i*.618%1);X=g.uniform(-1,1)*Z;w,d=g.uniform(.12,.3),g.uniform(.14,.34);C=['#b8a850','#8a9a48','#a88a48','#6f8a40','#c8b060'][i%5];P=[PW(X-w,Z),PW(X+w,Z),PW(X+w,Z+d),PW(X-w,Z+d)];cv.drawPath(poly(P),fillp(C,.8));rough(cv,P+[P[0]],max(1.4,5/Z),'#3a3020',i);[cv.drawPath(poly([PW(X-w+2*w*k/7,Z),PW(X-w+2*w*k/7,Z+d)],False),strokep(max(1,3/Z),'#3a3020',.4)) for k in range(1,7)]
        strip(cv,c,[(.25,1.2),(.0,2),(.5,3),(.1,4.4),(.9,7),(.3,12)],.3,fillp('#ffffff',shader=lin2((0,60),(0,1080),['#c8e0e0','#3a8aa8'])),9,3)
        for Z,X in((1.75,.09),(3.6,.36)):a,b=PW(X-.30,Z),PW(X+.30,Z);h=70/Z;O(cv,poly([(a[0],a[1]-h),(b[0],b[1]-h),(b[0],b[1]+h),(a[0],a[1]+h)]),'#b89a78',max(2,9/Z));[rough(cv,[(a[0]+(b[0]-a[0])*k/9,a[1]-h),(a[0]+(b[0]-a[0])*k/9,a[1]+h)],max(1,4/Z),INK2,k) for k in range(1,9)]
        for i in range(150):k=i%4;cx,cz=[(-2.3,3.),(2.6,3.4),(-1.2,5.2),(-1.25,1.55)][k];Z=cz*g.uniform(.88,1.14);x,y=PW(cx+g.normal(0,.22),Z);tuft(cv,x,y,3.0/Z,'#5a7a3a',i)
        x,y=PW(-2.9,6);adlan(cv,x,y,.36,.4);x,y=PW(-1.55,2.6);town(cv,x,y,.62,5,9)
        for X,Z in((2.7,5.2),(1.9,6.2),(3.6,6.4)):x,y=PW(X,Z);town(cv,x,y,.34,int(X*9),7,False);fires(cv,((x,y-20,.4),));smoke(cv,x,y-40,.7,'#2a1c20',.7)
    def unit(cv,X,Z,n,m,col_,kind,sp=.052):
        for j in range(m)[::-1]:
            z=Z+j*sp*1.5
            for i in range(n):
                x,y=PW(X+(i-n/2)*sp,z);s=1/z;jr=(i*7+j*3)%5
                if kind=='ot':horse(cv,x,y,.085*s*1.7,['#8a5230','#c8a070','#4a3024'][jr%3],(i+j)%2);x+=0;y-=46*s
                cv.drawPath(blob([(x-17*s,y),(x-13*s,y-26*s),(x+13*s,y-26*s),(x+17*s,y)],.6),fillp(col_));cv.drawPath(blob([(x-17*s,y),(x-13*s,y-26*s),(x+13*s,y-26*s),(x+17*s,y)],.6),strokep(max(1.2,4*s)));H_=blob(ell(x,y-38*s,14*s,13*s));cv.drawPath(H_,fillp('#c8d2dc' if kind!='j' else '#8a9a50'));cv.drawPath(H_,strokep(max(1.2,4*s)))
                if kind in('nz','j') and jr<3:cv.drawPath(poly([(x+15*s,y),(x+(22 if kind=='nz' else 34)*s,y-90*s)],False),strokep(max(1.2,5*s),'#3a2418'))
        x,y=PW(X-n*sp*.5,Z+m*sp*1.5);kind!='j' and banner(cv,x,y,.42/Z*1.2,col_)
    def armies(cv):
        U=[(-1.9,4.4,16,4,QC[3],'nz'),(-.9,4.2,14,4,QC[4],'nz'),(-1.0,3.2,16,5,QC[1],'nz'),(-2.4,3.6,10,3,QC[2],'ot'),(-.75,2.35,15,4,QC[0],'nz'),(-1.35,1.85,9,3,QC[5],'ot'),(-.55,1.62,12,2,QC[6],'nz'),(-.05,3.62,6,2,QC[1],'nz')]
        U+=[(x,z,n,m,'#4a2430','j') for x,z,n,m in((1.5,4.8,26,6),(2.9,4.4,20,6),(1.2,3.75,17,5),(2.3,3.3,22,6),(.95,2.7,17,6),(1.75,2.35,20,6),(.75,1.95,13,5),(1.25,1.55,15,4),(.42,3.62,5,2))]
        for u in sorted(U,key=lambda u:-u[1]):unit(cv,*u)
    def fx(cv,t):
        g=np.random.default_rng(6)
        for i in range(150):
            b=g.uniform(0,3.6);u=(t-b)/1.3
            if 0<u<1:
                a=np.array(PW(-1.2+g.uniform(-.5,.4),3.4+g.uniform(-.2,.3)));e=np.array(PW(1.5+g.uniform(-.6,.8),3.4+g.uniform(-.8,.9)));p=a+(e-a)*u-[0,4*230*u*(1-u)];d=(e-a)-np.array([0,920*(1-2*u)]);d/=np.hypot(*d);cv.drawPath(poly([tuple(p-d*26),tuple(p)],False),strokep(5,'#2a1410'))
        for i in range(7):cloud(cv,-200+i*380+t*22,[-10,1090][i%2],1.5,'#ffffff','#d8c8d0',.35)
    return [Y(land,(0,0,1.),(0,0,1.10)),Y(armies,(0,0,1.),(0,0,1.10))],fx
