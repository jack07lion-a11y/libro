"""O'yin ekranlari namunasi: A strategiya, B yakka jangchi; har birida birinchi ikki ekran.
python3 oyin.py <papka> [A1 A2 B1 B2]"""
import sys,jang,zarba,olam
from kino import *
from jang import *
from treyler import archer,apple,horde,parts,field
from olam import town,tuft,peak,cliff
from qon import blood,jet,JIR
F_='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf';TF=skia.Typeface.MakeFromFile(F_)
CR='#fff3d6';DK='#1b1220'
def T(cv,t,x,y,sz,c=CR,al=0,ink=True):
    t=t.replace("'",'’');f=skia.Font(TF,sz);w=f.measureText(t);x-=w*al
    if ink:p=strokep(max(4,sz*.2),DK);cv.drawString(t,x,y,f,p)
    cv.drawString(t,x,y,f,fillp(c));return w
def rr(x,y,w,h,r=18):p=skia.Path();p.addRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r);return p
def panel(cv,x,y,w,h,c='#2a1c2c',b='#d8a44a',a=.9,r=18):
    cv.drawPath(rr(x,y+6,w,h,r),fillp('#000000',.4,8));cv.drawPath(rr(x,y,w,h,r),fillp(c,a));cv.drawPath(rr(x,y,w,h,r),strokep(9,DK));cv.drawPath(rr(x,y,w,h,r),strokep(4,b))
def bar(cv,x,y,w,h,k,c,back='#3a2430',right=False):
    cv.drawPath(rr(x,y,w,h,h/2),fillp(back));cv.save();cv.clipPath(rr(x,y,w,h,h/2),True);X=x+w*(1-k) if right else x;cv.drawPath(R(X,y,w*k,h),fillp(c));cv.drawPath(R(X,y,w*k,h*.38),fillp('#ffffff',.25));cv.restore();cv.drawPath(rr(x,y,w,h,h/2),strokep(7,DK))
def face(cv,who,x,y,r,c,sc=None,dy=0,**k):
    P=blob(ell(x,y,r,r,n=24));cv.drawPath(P,fillp(c));cv.save();cv.clipPath(P,True);H_=heroes_H(who);s=sc or r*2.9/H_;A(cv,who,x,y+H_*s*.80+dy,s,**k);cv.restore();cv.drawPath(P,strokep(13,DK));cv.drawPath(P,strokep(5,'#e8b84a'))
def heroes_H(w):
    from heroes import CFG;return CFG[w]['H']
def btn(cv,x,y,r,c,icon,lab=None,cool=0):
    P=blob(ell(x,y,r,r,n=24));cv.drawPath(blob(ell(x,y+6,r,r,n=24)),fillp('#000000',.4,8));cv.drawPath(P,fillp(c,.92));cv.drawPath(blob(ell(x,y-r*.34,r*.72,r*.42)),fillp('#ffffff',.14));cv.save();cv.translate(x,y);cv.scale(r/70,r/70);icon(cv);cv.restore()
    cv.drawPath(P,strokep(11,DK));cv.drawPath(P,strokep(4,'#ffe6a8'));lab and T(cv,lab,x,y+r+34,25,al=.5)
def i_bow(cv):
    cv.drawPath(curve([(-14,-46),(20,-26),(30,0),(20,26),(-14,46)],False),strokep(15));cv.drawPath(curve([(-14,-46),(20,-26),(30,0),(20,26),(-14,46)],False),strokep(8,'#e8a85a'));cv.drawPath(poly([(-14,-46),(-30,0),(-14,46)],False),strokep(4,CR));cv.drawPath(poly([(-34,0),(48,0)],False),strokep(6,CR));O(cv,poly([(58,0),(38,-11),(38,11)]),CR,4)
