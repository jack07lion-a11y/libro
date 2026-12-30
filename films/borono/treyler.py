"""BORONO treyleri: 1-qism kadrlar (tinchlik, qulash, qora kuch). Tartib va matn: storibord.py"""
from kino import *
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def card(cv,t,x,y,sz,a=1.,c='#f6e6c0',sp=.22):
    f=skia.Font(skia.Typeface.MakeFromFile(SERIF),sz);t=t.replace("'",'’');W_=[f.measureText(ch)+sz*sp for ch in t];x-=(sum(W_)-sz*sp)/2
    for ch,w in zip(t,W_):cv.drawString(ch,x,y,f,fillp(c,a));x+=w
def parts(cv,t,n,c,sd=1,up=1.,size=(2,7),wind=60,mode=skia.BlendMode.kScreen,a=.9,y=(140,960)):
    g=np.random.default_rng(sd);h=y[1]-y[0]
    for i in range(n):
        x0,y0,v,r,p=g.uniform(-100,2020),g.uniform(0,h),g.uniform(40,150),g.uniform(*size),g.uniform(0,6);yy=y[0]+(y0-up*v*t)%h;xx=(x0+wind*t*(.5+v/150)+math.sin(t*2+p)*22+100)%2120-100;cv.drawPath(blob(ell(xx,yy,r,r)),fillp(c,a*(.5+.5*math.sin(t*5+p)),r*.35,mode))
def flash(cv,a,c='#ffffff'):
    if a>0:cv.drawPaint(fillp(c,min(a,1)))
def archer(cv,who,X,Yy,s,pull=1.,tilt=0,arrow=True,light=None,dark=0,face=None,bowc='#9a5a2a'):
    """o'ngga qarab kamon tortgan odam; pull 0..1"""
    U=CFG[who]['U']/106;q=base2();q.update(x=X,y=Yy,s=s,al=la(who,(128+70*(1-pull))*U,-12*U),ar=ra(who,210*U,-22*U),turn=.62,gx=1,eyes='angry',mouth='M',bl=(-.3,.7),br=(-.3,.7),hR='grip',fr=2,hl='fist',fl=2);q.update(face or {})
    f=CLS.get(who,Person)(cv,who,q,3);w2=lambda p_:np.array([X,Yy])+np.array(p_)*s;h1=w2(f.handpos('l')[0]);h2=w2(f.handpos('r')[0]);b=s/1.42*(1 if U>.9 else .72)
    Bw=[(-150,-430),(-96,-330),(10,-190),(24,-60),(10,0),(24,60),(10,190),(-96,330),(-150,430)];Qq=[(h2[0]+a_*b,h2[1]+c_*b) for a_,c_ in Bw]
    def go(cv):
        f.cv=cv;f.render();e0=h1 if arrow else np.array([Qq[0][0],h2[1]])
        for e in(Qq[0],Qq[-1]):cv.drawPath(poly([e,e0],False),strokep(13*b));cv.drawPath(poly([e,e0],False),strokep(5*b,'#fff6dc'))
        cv.drawPath(curve(Qq,False),strokep(44*b));cv.drawPath(curve(Qq,False),strokep(25*b,bowc))
        if arrow:arrowp(cv,h1,h2+(h2-h1)/np.hypot(*(h2-h1))*190*b,b)
        for c in(h1,h2):hd,cr=cast2.paw('grip',CFG[who]['R']*s,-4,1,c);O(cv,hd,'#ffffff',LW*b);[cv.drawPath(curve(l,False),strokep(LW*.7*b)) for l in cr]
    go(cv) if not(light or dark) else graded(cv,go,X,Yy,CFG[who]['H']*s,light,dark)
def arrowp(cv,h1,t_,b=1.):
    h1,t_=np.array(h1,float),np.array(t_,float);d=t_-h1;d/=np.hypot(*d);n=np.array([-d[1],d[0]]);cv.drawPath(poly([h1-d*10,t_],False),strokep(31*b));cv.drawPath(poly([h1-d*10,t_],False),strokep(13*b,'#c99a5a'));O(cv,poly([t_+d*92*b,t_-d*14*b+n*36*b,t_+d*8*b,t_-d*14*b-n*36*b]),'#e0eaf2',11*b)
    for k in(-1,1):O(cv,poly([h1+d*4*b,h1+d*34*b+n*k*36*b,h1+d*112*b+n*k*34*b,h1+d*92*b]),'#c4473a',9*b)
def graded(cv,go,x,y,H_,light,dark):
    cv.saveLayer(None,None);go(cv);d=1-dark;L_=light or ('#ffffff',1,0);k=L_[2]*1.9;lo=[max(0,d*(1-v*k)) for v in(.42,.50,.30)];hi=[min(1,d+k*.5)*(1-(1-c)*min(1,k)) for c in rgb(L_[0])]
    cv.drawPaint(fillp('#ffffff',1,0,skia.BlendMode.kModulate,skia.GradientShader.MakeLinear([skia.Point(x+L_[1]*H_*.32,y),skia.Point(x-L_[1]*H_*.32,y)],[skia.Color4f(*hi,1).toColor(),skia.Color4f(*lo,1).toColor()])));cv.restore()
def apple(cv,x,y,r):
    O(cv,blob([(x,y-r*.72),(x+r*.5,y-r*.95),(x+r,y-r*.35),(x+r*.86,y+r*.5),(x+r*.36,y+r*.95),(x,y+r*.82),(x-r*.36,y+r*.95),(x-r*.86,y+r*.5),(x-r,y-r*.35),(x-r*.5,y-r*.95)],.9),'#ffffff',max(6,r*.09),lin2((x-r,y-r),(x+r,y+r),['#ff7a5a','#d0323a','#6a1428']))
    cv.drawPath(curve([(x,y-r*.72),(x+r*.06,y-r*1.1),(x+r*.2,y-r*1.36)],False),strokep(r*.17));O(cv,blob([(x+r*.12,y-r*1.1),(x+r*.5,y-r*1.45),(x+r*.9,y-r*1.3),(x+r*.5,y-r*1.02)],.8),'#6fa04a',max(5,r*.07));cv.drawPath(blob(ell(x-r*.45,y-r*.35,r*.16,r*.27,25)),fillp('#ffffff',.75))
def foot(cv,x,y,s,c='#5f7a3a'):
    """osmondan tushgan ulkan oyoq"""
    cv.save();cv.translate(x,y);cv.scale(s,s);sh=lin2((-260,0),(260,0),[mix(c,'#ff9a4a',.35),c,mix(c,'#0a0612',.7)])
    O(cv,blob([(-170,-1300),(170,-1300),(190,-700),(170,-330),(230,-160),(150,-60),(-150,-60),(-220,-160),(-170,-330),(-190,-700)],.6),'#ffffff',22,sh)
    O(cv,poly([(-230,-560),(230,-560),(212,-300),(120,-250),(0,-290),(-120,-250),(-212,-300)]),'#5c6072',20);[O(cv,blob(ell(a,-470,22,22)),'#c9743a',12) for a in(-150,0,150)]
    for a,w in((-240,120),(0,140),(240,120)):
        O(cv,blob([(a*.5-w*.7,-170),(a*.5+w*.7,-170),(a+w*.8,-50),(a+w*.7,10),(a-w*.7,10),(a-w*.8,-50)],.8),'#ffffff',20,sh);O(cv,poly([(a-w*.5,-30),(a+w*.5,-30),(a+w*.12,66)]),'#e6d9b4',15)
    for a,b in((-90,-800),(70,-900),(110,-660),(-40,-640)):O(cv,blob(ell(a,b,28,24)),mix(c,'#ffffff',.2),9)
    cv.restore()
