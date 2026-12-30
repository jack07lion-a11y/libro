"""BORONO treyleri: 2-qism kadrlar: saroy, qirg'in, lashkar, jang (18+). Boron qoni qizil, jirkanch qoni qora-yashil."""
from treyler import *
_A=A
def A(cv,who,x,y,s=1.,*a,lean=0,**k):return _A(cv,who,x,y,s,*a,lean=lean/50,**k)
RED,GRN='#a8101c','#2f5a1a'
def splat(cv,x,y,s,sd=1,c=RED,ang=None,drip=True,a=1.,mode=None):
    """qon sachrashi: markaz, uchqunlar, oqma"""
    g=np.random.default_rng(sd);n=11;B=blob([(x+math.cos(i/n*6.283)*s*(.42 if i%2 else g.uniform(.62,1.05)),y+math.sin(i/n*6.283)*s*(.4 if i%2 else g.uniform(.55,.95))) for i in range(n)],.8);q=[B]
    for i in range(26):
        t=(g.uniform(0,6.283) if ang is None else math.radians(ang)+g.normal(0,.36));d=s*g.uniform(.8,2.9);r=s*g.uniform(.03,.17)*(1.3-d/s/3);q.append(blob(ell(x+math.cos(t)*d,y+math.sin(t)*d,r*2.1,r*.8,math.degrees(t))))
    if drip:q+=[capsule((x+k*s,y),(x+k*s,y+s*g.uniform(.9,2.1)),s*.12,s*.08) for k in(-.4,-.05,.36)]
    for p in q:cv.drawPath(p,fillp(c,a,0,mode or skia.BlendMode.kSrcOver))
    if mode is None:cv.save();cv.clipPath(B,True);cv.drawPath(blob(ell(x-s*.25,y-s*.3,s*.3,s*.14,-25)),fillp(mix(c,'#ffffff',.4),.55));cv.restore()
def arcblood(cv,P,w,c=RED,sd=1):
    """qilich izidan uchgan qon yoyi"""
    g=np.random.default_rng(sd);C=np.array([[ (1-t)**2*np.array(P[0])+2*t*(1-t)*np.array(P[1])+t*t*np.array(P[2])] for t in np.linspace(0,1,40)])[:,0]
    for i in range(0,40):r=w*math.sin(math.pi*(i+1)/42)*g.uniform(.45,1.);cv.drawPath(blob(ell(*C[i],r*1.3,r*.8,g.uniform(0,180))),fillp(c))
    for i in range(46):k=g.integers(4,40);o=g.normal(0,w*2.1,2);r=w*g.uniform(.08,.36);cv.drawPath(blob(ell(*(C[k]+o),r*1.5,r,g.uniform(0,180))),fillp(c))
# ---- o'lkalar: yetti rang, yetti qirol
QC=['#24507f','#a83238','#3f7a44','#6a4a94','#c9772c','#2f8f8a','#d8cba8']
person('q1','tall',top='#a83238',top2=GOLD,belt='#4a1a1c',pants='#3b2a30',hair='long',haircol='#1f1512',beard='short',moust='thick',hat='crown',hatcol='#c9d0da',hatcol2='#c4333a',brow='#1f1512')
person('q2','fat',top='#3f7a44',top2=GOLD,coat='#f1e6cb',belt='#7a4a24',hair='curly',haircol='#8a4a20',beard='long',moust='thick',hat='crown',hatcol='#c98a3a',hatcol2='#3f7a44',brow='#8a4a20')
person('q3','woman',top='#6a4a94',top2=GOLD,dress=True,belt=GOLD,hair='long',haircol='#2a1420',hat='crown',hatcol='#e8e0f0',hatcol2='#6a4a94',lashes=True)
person('q4','old',top='#c9772c',coat='#f1e6cb',belt='#5a2f1c',hair='side',haircol='#e4ddd0',beard='long',beardcol='#e4ddd0',moust='thick',hat='turban',hatcol='#e8a04a',brow='#e4ddd0')
person('q5','man',top='#2f8f8a',top2='#f4efe2',belt='#1f4a48',hair='short',haircol='#1a1210',beard='goatee',moust='thin',hat='crown',hatcol='#aebccb',hatcol2='#2f8f8a',brow='#1a1210')
person('q6','tall',top='#d8cba8',top2='#7a5a34',belt='#7a5a34',pants='#5a4a3a',hair='spiky',haircol='#b8b0a4',moust='thick',beardcol='#b8b0a4',hat='crown',hatcol=GOLD,hatcol2='#8a3a2a',brow='#8a8278',nose=1.2)
def banner(cv,x,y,s,c,k=0):
    stick(cv,(x,y),(x,y-520*s),11*s,'#6b4320');O(cv,blob([(x+8*s,y-510*s),(x+120*s,y-(530+14*k)*s),(x+230*s,y-(500-16*k)*s),(x+190*s,y-430*s),(x+236*s,y-360*s),(x+120*s,y-(380+10*k)*s),(x+8*s,y-360*s)],.45),c,max(3,9*s));X,Y_=x+104*s,y-446*s
    for a in range(0,360,45):t=math.radians(a);cv.drawPath(poly([(X+math.cos(t)*28*s,Y_+math.sin(t)*28*s),(X+math.cos(t)*44*s,Y_+math.sin(t)*44*s)],False),strokep(7*s,GOLD if c!=QC[4] else '#fff0c0'))
    cv.drawPath(blob(ell(X,Y_,19*s,19*s)),fillp(GOLD if c!=QC[4] else '#fff0c0'))
