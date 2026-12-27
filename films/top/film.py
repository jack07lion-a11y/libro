"""Uyda to'p o'ynama! - 12,4 soniya, 30 k/s. Poza jadvali (exposure sheet)."""
import sys,json,os,subprocess
from cast import *
import room,cv2
FPS=30;N=374;OUT=os.environ.get('OUT','/tmp/top_out');os.makedirs(OUT,exist_ok=True)
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts/')
def P(b=None,**k):r=dict(b or base());r.update(k);return r
# ---------------- to'p fizikasi: g doimiy, har urilishda tezlik 0.78 qoladi
G=6.6;FLOOR=1548;RB=50;XS=905;YS=1520
def simulate():
    x,y,vx,vy=318.,1262.,9.4,0.;rot=0;o={};ev=[];n=8
    for f in range(106,N):
        o[f]=(x,y,vx,vy,rot,next((e[2] for e in ev if e[0]==f),0))
        for _ in range(n):
            vy+=G/n;y+=vy/n;x+=vx/n;rot+=math.degrees(vx/n/RB)
            if y>FLOOR-RB and vy>0:
                y=FLOOR-RB
                if vy>7:ev.append((f+1,'bounce',min(1,vy/52),x));vy*=-.78;vx*=.985
                else:vy=0;vx*=.994
            if x>XS-62-RB and vx>0:ev.append((f+1,'hit',1.,x));vx=-3.4;x=XS-62-RB
    return o,ev
BALL,EV=simulate();HIT=[e[0] for e in EV if e[1]=='hit'][0]
def rocking():
    """tosh kabi tebranish: chayqalish kichraygan sari tezlashadi"""
    th={};ev=[];t=HIT+.0;A=17.;sd=1
    while A>.7:
        T=2.2+6.6*math.sqrt(A/17)
        for f in range(int(t),int(t+T)+2):
            u=(f-t)/T
            if 0<=u<=1:th[f]=(sd*A*4*u*(1-u),sd)
        t+=T;ev.append((t,A/17));A*=.70;sd=-sd
    return th,ev