def i_sword(cv):cv.save();cv.rotate(40);O(cv,poly([(-7,20),(-7,-40),(0,-54),(7,-40),(7,20)]),'#e4ecf4',6);O(cv,R(-22,18,44,10),GOLD,5);O(cv,R(-6,28,12,20),'#8a5230',5);cv.restore()
def i_shield(cv):O(cv,blob([(-34,-34),(0,-44),(34,-34),(32,8),(0,46),(-32,8)],.5),'#3a6aa8',7);cv.drawPath(blob(ell(0,-4,13,13)),fillp(GOLD))
def i_horse(cv):cv.save();cv.translate(-2,30);horse(cv,0,0,.105,'#c8a070');cv.restore()
def i_jump(cv):O(cv,poly([(0,-42),(34,-4),(14,-4),(14,38),(-14,38),(-14,-4),(-34,-4)]),CR,7)
def i_spear(cv):cv.save();cv.rotate(28);stick(cv,(0,46),(0,-26),5,'#a8743a');O(cv,poly([(0,-54),(12,-26),(-12,-26)]),'#e4ecf4',6);cv.restore()
def i_fire(cv):flame(cv,0,40,.42,2)
def joy(cv,x,y,dx=0,dy=0):
    P=blob(ell(x,y,112,112,n=24));cv.drawPath(P,fillp('#1b1220',.42));cv.drawPath(P,strokep(5,CR,.7))
    for a in range(0,360,90):cv.save();cv.translate(x,y);cv.rotate(a);cv.drawPath(poly([(0,-98),(13,-80),(-13,-80)]),fillp(CR,.75));cv.restore()
    Q_=blob(ell(x+dx,y+dy,52,52,n=24));cv.drawPath(Q_,fillp('#f0d8a8',.95));cv.drawPath(Q_,strokep(9,DK))
def mark(cv,x,y,c='#ffd24a'):O(cv,poly([(x-20,y-58),(x+20,y-58),(x+20,y-28),(x,y),(x-20,y-28)]),c,8);T(cv,'!',x,y-27,28,DK,.5,False)
def dash(cv,P,c,w=12,head=True):
    q=curve(P,False)
    for ww,cc in((w+9,DK),(w,c)):p=strokep(ww,cc);p.setPathEffect(skia.DashPathEffect.Make([w*2.4,w*1.9],0));cv.drawPath(q,p)
    if head:a,b=np.array(P[-2],float),np.array(P[-1],float);d=(b-a)/np.hypot(*(b-a));n=np.array([-d[1],d[0]]);O(cv,poly([b+d*w*2.4,b-d*w+n*w*1.9,b-d*w-n*w*1.9]),c,8)
def talk(cv,who,name,t,x,y,w,c,col_='#ffd98a',**k):
    panel(cv,x,y,w,40+46*len(t)+34,a=.93);face(cv,who,x-6,y+66,82,c,**k);T(cv,name,x+96,y+42,27,col_,ink=False)
    for i,l in enumerate(t):T(cv,l,x+96,y+88+i*44,33,CR,ink=False)
def tagl(cv,t,x,y,c,sz=27):
    f=skia.Font(TF,sz);w=f.measureText(t.replace("'",'’'));O(cv,rr(x-w/2-16,y-sz,w+32,sz*1.45,10),c,6);T(cv,t,x,y+sz*.06,sz,CR,.5,False)
def soldiers(cv,x,y,s,c,n=5,m=3,jir=False):
    for j in range(m):
        for i in range(n):
            u,v=x+(i-n/2+.5+(j%2)*.4)*26*s,y+j*17*s;B_=blob([(u-11*s,v),(u-9*s,v-19*s),(u+9*s,v-19*s),(u+11*s,v)],.6);cv.drawPath(poly([(u+11*s,v),(u+13*s,v-52*s)],False),strokep(3.4*s,'#3a2418'));cv.drawPath(B_,fillp(c));cv.drawPath(B_,strokep(3.4*s));H_=blob(ell(u,v-27*s,11*s,10*s));cv.drawPath(H_,fillp('#8fae4a' if jir else '#d4dce4'));cv.drawPath(H_,strokep(3.4*s))