def bigeye(cv,refl,lid=0.,hot='#ff9a52',brow=0):
    """kamonchining ko'zi ekranni to'ldiradi"""
    cv.drawPath(R(-400,-400,2800,2000),fillp('#ffffff',shader=lin2((1700,300),(100,900),['#ffe2c0','#e8b89a','#7a5468'])))
    cx,cy=960,560;E=blob([(430,600),(600,440),(860,352),(1120,360),(1360,470),(1500,610),(1330,730),(1080,790),(820,780),(590,710)],.9);cv.drawPath(E,fillp('#ffffff',shader=lin2((1500,400),(430,800),['#ffffff','#f3dccb','#a88494'])));cv.save();cv.clipPath(E,True)
    cv.drawPath(blob(ell(cx+40,cy+10,236,236,n=24)),fillp('#120a0a'));C=blob(ell(cx+40,cy+10,212,212,n=24));cv.drawPath(C,fillp('#ffffff',shader=skia.GradientShader.MakeRadial(skia.Point(cx+40,cy+30),220,[col(c).toColor() for c in('#2a120c','#6b3418','#b86a2a','#3a1a10')],[0,.45,.82,1])))
    for a in range(0,360,12):t=math.radians(a);cv.drawPath(poly([(cx+40+math.cos(t)*110,cy+10+math.sin(t)*110),(cx+40+math.cos(t+.03)*196,cy+10+math.sin(t+.03)*196)],False),strokep(5,'#2a120c',.45))
    cv.drawPath(blob(ell(cx+40,cy+10,104,104,n=20)),fillp('#070406'));cv.save();cv.clipPath(C,True);refl(cv,cx+40,cy+10);cv.restore()
    cv.drawPath(blob(ell(cx-50,cy-90,44,32,-20)),fillp('#ffffff',.92));cv.drawPath(blob([(380,560),(700,330),(1100,300),(1520,560),(1500,440),(1100,240),(600,260)],.9),fillp('#3a1a2a',.45,26));cv.restore()
    cv.drawPath(E,strokep(26))
    for (a,b),(c_,d) in(((560,470),(520,436)),((690,402),(660,356)),((1290,428),(1330,388)),((1400,508),(1446,476))):cv.drawPath(curve([(a,b),((a+c_)/2+6,(b+d)/2+12),(c_,d)],False),strokep(22))
    if lid:cv.save();cv.clipPath(E,True);cv.drawPath(R(300,250,1300,560*lid),fillp('#d8a68c'));cv.drawPath(curve([(400,300+470*lid),(960,250+560*lid),(1540,300+470*lid)],False),strokep(26));cv.restore()
    b=blob([(330,300+brow),(620,150+brow),(1000,150+brow),(1330,250+brow),(1590,380+brow),(1560,250+brow),(1240,96+brow),(880,36+brow),(560,60+brow)],.8);cv.drawPath(b,fillp('#1f1210'));cv.drawPath(b,strokep(12))
    cv.drawPath(blob([(1590,1200),(1610,800),(1720,620),(1900,560),(2300,560),(2300,1200)],.7),fillp('#ffe8cc',.45,30))
def fleet_refl(cv,x,y):
    cv.drawPath(R(x-260,y+20,520,260),fillp('#1a1030',.55));cv.drawPath(R(x-260,y-60,520,84),fillp('#ff8a3a',.5,8,skia.BlendMode.kScreen))
    for i,(a,s) in enumerate(((-120,.12),(-55,.16),(20,.2),(95,.15),(150,.1))):sil(cv,lambda c:ship(c,x+a,y+26,s,det=False),'#0a0510')
BLACK=lambda cv:cv.drawPath(R(-400,-400,2800,2000),fillp('#050308'))
def fam(cv,x,y,s,bow=True):    # ota va o'g'il siluetda
    A(cv,'kamonchi',x,y,s,al=(-40,170),ar=(190,120),hR='flat',fr=2);A(cv,'bola',x+330*s,y+8,s*.86,al=(-20,130),ar=(130,-120),hR='point')
FI=[(250,770,1.0),(620,560,.66),(980,470,.46),(1290,420,.32),(1530,420,.22)]
def horde(cv,y0=560):
    g=np.random.default_rng(6)
    for row in range(13):
        y=y0+row**1.5*13;r=7+row*3.6;x=-300+(row%2)*r
        while x<2250:
            u,v=x+g.uniform(-.2,.2)*r,y+g.uniform(-.3,.3)*r;c=mix('#2a2030','#0c0812',row/13)
            if g.random()<.4:cv.drawPath(poly([(u+r,v+r),(u+r*1.1,v-r*4)],False),strokep(max(2.5,r*.16),'#0a0610'))
            if g.random()<.12:cv.drawPath(blob(ell(u+r*1.1,v-r*4.2,r*.5,r*.7)),fillp('#ffb050'));glow(cv,u+r*1.1,v-r*4.2,r*2.2,'#ff7a2a',.5)
            h=blob([(u-r,v+r*1.4),(u-r*1.02,v),(u-r*1.5,v-r*.7),(u-r*.8,v-r*.6),(u-r*.3,v-r*.95),(u,v-r*1.5),(u+r*.3,v-r*.95),(u+r*.8,v-r*.6),(u+r*1.5,v-r*.7),(u+r*1.02,v),(u+r,v+r*1.4)],.5);cv.drawPath(h,fillp(c));cv.drawPath(h,strokep(max(1.5,r*.09),'#a8502a',.55));x+=r*2.35
# ============================ I. KO'Z
@shot(3.4,'I. NAFAS',"Ko'z","ENG YIRIK plan. Kamera millimetrlab yaqinlashadi.","Bu kim? Nimaga bunday qarayapti? Ko'zining ichida qora flot aks etgan.","Faqat yurak urishi va nafas.",.7)
def f():
    return [Y(lambda c:bigeye(c,fleet_refl),(0,0,1.),(-20,10,1.13)),Y(lambda c:bigeye(c,fleet_refl,1.),(0,0,1.),(-20,10,1.13),op=lambda t:1. if t<.35 or 1.5<t<1.6 else 0.)],lambda cv,t:flash(cv,1-t/.8,'#050308')
@shot(2.0,'I. NAFAS',"Ip","MAKRO: barmoqlar va ip. Fon butunlay xira.","Kuch yig'iladi. Ip uzilay deydi, lekin o'q uchmaydi.","Ip g'ichirlashi. Birdan qora ekran.",.55)
def f():
    def bg(cv):grad(cv,['#2a2448','#b85a48','#ffb060'],0,1000);glow(cv,1500,480,500,'#ffe0a0',.8);[ship(cv,1100+i*230,640,.42,det=False,sail='#4a1626') for i in range(4)]
    def hand(cv):
        for a in(-600,1700):cv.drawPath(poly([(1010,a),(760,560)],False),strokep(34));cv.drawPath(poly([(1010,a),(760,560)],False),strokep(17,'#fff0cc'))
        def go(cv):
            arrowp(cv,(770,560),(2300,540),2.4);hd,cr=cast2.paw('grip',235,-4,1,(690,570));fa=limb((-300,860),(150,720),(520,600),330,250)[0];O(cv,fa,NAVY,24);O(cv,hd,'#ffffff',26);[cv.drawPath(curve(l,False),strokep(20)) for l in cr]
        graded(cv,go,800,900,1300,('#ffb070',1,.42),.12)
    return [Y(bg,(0,0,1.05),(-50,0,1.1),blur=22),Y(hand,(30,0,1.),(-16,0,1.05))],lambda cv,t:(parts(cv,t,26,'#ffc070',3),flash(cv,(t-1.82)*9,'#050308'))