ROCK,REV=rocking()
# ---------------- poza jadvali
D0=P(x=552,y=1400);S0=P(x=184,y=1584,s=.95)
hold=dict(al=(-12,72,26,38),ar=(12,72,-26,142),fl=2,fr=2,hl='mitt',hR='mitt')
HIP=dict(al=(-62,86,46,20),hl='fist',ar=(62,86,-46,160),hR='fist')
DADA=[
 (0,P(D0,eyes='shut',mouth='M',lean=-.10,sq=1.04,hy=-8,bl=(.8,.6),br=(.8,.6),**HIP)),
 (6,P(D0,eyes='angry',mouth='O',lean=.10,sq=.95,hy=16,hs=1.06,bl=(-.2,1.1),br=(-.2,1.1),al=(-92,70,40,35),hl='fist',ar=(92,70,-40,145),hR='fist')),
 (13,P(D0,eyes='squeeze',mouth='E',lean=-.04,hy=4,hr=-5,sq=.98,bl=(-.2,1.2),br=(-.2,1.2),al=(-104,34,44,-40),hl='fist',ar=(104,34,-44,-140),hR='fist')),
 (28,P(D0,eyes='angry',mouth='O',lean=-.34,turn=-.75,hr=-4,hy=6,bl=(0,1.1),br=(.2,1.1),al=(-168,-44,14,184),hl='point',ar=(66,92,-44,155),hR='fist')),
 (38,P(D0,eyes='angry',mouth='O',lean=-.2,turn=-.7,hr=5,hy=-4,bl=(.3,1.),br=(-.1,1.),al=(-142,-66,22,-120),hl='point',ar=(66,92,-44,155),hR='fist')),
 (45,P(D0,eyes='angry',mouth='A',lean=-.40,turn=-.8,hr=-6,hy=12,sq=.96,bl=(-.1,1.2),br=(-.1,1.2),al=(-176,-26,18,160),hl='point',ar=(66,92,-44,155),hR='fist')),
 (57,P(D0,eyes='half',mouth='rest',lean=.06,turn=-.55,hr=3,bl=(-.2,.7),br=(-.2,.7),**HIP)),
 (106,P(D0,eyes='dot',mouth='rest',turn=-.6,bl=(.3,0),br=(.3,0),track=1,**HIP)),
 (115,P(D0,eyes='wide',mouth='O',turn=-.4,sq=1.05,hy=-10,bl=(1,-.4),br=(1,-.4),track=1,al=(-84,20,30,-120),hl='open',ar=(84,20,-30,-60),hR='open')),
 (136,P(D0,eyes='wide',mouth='U',turn=.15,sq=.97,hy=6,bl=(1,-.6),br=(1,-.6),track=1,lean=.05,al=(-100,60,30,150),hl='open',ar=(100,60,-30,30),hR='open')),
 (151,P(D0,eyes='wide',mouth='GRIT',turn=.6,lean=.14,bl=(1,-.7),br=(1,-.7),track=1,al=(-70,10,40,-100),hl='open',ar=(120,20,-24,-20),hR='open')),
 (HIT+1,P(D0,x=548,eyes='tiny',mouth='GASP',turn=.55,sq=1.08,hy=-18,lean=.05,bl=(1.6,-.8),br=(1.6,-.8),gx=.9,gy=.1,al=(-104,-70,36,-120),hl='open',fl=2,ar=(104,-76,-36,-60),hR='open',fr=2,foot=(0,-14,0,-14),y=1384)),
 (HIT+11,P(D0,x=606,eyes='wide',mouth='GRIT',turn=.8,lean=.36,sq=.94,bl=(1,-.9),br=(1,-.9),gx=.9,gy=.3,al=(236,26,6,-6),hl='open',ar=(150,-60,-24,-30),hR='open',foot=(-26,0,10,0),sweat=.2)),
 (HIT+27,P(D0,x=606,eyes='wide',mouth='WAVE',turn=.7,lean=.28,sq=.97,bl=(1,-1),br=(1,-1),gx=.9,gy=.3,al=(228,40,6,0),hl='open',ar=(140,-46,-24,-30),hR='open',foot=(-26,0,10,0),sweat=.7)),
 (212,P(D0,x=600,eyes='shut',mouth='U',turn=.1,lean=-.06,sq=1.05,hy=-12,hr=-5,bl=(1,-.8),br=(1,-.8),al=(-58,96,30,60),hl='mitt',ar=(-30,-196,96,190),hR='flat',fr=2,sweat=.9)),
 (222,P(D0,x=600,eyes='shut',mouth='U',turn=.2,lean=.04,sq=.94,hy=14,hr=5,bl=(.8,-.8),br=(.8,-.8),al=(-58,100,24,70),hl='mitt',ar=(52,-190,70,-60),hR='flat',fr=2)),
 (238,P(D0,x=606,eyes='happy',mouth='SMILE',turn=-.35,lean=.12,hr=-6,bl=(.7,-.2),br=(.7,-.2),al=(-64,84,46,20),hl='fist',ar=(110,-40,-20,-30),hR='mitt')),
 (247,P(D0,x=622,eyes='happy',mouth='SMILE',turn=-.45,lean=.46,sq=.96,hr=-12,hy=10,bl=(.7,-.2),br=(.7,-.2),al=(-64,84,46,20),hl='fist',ar=(166,-20,-34,-8),hR='flat',foot=(-20,0,-8,0))),
 (258,P(D0,x=622,eyes='wide',mouth='rest',turn=.5,lean=.44,sq=.98,hr=-4,hy=4,gx=1,gy=.7,bl=(1.2,-.3),br=(1.2,-.3),al=(-64,84,46,20),hl='fist',ar=(166,-20,-34,-8),hR='flat',foot=(-20,0,-8,0))),
 (264,P(D0,x=612,y=1386,eyes='tiny',mouth='GRIT',turn=.4,lean=.04,sq=1.10,hy=-22,gx=.9,gy=.8,bl=(1.8,-.9),br=(1.8,-.9),al=(-70,-10,36,-110),hl='open',ar=(84,-10,-36,-70),hR='open',foot=(0,-14,0,-14))),
 (276,P(D0,x=606,eyes='wide',mouth='WAVE',turn=-.35,lean=-.05,sq=.95,hy=12,gx=-.95,gy=.35,bl=(1,-1),br=(1,-1),al=(-40,90,34,40),hl='mitt',ar=(40,90,-34,140),hR='mitt',sweat=.3)),
 (286,P(D0,x=556,y=1392,s=.88,eyes='wide',mouth='GRIT',turn=-.5,sq=.96,hy=8,gx=-.9,gy=.7,bl=(1,-1),br=(1,-1),al=(10,86,36,30),hl='mitt',ar=(-10,86,-36,150),hR='mitt',fl=1,fr=1)),
 (318,P(D0,x=556,y=1392,s=.88,eyes='wide',mouth='WAVE',turn=.35,sq=.95,hy=12,gx=.9,gy=-.5,bl=(.9,-1),br=(.9,-1),al=(16,82,40,30),hl='mitt',ar=(-16,82,-40,150),hR='mitt',sweat=.4)),
 (346,P(D0,x=556,y=1392,s=.88,eyes='shut',mouth='SAD',turn=-.2,lean=-.05,sq=.90,hy=30,hr=5,pitch=.5,bl=(.4,-1),br=(.4,-1),al=(-40,104,20,80),hl='mitt',ar=(40,104,-20,100),hR='mitt'))]