# ============ A1: XARITA
def A1(cv):
    cv.drawPath(R(0,0,1920,1080),fillp('#ffffff',shader=lin2((0,0),(1920,300),['#3f9aa8','#2a6a8a','#16304e'],[0,.6,1.])));g=np.random.default_rng(3)
    for i in range(210):x,y=g.uniform(0,1920),g.uniform(0,1080);w=g.uniform(14,40);rough(cv,[(x-w,y),(x-w/3,y-6),(x+w/3,y+3),(x+w,y-3)],g.uniform(2.5,5),'#bfe4e0',i,a=.32)
    C_=[(150,300),(250,150),(430,120),(600,60),(800,95),(960,70),(1120,130),(1230,250),(1190,370),(1290,480),(1270,640),(1160,720),(1180,850),(1010,960),(820,930),(640,1000),(430,940),(260,960),(120,820),(170,640),(70,480)];con=blob(C_,.85)
    for r,a in((92,.13),(62,.2),(32,.35)):cv.drawPath(con,strokep(r,'#c8f0e4',a))
    cv.save();cv.translate(0,20);cv.drawPath(con,fillp('#6a4430'));cv.drawPath(con,strokep(13));cv.restore();cv.drawPath(con,fillp('#e8d49a'))
    V=dict(a=(480,330),b=(760,300),c=(900,520),d=(700,690),e=(420,600),n1=(520,-60),n2=(900,-60),e1=(1400,330),e2=(1400,740),s1=(790,1200),s2=(380,1200),w1=(-60,740),w2=(-60,330));W=lambda k:V[k]
    PR=[('Shimol','a b n2 n1','#a8c8d0'),('Tepalik','n1 a w2 -80,-80','#b8c070'),('Sohil','b n2 1500,-80 e1 c','#d8c078'),('Adlan','a b c d e','#f0dc9a'),("G'arb",'w2 a e w1','#a8bc68'),('Qirg\'oq','c e1 e2 s1 d','#e0b070'),('Janub','e d s1 s2 w1','#c8a860')]
    pt=lambda s:[W(q) if q in V else tuple(map(float,q.split(','))) for q in s.split()]
    cv.save();cv.clipPath(con,True)
    for i,(n,s,c) in enumerate(PR):cv.drawPath(poly(pt(s)),fillp(mix(c,QC[i],.30)))
    for n,s,c in PR:
        P=pt(s);cv.drawPath(poly(P),strokep(15,'#fff0c0',.55));rough(cv,P+[P[0]],6,'#5a3424',len(n))
    for i in range(330):x,y=g.uniform(60,1300),g.uniform(60,990);rough(cv,[(x,y),(x+g.uniform(8,22),y-4)],3,'#6a4a2a',i,a=.3)
    P=[(590,120),(640,240),(600,340),(690,440),(650,560),(560,680),(600,820),(540,1010)];cv.drawPath(curve(P,False),strokep(25));cv.drawPath(curve(P,False),strokep(15,'#4aa0b0'))
    cv.restore();cv.drawPath(con,strokep(13))
    for x,y,w,h in((330,250,150,120),(430,215,190,165),(270,310,120,80),(720,170,170,130),(830,190,140,100)):peak(cv,x,y+30,w,h,'#8a8094',True,x)
    for i in range(120):
        cx,cy,sx,sy=[(255,480,75,60),(330,800,95,60),(960,215,85,45),(860,830,95,45)][i%4];x,y=cx+g.normal(0,1)*sx*.6,cy+g.normal(0,1)*sy*.6;tuft(cv,x,y,.95,['#5a7a3a','#6f8f42','#4f7040'][i%3],i)
    cv.save();cv.drawPath(blob(ell(690,520,185,54)),fillp('#5a3424',.35,8));adlan(cv,700,520,.31,.6);cv.restore()
    for x,y,s,k in((300,640,.5,1),(500,860,.5,2),(1050,330,.5,3),(1090,600,.6,4),(960,740,.42,5),(560,215,.38,6)):town(cv,x,y,s,k,7)
    for x,y,i in((560,560,3),(235,610,4),(440,840,6),(1120,300,2),(1185,560,5),(500,190,0)):banner(cv,x,y,.24,QC[i])
    soldiers(cv,800,610,1.,QC[3],6,3);soldiers(cv,1010,455,1.,QC[2],5,3);soldiers(cv,1130,700,1.,QC[5],5,3)
    dash(cv,[(850,575),(930,520),(1010,560),(1050,590)],'#7ad0ff',11)
    # dushman
    cv.drawPath(blob([(1760,-60),(1720,150),(1790,300),(1740,480),(1800,700),(1750,900),(1830,1140),(2100,1140),(2100,-60)],.8),fillp('#2a1c2c'));rough(cv,[(1760,-60),(1720,150),(1790,300),(1740,480),(1800,700),(1750,900),(1830,1140)],13,INK2,4)
    [spire(cv,x,y,w,h,int(x)) for x,y,w,h in((1845,330,84,190),(1885,560,70,150),(1830,760,64,130))];glow(cv,1880,420,190,'#ff5a2a',.55);smoke(cv,1850,150,.8,'#1a1018',.8)
    for x,y,s in((1520,330,.3),(1610,400,.33),(1490,455,.32),(1590,530,.35),(1470,590,.33),(1580,670,.36),(1660,600,.3),(1690,480,.28)):ship(cv,x,y,s,det=False,flip=-1,sail='#5a1626')
    dash(cv,[(1400,480),(1340,520),(1310,560)],'#ff5a3a',15);dash(cv,[(1410,330),(1330,300),(1270,300)],'#ff5a3a',15)
    mark(cv,1215,520,'#ff6a3a');mark(cv,1160,260,'#ff6a3a')
    for n,x,y,i in(('ADLAN',700,582,3),("G'ARB",300,690,4),('JANUB',640,866,6),('SOHIL',1050,380,2),("QIRG'OQ",1090,650,5),('SHIMOL',700,215,0),('TEPALIK',330,325,1)):tagl(cv,n,x,y,QC[i] if i!=6 else '#8a6a3a',24)
    T(cv,'TETIS OKEANI',1470,800,40,'#a8dce0',.5);tagl(cv,'JIRKANCHLAR YERI',1770,226,'#6a1a2a',23)
    # HUD
    panel(cv,24,20,1140,78)
    for i,(n,v,c) in enumerate((('Oltin','4 200',GOLD),('Don','9 800','#e8c060'),('Temir','1 150','#a8b8c8'),('Askar','32 000','#e07a5a'))):
        x=62+i*284;cv.drawPath(blob(ell(x,59,19,19)),fillp(c));cv.drawPath(blob(ell(x,59,19,19)),strokep(6));T(cv,n,x+32,52,21,'#d8c09a',ink=False);T(cv,v,x+32,82,30,ink=False)
    panel(cv,1330,20,350,78,'#6a1a2a','#ff9a5a');T(cv,'HUJUMGA 3 KUN',1505,71,33,'#ffe0b0',.5,False)
    talk(cv,'podsho','PODSHOH',["Ular dengizdan kelyapti.","Qaysi o'lkaga lashkar yuboramiz?"],120,892,770,'#8a5a3a',mouth='A')
    for i,(n,c,ic) in enumerate((('Lashkar','#a83238',i_sword),('Qurilish','#4a7a4a',i_shield),('Kamonchilar','#c9772c',i_bow))):btn(cv,1090+i*170,952,64,c,ic,n)
    btn(cv,1640,945,80,'#d8902a',i_jump,None);T(cv,'KEYINGI KUN',1640,1062,27,'#ffe6a8',.5)