def lashkar(cv,y0=430,n=13,x0=-320,x1=2260,back=False,dim=.0,sd=6,prog=1.5,k=13,cell=430):
    """sanoqsiz boron lashkari: bizga qaragan, o'lkalar rangi bo'yicha bo'lingan"""
    g=np.random.default_rng(sd)
    for row in range(n):
        y=y0+row**prog*k;r=7+row*3.5;x=x0+(row%2)*r;hz=1-row/n
        for i in range(7):
            if row%4==1:X=x0+(i+.5)*(x1-x0)/7+g.uniform(-60,60);banner(cv,X,y+r,.12+row*.045,mix(QC[i],'#ffd8a0',.35*hz),i%3-1)
        while x<x1:
            u,v=x+g.uniform(-.16,.16)*r,y+g.uniform(-.25,.25)*r;c=QC[int((u-x0+(960-u)*.25*hz)/(x1-x0)*7)%7];f=lambda q:mix(q,'#ffcf94',.42*hz) if not dim else mix(mix(q,'#ffcf94',.3*hz),'#1a1430',dim);w=max(1.6,r*.12)
            if g.random()<.6:
                L_=r*4.6;cv.drawPath(poly([(u+r*1.1,v+r),(u+r*1.1,v-L_)],False),strokep(max(2,r*.17),f('#5a3820')))
                if r>12:O(cv,poly([(u+r*1.1,v-L_-r*.95),(u+r*1.38,v-L_-r*.1),(u+r*1.1,v-L_+r*.2),(u+r*.82,v-L_-r*.1)]),f('#dfe8f0'),w)
            O(cv,blob([(u-r*1.15,v+r*2.4),(u-r*1.05,v+r*1.1),(u,v+r*.8),(u+r*1.05,v+r*1.1),(u+r*1.15,v+r*2.4)],.6),f(c),w);O(cv,blob(ell(u,v,r,r*.9)),f('#ffffff'),w)
            O(cv,blob([(u-r*1.06,v-r*.2),(u-r*.9,v-r*.95),(u,v-r*1.35),(u+r*.9,v-r*.95),(u+r*1.06,v-r*.2),(u,v-r*.42)],.7),f('#aebccb'),w);cv.drawPath(curve([(u-r*1.02,v-r*.26),(u,v-r*.48),(u+r*1.02,v-r*.26)],False),strokep(max(1.5,r*.16),f(GOLD)))
            if r>13:
                for a in(-1,1):cv.drawPath(blob(ell(u+a*r*.34,v+r*.1,r*.09,r*.13)),fillp(INK));cv.drawPath(poly([(u+a*r*.55,v-r*.18),(u+a*r*.18,v-r*.05)],False),strokep(max(1.5,r*.09)))
                cv.drawPath(poly([(u-r*.2,v+r*.5),(u+r*.2,v+r*.5)],False),strokep(max(1.5,r*.09)))
            x+=r*2.45
def horse(cv,x,y,s,c='#8a5230',ph=0,rider=None,cloth=NAVY,mane='#2a1814'):
    """chopayotgan ot, o'ngga; rider(cv) otdan oldin chiziladi: oyog'i ot ortida qoladi"""
    cv.save();cv.translate(x,y);cv.scale(s,s);w=14;dk=mix(c,'#1a1020',.38)
    F=[[(150,-230),(300,-190),(390,-110)],[(120,-220),(230,-110),(150,-20)]];H=[[(-170,-240),(-290,-150),(-420,-120)],[(-150,-230),(-250,-110),(-330,-10)]]
    if ph:F=[[(150,-230),(210,-120),(110,-90)],[(120,-220),(140,-110),(40,-50)]];H=[[(-170,-240),(-130,-120),(-30,-60)],[(-150,-230),(-190,-120),(-90,-20)]]
    def leg(P,cc):
        a,b,d=map(np.array,P);O(cv,limb(a,b,d,92,40)[0],cc,w);v=(d-b)/np.hypot(*(d-b));n=np.array([-v[1],v[0]]);O(cv,poly([d-v*12+n*24,d+v*34+n*32,d+v*34-n*28,d-v*12-n*22]),'#2a2024',w*.8)
    leg(F[0],dk);leg(H[0],dk);O(cv,blob([(-215,-330),(-330,-390),(-470,-340),(-560,-250),(-450,-270),(-400,-220),(-320,-270),(-220,-270)],.8),mane,w)
    if rider:rider(cv)
    sh=lin2((0,-420),(0,-150),[mix(c,'#ffe0b0',.32),c,dk])
    O(cv,blob([(150,-190),(230,-300),(300,-470),(330,-560),(392,-622),(404,-560),(500,-470),(520,-420),(480,-392),(404,-420),(350,-360),(290,-230)],.75),'#ffffff',w,sh)
    O(cv,blob([(-235,-290),(-190,-372),(-60,-352),(80,-352),(210,-380),(270,-300),(240,-200),(110,-160),(-90,-168),(-200,-190)],.9),'#ffffff',w,sh)
    cv.drawPath(blob([(215,-360),(285,-440),(262,-300),(200,-230),(180,-300)],.8),fillp(mix(c,'#ffe0b0',.12)))
    O(cv,blob([(384,-640),(330,-620),(290,-560),(210,-560),(262,-510),(170,-470),(232,-430),(130,-390),(214,-370),(262,-430),(304,-520),(344,-580)],.6),mane,w)
    cv.drawPath(blob(ell(418,-530,11,15)),fillp(INK));cv.drawPath(curve([(396,-556),(420,-560),(440,-546)],False),strokep(9));cv.drawPath(blob(ell(496,-440,7,9)),fillp(INK));cv.drawPath(curve([(470,-404),(486,-414),(500,-412)],False),strokep(8))
    cv.drawPath(curve([(372,-590),(420,-480),(410,-424)],False),strokep(13,'#c4473a'));cv.drawPath(curve([(430,-430),(300,-380),(120,-400)],False),strokep(9,'#5a2a1c'))
    O(cv,blob([(-120,-372),(110,-372),(130,-230),(0,-206),(-130,-232)],.4),cloth,w);cv.drawPath(curve([(-112,-246),(0,-224),(116,-246)],False),strokep(11,GOLD))
    if rider:O(cv,limb((-6,-350),(80,-270),(50,-180),78,56)[0],'#4a3a34',w);O(cv,blob([(20,-190),(80,-196),(140,-160),(130,-132),(30,-134)],.7),'#5a3218',w)
    leg(H[1],c);leg(F[1],c);cv.restore()