OGIL=[
 (0,P(S0,eyes='dot',mouth='SMILE',turn=.2,**hold)),
 (29,P(S0,eyes='wide',mouth='O',turn=.6,sq=1.1,hy=-14,y=1556,lean=-.16,gx=.7,gy=-.9,bl=(1.2,-.3),br=(1.2,-.3),foot=(0,-12,0,-12),**hold)),
 (36,P(S0,eyes='wide',mouth='M',turn=.6,sq=.93,hy=8,lean=-.1,gx=.7,gy=-.8,bl=(.8,-.6),br=(.8,-.6),**hold)),
 (47,P(S0,eyes='dot',mouth='M',turn=.5,pitch=-.5,sq=.96,hy=6,lean=-.14,gx=.5,gy=-.6,bl=(.9,-.6),br=(.9,-.6),**hold)),
 (66,P(S0,eyes='dot',mouth='rest',turn=.3,pitch=-.3,gx=.4,gy=-.4,bl=(.5,-.2),br=(.5,-.2),**hold)),
 (74,P(S0,eyes='happy',mouth='N',turn=.25,sq=1.05,hy=-10,hr=-7,bl=(1,0),br=(1,0),**hold)),
 (87,P(S0,eyes='happy',mouth='A',turn=.3,sq=.95,hy=8,hr=7,lean=.06,bl=(1,0),br=(1,0),**hold)),
 (95,P(S0,eyes='happy',mouth='GRIN',turn=.1,sq=1.07,hy=-12,hr=-4,bl=(1.2,0),br=(1.2,0),al=(-86,-26,24,-130),hl='open',ar=(86,-26,-24,-50),hR='open')),
 (102,P(S0,eyes='wide',mouth='U',turn=.35,sq=.95,hy=8,gx=.6,gy=1,bl=(1.2,-.4),br=(1.2,-.4),al=(-86,-10,24,-150),hl='open',ar=(86,-10,-24,-30),hR='open')),
 (112,P(S0,eyes='wide',mouth='O',turn=.5,track=1,bl=(1,-.4),br=(1,-.4),al=(-66,40,20,150),hl='open',ar=(70,36,-20,20),hR='open')),
 (135,P(S0,eyes='wide',mouth='U',turn=.7,track=1,lean=.12,bl=(1,-.4),br=(1,-.4),al=(-60,50,20,140),hl='open',ar=(90,0,-20,-10),hR='open')),
 (HIT+2,P(S0,eyes='tiny',mouth='GRIT',turn=.6,sq=.94,hy=8,gx=.9,gy=-.7,bl=(1.5,-.8),br=(1.5,-.8),al=(-44,-116,44,-50),hl='open',fl=2,ar=(44,-116,-44,-130),hR='open',fr=2)),
 (286,P(S0,x=214,y=1600,s=1.05,eyes='half',mouth='N',turn=.45,hr=3,bl=(-.1,0),br=(-.1,0),al=(-46,62,34,20),hl='fist',ar=(46,62,-34,160),hR='fist')),
 (308,P(S0,x=214,y=1600,s=1.05,eyes='half',mouth='rest',turn=-.1,hr=-3,bl=(.1,0),br=(.5,0),al=(-46,62,34,20),hl='fist',ar=(46,62,-34,160),hR='fist')),
 (317,P(S0,x=214,y=1600,s=1.05,eyes='half',mouth='U',turn=.35,hr=4,sq=1.02,bl=(.0,0),br=(.6,0),al=(-46,62,34,20),hl='fist',ar=(104,-52,34,-70),hR='point',fr=2)),
 (326,P(S0,x=214,y=1600,s=1.05,eyes='half',mouth='A',turn=.4,hr=-4,sq=.98,hy=4,bl=(.0,0),br=(.6,0),al=(-46,62,34,20),hl='fist',ar=(116,-34,34,-46),hR='point',fr=2)),
 (335,P(S0,x=214,y=1600,s=1.05,eyes='shut',mouth='O',turn=.3,hr=5,hy=-4,sq=1.02,bl=(.8,0),br=(.8,0),al=(-46,62,34,20),hl='fist',ar=(98,-60,34,-94),hR='point',fr=2)),
 (344,P(S0,x=214,y=1600,s=1.05,eyes='shut',mouth='A',turn=.35,hr=-3,hy=4,sq=.97,bl=(.8,0),br=(.8,0),al=(-46,62,34,20),hl='fist',ar=(114,-38,34,-50),hR='point',fr=2)),
 (358,P(S0,x=214,y=1600,s=1.05,eyes='sly',mouth='SMIRK',turn=0,hr=-5,sq=1.0,bl=(-.1,.3),br=(1.0,0),al=(-46,62,34,20),hl='fist',ar=(46,62,-34,160),hR='fist'))]