# ============================ II. TINCHLIK
@shot(5.0,'II. TINCHLIK',"Ota va o'g'il","ORQADAN, KENG: kran sekin ko'tariladi, tepalik ortidan Adlan ochiladi.","Uy. Hamma narsa joyida. Yo'qotishga arziydigan narsa shu.","Tong qushlari, uzoqda shahar qo'ng'irog'i. Yozuv: YUZ YIL KEYIN",.72)
def f():
    def sky(cv):grad(cv,['#3f7fb0','#f0c08a','#ffdf9a','#ffc47a'],0,800);glow(cv,1240,430,520,'#fff0b0',.95);cv.drawPath(blob(ell(1240,430,112,112,n=24)),fillp('#fffbe6'));[cloud(cv,x,y,s,'#fff0dc','#f0b088',.9) for x,y,s in((300,240,1.5),(760,170,.9),(1740,260,1.4))]
    def far(cv):tint(cv,lambda c:(hills(c,600,50,'#a9b4d0','#8a96b8',5,5,150),adlan(c,1240,650,.62,.5)),'#ffcf94',.34)
    def mid(cv):tint(cv,lambda c:(hills(c,700,30,'#b8c878','#7aa65c',9,7),[tree(c,x,y,s,'#7aa04a',int(x)) for x,y,s in((900,740,.42),(1560,735,.5),(1720,760,.62),(780,770,.5))]),'#ffb870',.25)
    def near(cv):
        def d(c):
            p=blob([(-400,900),(100,800),(520,770),(900,840),(1500,980),(2400,1100),(2400,1500),(-400,1500)],.8);c.drawPath(p,fillp('#000000'));fam(c,470,790,.62)
            for i in range(60):x=-60+i*26;y=(812+ (x-300)*-.02 if x<620 else 780+(x-620)*.17);rough(c,[(x,y+10),(x+8,y-26-(i*37)%22)],6,'#000000',i)
        sil(cv,d,'#23182c','#ffcf7a',(7,-6))
    def fg(cv):
        g=np.random.default_rng(3)
        for i in range(70):x=g.uniform(-200,2100);h=g.uniform(160,420);rough(cv,[(x,1240),(x+g.uniform(-30,60),1000-h*.3),(x+g.uniform(0,140),1060-h)],20,'#160f1e',i,True)
    return [Y(sky,(0,-20,1.05),(0,30,1.05)),Y(far,(0,40,1.),(-20,-10,1.03)),Y(lambda c:mist(c,560,220,'#ffe0b0',.7),(0,30,1.),(0,-10,1.)),Y(mid,(0,70,1.),(-34,-10,1.05)),Y(near,(20,150,1.),(-60,0,1.1)),Y(fg,(40,190,1.),(-130,120,1.12),blur=15)],lambda cv,t:(ray(cv,1240,430,'#ffe0a0',.07,[i*30+t*3 for i in range(12)]),[bird(cv,500+t*46+a,360-t*12+b,.9) for a,b in((0,0),(70,-34),(120,20))],parts(cv,t,20,'#fff0b0',5,.3,(2,5)),card(cv,"YUZ YIL KEYIN",960,560,46,smooth(t/.7)*(1-smooth((t-1.7)/.6)),'#ffffff'),flash(cv,1-t/.6,'#050308'))
def field(cv):grad(cv,['#8ac0d0','#ffe8b0','#ffcf88'],0,760);glow(cv,560,360,560,'#fff2c0',.9);hills(cv,640,36,'#b8c878','#8aa85a',9,0);adlan(cv,330,640,.42,.4);[tree(cv,x,730,s,'#7aa04a',int(x)) for x,s in((760,.7),(1500,1.0),(1180,.6))];ground(cv,720,'#c8b464','#7a7a3a',4,False)
@shot(4.2,'II. TINCHLIK',"Birinchi saboq","OLMA ORTIDAN: oldinda ulkan xira olma. Fokus olmadan bolaga o'tadi.","Mehr. Otaning qo'li o'g'lining yelkasida: «Nafasingni ushla...»","Shamol, ota nafasi, yosh kamon g'ichiri.",.78)
def f():
    def two(cv,m='SMILE'):
        A(cv,'kamonchi',560,1030,1.18,al=(-60,150),ar=(170,70),hR='flat',fr=2,turn=.6,gx=1,gy=.3,mouth=m,eyes='happy',hr=5,light=('#ffe0a0',-1,.22))
        archer(cv,'bola',880,1030,1.12,light=('#ffe0a0',-1,.22),face=dict(eyes=('squeeze','dot'),mouth='GRIT'))
    def ap(cv):O(cv,poly([(1500,1500),(1530,760),(1860,760),(1900,1500)]),'#6b4a30',20);apple(cv,1690,590,185)
    m0,m1=(30,0,1.),(-30,-6,1.08);n0,n1=(70,0,1.),(-60,0,1.1)
    return [Y(field,(0,0,1.02),(-10,0,1.05),blur=12),Y(two,m0,m1,blur=13,op=off(1.7,2.5)),*[Y(lambda c,m=m:two(c,m),m0,m1,op=lambda t,k=k:step(1.4,2.2)(t)*og('Birinchi saboq',k)(t)) for k,m in enumerate(('SMILE','E','A'))],Y(ap,n0,n1,op=off(1.7,2.5)),Y(ap,n0,n1,blur=20,op=step(1.4,2.2))],lambda cv,t:parts(cv,t,24,'#fff6c8',8,.2,(3,8))
@shot(.9,'II. TINCHLIK',"O'q uchdi","TEZ: o'q bilan birga uchamiz. Keyingi kadrda flot ham xuddi shu o'q uchi shaklida keladi.","Quvonch bir lahza.","Vizz! va to'satdan jimlik.",.5)
def f():
    def bg(cv):
        cv.save();cv.rotate(24,960,540);grad(cv,['#8ac0d0','#ffe8b0','#e8a860'],100,1000);g=np.random.default_rng(2)
        for i in range(60):y=g.uniform(-400,1500);x=g.uniform(-600,1500);cv.drawPath(poly([(x,y),(x+g.uniform(400,1100),y)],False),strokep(g.uniform(4,26),['#ffffff','#ffd890','#6a8a4a'][i%3],.55))
        cv.restore()
    return [Y(bg,(-160,-70,1.15),(160,70,1.15),blur=5,ease_=False),Y(lambda c:arrowp(c,(560,360),(1240,663),1.7),(-120,-54,1.),(120,54,1.04),ease_=False)]
