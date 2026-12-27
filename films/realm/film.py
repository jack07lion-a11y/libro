"""THE LAST REALM: So'nggi saltanat. 1020 kadr, 34 s."""
from heroes import *
import lips
N=1020;U_={w:CFG[w]['U']+CFG[w]['F'] for w in('nigora','mirzo','bek','malika')}
def l(w,*a):return la(w,*a)
def r(w,*a):return ra(w,*a)
def up(who,dx,dy,to=-90):       # panja 'to' burchakka qaraydi
    q=ra(who,dx,dy);p=base2();p['ar']=q;fa=Hero(None,who,p,0).joints('r')[3];return (q[0],q[1],q[2],to-fa)
def B(w,x,y,s=1.,**k):h=U_[w];d=dict(x=x,y=y,s=s,al=l(w,-.24*h,.58*h),ar=r(w,.24*h,.58*h));d.update(k);return P(base2(),**d)
SURP=dict(bl=(1.2,0),br=(1.2,0))
CUTS=(0,205,295,375,425,470,510,528,560,636,650,664,700,772,850)
W_=dict(malika=[('Endi',.16,.8),('dunyo',1.04,1.52),('jim',1.6,1.84),("bo'ladi",1.92,2.48)],mal2=[('Shunchaki',3.6,4.6),('aksirdingmi',4.64,5.8)],nig=[('Ovozlarimizni',.08,.8),('qaytar',.88,1.6)],
 bek1=[('Men',.16,.32),('jim',.4,.56),('turolmayman',.64,1.3),('ku',1.3,1.56)],bek3=[('Kechirasiz',8.72,9.72),('chang',10,10.24),('ekan',10.36,10.8)],tosh=[('Nihoyat',.32,1.5),("uyg'ondim",1.84,2.96)])