VO=dict(dada1=4,xop=72,uff=179,vaza=286)     # uff: 35-kadridan ishlatiladi
LIP_D=[(4+a,m) for a,m in((2,'O'),(5,'U'),(8,'N'),(10,'E'),(13,'M'),(16,'GRIT'),(26,'U'),(30,'E'),(32,'N'),(34,'A'),(37,'N'),(38,'O'),(42,'M'),(44,'O'),(47,'E'),(49,'N'),(51,'A'),(53,'M'),(54,'A'),(57,'N'),(59,'M'))]+[(66,None),(214,'U'),(217,'O'),(222,'U'),(236,None)]
LIP_S=[(72+a,m) for a,m in((3,'N'),(6,'O'),(11,'M'),(16,'N'),(18,'A'),(21,'N'),(23,'A'),(27,'GRIN'))]+[(102,None)]+[(286+a,m) for a,m in((1,'N'),(3,'A'),(8,'N'),(10,'A'),(16,'N'),(20,'rest'),(31,'U'),(34,'E'),(36,'N'),(38,'A'),(41,'N'),(43,'A'),(46,'N'),(48,'A'),(50,'O'),(53,'E'),(55,'N'),(57,'A'),(59,'M'),(60,'A'),(65,'N'),(69,'rest'))]+[(358,None)]
def lip(tab,f):
    r=None
    for a,m in tab:
        if a<=f:r=m
    return r
#   chizma qadamlari: oraliq(smir) -> o'tib ketish -> qaytish -> tinch
STEP=[(0,.52),(1,1.16),(3,1.05),(5,.955),(8,1.012),(11,1.)]
SQS=[(0,.045),(1,-.05),(3,-.02),(5,.018),(8,-.006),(11,0)]
def stepv(T,t):
    r=T[0][1];k=0
    for i,(a,v) in enumerate(T):
        if t>=a:r,k=v,i
    return r,k