# ============================ III. YUZ YIL OLDIN
@shot(5.4,'III. YUZ YIL OLDIN',"Tushgan yulduz","KENG, SUV BO'YIDA: qizaloq mitti, osmon ulkan. Bitta yulduz boshqalaridan yorug'roq.","Go'zallik. U yulduzga qo'l cho'zadi. Biz esa bilamiz: bu yulduz emas.","Chigirtka, suv. Pastdan sekin gumburlash. Yozuv: YUZ YIL OLDIN",.62)
def f():
    def sky(cv):grad(cv,['#050a22','#142a5a','#2f5a8a','#6a9ab0'],0,720);stars(cv,320,640,8);mist(cv,-60,560,'#8ab0ff',.12)
    def land(cv):sil(cv,lambda c:hills(c,640,60,'#000000','#000000',7,0,170,True),'#0f1a3a');cv.drawPath(R(-400,690,2800,900),fillp('#ffffff',shader=lin2((0,690),(0,1080),['#5a8aa8','#0e1f48'])));g=np.random.default_rng(4);[rough(cv,[(x,y),(x+60,y-3),(x+130,y)],3+(y-690)*.012,'#b8e0f0',i,True,.4) for i,(x,y) in enumerate(zip(g.uniform(-100,1900,70),g.uniform(700,960,70)))]
    def girl(cv):sil(cv,lambda c:(c.drawPath(blob([(-400,980),(200,880),(620,850),(900,880),(1040,960),(1200,1100),(1000,1500),(-400,1500)],.7),fillp('#000000')),A(c,'qiz2',620,870,.44,al=(-40,110),ar=(110,-170),hR='open')),'#070a1c','#8ac8ff',(6,-4))
    def fx(cv,t):
        k=t/5.4;e=k**1.5;x,y=300+1020*e,170+455*e;L_=160+300*k;d=np.array([.913,.407])
        for w,c,a in((54,'#ff7a3a',.35),(26,'#ffc070',.7),(10,'#ffffff',1.)):P=[np.array([x,y])-d*L_,np.array([x,y])];cv.drawPath(poly([tuple(P[0]),tuple(P[1]+np.array([-d[1],d[0]])*w*.6*(1+k)),tuple(P[1]-np.array([-d[1],d[0]])*w*.6*(1+k))]),fillp(c,a,w*.25,skia.BlendMode.kScreen))
        glow(cv,x,y,90+240*k,'#ffd090',.95);glow(cv,x,1400-y,60+150*k,'#ffb070',.5)
        for i in range(6):
            q=max(0,t-1.6-i*.35)
            if q>0:u=q*(120+i*14);xx,yy=260+i*250+u*.913,150+(i*67)%130+u*.407;cv.drawPath(poly([(xx,yy),(xx-60,yy-27)],False),strokep(5,'#ffc890',.8));glow(cv,xx,yy,26,'#ffe0b0',.8)
        card(cv,"YUZ YIL OLDIN",960,860,44,smooth((t-.5)/.7)*(1-smooth((t-2.6)/.7)),'#ffffff')
    return [Y(sky,(0,0,1.),(0,-10,1.04)),Y(land,(0,0,1.),(0,-6,1.06)),Y(girl,(0,0,1.),(-26,0,1.14))],fx
@shot(3.2,'III. YUZ YIL OLDIN',"Tabassum so'nadi","YIRIK, YUZMA-YUZ: yorug'lik yuziga to'lib keladi, ortida qorong'i.","Hayrat asta qo'rquvga aylanadi. So'zsiz, faqat ko'zlar.","Chigirtkalar birdan jim. Gumburlash kuchayadi.",.72)
def f():
    def bg(cv):grad(cv,['#050a22','#1a2a55','#33406a'],0,900);stars(cv,90,700,5);[O(cv,poly([(x-170,860),(x,460),(x+170,860)]),'#2a2440',12) for x in(230,1720)]
    kw=dict(turn=0,gx=.1,gy=-.75,pitch=-.5);g=lambda li,dk,**k:(lambda c:A(c,'qiz2',960,1450,2.2,light=li,dark=dk,**{**kw,**k}))
    a,b=(0,20,1.),(0,-10,1.16);sm=dict(mouth='SMILE',eyes='wide',bl=(.9,-.2),br=(.9,-.2),al=(-50,140),ar=(50,140));fr=dict(mouth='O',eyes='tiny',bl=(1.,-1.),br=(1.,-1.),al=(-6,46),ar=(6,46),fl=2,fr=2,hl='pinch',hR='pinch')
    return [Y(bg,(0,0,1.),(0,0,1.05),blur=12),Y(g(('#9ac8ff',1,.25),.35,**sm),a,b,op=lambda t:1. if t<1.75 else 0.),Y(g(('#ff9a4a',1,.42),.05,**sm),a,b,op=lambda t:smooth(t/1.6) if t<1.75 else 0.),Y(g(('#ff8a3a',1,.46),0,**fr),a,b,op=lambda t:1. if t>=1.75 else 0.)],lambda cv,t:(glow(cv,1500,120,300+t*170,'#ff9a4a',.18+.2*t/3.2),flash(cv,(t-2.75)*2.4,'#fff0d8')),((1.75,7,.25),)
@shot(2.4,'III. YUZ YIL OLDIN',"Oyoq","YERDAN, CHUMOLI KO'ZI: mitti gulxan. Ulkan oyoq ekranni yorib tushadi.","Zarba. Ularning yuzini ko'rsatmaymiz: noma'lum narsa qo'rqinchliroq.","Yarim soniya sukut. BUM.",.5)
def f():
    def bg(cv):grad(cv,['#1a1030','#6a2a3a','#e8743a'],0,860);glow(cv,1300,600,460,'#ff9a4a',.7);[tint(cv,lambda c:ufo(c,x,y,s,0,legs=True),'#1a0e20',.72) for x,y,s in((420,480,.6),(1500,420,.9),(960,360,.36))];hills(cv,700,30,'#2a1826','#120a14',6,0,150,True)
    def camp(cv):cv.drawPath(R(-400,780,2800,900),fillp('#ffffff',shader=lin2((0,780),(0,1000),['#4a2a2e','#140b12'])));[O(cv,poly([(x-110*s,800),(x,800-230*s),(x+110*s,800)]),'#5a3830',10) for x,s in((330,.9),(1540,1.))]
    def fire(cv):[rough(cv,[(900+a,866),(990-a,846)],20,'#3a2418',a+9) for a in(-10,30)];flame(cv,945,850,.5,3)
    y0=lambda t:0
    ft=lambda c:tint(c,lambda q:foot(q,980,862,.98),'#140a1a',.3)
    def fx(cv,t):
        if t>.75:
            u=t-.75;g=np.random.default_rng(5)
            for i in range(46):a=g.uniform(-3.0,-.14);v=g.uniform(200,900);x,y=980+math.cos(a)*v*u*1.3,860+math.sin(a)*v*u*.8+420*u*u;cv.drawPath(blob(ell(x,y,g.uniform(5,20),g.uniform(5,16))),fillp('#241018'))
            for i in range(14):x=980+(i-6.5)*(90+190*u);r=80+170*u;cv.drawPath(blob(ell(x,880-40*u,r,r*.5)),fillp('#a8644a',max(0,.55-.3*u),24))
        flash(cv,1-t/.35,'#fff0d8')
    return [Y(bg,(0,0,1.),(0,0,1.05),blur=5),Y(camp,(0,0,1.),(0,0,1.08)),Y(fire,(0,0,1.),(0,0,1.08),op=lambda t:1. if t<.75 else 0.)]+[Y(ft,(0,d,1.),(0,d,1.02),op=(lambda a,b:lambda t:1. if a<=t<b else 0.)(a,b)) for d,a,b in((-620,.62,.665),(-260,.665,.71),(-30,.71,.75),(0,.75,9))],fx,((.75,46,4.),)