# ============ A2: JANG
def A2(cv):
    i=[s['name'] for s in SHOTS].index("Qush ko'zi");S_=Shot(i,1920);S_.vig=S_.vig*0+1;im=S_.frame(2.0);a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy()
    cv.drawImage(skia.Image.fromarray(a,colorType=skia.kRGBA_8888_ColorType),0,0)
    cv.save();cv.translate(588,668);
    for w,c in((16,DK),(8,'#7dffa0')):cv.drawPath(blob(ell(0,0,240,58,n=28)),strokep(w,c))
    cv.restore()
    dash(cv,[(840,690),(950,640),(1070,640),(1160,665)],'#7dffa0',13);dash(cv,[(330,560),(480,470),(760,430),(1010,455)],'#ffd24a',13);dash(cv,[(1500,690),(1400,740),(1290,760)],'#ff5a3a',13)
    tagl(cv,'PIYODA 1 200',588,600,QC[0]);tagl(cv,'OTLIQ 600',300,520,QC[2]);tagl(cv,'KAMONCHI 900',650,452,QC[1])
    panel(cv,460,16,1000,92);face(cv,'podsho',452,66,66,'#8a5a3a');face(cv,'jbosh',1468,66,66,'#4a2430');bar(cv,540,58,370,34,.82,'#4a9ae0');bar(cv,1010,58,370,34,.94,'#7ab03a',right=True);T(cv,'BORONO 32 000',540,48,25,ink=False);T(cv,'JIRKANCH 90 000',1380,48,25,al=1,ink=False);T(cv,'VS',960,84,38,GOLD,.5)
    U=[('Piyoda','1 200',QC[0],i_spear),('Kamonchi','900',QC[1],i_bow),('Otliq','600',QC[2],i_horse),('Qalqon','800',QC[5],i_shield),("Olovli o'q",'2 marta',QC[4],i_fire)]
    for k,(n,v,c,ic) in enumerate(U):
        x=430+k*216;y=868 if k else 846;panel(cv,x,y,196,196,mix(c,DK,.35),'#7dffa0' if k==0 else '#d8a44a',.96);cv.save();cv.translate(x+98,y+66);cv.scale(1.1,1.1);ic(cv);cv.restore();T(cv,n,x+98,y+150,27,al=.5,ink=False);T(cv,v,x+98,y+182,24,'#ffd98a',.5,False)
    panel(cv,24,130,430,132);T(cv,'VAZIFA',50,170,24,'#ffd98a',ink=False);T(cv,"Ko'prikni ushlab tur",50,208,32,ink=False);bar(cv,50,224,370,22,.4,GOLD)
    btn(cv,1700,930,88,'#a83238',i_sword,'HUJUM');btn(cv,1560,1000,52,'#3a6aa8',i_shield);btn(cv,220,940,74,'#4a7a4a',i_jump,'KAMERA')