def pose(keys,f,who):
    i=max(j for j,k in enumerate(keys) if k[0]<=f);fk,B=keys[i];cut=i==0 or fk in CUTS
    A=keys[i-1][1] if i else B;t=f-fk;g,k=stepv(STEP,t)
    p=lerp(A,B,1. if cut else g);sd=fk*17+k*3+(1 if who=='ogil' else 0)
    if not cut:
        gl,_=stepv(STEP,t-1) if t>=1 else (.18,0)     # bosh va soch kechikib ergashadi
        for n in('hr','hx','hy'):p[n]=A[n]+(B[n]-A[n])*gl
        p['sq']+=stepv(SQS,t)[0]
        if t==0:
            p['mouth']=A['mouth'];
            for sd_,n in(('l','al'),('r','ar')):
                d=np.hypot(A[n][0]-B[n][0],A[n][1]-B[n][1])
                if d>85:p['smear_'+sd_]=(A[n][0]*.75+B[n][0]*.25,A[n][1]*.75+B[n][1]*.25);p['hl' if sd_=='l' else 'hR']='fist'
    # sekin 'nafas': har 5 kadrda yangi chizma
    if t>13:
        q=(t-13)//5;ph=math.sin(q*.9);p['sq']+=.006*ph;p['hy']+=1.3*math.sin(q*.9-.7);p['hr']+=.5*math.sin(q*.7);sd+=100+q
    # keyingi pozadan 2 kadr oldin teskari tayyorlanish (antitsipatsiya)
    if i+1<len(keys) and 0<keys[i+1][0]-f<=2 and keys[i+1][0] not in CUTS and keys[i+1][0]-fk>6:
        Z=lerp(p,keys[i+1][1],-.10)
        for n in NUM:p[n]=Z[n]
        p['sq']-=.03;sd+=500
    # ko'z pirpiratish
    if B['eyes'] in('dot','half') and (f+ (13 if who=='ogil' else 0))%71<3 and f>40:p['eyes']='shut'
    if B.get('track') and f in BALL:
        h=(p['x'],p['y']-p['s']*CFG[who]['heady']);f3=f-f%2;bx,by=BALL[f3][:2];d=np.array([bx-h[0],by-h[1]]);d/=np.hypot(*d);p['gx'],p['gy']=float(d[0])*1.0,float(d[1])*.95
        p['turn']=p['turn']*.35+d[0]*.65;p['pitch']+=.35*d[1]
    m=lip(LIP_D if who=='dada' else LIP_S,f)
    if m:
        p['mouth']=m
        op={'A':3,'O':2,'E':1,'GASP':3}.get(m,0);p['hy']-=op
    return p,sd
# ---------------- kamera
CUTS={0,66,106,200,286}
def ease(t):t=min(max(t,0),1);return 1-(1-t)**3
def lc(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))
WIDE=(540,1040,1.15)
def camera(f):
    """-> (kadr raqami, kamera, fon kamerasi)"""
    if f<26:c=lc((552,965,2.5),(552,962,2.75),ease(f/25));b=lc((520,640,1.75),(520,646,1.85),ease(f/25));s=1
    elif f<66:
        t=ease((f-25)/6);c=lc((552,962,2.75),WIDE,t);c=(c[0],c[1],c[2]*(1+.0006*(f-26)));b=c;s=2
    elif f<106:t=(f-66)/40;c=lc((190,1318,2.45),(190,1312,2.6),t);b=lc((230,760,1.7),(230,755,1.78),t);s=3
    elif f<200:
        c=WIDE;t=ease((f-HIT-2)/14);c=lc((540,1050,1.15),(572,1050,1.21),t);b=c;s=4
    elif f<286:t=ease((f-200)/60);c=lc((725,1035,1.66),(738,1035,1.76),t);b=c;s=5
    else:t=(f-286)/88;c=lc((372,1262,1.6),(362,1270,1.72),t);b=c;s=6
    for f0,a,dec in((6,9,.35),(HIT,9,.35),(262,34,.22)):
        if f>=f0 and f-f0<16:
            k=a*math.exp(-dec*(f-f0));q=f-f0;d=np.array([math.sin(q*2.9)*.7,math.cos(q*3.3)])*k/c[2];c=(c[0]+d[0],c[1]+d[1],c[2]);b=(b[0]+d[0],b[1]+d[1],b[2])
    return s,c,b
PL={1:(520,643,1.85,1.12),2:(540,1040,1.18,1.06),3:(230,758,1.78,1.1),4:(556,1050,1.21,1.14),5:(732,1035,1.76,1.14),6:(367,1266,1.72,1.14)}
_pl={}
def plate(s):
    if s not in _pl:
        x,y,z,pad=PL[s];fn=f'{OUT}/plate{s}.png'
        if not os.path.exists(fn):cv2.imwrite(fn,room.room(z,(x,y,z),pad=pad)[...,::-1])
        _pl[s]=cv2.imread(fn)[...,::-1]
    return _pl[s]