@shot(4.6,'III. YUZ YIL OLDIN',"Bo'sh chodirlar","QO'ZG'ALMAS kadr. Ranglar o'chgan. Oldinda yerda yotgan qo'g'irchoq.","Ular endi yo'q. Hech kim aytmaydi, bo'sh joyning o'zi aytadi.","Faqat shamol. Treylerdagi eng uzun sukut.",.6)
def f():
    def bg(cv):grad(cv,['#4a4c58','#8a8a90','#b8b0a8'],0,760);tint(cv,lambda c:(spire(c,1420,690,190,430,8,'#4a4650',False),spire(c,1210,690,110,250,9,'#4a4650',False),spire(c,1610,690,120,300,3,'#4a4650',False)),'#8a8a92',.45);mist(cv,480,300,'#b8b4b0',.8)
    def mid(cv):
        cv.drawPath(R(-400,700,2800,900),fillp('#ffffff',shader=lin2((0,700),(0,1080),['#8a847e','#3a3638'])))
        for x,s,b in((300,1.25,0),(760,.8,1),(1720,1.1,0)):
            y=800 if s>1 else 750;[rough(cv,[(x+a*s,y),(x+k*s,y-330*s)],13,INK2,int(x+a)) for a,k in((-130,20),(0,-6),(130,-20))]
            O(cv,poly([(x-130*s,y),(x-60*s,y-190*s),(x-6*s,y-300*s),(x+10*s,y-170*s),(x-24*s,y-120*s),(x+4*s,y-60*s),(x-30*s,y)]),'#6b625c',9)
        for i in range(5):rough(cv,[(980+i*26,790),(1010+i*18,770)],14,'#2a2628',i)
    def doll(cv):
        cv.drawPath(blob(ell(1010,898,250,24)),fillp('#1a1618',.5,10));cv.save();cv.translate(850,880);cv.rotate(80);O(cv,blob([(-60,-10),(-44,-150),(44,-150),(60,-10)],.4),'#a86a4a',12);[rough(cv,[(a*40,-120),(a*110,-70)],22,INK2,3) for a in(-1,1)];O(cv,blob(ell(0,-206,64,60)),'#efe6d8',12);cv.drawPath(blob([(-66,-200),(-52,-262),(0,-284),(52,-262),(66,-200),(20,-236),(-20,-236)],.7),fillp('#2a1c18'));[cv.drawPath(blob(ell(a*22,-200,7,9)),fillp(INK)) for a in(-1,1)];cv.drawPath(curve([(-14,-178),(0,-172),(14,-178)],False),strokep(6));[O(cv,blob(ell(a*18,-146+abs(a)*-6,9,11)),'#f4ead0',5) for a in(-1,0,1)];cv.restore()
    return [Y(bg),Y(mid),Y(doll,(0,0,1.),(0,0,1.015))],lambda cv,t:(parts(cv,t,60,'#d8d0c8',9,-.25,(2,6),190,skia.BlendMode.kSrcOver,.6),flash(cv,1-t/.5,'#0a0608'),flash(cv,(t-4.2)*2.6,'#050308'))
# ============================ IV. QORA KUCH
@shot(2.6,'IV. QORA KUCH',"Uch ko'z","QORONG'IDA: bitta ko'z ochiladi. Ikkinchisi. Keyin peshonada uchinchisi.","Seskanish. Nihoyat yuzini ko'ramiz, lekin faqat ko'zlarini.","Yirtqich nafasi. Har ko'zga bitta past zarba.",.92)
def f():
    def e(x,y,r,sl):
        def d(cv):
            glow(cv,x,y,r*1.9,'#ffb020',.35);E=blob([(x-r*1.25,y+sl*r*.3),(x-r*.6,y-r*.62),(x+r*.2,y-r*.78),(x+r*1.25,y-sl*r*.3),(x+r*.6,y+r*.62),(x-r*.3,y+r*.7)],.9);cv.drawPath(E,fillp('#ffffff',shader=skia.GradientShader.MakeRadial(skia.Point(x,y),r*1.2,[col(c).toColor() for c in('#fff08a','#ffc020','#a84a10')])));cv.save();cv.clipPath(E,True)
            for i in range(16):a=i*.4;cv.drawPath(poly([(x+math.cos(a)*r*.4,y+math.sin(a)*r*.4),(x+math.cos(a+.1)*r*1.2,y+math.sin(a+.1)*r*1.1)],False),strokep(5,'#a83a10',.5))
            cv.drawPath(blob(ell(x,y,r*.17,r*.66)),fillp('#050308'));cv.drawPath(blob(ell(x-r*.36,y-r*.3,r*.1,r*.13)),fillp('#ffffff',.9));cv.restore();cv.drawPath(E,strokep(20,'#050308'));cv.drawPath(curve([(x-r*1.5,y-sl*r*-.2-r*.5),(x,y-r*1.12),(x+r*1.5,y-sl*r*.2-r*.5)],False),strokep(16,'#2a3a1a'))
        return d
    a,b=(0,0,1.),(0,0,1.12)
    return [Y(BLACK),Y(e(610,630,170,-1),a,b,op=step(.35,.47)),Y(e(1310,630,165,1),a,b,op=step(.95,1.07)),Y(e(960,370,112,0),a,b,op=step(1.65,1.77))],None,((.37,6,6),(.97,8,6),(1.67,16,5))
@shot(4.8,'IV. QORA KUCH',"Millionlar","PASTDAN VA ORQADAN: podshoh siluetda. Kamera ko'tariladi, qo'shin ufqqacha ochiladi.","Bizdan ko'p. Juda ko'p. Kichrayib qolamiz.","Bitta baraban, keyin minglab nayza yerga uriladi.",.78)
def f():
    def sky(cv):grad(cv,['#08050e','#3a1020','#c0402a','#ff9a3a'],-60,620);glow(cv,960,560,620,'#ff8a3a',.7);[cloud(cv,x,y,s,'#2a141e','#0c060e') for x,y,s in((200,90,2.4),(900,40,2.8),(1650,100,2.5))]
    def sp(cv):[spire(cv,x,590,w,h,x,'#1a0f1c') for x,w,h in((140,150,300),(420,120,230),(1500,160,340),(1790,140,260))]
    def chief(cv):sil(cv,lambda c:(rockp(c,[(300,1500),(420,1010),(640,930),(960,910),(1300,930),(1500,1020),(1650,1500)],'#000000','#000000',3,4),A(c,'jbosh',960,960,1.12,al=(-150,130),ar=(190,-170),hR='grip',pr=rotp(SPEAR,0),mouth='M')),'#07040a','#ff9a4a',(9,-7))
    return [Y(sky,(0,-60,1.05),(0,0,1.05)),Y(sp,(0,20,1.02),(0,0,1.02)),Y(horde,(0,230,1.05),(0,0,1.02)),Y(lambda c:mist(c,480,260,'#ff7a3a',.35),(0,60,1.),(0,0,1.)),Y(chief,(0,60,1.42),(0,110,1.))],lambda cv,t:parts(cv,t,70,'#ff9a3a',4,1.,(2,7),50),((3.0,10,5),(3.6,12,5),(4.2,14,5))
@shot(.75,'IV. QORA KUCH',"Bolg'a","ZARBGA MOS KESIM 1: qizigan temir.","Tezlashuv.","TANG!",.45)
def f():
    def d(cv):
        grad(cv,['#0a0610','#3a1418','#0a0610'],0,1080);glow(cv,960,700,420,'#ff7a2a',.8);O(cv,poly([(380,760),(1540,760),(1400,900),(1240,1300),(680,1300),(520,900)]),'#3a3d4c',20);O(cv,poly([(620,690),(1500,690),(1560,725),(1500,765),(620,765)]),'#ffffff',16,lin2((620,0),(1500,0),['#a82a1a','#ff9a3a','#fff0b0']))
        cv.save();cv.translate(960,690);cv.rotate(-24);stick(cv,(60,-90),(900,-190),54,'#5a3820');O(cv,poly([(-190,-230),(190,-230),(190,0),(-190,0)]),'#6b7086',22);cv.restore()
        g=np.random.default_rng(1)
        for i in range(60):a=g.uniform(-3.2,.1);r0,r1=g.uniform(60,260),g.uniform(300,900);cv.drawPath(poly([(960+math.cos(a)*r0,690+math.sin(a)*r0*.7),(960+math.cos(a)*r1,690+math.sin(a)*r1*.7)],False),strokep(g.uniform(4,11),['#ffe08a','#ff9a3a'][i%2],.9))
    return [Y(d,(0,0,1.12),(0,0,1.))],lambda cv,t:flash(cv,.8-t*8,'#ffe0a0'),((0,34,8),)