# ============ B
def hud(cv,hp,st,name,arrows):
    face(cv,'kamonchi',100,100,76,'#4a7aa8');bar(cv,190,62,430,38,hp,'#d83a3a');bar(cv,190,112,320,24,st,'#e8b83a');T(cv,name,196,50,28);T(cv,f"O'q {arrows}",540,136,28,'#ffe6a8')
def olamda(cv,k,x0,y0,x1,y1):cv.save();cv.translate(x1,y1);cv.scale(k,k);cv.translate(-x0,-y0)   # personajlar o'yin o'lchamida
def B1(cv):
    field(cv);[tree(cv,x,752,s,c,int(x)) for x,s,c in((40,1.5,'#6f9a45'),(1880,1.6,'#6f9a45'),(1010,.5,'#8ab050'))];town(cv,900,735,.9,4,6,False);grass(cv,780,1060,'#6a7a34',80,3)
    for x in range(-40,2000,150):stick(cv,(x,840),(x,762),13,'#8a5a34')
    for y in(780,812):stick(cv,(-60,y),(2000,y+4),9,'#9a6a40')
    O(cv,blob(ell(960,1010,1100,110)),'#c8a058',0) if 0 else None
    horse(cv,1190,846,.34,'#7a4226');tagl(cv,'OTING',1190,655,'#7a4226',22)
    [A(cv,w,x,850,.3,al=(-60,150),ar=(90,-60 if w=='bola' else 150),mouth='SMILE') for w,x in(('ona',250),('bola',330)  )]
    olamda(cv,.62,620,960,560,930);[cv.drawPath(blob(ell(x,958,w,22)),fillp('#3a2818',.4,8)) for x,w in((230,120),(620,130))]
    A(cv,'ota' if 'ota' in __import__('heroes').CFG else 'bobo2',200,960,.9,al=(-60,150),ar=(130,30),hR='flat',fr=2,turn=.6,gx=1,mouth='A',light=('#ffe0a0',-1,.2))
    archer(cv,'kamonchi',640,960,.98,tilt=0,light=('#ffe0a0',-1,.22))
    cv.restore();cv.drawPath(blob(ell(1611,958,90,18)),fillp('#3a2818',.4,8));O(cv,poly([(1560,960),(1572,800),(1650,800),(1662,960)]),'#6b4a30',11);apple(cv,1611,752,46)
    for r,w,c in((92,13,DK),(92,6,'#ff5a3a')):cv.drawPath(blob(ell(1611,752,r,r,n=24)),strokep(w,c))
    for a in range(0,360,90):t=math.radians(a);p=[(1611+math.cos(t)*q,752+math.sin(t)*q) for q in(76,118)];cv.drawPath(poly(p,False),strokep(14));cv.drawPath(poly(p,False),strokep(7,'#ff5a3a'))
    for k in range(1,15):u=k/15;x=770+(1530-770)*u;y=735+17*u-120*4*u*(1-u)*.5;cv.drawPath(blob(ell(x,y,11-4*u,11-4*u)),fillp(DK));cv.drawPath(blob(ell(x,y,7.5-3*u,7.5-3*u)),fillp('#ffffff'))
    hud(cv,1.,.8,'BORON KAMONCHISI',12)
    panel(cv,1290,24,470,120);T(cv,'1-VAZIFA',1318,64,24,'#ffd98a',ink=False);T(cv,'Olmani nishonga ol',1318,108,36,ink=False)
    talk(cv,'bobo2',"USTOZ",['Nafasingni ushla. Kut...'],470,270,560,'#6a8a5a')
    bar(cv,450,520,230,26,.78,'#7dd05a');T(cv,'TORTISH KUCHI',565,508,24,al=.5)
    joy(cv,200,900);btn(cv,1790,925,92,'#c9772c',i_bow,"BOSIB TUR");btn(cv,1420,990,54,'#a83238',i_sword);btn(cv,1845,735,54,'#3a6aa8',i_jump)