VIG=room.vignette()
def bg(s,b):
    im=plate(s);x,y,z=PL[s][:3];h,w=im.shape[:2];k=b[2]/z
    M=np.array([[k,0,W/2-k*(w/2+(b[0]-x)*z)],[0,k,H/2-k*(h/2+(b[1]-y)*z)]]);
    r=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);v=VIG
    return (r*(v*(.86 if s in(1,3) else 1.))).astype(np.uint8)
# ---------------- matn
TXT=[(6,27,"O'G'LIM!",150),(28,66,"UYDA TO'P\nO'YNAMA!",118),(75,106,"XO'P, DADA!",116),(214,240,"UFFF...",112),(287,314,"DADA...",106),(317,374,"UYDA VAZA\nO'YNAMANG!",108)]
_f={}
TY={1:225,2:330,3:235,4:300,5:330,6:190}
def text(cv,f):
    for a,b,t,sz in TXT:
        if a<=f<b:
            k={0:.55,1:1.12,2:1.07}.get(f-a,1.);tf=_f.setdefault('t',skia.Typeface.MakeFromFile(FD+'bangers-latin-400-normal.ttf'));fo=skia.Font(tf,sz)
            cv.save();cv.translate(W/2,TY[camera(f)[0]]);sh=(math.sin(f*2.6)*4,math.cos(f*3.1)*4) if a in(6,) else (0,0);cv.translate(*sh);cv.scale(k,k);cv.rotate(-1.5)
            t=t.replace("'",'’');L=t.split('\n')
            for i,l in enumerate(L):
                bl=skia.TextBlob.MakeFromString(l,fo);x=-fo.measureText(l)/2;y=(i-(len(L)-1)/2)*sz*1.02+sz*.35
                cv.drawTextBlob(bl,x+3,y+8,strokep(26,'#0d0a09'));cv.drawTextBlob(bl,x,y,strokep(24,'#0d0a09'));cv.drawTextBlob(bl,x,y,fillp('#ffffff'))
            cv.restore()
# ---------------- qo'shimchalar
def puff(cv,x,y,t,s=1.):
    if 0<=t<7:
        r=1-(1-t/7)**2
        for sg in(-1,1):
            for j,(dx,rr) in enumerate(((46,17),(78,11))):
                R=rr*s*(1-r*.75);X=x+sg*(dx*.6+r*62*(1+j*.3))*s;Y=y-R*.6-r*16*s
                if R>3:cv.drawPath(blob(ell(X,Y,R*1.15,R,n=9)),fillp('#f0d9a8'));cv.drawPath(blob(ell(X,Y,R*1.15,R,n=9)),strokep(6))
def lines(cv,x,y,t,r0,r1,angs,w=9):
    if 0<=t<5:
        for a in angs:
            a=math.radians(a);p=lambda r:(x+math.cos(a)*r,y+math.sin(a)*r);q=t/5
            cv.drawPath(curve([p(r0+(r1-r0)*q*.8),p(r0+(r1-r0)*min(1,q*.6+.5))]),strokep(w*(1-q*.6),'#fff6dc'))