@shot(.75,'IV. QORA KUCH',"Yelkan","ZARBGA MOS KESIM 2: yelkan ochilib ekranni yopadi.","Uch ko'z endi bizga qaraydi.","GUP!",.5)
def f():
    def d(cv):
        grad(cv,['#2a1430','#a83a30','#ff9a4a'],0,1000);O(cv,blob([(240,-60),(960,-90),(1700,-50),(1800,460),(1720,1000),(1500,940),(1260,1040),(980,950),(700,1040),(440,940),(200,1010),(130,480)],.5),'#ffffff',24,lin2((130,0),(1800,0),['#d8503a','#8a2030','#3a0e20']))
        for x in(520,960,1400):cv.drawPath(curve([(x,-80),(x+(x-960)*.1,450),(x,960)],False),strokep(9,'#2a0a16',.6))
        for x,y,r in((690,600,130),(1230,600,130),(960,340,96)):cv.drawPath(blob(ell(x,y,r*1.2,r*.8)),fillp('#ffd93a'));cv.drawPath(blob(ell(x,y,r*1.2,r*.8)),strokep(16));cv.drawPath(blob(ell(x,y,r*.2,r*.66)),fillp(INK))
    return [Y(d,(0,-70,1.25),(0,0,1.))],None,((0,22,7),)
@shot(.75,'IV. QORA KUCH',"Tumshuq","ZARBGA MOS KESIM 3: kema bizning ustimizga keladi.","Endi to'xtatib bo'lmaydi.","SHARR!",.5)
def f():
    def bg(cv):grad(cv,['#0c1028','#3a3a68','#c86a58'],0,640);sea(cv,620,'#3a4478','#0c1430','#a8b8e8',5,60,1.6)
    def pr(cv):
        O(cv,poly([(560,-300),(1360,-300),(1420,120),(960,60),(500,120)]),'#7a1f2e',20);O(cv,blob([(960,40),(1240,200),(1330,420),(1170,760),(960,960),(750,760),(590,420),(680,200)],.5),'#ffffff',26,lin2((590,0),(1330,0),['#8a5a4a','#4a2a30','#140a14']));cv.drawPath(poly([(960,40),(960,960)],False),strokep(30));[cv.drawPath(curve([(960,300+i*130),(960+a*170,250+i*120),(960+a*(330-i*50),200+i*120)],False),strokep(12)) for i in range(4) for a in(-1,1)]
        for i in range(4):[O(cv,poly([(960+a*30,150+i*90),(960+a*(170-i*14),96+i*90),(960+a*40,206+i*90)]),'#e6d9b4',14) for a in(-1,1)]
    def sp(cv):
        for a in(-1,1):[cv.drawPath(blob(ell(960+a*(120+i*110),900-(i*61)%170,110,90)),fillp('#dfeaff',.8,10)) for i in range(7)]
    return [Y(bg,(0,0,1.),(0,0,1.06),blur=4),Y(pr,(0,60,.72),(0,0,1.2),ease_=False),Y(sp,(0,60,.8),(0,-10,1.25),ease_=False)],None,((0,20,5),)
@shot(4.2,'IV. QORA KUCH',"Tetis ustida","TIK TEPADAN: qora kemalar nayza uchi bo'lib tizilgan. Oldinda bitta mitti baliqchi qayig'i.","Kichkina qayiq hali bilmaydi. Soya uning ustini yopadi.","Ochiq dengiz. Uzoqdan bitta past surnay.",.62)
def f():
    def water(cv):
        grad(cv,['#2f8a9a','#1f6a8a','#174a72'],0,1080);g=np.random.default_rng(9);[rough(cv,[(x,y),(x+50,y+14),(x+110,y-4),(x+170,y+10)],5,'#8ad0d0',i,True,.4) for i,(x,y) in enumerate(zip(g.uniform(-300,2100,130),g.uniform(-280,1300,130)))]
    def top(cv,x,y,s):
        cv.save();cv.translate(x,y);cv.scale(s,s);[cv.drawPath(curve([(150,a*10),(-160,a*70),(-520,a*170)],False),strokep(13,'#d8f4f0',.55)) for a in(-1,1)];cv.drawPath(blob([(190,30),(60,100),(-150,90),(-180,40),(-150,-10),(60,-10)],.8),fillp('#06142a',.4,10))
        O(cv,blob([(200,0),(90,-58),(-120,-58),(-178,-30),(-178,30),(-120,58),(90,58)],.7),'#3a2228',11);[O(cv,blob([(m-26,-120),(m+22,-70),(m+40,0),(m+22,70),(m-26,120),(m-6,0)],.7),'#ffffff',10,lin2((0,-120),(0,120),['#c8403a','#5a1426'])) for m in(-90,20)];O(cv,poly([(190,-14),(262,0),(190,14)]),'#e6d9b4',8);cv.restore()
    def fl(cv):
        for r in range(7):
            for k in range(-r,r+1,2 if r<6 else 2):top(cv,900-r*215,540+k*96,.74)
    def sh(cv):cv.drawPath(blob([(1160,540),(760,300),(200,40),(-600,-300),(-600,1400),(200,1040),(760,780)],.4),fillp('#040a1c',.5,34))
    def boat(cv):cv.drawPath(blob(ell(1530,556,56,24)),fillp('#06142a',.4,6));O(cv,blob([(1590,540),(1545,514),(1480,518),(1466,540),(1480,562),(1545,566)],.7),'#e0b070',7);O(cv,blob([(1516,488),(1538,540),(1516,592),(1524,540)],.6),'#fff6e0',6);cv.drawPath(blob(ell(1490,540,10,10)),fillp(NAVY));glow(cv,1530,540,70,'#fff0b0',.35)
    return [Y(water,(60,0,1.1),(-40,0,1.1)),Y(sh,(-560,0,1.),(300,0,1.),ease_=False),Y(fl,(-620,0,1.),(200,0,1.),ease_=False),Y(boat,(-60,0,1.),(0,0,1.),ease_=False)]