A_=lambda n:os.path.join(os.path.dirname(os.path.abspath(__file__)),'audio',n+'.mp3')
LM=lips.table(A_('malika'),W_['malika'],215,.1,'SMIRK')+[(300,None),(600,None)]+lips.table(A_('malika'),W_['mal2'],705,3.55,'rest')
LN=lips.table(A_('nigora'),W_['nig'],318,0,'GRIT')+[(375,None)]
LB=lips.table(A_('bek'),W_['bek1'],380,.1,'GRIT')+[(425,None),(600,'O'),(610,'A'),(618,'O'),(626,'GASP'),(634,None),(650,'GASP'),(652,'A'),(656,'E'),(664,None)]+lips.table(A_('bek'),W_['bek3'],778,8.65,'GRIN')
def mute(o):                        # ovozsiz qichqirish
    def g(p,t,f):p['mouth']=['A','O','E','GASP','A','E'][(t//3+o)%6];p['hy']-=4*(t//3%2)
    return g
def tremble(a):
    def g(p,t,f):p['x']+=[-a,a][f%2];p['hr']+=[-1,1][f%2]
    return g
def sneeze(p,t,f):k=min(max(f-600,0)/34,1);p['pitch']-=.5*k;p['hy']-=22*k;p['sq']+=.05*k;p['x']+=[-1,1][f%2]*5*k
def shuffle(p,t,f):p['hr']+=3*math.sin(t*.5)
Mx,My=1240,1550
m=lambda **k:B('malika',Mx,My,**k)
hh=U_['malika']
MAL=Actor('malika',[(0,m()),(205,m(eyes='shut',mouth='rest',al=l('malika',-.72*hh,.30*hh),ar=r('malika',.72*hh,.30*hh),hl='flat',hR='flat',hy=6)),(214,m(eyes='half',mouth='rest',al=l('malika',-.80*hh,.10*hh),ar=r('malika',.80*hh,.10*hh),hl='open',hR='open',turn=-.1,hy=-6)),
 (252,m(eyes='half',mouth='SMIRK',al=l('malika',-.80*hh,-.12*hh),ar=up('malika',.42*hh,-.12*hh),hl='open',hR='pinch',turn=-.25,gx=-.6,pitch=.15)),
 (425,m(eyes='half',mouth='SMIRK',turn=-.4,gx=-.8)),(443,m(eyes='angry',mouth='SMIRK',al=l('malika',-.86*hh,-.02*hh),hl='open',turn=-.4,gx=-.8,hy=-6)),
 (510,m(eyes='half',mouth='rest',turn=-.15,gx=-.4)),(515,m(eyes='half',mouth='M',turn=-.1,gx=-.3,ar=up('malika',-.22*hh,-.03*hh),hR='point',fr=2,br=(1.,.2),bl=(0,0))),
 (636,m(eyes='half',mouth='SMIRK',ar=r('malika',.2*hh,.45*hh))),(641,m(eyes='tiny',mouth='rest',gx=-1,turn=-.35,hy=-10,sq=1.03,**SURP)),
 (664,m(eyes='tiny',mouth='GASP',al=l('malika',-.66*hh,-.52*hh),ar=r('malika',.66*hh,-.52*hh),hl='open',hR='open',hy=-14,sq=1.04,sweat=.3,fx=tremble(4),**SURP)),
 (700,m(eyes='wide',mouth='rest',gx=-.8,turn=-.25,hr=5,lean=.05,**SURP)),(742,m(eyes=('half','wide'),mouth='rest',gx=-.9,turn=-.35,hr=-7,al=l('malika',-.62*hh,.24*hh),hl='flat',bl=(-.4,.5),br=(1.4,0)))],LM,CUTS,Hero)
n=lambda x=430,y=1580,**k:B('nigora',x,y,1.05,**k);h=U_['nigora']
SW=dict(hR='grip')
NIG=Actor('nigora',[(0,n()),(295,n(eyes='angry',mouth='GRIT',sq=.86,al=l('nigora',-.7*h,.3*h),hl='open',ar=r('nigora',.66*h,.1*h),pr=sword(40),turn=.3,gx=.6,**SW)),(303,n(eyes='angry',mouth='GRIT',ar=r('nigora',.62*h,-.05*h),pr=sword(14),turn=.3,gx=.7,bl=(0,1),br=(0,1),**SW)),
 (317,n(eyes='angry',mouth='A',ar=r('nigora',.66*h,-.42*h),pr=sword(32),al=l('nigora',-.6*h,.15*h),hl='fist',turn=.35,gx=.8,sq=1.05,hy=-10,bl=(0,1.2),br=(0,1.2),**SW)),
 (375,n(eyes='angry',mouth='GRIT',ar=r('nigora',.62*h,-.05*h),pr=sword(14),turn=.3,gx=.7,**SW)),
 (425,n(520,eyes='angry',mouth='GRIT',ar=r('nigora',.70*h,-.58*h),pr=sword(-24),turn=.4,gx=.9,lean=-.12,**SW)),(438,n(905,eyes='angry',mouth='A',ar=r('nigora',.72*h,-.30*h),pr=sword(62),turn=.4,gx=.9,lean=.18,foot=(-30,0,30,0),**SW)),
 (451,n(870,eyes='tiny',mouth='GASP',ar=r('nigora',.72*h,-.12*h),pr=sword(48,True),turn=.4,gx=.5,lean=-.05,hy=-10,**SURP,**SW)),
 (528,n(eyes='wide',mouth='A',al=l('nigora',-.5*h,-.1*h),ar=r('nigora',.62*h,-.1*h),hl='open',hR='open',fx=mute(0),**SURP)),(560,n(eyes='wide',mouth='rest')),
 (772,n(eyes='half',mouth='rest',turn=.5,gx=1,ar=r('nigora',.3*h,.3*h),hR='fist',bl=(0,0),br=(1.4,0))),(812,n(eyes='squeeze',mouth='GRIN',turn=.2,ar=r('nigora',.12*h,.3*h),al=l('nigora',-.12*h,.3*h),hr=6,hy=6))],LN,CUTS,Hero)
z=lambda **k:B('mirzo',165,1560,1.05,**k);h=U_['mirzo']
MIR=Actor('mirzo',[(0,z()),(295,z(sq=.88,eyes='shut',mouth='GRIT',al=l('mirzo',-.6*h,.3*h),hl='open')),(305,z(eyes='angry',mouth='rest',turn=.3,gx=.7,ar=r('mirzo',.5*h,.3*h),hR='fist')),
 (375,z(eyes='dot',mouth='rest',turn=.3)),(470,z(eyes='angry',mouth='GRIN',ar=r('mirzo',.66*h,-.12*h),hR='grip',pr=clock(),turn=.2,gx=.8,fx=lambda p,t,f:p.update(hr=p['hr']+[-3,3][t//5%2]))),
 (492,z(eyes='tiny',mouth='GASP',ar=r('mirzo',.66*h,-.12*h),hR='grip',pr=clock(),turn=.25,gx=1,hy=-12,sq=1.04,sweat=.2,**SURP)),
 (528,z(eyes='wide',mouth='A',al=l('mirzo',-.6*h,-.1*h),ar=r('mirzo',.5*h,.25*h),hl='open',hR='open',fx=mute(2),**SURP)),(560,z(eyes='wide',mouth='rest')),
 (772,z(eyes='half',mouth='rest',turn=.55,gx=1,bl=(-.3,0),br=(1,0))),(812,z(eyes='happy',mouth='A',turn=.2,hy=6,al=l('mirzo',-.16*h,.32*h),ar=r('mirzo',.16*h,.32*h),fx=tremble(3)))],(),CUTS,Hero)
b=lambda **k:B('bek',680,1610,1.05,**k);h=U_['bek']
BEK=Actor('bek',[(0,b()),(295,b(sq=.84,eyes='squeeze',mouth='GRIT',al=l('bek',-.86*h,-.1*h),ar=r('bek',.86*h,-.1*h),hl='open',hR='open')),(304,b(eyes='happy',mouth='GRIN',al=l('bek',-.5*h,.3*h),ar=r('bek',.5*h,.3*h),hl='fist',hR='fist',turn=.2)),
 (375,b(eyes='wide',mouth='rest',gx=.7,**SURP)),(379,b(eyes='wide',mouth='A',al=l('bek',-.9*h,-.28*h),ar=r('bek',.9*h,-.28*h),hl='open',hR='open',hy=-8,sq=1.04,sweat=.3,fx=tremble(4),**SURP)),
 (528,b(eyes='wide',mouth='A',al=l('bek',-.9*h,-.1*h),ar=r('bek',.9*h,-.1*h),hl='open',hR='open',fx=mute(4),**SURP)),
 (560,b(eyes='dot',mouth='M',puffc=.4)),(574,b(eyes='wide',mouth='M',gy=-1,gx=.2,pitch=-.2,**SURP)),(588,b(eyes='tiny',mouth='M',gy=.7,gx=0,pitch=.05,**SURP)),
 (600,b(eyes='squeeze',mouth='O',bl=(1,-.6),br=(1,-.6),ar=r('bek',.5*h,.35*h),al=l('bek',-.5*h,.35*h),hl='open',hR='open',fx=sneeze)),
 (650,b(eyes='squeeze',mouth='GASP',hy=36,pitch=.7,sq=.82,al=l('bek',-.9*h,.25*h),ar=r('bek',.9*h,.25*h),hl='open',hR='open',fx=tremble(8))),
 (772,b(eyes='dot',mouth='rest',gx=.6,turn=.2)),(777,b(eyes='half',mouth='SMILE',gx=-.4,turn=-.1,hr=-5,ar=r('bek',.45*h,-.78*h),hR='open',fr=2,al=l('bek',-.4*h,.5*h),bl=(1,-.8),br=(1,-.8),fx=shuffle)),(812,b(eyes='happy',mouth='GRIN',hr=5,al=l('bek',-.86*h,-.05*h),ar=r('bek',.86*h,-.05*h),hl='flat',hR='flat',hy=-6,sq=1.03))],LB,CUTS,Hero)
def sets(cv,k):
    if k==1:skyset(cv)
    elif k==2:tower(cv)
    elif k==9:faceset(cv)
    else:plaza(cv)
PL={1:(540,1010,1.12,1.14),2:(540,900,1.12,1.14),3:(1240,985,1.22,1.12),4:(420,1210,1.42,1.12),5:(680,1360,2.0,1.26),6:(950,1105,1.12,1.4),7:(175,1240,1.75,1.12),8:(1240,880,1.95,1.12),9:(560,1130,1.1,1.16),10:(1240,866,1.56,1.2),11:(500,1245,1.5,1.36)}
def camera(f):
    H=[(156,16,.2),(174,7,.25),(303,20,.22),(450,24,.22),(492,10,.3),(652,40,.16),(664,34,.09),(868,14,.14)]
    if f<150:k,c=1,lc((560,1040,.98),(540,1000,1.12),f/150)
    elif f<205:k,c=2,lc((540,900,1.02),(540,900,1.12),(f-150)/55)
    elif f<295:k,c=3,lc((1240,1000,1.08),(1240,985,1.22),(f-205)/90)
    elif f<375:k,c=4,lc((420,1230,1.28),(420,1210,1.42),(f-295)/80)
    elif f<425:k,c=5,lc((680,1345,1.72),(680,1340,1.88),(f-375)/50)
    elif f<470:k,c=6,lc((880,1110,.94),(1030,1100,1.10),ease((f-436)/8))
    elif f<510:k,c=7,lc((180,1250,1.55),(175,1240,1.72),(f-470)/40)
    elif f<528:k,c=8,lc((1240,890,1.75),(1240,880,1.92),(f-510)/18)
    elif f<560:k,c=4,lc((420,1210,1.42),(420,1220,1.32),(f-528)/32)
    elif f<636:k,c=5,lc((680,1350,1.72),(680,1335,1.92),(f-560)/76)
    elif f<650:k,c=8,lc((1240,880,1.80),(1240,880,1.92),(f-636)/14)
    elif f<664:k,c=5,lc((680,1370,1.92),(680,1365,1.75),ease((f-650)/5))
    elif f<700:k,c=3,lc((1240,985,1.20),(1240,1000,1.08),ease((f-664)/12))
    elif f<772:k,c=10,lc((1240,875,1.40),(1240,862,1.54),(f-700)/72)
    elif f<850:k,c=11,lc((440,1240,1.26),(560,1250,1.46),ease((f-775)/10));c=lc(c,(440,1240,1.26),ease((f-810)/7))
    else:k,c=9,lc((560,1130,1.0),(560,1120,1.1),(f-850)/110)
    return k,shake(c,f,H)
LT=(('#6b4fc0',.10),('#ff9a50',.18))
ORB=[(i*math.pi/3,NC[i]) for i in range(6)]
def orbit(cv,f,front,gone=0):
    for i,(a,c) in enumerate(ORB):
        t=a+f*.018;y=math.sin(t);x=Mx+math.cos(t)*330;Y=1000+i%3*70-60+y*60+math.sin(f*.09+i)*10
        if (y>0)==front and f<664+i*4:jar(cv,x,Y,(1.05+.22*y),c,math.sin(f*.06+i)*9)
def burst(cv,f):
    g=np.random.default_rng(11)
    for i,(a,c) in enumerate(ORB):
        t0=664+i*4;t=f-t0
        ph=a+t0*.018;x=Mx+math.cos(ph)*330;y=1000+i%3*70-60+math.sin(ph)*60
        for j in range(9):
            vx,vy,rt=g.uniform(-17,17),g.uniform(-24,-4),g.uniform(-20,20);s_=g.uniform(.7,1.5);n1,n2=g.uniform(-22,22),g.uniform(-26,-6)
            if t>=0:
                shard(cv,x+vx*t,y+vy*t+.55*t*t,s_,rt*t)
                if j<5:note(cv,x+n1*t*(1-.008*t),y+n2*t+math.sin(t*.4+j)*14,.8+.03*t,NC[(i+j)%6],math.sin(t*.3+j)*20)
        if 0<=t<4:glow(cv,x,y,170,c,1-t*.2)
def scene(cv,f,k):
    G['f']=f;G['messy']=f>=664
    if k==1:
        for i in range(3):x=(i*700+f*-2.2+900)%2000-500;cloud(cv,x,640+i*360,.55,a=.55)
        cv.save();cv.translate(455+f*.22,1130+math.sin(f*.06)*16);cv.rotate(math.sin(f*.05)*1.5);cv.scale(.85,.85);turtle(cv,f);cv.restore()
        for i in range(3):x=(i*820+f*-5+1500)%2300-600;cloud(cv,x,1480+i*110,.9,'#fff6e6',.9)
    elif k==2:
        a=26*math.sin((f-150)*math.pi/18+1.0);cv.save();cv.translate(540,500);bell(cv,a);cv.restore()
        for t0,n_,c in((156,5,'#ffb52e'),(174,2,'#a99ad6')):
            t=f-t0
            if 0<=t<17:
                for i in range(n_):A=(i+.5)/n_*math.pi*2;note(cv,540+math.cos(A)*(150+t*17),760+math.sin(A)*(120+t*15),(1.5 if n_>2 else .9)*(1-t/22),NC[i] if n_>2 else c,A*10)
        if f>=182:          # sukunat to'lqini
            t=(f-182)/23;cv.drawPath(blob(ell(540,800,1500*t+30,1500*t+30,n=30)),fillp('#8f7cc8',.30));cv.drawPath(blob(ell(540,800,1500*t+30,1500*t+30,n=30)),strokep(18,'#e8dcff',.8*(1-t)))
    elif k==9:
        op=0 if f<868 else min(1,[.12,.3,.3,.75,1.12,1.05,1][min(f-868,6)]);
        if f in(912,913,914):op=.05
        v=lip(LT_,f);head_big(cv,f,op,{'A':.95,'O':.7,'E':.5,'N':.3,'U':.5}.get(v,.0))
        for i in range(7):       # chang to'kiladi
            t=f-868-i*2
            if 0<=t<50:cv.drawPath(blob(ell(200+i*120,740+t*t*.6,14-i%3*3,12)),fillp('#e8d6b0',.9)),cv.drawPath(blob(ell(200+i*120,740+t*t*.6,14-i%3*3,12)),strokep(5))
    else:
        if k in(3,6,8,10):
            if k in(3,8) and f<700:          # qanotli soya
                w=.5+.5*math.sin(f*.05);S=[(1240,360),(1330,520),(1560,330-w*30),(1830,520),(1740,640),(1760,800),(1610,800),(1560,960),(1420,900),(1350,1400),(1130,1400),(1060,900),(920,960),(870,800),(720,800),(740,640),(650,520),(920,330-w*30),(1150,520)];cv.drawPath(blob(S,.6),fillp('#1c1238',.42 if f<664 else .15,6))
            if k!=10:orbit(cv,f,False)
            if k==6:NIG.draw(cv,f,LT) if f<436 else None
            MAL.draw(cv,f,LT)
            if k!=10:orbit(cv,f,True)
        if k==6 and f>=436:NIG.draw(cv,f,LT)
        if k==6 and f>=450:
            g=np.random.default_rng(4);t=f-450
            if t<4:glow(cv,1050,1130,260,'#ffffff',1-t*.2)
            for j in range(22):shard(cv,1040+g.uniform(-26,20)*t,1140+g.uniform(-26,6)*t+.9*t*t,g.uniform(.8,1.9),g.uniform(-25,25)*t,['#8fe6ee','#ffb347','#eaffff'][j%3])
        fall=0 if f>=303 or f<295 else (303-f)*170
        def her(A,dl=0):
            d=0 if f>=303+dl or f<295 else (303+dl-f)*150;cv.save();cv.translate(0,-d);A.draw(cv,f,LT);cv.restore()
        if k==7:MIR.draw(cv,f,LT)
        if k in(4,11):her(MIR,4);her(NIG);her(BEK,6)
        if k==4 and 303<=f<326:
            for x,t0 in((430,303),(165,307),(680,309)):
                t=f-t0
                if 0<=t<16:
                    for sg in(-1,1):
                        for j in range(3):q=blob(ell(x+sg*(95+j*34+t*(12-j*2)),1596-(j%2)*20-t*2,(54-j*10)*(1-t/17),(42-j*8)*(1-t/17)));cv.drawPath(q,fillp('#f3dcc0'));cv.drawPath(q,strokep(8))
        if k==4 and f>=528:       # ovozlari uchib ketadi
            for i,(x,y) in enumerate(((165,1150),(430,1130),(680,1330))):
                for j in range(4):
                    t=(f-530-j*6-i*2)
                    if t>=0:u=t/16;note(cv,x+70*u+u*u*760,y-u*300+math.sin(t*.6+i)*22,min(1.05,.15+u*1.1),NC[(i*2+j)%6],math.sin(t*.4)*24)
        if k==5:
            if f<425:BEK.draw(cv,f,LT)
            else:
                BEK.draw(cv,f,LT)
                if 562<=f<650:       # chang zarrasi burniga qo'nadi
                    t=min((f-562)/26,1);x=680+math.sin(t*9)*90*(1-t);y=980+(1298-980)*t;
                    if f>=600:k_=min((f-600)/34,1);y-=30*k_;x+=[-1,1][f%2]*5*k_
                    q=union(*[blob(ell(x+math.cos(a)*9,y+math.sin(a)*9,8,8)) for a in np.arange(0,6.28,1.05)]);cv.drawPath(q,strokep(9));cv.drawPath(q,fillp('#d8b8f0'))
                if f>=650:
                    t=f-650;g=np.random.default_rng(8)
                    for i in range(20):
                        A=math.pi*g.uniform(.02,.98);v=g.uniform(24,62);d=95+t*v;q=blob(ell(680+math.cos(A)*d,1395+math.sin(A)*d*.45-60*g.random()+.8*t*t,g.uniform(8,19),g.uniform(8,16)))
                        if t>=1:cv.drawPath(q,fillp('#d8f2ff'));cv.drawPath(q,strokep(7))
        if k==3 and f>=664:burst(cv,f)
LT_=lips.table(A_('tosh'),W_['tosh'],876,.25)
T=[(10,62,"OSMONDA BITTA SHAHAR",92,0),(62,104,"QOLGAN EDI...",112,0),(106,150,"SO'NGGI SALTANAT",124,0),(156,173,"DONG!",220,1),(174,184,"dong...",110,0),(215,240,"ENDI...",124,0),(241,292,"DUNYO JIM BO'LADI",112,0),(318,372,"OVOZLARIMIZNI\nQAYTAR!",124,1),(381,423,"MEN JIM\nTUROLMAYMAN-KU!",118,0),
 (601,617,"A...",120,0),(620,636,"A-A-A...",150,1),(650,664,"APCHXI!",230,1),(706,735,"SHUNCHAKI...",116,0),(737,772,"AKSIRDINGMI?",128,0),(779,809,"KECHIRASIZ...",112,0),(818,850,"CHANG EKAN.",124,0),(878,914,"NIHOYAT...",130,0),(923,958,"UYG'ONDIM.",140,0)]
class Realm(Film):
    def plate(s,k):s.set=lambda cv:sets(cv,k);return super().plate(k)
    def frame(s,f):
        if f>=960:
            sf=skia.Surface(W,H);cv=sf.getCanvas();cv.clear(col('#07060c'));t=f-960
            g=np.random.default_rng(2);[cv.drawPath(blob(ell(g.uniform(0,W),g.uniform(0,H),2.5,2.5)),fillp('#fff6d8',g.uniform(.2,.8))) for _ in range(60)]
            if t>=4:
                k={4:.6,5:1.12,6:1.05}.get(t,1+.0006*t);cv.save();cv.translate(W/2,860);cv.scale(k,k);cv.rotate(-3);label(cv,"THE LAST",190,0,-60,'#ffffff',34);label(cv,"REALM",290,0,190,'#ffc93c',46);cv.restore()
            if t>=22:label(cv,"WILL RETURN...",96,W/2,1260,'#c9b6ff',16)
            return to_np(sf).copy()
        im=super().frame(f);x=im.astype(np.float32)
        sat=1.
        if 182<=f<205:sat=1-.45*(f-182)/23
        elif 205<=f<515:sat=.80
        elif 515<=f<664:sat=max(.16,.80-.64*(f-515)/8)
        if sat<1:
            gy=(x@np.array([.30,.59,.11],np.float32))[...,None];x=gy*np.array([.96,.96,1.10],np.float32)*(1-sat)+x*sat
        if f in(664,665,666):x=x+(255-x)*[.9,.55,.25][f-664]
        if f>=952:x*=1-(f-951)/9
        return np.clip(x,0,255).astype(np.uint8)
F_=Realm(N,PL,camera,None,scene,T,ty={1:300,2:255,3:220,4:290,5:270,6:250,8:240,9:260,10:215,11:290})
if __name__=='__main__':F_.main()