def ballpic(cv,f):
    x,y,vx,vy,rot,_=BALL[f];b=[e for e in EV if e[0]==f];sp=math.hypot(vx,vy);cv.drawPath(blob(ell(x,FLOOR+4,46*(1-.55*min(1,(FLOOR-RB-y)/330)),9)),fillp('#0a0503',.45,6))
    if b and b[0][1]=='bounce':q=1-.42*b[0][2];ball(cv,x,FLOOR-RB*q,RB,rot,q,90,seed=f)
    elif b:ball(cv,x+8,y,RB,rot,.72,0,seed=f)
    else:
        q=1+min(.26,max(0,sp-14)/130);ang=math.degrees(math.atan2(vy,vx));tr=None
        if sp>44:tr=np.array([x-vx*1.35,y-vy*1.35])
        ball(cv,x,y,RB,rot,q,ang,tr,seed=f//2)
def vasepic(cv,f):
    sx=XS;top=YS-300;kick=0
    if f>=HIT:q=f-HIT;kick=9*math.exp(-.3*q)*math.cos(q*1.5)
    if f<286:
        room.stand(cv,XS,YS,kick,seed=5)
        if f<250:
            th,pv=ROCK.get(f,(0,0));vase(cv,sx+kick,top+4,th,1.,pv,seed=f//3 if f>=HIT else 1)
        elif f<262:   # turtib yuborildi: avval qirrasida ag'dariladi, keyin erkin tushadi
            q=f-250
            if q<7:vase(cv,sx+q*3.5,top+4,[2,5,9,15,23,34,47][q],1.,1,seed=f)
            else:
                t=q-6;vase(cv,sx+42+t*9.5,top+30+.5*G*t*t+6*t,47+t*13,1.,0,seed=f,sq=1.05)
def frame(f):
    s,c,b=camera(f);im=np.dstack([bg(s,b),np.full((H,W),255,np.uint8)]).copy();sf=skia.Surface(im);cv=sf.getCanvas();cv.save();cam_apply(cv,c)
    dp,ds=pose(DADA,f,'dada');sp_,ss=pose(OGIL,f,'ogil')
    show=dict(d=s!=3,o=s in(2,3,4,6))
    if s in(5,):vasepic(cv,f)
    if show['d']:Draw(cv,'dada',dp,ds).render()
    if s in(2,4):vasepic(cv,f)
    if s==5 and f>=247:                       # qo'l kursi ustida ko'rinsin
        pass
    if s==6:
        room.stand(cv,XS,YS,0,seed=5)
        for i,(x,y,r,k,z) in enumerate(((470,1640,12,0,1.1),(600,1600,-20,1,1.),(400,1700,40,2,1.),(560,1705,-8,3,1.15),(520,1560,75,2,.8),(655,1660,15,1,.9))):
            w=14*math.exp(-.12*(f-286))*math.sin((f-286)*.9) if i==3 else 0;shard(cv,x,y,r+w,k,z)
    if show['o']:
        d=Draw(cv,'ogil',sp_,ss);bl=None
        if f<106 and s in(2,3):
            if f<95:
                o=d.D([[0,-104]])[0];r2=(sp_['hr'])*.6;bl=lambda:ball(cv,o[0],o[1],RB/.95,r2-12,1.,90,seed=ss)
            else:
                t=f-95;cv_=0;yy=[-132,-158,-170,-172,-166,-140,-92,-24,64,170,290][min(t,10)];q=1.+(.0 if t<5 else min(.3,(t-4)*.05));bl=lambda:ball(cv,20+t*4,yy,RB/.95,-12+t*11,q,84,seed=f//2)
        d.render(bl)
    if s==4:
        lines(cv,XS-70,BALL[HIT][1],f-HIT,45,130,(110,150,180,215,250));ballpic(cv,f)
        for e in EV:
            if e[1]=='bounce':puff(cv,e[3],FLOOR,f-e[0]-1,.6+.5*e[2])
    if s==6 and f>=286:ball(cv,96,1652,RB,-24,1.,90,seed=3)
    if s==5 and f>=262:                       # siniqlar uchib chiqadi: har biri o'z yoyi bilan
        lines(cv,1090,1560,f-262,30,190,(190,212,234,256),13);q=f-261
        for i,(vx,vy,k,z,w) in enumerate(((-17,-44,0,1.,17),(-27,-30,1,1.,-24),(-10,-58,2,1.1,31),(-34,-17,3,.8,12),(-21,-52,1,.8,-33))):
            x,y,v=1085.,1545.,vy;b_=0;tt=0
            for _ in range(q):
                x+=vx*(.45**b_);y+=v;v+=5.;tt+=w*(.4**b_)
                if y>1570+i*9:y=1570+i*9;v=-abs(v)*.32 if b_<2 else 0;b_+=1
                if b_>3:vx=0;w=0
            shard(cv,x,y,tt,k,z)
    cv.restore();text(cv,f);return im[...,:3]
if __name__=='__main__':
    if sys.argv[1]=='ev':
        json.dump(dict(ev=EV,rock=REV,vo=VO,hit=HIT),open('events.json','w'));print(HIT,EV[:8],[round(a) for a,_ in REV]);sys.exit()
    if sys.argv[1]=='plates':
        for s in map(int,sys.argv[2:]):plate(s)
        sys.exit()
    k,n=int(sys.argv[1]),int(sys.argv[2]);st=int(sys.argv[3]) if len(sys.argv)>3 else 1
    for f in range(0,N,st):
        if (f//st)%n==k:cv2.imwrite(f'{OUT}/{f:04d}.png',frame(f)[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1])