# ============================ V. BUGUN
@shot(5.2,'V. BUGUN',"Bola ko'rmayapti","YIRIK + CHUQUR FON: bola oldinda kuladi. Ortida, xira tumanda, yelkanlar ko'tariladi. Fokus orqaga o'tadi.","Eng katta taranglik: biz ko'ramiz, bola yo'q. Baqirging keladi.","Mayin to'lqin, bolaning xirgoyisi. Musiqa yo'q.",.8)
def f():
    def sky(cv):grad(cv,['#7ab0c0','#d8d8c0','#ffe0b0'],0,660);glow(cv,1400,420,420,'#fff0d0',.6);sea(cv,610,'#7ab0b0','#3a7080','#ffffff',4,50,.7)
    def fl(cv):tint(cv,lambda c:([ship(c,x,612,s,det=False) for x,s in((760,.4),(1000,.52),(1270,.66),(1540,.5),(1790,.62))],[ship(c,x,650,s) for x,s in((880,.62),(1150,.86),(1480,.95),(1760,.8))]),'#8a98a0',.35)
    def beach(cv):cv.drawPath(blob([(-400,860),(300,810),(1000,830),(1700,800),(2400,840),(2400,1500),(-400,1500)],.8),fillp('#ffffff',shader=lin2((0,800),(0,1080),['#f0d8a0','#b88a54'])))
    boy=lambda c:(A(c,'bola',480,1330,2.0,al=(-20,40),ar=(64,-6),hR='flat',fr=2,hl='relax',mouth='SMILE',eyes='happy',turn=-.25,hr=-6,light=('#ffe8c0',1,.16)),apple(c,644,888,58))
    a,b=(0,0,1.),(-10,0,1.05);p,q=(0,0,1.04),(-60,0,1.14);A_,B_=(60,290,1.),(-40,0,1.06)
    return [Y(sky,a,b,blur=9),Y(fl,A_,B_,blur=16,op=off(2.8,3.6)),Y(fl,A_,B_,op=step(2.6,3.4)),Y(lambda c:sea(c,650,'#7ab0b0','#3a7080','#ffffff',6,50,.7),a,b,blur=6),Y(lambda c:mist(c,470,260,'#f4ecd8',1.),(0,0,1.),(0,50,1.),op=lambda t:1-.75*smooth((t-1.5)/3)),Y(beach,a,b,blur=7),Y(boy,p,q,op=off(2.9,3.7)),Y(boy,p,q,blur=12,op=step(2.6,3.4))],lambda cv,t:flash(cv,1-t/.4,'#0c2038')
@shot(2.2,'V. BUGUN',"Olma","YERDAN, YIRIK: olma qumga dumalab tushadi. Soya. Oyoq. (Birinchi oyoqning takrori.)","Tushunamiz: yuz yil oldingi balo endi bu yerda. Bolalik shu soniyada tugadi.","To'lqin orqaga tortiladi. Sukut. BUM.",.3)
def f():
    def bg(cv):grad(cv,['#8ab0b8','#e8dcc0'],0,560);sea(cv,520,'#7ab0b0','#4a8088','#ffffff',4,40,.7);cv.drawPath(blob([(-400,700),(400,670),(1200,690),(2400,660),(2400,1500),(-400,1500)],.8),fillp('#ffffff',shader=lin2((0,660),(0,1000),['#e8cc94','#8a6440'])))
    ap=lambda c:(c.drawPath(blob(ell(960,876,130,20)),fillp('#3a2418',.5,8)),apple(c,960,782,100));ft=lambda c:foot(c,960,872,.95)
    def fx(cv,t):
        cv.drawPaint(fillp('#0c0818',.62*smooth((t-.45)/.6)*(1 if t<1.15 else .5)))
        if t>1.15:
            u=t-1.15;g=np.random.default_rng(5)
            for i in range(60):a=g.uniform(-3.0,-.14);v=g.uniform(200,950);cv.drawPath(blob(ell(960+math.cos(a)*v*u*1.4,860+math.sin(a)*v*u*.8+460*u*u,g.uniform(4,17),g.uniform(4,14))),fillp(['#d8b478','#c4323a','#ffe8c0'][i%3]))
        flash(cv,(t-2.0)*6,'#050308')
    return [Y(bg,(0,0,1.),(0,0,1.05),blur=10),Y(ap,(0,0,1.),(0,0,1.05),op=lambda t:1. if t<1.15 else 0.)]+[Y(ft,(0,d,1.),(0,d,1.02),op=(lambda a,b:lambda t:1. if a<=t<b else 0.)(a,b)) for d,a,b in((-560,1.04,1.08),(-200,1.08,1.12),(-20,1.12,1.15),(0,1.15,9))],fx,((1.15,46,4.),)
@shot(3.2,'V. BUGUN',"Otaning ko'zi","YIRIK, ENGASHGAN KAMERA: yuzining yarmi olovda, yarmi soyada.","Avval qo'rquv (u ota). Keyin qaror (u himoyachi). Butun film shu ikki soniyada.","Shovqin uzoqlashadi, quloqda shang'illash.",.85)
def f():
    def bg(cv):cv.save();cv.rotate(-6,960,540);grad(cv,['#1a1a38','#8a3a3a','#ff8a3a'],0,900);glow(cv,1500,640,480,'#ffa04a',.8);smoke(cv,1300,560,1.3,'#2a1a24');smoke(cv,300,600,1.1,'#2a1a24');cv.restore()
    g=lambda **k:(lambda c:(c.save(),c.rotate(-6,960,540),A(c,'kamonchi',940,1530,2.15,light=('#ff9a4a',1,.46),turn=.25,al=(-60,150),ar=(60,150),**k),c.restore()))
    a,b=(20,0,1.),(-20,-10,1.2);F=dict(mouth='O',eyes='tiny',bl=(1.,-1.),br=(1.,-1.),gx=.3);D=dict(mouth='M',eyes='angry',bl=(-.4,.8),br=(-.4,.8),gx=.6,pitch=.1)
    return [Y(bg,(0,0,1.),(20,0,1.06),blur=14),Y(g(**F),a,b,op=lambda t:1. if t<1.7 else 0.),Y(g(**{**F,'eyes':'shut','mouth':'M','bl':(.2,-.4),'br':(.2,-.4)}),a,b,op=lambda t:1. if 1.7<=t<2.15 else 0.),Y(g(**D),a,b,op=lambda t:1. if t>=2.15 else 0.)],lambda cv,t:(parts(cv,t,44,'#ffa04a',6,1.,(3,9),110),flash(cv,1-t/.3,'#050308'))
@shot(3.4,'V. BUGUN',"Mash'allar","PANORAMA: cho'qqidan cho'qqiga olov yonadi, Adlangacha yetadi.","Yolg'iz emasmiz. Butun mamlakat uyg'onadi. Badan jimirlaydi.","Har olovga bitta qo'ng'iroq, ketma-ket kuchayib.",.92)
def f():
    def sky(cv):grad(cv,['#070c22','#1c2a55','#5a4a78'],0,700);stars(cv,220,520,4)
    def m(y,am,c0,sd):return lambda cv:sil(cv,lambda c:hills(c,y,am,'#000000','#000000',sd,0,230,True),c0)
    def peaks(cv):
        for (x,y,s),c in list(zip(FI,('#080a1a','#10152e','#1a2244','#243058','#2e3c68')))[::-1]:cv.drawPath(poly([(x-1500*s-300,1400),(x-420*s,y+260*s),(x-150*s,y+120*s),(x-70*s,y+10),(x+70*s,y+10),(x+200*s,y+150*s),(x+430*s,y+240*s),(x+1500*s+300,1400)]),fillp(c))
    def ad(cv):tint(cv,lambda c:adlan(c,1740,470,.16,1.),'#1a2550',.35);glow(cv,1740,440,120,'#ffd080',.35)
    def fx(cv,t):
        k=smooth(t/3.4);z=1+.06*k
        for i,(x,y,s) in enumerate(FI):
            u=t-.3-i*.5
            if u>0:cv.save();cv.translate(960,540);cv.scale(z,z);cv.translate(-960-20*k,-540);b=1+.5*math.exp(-u*7);flame(cv,x,y+14,s*1.05*b,int(t*12)+i);cv.restore()
        if t>2.75:glow(cv,1740,420,170+60*(t-2.75),'#ffe09a',.5)
    return [Y(sky,(0,0,1.),(0,0,1.03)),Y(ad,(0,0,1.),(-15,0,1.05)),Y(lambda c:mist(c,430,300,'#8a90c8',.4)),Y(peaks,(0,0,1.),(-20,0,1.06))],fx