def B2(cv):
    grad(cv,['#2a1830','#a8402e','#ffb060'],0,660);glow(cv,1180,470,480,'#ffd890',.85);[smoke(cv,x,430,s,'#1a1018',.8) for x,s in((300,1.5),(1650,1.7),(1000,1.))];sea(cv,560,'#7a4a58','#2a2038','#ffc890',4,60,.8)
    [sil(cv,lambda c,x=x,s=s:ship(c,x,600,s,det=False,flip=-1),'#2a1424') for x,s in((900,.5),(1180,.62),(1480,.7),(1780,.6))];fires(cv,((1030,600,.45),(1890,600,.5)))
    cv.save();cv.clipPath(poly([(1130,-100),(2400,-100),(2400,1500),(1040,1500)]),True);horde(cv,650);cv.restore()
    cv.save();cv.clipPath(poly([(-400,-100),(560,-100),(640,1500),(-400,1500)]),True);lashkar(cv,650,8,-420,700,k=14,sd=4);cv.restore()
    ground(cv,800,'#b8784a','#4a2a26',5);mist(cv,640,260,'#ffb070',.35)
    jk=dict(eyes='angry',turn=-.4,gx=-1,lean=10,mouth='A',light=('#ffb060',1,.34),dark=.12)
    [A(cv,w,x,y,s,al=(-120,40),ar=(130,-150),hR='grip',pr=rotp(p,a),**jk) for w,x,y,s,p,a in(('jir',1520,872,.5,SPEAR,-40),('jir3',1700,890,.56,CLUB,20),('jir2',1330,858,.44,SPEAR,-50))]
    [A(cv,w,x,y,s,al=(-60,60),ar=(150,-60),hR='grip',fr=2,pr=rotp(SPEAR,50),mouth='A',eyes='angry',turn=.6,gx=1,light=('#ffb060',1,.3)) for w,x,y,s in(('posbon',250,872,.46),('posbon2',400,858,.42))]
    olamda(cv,.64,960,975,900,945)
    body(cv,'jir2',1130,1040,.5,-84);blood(cv,2.,[],1000,JIR,pools=((1180,190,0),))
    [cv.drawPath(blob(ell(x,975,w,24)),fillp('#180c12',.5,8)) for x,w in((560,140),(1370,190))]
    A(cv,'jir2',1370,975,1.02,al=(-150,40),ar=(150,-150),hR='grip',pr=rotp(CLUB,30),mouth='A',eyes='angry',turn=-.4,gx=-1,lean=10,light=('#ffb060',1,.34))
    from treyler import arrowp;arrowp(cv,(1120,628),(1290,650),.75)
    blood(cv,.17,[jet((1300,650),205,820,n=70,spread=22,seed=3),jet((1420,640),-25,900,n=90,spread=17,seed=5)],985,JIR)
    archer(cv,'kamonchi',560,975,1.0,pull=1.,light=('#ffb060',1,.32));cv.restore()
    parts(cv,1.2,60,'#ffb050',5,.6,(2,7),-160)
    hud(cv,.64,.5,'BORON KAMONCHISI',7);bar(cv,1250,62,440,38,.38,'#7ab03a',right=True);T(cv,'JIRKANCH NAYZACHI' if 0 else "JIRKANCH TO'QMOQCHI",1690,50,28,al=1);face(cv,'jir2',1776,100,76,'#4a2430')
    T(cv,'-48',1180,470,74,'#ffe04a',.5);T(cv,'BOSHGA TEGDI!',1180,512,34,'#ff8a5a',.5);T(cv,"3 TA KETMA-KET",620,440,46,'#ffd24a',.5)
    panel(cv,770,24,360,92,'#6a1a2a','#ff9a5a');T(cv,'SOHIL JANGI',950,62,28,al=.5,ink=False);T(cv,"Dushman 4 / 20",950,98,28,'#ffd98a',.5,False)
    joy(cv,200,900,34,-6);btn(cv,1740,880,98,'#c9772c',i_bow,"O'Q");btn(cv,1550,975,66,'#a83238',i_sword);btn(cv,1840,700,58,'#3a6aa8',i_jump);btn(cv,1610,790,58,'#4a7a4a',i_horse) 
def go(a):
    o,n=a;sf=skia.Surface(1920,1080);cv=sf.getCanvas();globals()[n](cv);sf.makeImageSnapshot().save(f'{o}/oyin_{n}.png',skia.kPNG);return n
if __name__=='__main__':
    with Pool(4) as p:print(p.map(go,[(sys.argv[1],n) for n in(sys.argv[2:] or['A1','A2','B1','B2'])],1))