def dust(cv,x,y,s,c,a=.6,sd=1):
    g=np.random.default_rng(sd)
    for i in range(14):r=s*g.uniform(40,120);cv.drawPath(blob(ell(x+s*g.uniform(-380,300),y-s*g.uniform(0,120),r,r*.7)),fillp(c,a*g.uniform(.4,1),14*s))
def body(cv,who,x,y,s,a=88,**k):cv.save();cv.translate(x,y);cv.rotate(a);A(cv,who,0,0,s,**{**dict(eyes='shut',mouth='O',al=(-120,60),ar=(110,100),hl='open',hR='open'),**k});cv.restore()
def fighters(cv,y,s,n,sd,c,rim):
    """uzoqdagi jang silueti"""
    g=np.random.default_rng(sd)
    def d(q):
        for i in range(n):
            x=-80+i*2080/n+g.uniform(-20,20);j=i%2;A(q,('jir','jir2')[i%4//2] if j else('posbon','posbon2')[i%4//2],x,y+g.uniform(-14,14),s*(.9 if j else 1),al=(-100,g.uniform(-120,60)),ar=(110,g.uniform(-170,40)),hR='grip',pr=rotp((CLUB,SABER)[i%3>0] if j else(SPEAR,SABER)[i%3>0],g.uniform(-60,60)),lean=g.uniform(-14,14))
    sil(cv,d,c,rim,(4,-4))
def fires(cv,P):[(glow(cv,x,y-60*s,260*s,'#ff7a2a',.6),flame(cv,x,y,s,int(x))) for x,y,s in P]
# ================================================================= KADRLAR
@shot(5.6,'II. TINCH YURT',"Adolat saroyi","MARKAZIY SIMMETRIYA: kamera xalq orasidan taxtga suziladi. Ikki yonda o'lka qirollari.","Kuch va tartib. Bu yirik davlat: bosh podshoh, olti o'lka qiroli, ularning bayroqlari, xalq.","Zal aks-sadosi, uzoqda karnay.",.6)
def f():
    def bg(cv):
        grad(cv,['#5a3828','#a8703c','#e8b468'],0,820);O(cv,poly([(700,-300),(1220,-300),(1220,560),(960,650),(700,560)]),'#ffffff',12,lin2((0,0),(0,650),['#1c3a68','#2f66a0']))
        for a in range(0,360,30):t=math.radians(a);cv.drawPath(poly([(960+math.cos(t-.11)*88,170+math.sin(t-.11)*88),(960+math.cos(t)*150,170+math.sin(t)*150),(960+math.cos(t+.11)*88,170+math.sin(t+.11)*88)]),fillp(GOLD))
        O(cv,blob(ell(960,170,70,70,n=20)),GOLD,10)
        for i,(x,w) in enumerate(((600,50),(430,72),(200,104),(-90,150))):
            for sg in(-1,1):
                X=960+sg*(960-x);yb=640+i*70;O(cv,R(X-w/2,-300,w,yb+300),'#ffffff',10,lin2((X-w/2,0),(X+w/2,0),['#fbeccb','#d8b07a','#8a5a3a'] if sg<0 else['#a87a4a','#d8b07a','#fbeccb']));O(cv,R(X-w*.7,yb-16,w*1.4,30+i*6),GOLD,9);c=QC[1+i+(3 if sg>0 else 0)] if i<3 else None
                if c:O(cv,poly([(X-w*.42,90-i*20),(X+w*.42,90-i*20),(X+w*.42,330+i*30),(X,390+i*36),(X-w*.42,330+i*30)]),c,8)
    def fl(cv):
        cv.drawPath(poly([(480,640),(1440,640),(2700,1500),(-780,1500)]),fillp('#ffffff',shader=lin2((0,640),(0,1080),['#c08850','#5a2f1c'])));O(cv,poly([(840,640),(1080,640),(1420,1500),(500,1500)]),'#a8323a',10);[rough(cv,[(960+a*104,650),(960+a*410,1480)],10,GOLD,3) for a in(-1,1)]
        for i in range(3):O(cv,R(740-i*36,560+i*32,440+i*72,34),'#ffffff',9,lin2((740,0),(1180,0),['#fff0cc','#d8a868','#9a6a40']))
        O(cv,blob([(836,560),(826,330),(880,250),(960,216),(1040,250),(1094,330),(1084,560)],.6),GOLD,11);A(cv,'podsho',960,576,.52,al=(-120,60),ar=(150,20),hR='grip',pr=rotp(SPEAR,0),mouth='M',eyes='dot')
        for i,(q,x,y,s) in enumerate((('q3',690,720,.50),('q5',1230,720,.50),('q2',500,820,.62),('q4',1420,820,.64),('q1',280,960,.76),('q6',1650,960,.76))):A(cv,q,x,y,s,al=(-40,150),ar=(50,150),turn=.7 if x<960 else -.7,gx=.8 if x<960 else -.8,eyes='dot',mouth='M' if i%2 else 'SMILE')
    def fg(cv):sil(cv,lambda c:[A(c,w,x,1420,1.0) for w,x in(('dehqon',120),('ona',560),('bobo2',1360),('posbon',1800))]+[A(c,'bola',980,1330,.9)],'#1a0e14','#ffcf8a',(3,-7))
    return [Y(bg,(0,0,1.02),(0,10,1.06)),Y(fl,(0,0,1.02),(0,0,1.10)),Y(fg,(0,30,1.),(0,120,1.2),blur=9)],lambda cv,t:(ray(cv,300,-200,'#ffe0a0',.09,[52,60,70]),ray(cv,1620,-200,'#ffe0a0',.09,[110,120,128]),parts(cv,t,40,'#ffe8b0',3,.2,(2,6),10))
@shot(3.4,'III. YUZ YIL OLDIN',"Chodir matosida","SOYA TEATRI: qirg'inni ko'rmaymiz, faqat chodir matosidagi soyani. Bir zarba, mato qizaradi.","Eng qattiq zarba tomoshabinning o'z xayolida bo'ladi. Bu 18+ film ekani shu yerda bilinadi.","Olov, uzoq faryod. Tig' ovozi. Birdan jim.",.8)
def f():
    def tent(cv):
        cv.drawPath(R(-400,-400,2800,2000),fillp('#ffffff',shader=rad((1000,560),1100,[(1.,.80,.42,1),(.93,.47,.18,1),(.42,.14,.12,1)],[0,.45,1])));[cv.drawPath(curve([(x,-300),(x+(x-960)*.12,500),(x+(x-960)*.3,1400)],False),strokep(w,'#6a2418',.5)) for x,w in((180,16),(560,9),(960,20),(1380,9),(1760,16))]
        for i in range(7):y=120+i*150;cv.drawPath(curve([(-100,y+30),(960,y),(2020,y+30)],False),strokep(3,'#8a3a20',.35))
        [cv.drawPath(blob(ell(960,120+i*130,9,9)),fillp('#4a1814')) for i in range(8)]
    def man(cv):sil(cv,lambda c:A(c,'qabila',560,1010,1.15,al=(-90,-60),ar=(130,-130),hl='open',hR='open',lean=-16,hr=-12),'#2a0a10')
    def jr(ang,dy):return lambda cv:sil(cv,lambda c:A(c,'jbosh',1290,1050,1.32,al=dy,ar=(120,60),hl='grip',pl=rotp(SABER,ang),lean=-9),'#1c060c')
    on=lambda a,b:(lambda t:1. if a<=t<b else 0.)
    bl=lambda cv:(splat(cv,600,430,210,4,'#8a0c16',200),splat(cv,250,250,90,8,'#8a0c16',200),splat(cv,900,640,70,2,'#8a0c16'))
    sm=lambda c:c.saveLayer(None,None)
    return [Y(tent,(0,0,1.),(0,0,1.06)),Y(man,(0,0,1.),(0,0,1.06),blur=3,op=on(0,2.05)),Y(jr(40,(-70,-250)),(0,0,1.),(-20,0,1.06),blur=3,op=on(0,1.95)),Y(jr(-110,(-240,40)),(-60,0,1.),(-60,0,1.06),blur=3,op=on(1.95,9)),Y(bl,(0,0,1.),(0,0,1.06),op=on(2.0,9))],lambda cv,t:(glow(cv,1000,620,520+30*math.sin(t*9),'#ffb050',.16),flash(cv,.9-(t-1.95)*7 if t>1.95 else 0,'#ffe0b0')),((1.97,26,5),)
@shot(3.8,'III. YUZ YIL OLDIN',"Qizil suv","AYNAN 'Tushgan yulduz' KOMPOZITSIYASI: o'sha qirg'oq, o'sha tog'. Faqat suv qizil.","Yulduzga qo'l cho'zgan joyimiz endi jang emas, qirg'in maydoni.","Qarg'alar. Suv sekin uriladi.",.6)
def f():
    def sky(cv):grad(cv,['#1a1420','#5a2a2e','#c06a48','#e8a868'],0,700);glow(cv,1240,640,360,'#ffb060',.7);[smoke(cv,x,640,s,'#1a1018',.8) for x,s in((380,1.3),(1560,1.6),(980,.9))]
    def land(cv):
        sil(cv,lambda c:hills(c,640,60,'#000000','#000000',7,0,170,True),'#2a141c');tint(cv,lambda c:ufo(c,1500,470,.55,8,legs=True),'#1a0e18',.8);cv.drawPath(R(-400,690,2800,900),fillp('#ffffff',shader=lin2((0,690),(0,1080),['#c85a3a','#7a1018','#3a060e'])));g=np.random.default_rng(4);[rough(cv,[(x,y),(x+60,y-3),(x+130,y)],3+(y-690)*.012,'#ff9a6a',i,True,.45) for i,(x,y) in enumerate(zip(g.uniform(-100,1900,70),g.uniform(700,1060,70)))]
    def dead(cv):
        def d(c):
            for x,y,s,a in((330,790,.34,86),(820,768,.28,-84),(1350,800,.38,92),(1700,772,.28,-88)):body(c,'qabila',x,y,s,a)
            for x,y,h,a in((560,800,190,12),(1130,790,160,-9),(1520,830,230,17),(980,850,200,5)):t=math.radians(a);c.drawPath(poly([(x,y),(x+math.sin(t)*h,y-math.cos(t)*h)],False),strokep(8,'#000000'));c.drawPath(poly([(x+math.sin(t)*h-9,y-math.cos(t)*h),(x+math.sin(t)*(h+40),y-math.cos(t)*(h+40)),(x+math.sin(t)*h+9,y-math.cos(t)*h)]),fillp('#000000'))
        sil(cv,d,'#14060c','#ff8a5a',(3,-3))
    def fg(cv):
        def d(c):
            c.drawPath(blob([(-400,1000),(200,930),(700,900),(1100,960),(1500,1060),(2400,1100),(2400,1500),(-400,1500)],.7),fillp('#000000'));body(c,'qabila',620,960,.72,90,pl=None);c.drawPath(poly([(900,980),(1010,600)],False),strokep(13,'#000000'));c.drawPath(poly([(990,610),(1030,530),(1026,618)]),fillp('#000000'))
            for x,y in((250,905),(1180,955)):c.drawPath(blob([(x-34,y+2),(x-6,y-30),(x+20,y-48),(x+46,y-38),(x+26,y-26),(x+14,y),(x-50,y+16)],.8),fillp('#000000'))
        sil(cv,d,'#0a0408','#ff9a6a',(4,-5))
    return [Y(sky,(0,0,1.),(0,-10,1.04)),Y(land,(0,0,1.),(0,-6,1.06)),Y(dead,(0,0,1.),(0,-4,1.08)),Y(fg,(0,0,1.),(-26,0,1.12))],lambda cv,t:([bird(cv,700+t*50+a,220+b+math.sin(t*3+a)*10,1.1) for a,b in((0,0),(120,50),(260,-20),(420,60))],parts(cv,t,40,'#c8b0a0',5,.4,(2,6),60,skia.BlendMode.kSrcOver,.6))
@shot(3.6,'V. BUGUN',"Birinchi qon","YELKA BALANDLIGIDA, KAMERA YUGURADI: qirg'oq qishlog'i yonmoqda. Soqchi bolani to'sib oldinga chiqadi.","Endi yopiq soya emas. Qilich tegadi, qon otiladi. Bola hammasini ko'radi.","Tig' shaqillashi, olov, bo'g'iq nafas.",.6)
def f():
    def bg(cv):grad(cv,['#140c1c','#5a1e24','#e8642a'],0,760);[smoke(cv,x,520,1.5,'#1a0e16') for x in(260,900,1650)];[house(cv,x,740,w,h,'#7a4a3a',i+3,None,.9) for i,(x,w,h) in enumerate(((170,260,300),(620,200,220),(1330,220,260),(1740,280,330)))];fires(cv,((140,480,1.),(640,560,.7),(1360,520,.8),(1760,450,1.1)));fighters(cv,790,.34,12,3,'#1a0a12','#ff8a3a')
    def mid(cv):ground(cv,800,'#6a3428','#1e0e14',5,True);cv.drawPath(blob(ell(1080,980,300,40)),fillp('#7a0c14'));splat(cv,1180,960,60,5,RED,20,False)
    def duel(cv):
        A(cv,'jir2',620,990,1.12,al=(-110,60),ar=(230,-60),hR='grip',fr=2,pr=rotp(SABER,78),mouth='GRIN',turn=.6,gx=1,lean=12,light=('#ff9a4a',-1,.36),dark=.12);A(cv,'posbon',1190,1000,1.02,al=(-120,40),ar=(130,-50),hl='open',hR='open',mouth='A',eyes='squeeze',turn=-.5,lean=17,hr=14,bl=(.8,-.6),br=(.8,-.6),light=('#ff9a4a',1,.30),dark=.05)
        arcblood(cv,[(1000,640),(1160,330),(1430,430)],24,RED,3);splat(cv,1110,720,52,3,RED,-60)
    def kid(cv):A(cv,'bola',1610,1130,1.2,al=(-10,40),ar=(10,40),hl='fist',hR='fist',fl=2,fr=2,mouth='O',eyes='tiny',turn=-.5,gx=-1,bl=(1,-1),br=(1,-1),light=('#ff9a4a',-1,.36),dark=.15)
    return [Y(bg,(40,0,1.02),(-40,0,1.08),blur=6),Y(mid,(30,0,1.),(-30,0,1.08)),Y(duel,(60,0,1.),(-60,0,1.12)),Y(kid,(110,0,1.),(-60,0,1.16),blur=2)],lambda cv,t:parts(cv,t,60,'#ff9a3a',4,1.,(2,8),120),((1.4,18,5),)
@shot(5.4,'VI. LASHKAR',"Yetti qo'l, bitta xarita","TIK TEPADAN: dumaloq stolda Borono xaritasi. Har qirol o'z donasini suradi: otliq, kamonchi, devor, kema.","Bu shunchaki urush emas, bu o'yin: har qirolning o'z vazifasi va strategiyasi bor. O'yin tili shu kadrda tug'iladi.","Yog'och donalar taqillashi, har qo'lga bitta zarba.",.7)
def f():
    def tb(cv):
        cv.drawPath(R(-400,-400,2800,2000),fillp('#1c1014'));O(cv,blob(ell(960,540,900,640,n=36)),'#ffffff',18,rad((960,480),900,[(.66,.42,.22,1),(.44,.25,.14,1),(.2,.1,.08,1)],[0,.6,1]));[cv.drawPath(blob(ell(960,540,900*k,640*k,n=36)),strokep(5,'#2a140e',.4)) for k in(.96,.8)]
        O(cv,poly([(360,170),(1560,150),(1590,920),(340,935)]),'#ffffff',10,rad((960,500),800,[(.98,.91,.72,1),(.90,.76,.50,1),(.62,.44,.26,1)],[0,.6,1]));g=np.random.default_rng(2)
        for i in range(40):x,y=g.uniform(400,1540),g.uniform(200,890);rough(cv,[(x,y),(x+24,y-6),(x+48,y)],3,'#5a90a0',i,True,.6)
        P=[(560,520),(620,360),(800,290),(980,320),(1130,270),(1300,360),(1360,520),(1280,690),(1100,780),(900,740),(760,800),(620,690)];B=blob(P);O(cv,B,'#c8bc7a',9);cv.save();cv.clipPath(B,True)
        for (a,b),c in zip(((640,460),(800,370),(1000,380),(1220,400),(1240,640),(1000,680),(740,680)),QC):cv.drawPath(blob(ell(a,b,150,120)),fillp(c,.42,16))
        [rough(cv,q,4,'#5a3a20',i,True,.8) for i,q in enumerate(([(700,280),(730,500),(640,760)],[(900,300),(900,460),(1000,540),(1120,800)],[(1110,280),(1090,440),(1000,540)],[(730,500),(900,460)],[(1090,440),(1380,560)]))];cv.restore();cv.drawPath(B,strokep(9))
        for x,y in((820,560),(850,535),(880,560),(1180,520),(1210,495),(1240,520)):O(cv,poly([(x-24,y+20),(x,y-24),(x+24,y+20)]),'#a89878',5)
        adlan(cv,985,560,.15,.3);[O(cv,poly([(x,y),(x+44,y+14),(x+4,y+34),(x+12,y+16)]),'#7a1420',6) for x,y in((1420,330),(1450,400),(1410,470),(1460,540),(1430,620),(1480,470),(1480,350))];rough(cv,[(1400,480),(1340,500),(1290,520)],9,'#b01420',3)
        stick(cv,(1330,490),(1390,380),12,'#4a2a20');O(cv,poly([(1318,512),(1322,470),(1342,482)]),'#dfe8f0',6)
    def pc(cv,x,y,c,k):
        cv.drawPath(blob(ell(x+12,y+26,40,18)),fillp('#1a0e0a',.5,6));O(cv,blob(ell(x,y+20,36,17)),mix(c,'#000000',.25),7)
        if k==0:O(cv,blob([(x-20,y+16),(x-22,y-20),(x-4,y-52),(x+30,y-40),(x+34,y-24),(x+10,y-22),(x+18,y+16)],.6),c,7)
        elif k==1:O(cv,poly([(x-22,y+18),(x-22,y-40),(x-8,y-40),(x-8,y-28),(x+8,y-28),(x+8,y-40),(x+22,y-40),(x+22,y+18)]),c,7)
        else:O(cv,blob([(x-20,y+16),(x-12,y-14),(x+12,y-14),(x+20,y+16)],.5),c,7);O(cv,blob(ell(x,y-30,18,18)),c,7)
    HN=[(330,-140,690,390,1,'grip'),(960,-240,900,300,2,'grip'),(1640,-160,1230,360,3,'grip'),(2120,520,1420,640,4,'point'),(1660,1260,1190,740,5,'grip'),(930,1330,900,740,6,'grip'),(-180,700,590,600,0,'fist')]
    def hd(i):
        x0,y0,x1,y1,c,kd=HN[i]
        def d(cv):
            a=math.degrees(math.atan2(y1-y0,x1-x0));v=np.array([x1-x0,y1-y0],float);v/=np.hypot(*v);e=np.array([x1,y1])-v*70;n=np.array([-v[1],v[0]]);cv.drawPath(limb((x0+20,y0+30),((x0+e[0])/2+20,(y0+e[1])/2+34),(e[0]+20,e[1]+34),150,100)[0],fillp('#1a0e0a',.45,14))
            if kd!='point':pc(cv,x1+v[0]*46,y1+v[1]*46,QC[c],i%3)
            O(cv,limb((x0,y0),((x0+e[0])/2,(y0+e[1])/2),tuple(e),160,104)[0],QC[c],13);O(cv,poly([e-v*34+n*62,e+v*6+n*58,e+v*6-n*58,e-v*34-n*62]),GOLD,10);h,cr=cast2.paw(kd,62,a,1 if x0<960 else -1,(x1,y1));O(cv,h,'#ffffff',12);[cv.drawPath(curve(l,False),strokep(8)) for l in cr]
        return d
    L=[Y(tb,(0,0,1.),(0,0,1.07))]
    for i in range(7):v=np.array([HN[i][0]-HN[i][2],HN[i][1]-HN[i][3]],float);v=v/np.hypot(*v)*260;L.append(Y(hd(i),(v[0],v[1],1.),(0,0,1.07),op=step(.3+i*.35,.5+i*.35)))
    return L,lambda cv,t:(glow(cv,960,420,560+14*math.sin(t*8),'#ffb050',.22),),tuple((.45+i*.35,5,8) for i in range(7))
@shot(6.4,'VI. LASHKAR',"Sanoqsiz","TEPAGA KO'TARILUVCHI KRAN ('Millionlar' kadrining javobi): avval otliq podshoh, keyin ufqqacha lashkar.","Yakka emasmiz. Yetti rang, yetti o'lka, bitta yurt. Ter bosadi, badan jimirlaydi.","Bitta karnay, keyin yuz mingta nayza: DUM. DUM.",.85)
def f():
    def sky(cv):grad(cv,['#2a4a80','#8a88a8','#ffc890','#ffe6b0'],0,440);glow(cv,960,360,620,'#fff0c0',.8);[cloud(cv,x,y,s,'#ffe6c8','#c88a88',.9) for x,y,s in((260,120,1.6),(1000,60,1.2),(1660,150,1.8))]
    def far(cv):tint(cv,lambda c:(hills(c,410,40,'#8a8aa8','#6a6a88',5,5,150),adlan(c,960,420,.34,.6)),'#ffcf94',.4);cv.drawPath(R(-400,425,2800,1200),fillp('#ffffff',shader=lin2((0,425),(0,900),['#d8a878','#4a3a34'])))
    def king(cv):
        def d(c):
            horse(c,900,1110,.86,'#e8e0d4',0,lambda q:A(q,'podsho',-10,-190,.86,al=(-60,60),ar=(170,-190),hR='grip',fr=2,pr=rotp(SABER,14),turn=.3),'#a83238','#b8b0a4')
        graded(cv,d,900,1110,900,('#ffd090',1,.36),.18)
    return [Y(sky,(0,-60,1.05),(0,0,1.02)),Y(far,(0,30,1.02),(0,0,1.02)),Y(lambda c:lashkar(c,440,14),(0,280,1.06),(0,0,1.02)),Y(lambda c:mist(c,370,190,'#ffdca8',.6),(0,60,1.),(0,0,1.)),Y(king,(0,-60,1.4),(0,30,.92))],lambda cv,t:(ray(cv,960,330,'#ffe0a0',.05,[i*30+t*2 for i in range(12)]),parts(cv,t,50,'#ffe0a0',4,.5,(2,6),70)),((4.2,9,5),(4.9,11,5),(5.6,13,5))
@shot(3.6,'VI. LASHKAR',"Podshoh so'zi","PASTDAN YUQORIGA, YIRIK: podshoh osmonga suyangan, ortida yetti bayroq.","U buyurmaydi, iltimos qiladi. Shuning uchun ortidan borishadi.","Ovoz maydonda aks sado beradi. Javob: yuz ming tomoq.",.7)
def f():
    def bg(cv):cv.save();cv.rotate(5,960,540);grad(cv,['#24407a','#a87a8a','#ffc080'],0,1000);glow(cv,560,700,560,'#ffe0a0',.8);[cloud(cv,x,y,s,'#ffdcc0','#b87a80') for x,y,s in((300,240,1.8),(1500,160,2.1))];cv.restore()
    def bn(cv):[banner(cv,x,y,s,QC[i],i%3-1) for i,(x,y,s) in enumerate(((40,1000,1.2),(300,1060,1.5),(560,980,1.1),(1180,1000,1.2),(1400,1080,1.6),(1690,1010,1.3),(860,960,.9)))]
    def kg(cv):cv.save();cv.rotate(4,960,540);A(cv,'podsho',900,1420,1.85,al=(-120,60),hl='fist',ar=(190,-150),hR='grip',fr=2,pr=rotp(SABER,20),mouth='A',eyes='angry',bl=(-.4,.7),br=(-.4,.7),turn=.2,gx=.4,pitch=-.2,light=('#ffd090',-1,.40),dark=.03);cv.restore()
    return [Y(bg,(0,0,1.),(0,20,1.05),blur=10),Y(bn,(0,30,1.),(0,-10,1.08),blur=3),Y(kg,(0,40,1.),(0,0,1.12))],lambda cv,t:parts(cv,t,50,'#ffe0a0',6,.8,(2,7),110)
@shot(4.6,'VII. JANG',"Ikki daryo","JUDA KENG, YONDAN: chapda tong va Borono, o'ngda qora osmon va jirkanchlar. O'rtada bo'sh yer.","Bo'ron oldidan sukut. Shu bo'shliq hozir qonga to'ladi.","Shamol. Bitta ot kishnaydi. Qolgani jim.",.6)
def f():
    def sky(cv):cv.drawPath(R(-400,-400,2800,2000),fillp('#ffffff',shader=lin2((100,0),(1820,0),['#ffdc9a','#f0a070','#7a3440','#1c0c18'],[0,.4,.62,1.])));glow(cv,240,470,420,'#fff0c0',.9);[cloud(cv,x,y,s,a,b) for x,y,s,a,b in((300,170,1.5,'#fff0d8','#e8a888'),(820,110,1.1,'#ffd8b8','#c87a70'),(1350,130,2.2,'#3a1a26','#1a0a12'),(1780,220,2.6,'#241018','#100610'))]
    def far(cv):tint(cv,lambda c:adlan(c,250,560,.36,.5),'#ffd8a0',.45);[spire(cv,x,560,w,h,x,'#1c0f1a') for x,w,h in((1560,110,260),(1700,140,330),(1850,110,240))];[tint(cv,lambda c:ship(c,x,590,.42,det=False),'#1a0c16',.75) for x in(1280,1420)];cv.drawPath(R(-400,555,2800,1100),fillp('#ffffff',shader=lin2((200,0),(1800,0),['#c89a60','#8a5a40','#3a1c22','#160a12'])))
    def left(cv):cv.save();lashkar(cv,590,10,-420,640,k=15,sd=4);cv.restore()
    def right(cv):cv.save();cv.clipPath(poly([(2400,-400),(1230,-400),(1230,570),(1110,1500),(2400,1500)]),True);horde(cv,590);cv.restore()
    def lead(cv):
        horse(cv,700,960,.42,'#e8e0d4',1,lambda q:A(q,'podsho',-10,-190,.86,al=(-60,60),ar=(190,-60),hR='grip',fr=2,pr=rotp(SABER,60),turn=.6),'#a83238','#b8b0a4');A(cv,'jbosh',1275,985,.62,al=(-190,-110),hl='grip',ar=(150,60),pl=rotp(CLUB,-30),mouth='GRIN',turn=-.6,gx=-1,light=('#ff8a4a',1,.3),dark=.2)
    return [Y(sky,(0,0,1.),(0,0,1.03)),Y(far,(0,0,1.),(0,0,1.05)),Y(left,(-120,0,1.),(0,0,1.06)),Y(right,(120,0,1.),(0,0,1.06)),Y(lead,(0,0,1.),(0,0,1.1))],lambda cv,t:parts(cv,t,50,'#ffc890',4,.2,(2,6),150)
@shot(2.4,'VII. JANG',"O'q yomg'iri","O'QLAR BILAN BIRGA: minglab o'q quyoshni to'sadi, pastda jirkanchlar boshini ko'taradi.","«O'q otish san'ati» shu. Bir odamning nafasi minglab odamniki bo'ldi.","Minglab ip birdan: SHSHUX. Keyin hushtak.",.6)
def f():
    def sky(cv):grad(cv,['#3a2038','#c05a3a','#ffb868'],-100,900);glow(cv,420,260,520,'#ffe6a8',.95);cv.drawPath(blob(ell(420,260,120,120,n=24)),fillp('#fff8e0'))
    def ar(n,s,sd,c=None):
        def d(cv):
            g=np.random.default_rng(sd)
            for i in range(n):
                x,y=g.uniform(-200,1900),g.uniform(-250,760);x-=y*.4;q=lambda c_:arrowp(c_,(x,y),(x+230*s,y+150*s),s)
                (sil(cv,q,c) if c else q(cv))
        return d
    def low(cv):horde(cv,830);[A(cv,w,x,1330,.95,al=(-90,-90),ar=(100,-70),hl='open',hR='open',mouth='A',eyes='tiny',pitch=-.6,gx=-.5,gy=-1,light=('#ffb060',-1,.36),dark=.25) for w,x in(('jir',420),('jir2',1010),('jir',1600))]
    return [Y(sky),Y(ar(110,.34,1,'#3a1a24'),(-170,-110,1.),(170,110,1.),ease_=False),Y(low,(0,60,1.),(0,0,1.05)),Y(ar(20,.8,2),(-380,-250,1.),(300,196,1.),ease_=False),Y(ar(4,2.2,5),(-900,-590,1.),(700,456,1.),blur=8,ease_=False)]
@shot(3.2,'VII. JANG',"Otliqlar","OT BILAN YONMA-YON: kamera to'zon ichida. Qahramon egardan turib kamon tortadi.","Tezlik, erkinlik. O'yinning asosiy his-tuyg'usi: ot ustida o'q otish.","Tuyoqlar yurak urishiga aylanadi.",.6)
def f():
    def bg(cv):grad(cv,['#5a3a58','#e8885a','#ffd08a'],0,700);glow(cv,1500,460,460,'#fff0b8',.8);hills(cv,620,40,'#8a5a50','#5a3a3c',3,0);lashkar(cv,600,5,k=14,dim=.25);cv.drawPath(R(-400,735,2800,900),fillp('#ffffff',shader=lin2((0,735),(0,1080),['#b8784a','#5a3024'])))
    sp=lambda q:A(q,'posbon',-10,-190,.86,al=(-50,60),ar=(170,-30),hR='grip',fr=2,pr=rotp(SPEAR,72),mouth='A',eyes='angry',turn=.6,gx=1,lean=8)
    def mid(cv):horse(cv,330,900,.56,'#5a3a2c',1,sp,QC[1]);horse(cv,1500,890,.54,'#c8a070',0,sp,QC[2]);dust(cv,300,910,.8,'#ffd8a0',.6,2);dust(cv,1420,900,.8,'#ffd8a0',.6,3)
    def hero(ph,dy):
        return lambda cv:graded(cv,lambda c:horse(c,880,1010+dy,.98,'#7a4226',ph,lambda q:archer(q,'kamonchi',-20,-200,.98)),900,1010,1150,('#ffd090',1,.3),.04)
    osc=lambda j:(lambda t:1. if int(t*7)%2==j else 0.)
    def fg(cv):g=np.random.default_rng(2);[rough(cv,[(x,1330),(x-60,1080),(x-190,980-g.uniform(0,90))],24,'#1a0e14',i,True) for i,x in enumerate(range(-100,2200,95))]
    return [Y(bg,(80,0,1.04),(-80,0,1.04),blur=7),Y(mid,(-40,0,1.),(40,0,1.)),Y(hero(0,0),(-20,0,1.),(30,0,1.05),op=osc(0)),Y(hero(1,-16),(-20,0,1.),(30,0,1.05),op=osc(1)),Y(lambda c:(dust(c,420,1070,1.3,'#ffd8a0',.6,5),dust(c,1150,1090,.8,'#ffd8a0',.4,6))),Y(fg,(700,0,1.),(-700,0,1.),blur=16,ease_=False)],lambda cv,t:parts(cv,t,50,'#ffe0a0',7,.3,(2,8),-420)
@shot(1.3,'VII. JANG',"Tegdi","ZARBGA MOS KESIM: o'q ekranni kesib o'tib jirkanchning ko'ziga sanchiladi.","Birinchi javob. Yuz yillik qarz.","TUQ. Xirillash.",.6)
def f():
    def bg(cv):grad(cv,['#2a1018','#8a2a20','#ff8a3a'],0,1000);fighters(cv,960,.7,8,5,'#2a0e14','#ff9a4a')
    def j(cv):
        cv.save();cv.rotate(9,960,540);A(cv,'jir',1010,1290,2.0,al=(-150,-60),ar=(160,-40),hl='open',hR='open',mouth='A',eyes='tiny',turn=.1,lean=10,hr=12,light=('#ffa04a',-1,.36),dark=.05);cv.restore()
        splat(cv,880,480,84,6,GRN,205);arcblood(cv,[(860,470),(560,220),(330,420)],26,GRN,4);arrowp(cv,(330,330),(820,470),1.5)
    return [Y(bg,(0,0,1.),(20,0,1.05),blur=10),Y(j,(-40,0,1.),(40,0,1.1))],lambda cv,t:flash(cv,.8-t*9,'#fff0d0'),((0,30,6),)
@shot(3.4,'VII. JANG',"To'qnashuv","OLOMON ICHIDA, QO'LDA TUTILGAN KAMERA: qahramon qilich bilan. Ob'ektivga qon sachraydi.","Go'zallik tugadi. Urush iflos, tor va qonli. Biz ham ichidamiz.","Temir, baqiriq, keyin hammasi suv ostidagidek bo'g'iladi.",.55)
def f():
    def bg(cv):grad(cv,['#1c1018','#7a2a22','#ff8a3a','#ffc070'],0,760);[smoke(cv,x,520,1.6,'#1a0e14') for x in(150,1000,1750)];fighters(cv,730,.36,16,8,'#3a141c','#ffb060');fires(cv,((330,700,.6),(1580,690,.7)))
    def mid(cv):fighters(cv,900,.62,9,4,'#1a0a12','#ff9a4a');cv.drawPath(R(-400,900,2800,800),fillp('#ffffff',shader=lin2((0,900),(0,1080),['#4a1a1a','#1a080c'])))
    def hero(cv):
        cv.drawPath(blob(ell(900,1010,460,44)),fillp('#6a0a12'));tint(cv,lambda c:(body(c,'jir2',250,1060,.8,84,mouth='GASP'),body(c,'posbon2',1560,1060,.8,-84)),'#1a0a10',.35);splat(cv,470,1030,50,2,GRN,None,False);splat(cv,1390,1040,60,3,RED,None,False)
        A(cv,'jir',1290,1010,1.18,al=(-150,-80),ar=(140,-120),hl='open',hR='grip',pr=rotp(CLUB,50),mouth='GASP',eyes='tiny',turn=-.3,lean=16,hr=16,light=('#ffa04a',1,.36),dark=.08)
        A(cv,'kamonchi',730,1020,1.22,al=(-120,60),ar=(200,-70),hl='fist',hR='grip',fr=2,pr=rotp(SABER,64),mouth='GRIT',eyes='angry',bl=(-.4,.8),br=(-.4,.8),turn=.6,gx=1,lean=9,light=('#ffa04a',-1,.32),dark=.02);splat(cv,640,660,20,7,RED,None,False)
        sw=[(560,250),(900,60),(1290,280),(1420,700)];p=curve(sw,False);cv.drawPath(blob([(520,300),(700,130),(930,40),(1180,120),(1350,340),(1420,700),(1290,400),(1120,220),(920,140),(720,190)],.9),fillp('#fff4d8',.75,3));arcblood(cv,[(1150,640),(1330,260),(1680,300)],28,GRN,8);splat(cv,1180,680,56,5,GRN,-40)
    def lens(cv):[splat(cv,x,y,r,s_,c,None,False,.88) for x,y,r,s_,c in((190,190,88,3,RED),(1720,830,110,8,RED),(1560,130,46,6,GRN),(420,900,50,12,RED))]
    return [Y(bg,(0,0,1.02),(-30,0,1.06),blur=6),Y(mid,(0,0,1.),(-20,0,1.06),blur=2),Y(hero,(40,0,1.),(-40,0,1.1)),Y(lens,blur=9,op=lambda t:1. if t>1.5 else 0.)],lambda cv,t:parts(cv,t,70,'#ffa04a',4,1.,(2,8),140),((.0,9,.3),(1.5,34,5))