@shot(4.6,'V. BUGUN',"Oxirgi saf","O'TA KENG: pastda bir qator mitti odam. Tepada butun ekranni qoplagan yelkanlar devori.","Teng emas. Lekin hech kim qochmayapti. G'urur.","Shamol, bayroq shapillashi. Hamma jim turadi.",.7)
def f():
    def sky(cv):grad(cv,['#141a38','#6a3a58','#ff8a4a','#ffcf80'],0,860);glow(cv,960,760,640,'#ffc070',.8)
    def wall(cv):
        for i in range(8):tint(cv,lambda q:ship(q,-60+i*290,740,.92+.1*(i%2),det=False,flip=-1 if i%2 else 1,sail='#8a3040'),'#a8483a',.55)
        for i,x in enumerate((130,560,985,1410,1830)):
            z=1.22 if i!=2 else 1.5;rimc=lambda q:ship(q,x,850,z,det=False,sail='#3a1422',hull='#1c0f18')
            sil(cv,lambda q:ship(q,x,850,z,det=False),'#160a16','#ffb060',(6,-5));cv.saveLayer(None,None);rimc(cv);cv.drawPaint(fillp('#ffffff',1,0,skia.BlendMode.kModulate,lin2((0,250),(0,860),['#c8808a','#5a3a4a'])));cv.restore()
            for mx,h in((-90,430),(90,380)):
                for a,b,q in((-30,-h*.60,22),(56,-h*.60,22),(12,-h*.74,16)):X,Y_=x+(mx+a)*z,850+b*z;glow(cv,X,Y_,q*z*1.7,'#ff9a2a',.5);cv.drawPath(blob(ell(X,Y_,q*z,q*z*.72)),fillp('#ffcf3a'));cv.drawPath(blob(ell(X,Y_,q*z*.22,q*z*.6)),fillp(INK))
    def line(cv):
        def d(c):
            c.drawPath(blob([(-400,880),(400,868),(960,860),(1500,868),(2400,884),(2400,1500),(-400,1500)],.8),fillp('#000000'))
            for i in range(13):x=330+i*105;A(c,'kamonchi' if i==6 else('posbon','posbon2')[i%2],x,872,.165 if i!=6 else .185,al=(-60,140),ar=(70,60),hR='grip',pr=rotp(SPEAR,0) if i!=6 else None)
        sil(cv,d,'#0a0612','#ffd08a',(3,-3))
    return [Y(sky,(0,0,1.),(0,0,1.03)),Y(wall,(0,30,1.),(0,-10,1.14)),Y(lambda c:mist(c,640,260,'#ffb070',.55)),Y(line,(0,0,1.),(0,0,1.05))],lambda cv,t:parts(cv,t,50,'#ffc080',7,.6,(2,6),130)
@shot(3.0,'VI. NAFAS',"Kamon tortiladi","PASTDAN, O'RTA: ota kamonni tortadi. Ortida o'g'li uning kamariga yopishgan.","Kim uchun otayotganini ko'ramiz.","Ip g'ichiri qaytadi (1-kadrdagi tovush).",.75)
def f():
    def bg(cv):grad(cv,['#1a1e40','#8a3a48','#ff8a42','#ffd88a'],0,900);glow(cv,1500,560,560,'#ffd890',.8);[sil(cv,lambda c:ship(c,x,800,s,det=False,flip=-1),'#4a1c30') for x,s in((1180,.8),(1500,1.1),(1830,.9))];cv.drawPath(R(-400,800,2800,700),fillp('#2a1828'))
    boy=lambda c:A(c,'bola',330,1220,1.35,al=(-40,110),ar=(130,-10),hR='grip',fr=2,turn=.6,gx=1,gy=-.4,mouth='SAD',eyes='wide',bl=(.8,-1),br=(.8,-1),light=('#ffb060',1,.4),dark=.1)
    ar=lambda p:(lambda c:archer(c,'kamonchi',720,1230,1.42,p,light=('#ffb060',1,.4),dark=.04))
    a,b=(10,30,1.),(-30,-6,1.12)
    return [Y(bg,(0,0,1.),(-10,0,1.05),blur=13),Y(boy,a,b,blur=2)]+[Y(ar(p),a,b,op=(lambda u,v:lambda t:1. if u<=t<v else 0.)(u,v)) for p,u,v in((.0,0,.5),(.35,.5,.75),(.7,.75,1.05),(1.,1.05,9))],lambda cv,t:parts(cv,t,46,'#ffb060',9,.9,(3,8),120)
@shot(2.8,'VI. NAFAS',"Yana o'sha ko'z","ENG YIRIK: filmning birinchi kadri qaytadi, undan ham yaqin.","Endi biz bu ko'z kimniki va nima uchun ekanini bilamiz. Xuddi shu rasm, boshqa ma'no.","Hamma tovush o'chadi. Uchta yurak urishi. Nafas... to'xtadi.",.6)
def f():
    def tr(cv):bigeye(cv,fleet_refl,0,brow=46)
    return [Y(tr,(-20,10,1.16),(-50,14,1.42))]
@shot(.7,'VI. NAFAS',"O'q bizga","O'q uchi to'g'ri kameraga keladi.","Bo'shalish.","VIZZ! Va mutlaq qora sukut.",.55)
def f():
    def bg(cv):
        cv.drawPath(R(-400,-400,2800,2000),fillp('#ff9a4a'));g=np.random.default_rng(4)
        for i in range(90):a=g.uniform(0,6.28);w=g.uniform(.004,.03);cv.drawPath(poly([(960+math.cos(a)*170,540+math.sin(a)*170),(960+math.cos(a-w)*1700,540+math.sin(a-w)*1700),(960+math.cos(a+w)*1700,540+math.sin(a+w)*1700)]),fillp(['#fff0c0','#6a2030','#2a1028'][i%3],.8))
    def tip(cv):
        for a in(45,135,225,315):t=math.radians(a);O(cv,poly([(960,540),(960+math.cos(t-.24)*330,540+math.sin(t-.24)*330),(960+math.cos(t+.24)*330,540+math.sin(t+.24)*330)]),'#c4473a',18)
        O(cv,poly([(960,300),(1060,540),(960,780),(860,540)]),'#ffffff',22,lin2((860,300),(1060,780),['#ffffff','#a8b8c8','#4a5468']));cv.drawPath(poly([(960,300),(960,780)],False),strokep(14));cv.drawPath(poly([(860,540),(1060,540)],False),strokep(10))
    return [Y(bg,(0,0,1.),(0,0,1.2)),Y(tip,(0,0,.12),(0,0,3.4),ease_=False)],lambda cv,t:flash(cv,(t-.52)*8,'#050308')
@shot(4.4,'VI. NAFAS',"BORONO","QORA EKRAN: nom sukutdan keyin chiqadi. Ortida uchqunlar.","Nafas chiqaramiz. O'ynagimiz keladi.","Bir zarba. Uzoqda Adlan qo'ng'irog'i.",.6)
def f():
    def fx(cv,t):
        a=smooth((t-.9)/.25);z=1.06-.03*min(t,4.4)/4.4;glow(cv,960,540,620,'#c0502a',.28*a);parts(cv,t,50,'#ff9a4a',4,.7,(2,7),40,a=.8*a);cv.save();cv.translate(960,560);cv.scale(z,z);card(cv,'BORONO',0,40,190,a,'#ffdf94',.14);cv.restore();cv.drawPath(R(960-330*a,660,660*a,5),fillp('#e2a93f',a));card(cv,"VATAN UCHUN",960,745,44,smooth((t-1.9)/.6));flash(cv,(t-3.9)*2.2,'#050308')
    return [Y(BLACK)],fx,((.9,20,5),)
