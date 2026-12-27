"""Tuzi sal kam - 12,7 soniya, 30 k/s."""
import sys,json,os
from yard import *
import room
FPS=30;N=382;OUT=os.environ.get('OUT','/tmp/osh_out');os.makedirs(OUT,exist_ok=True)
def P(b,**k):r=dict(b);r.update(k);return r
o='oshpaz';b_='bobo'
def l(*a):return la(o,*a)
def r(*a):return ra(o,*a)
def bl_(*a):return la(b_,*a)
def br_(*a):return ra(b_,*a)
C0=P(base2(),x=540,y=1520,al=l(-52,150),hl='fist',ar=r(52,150),hR='fist')
B0=P(base2(),x=1400,y=1640,s=1.1,al=bl_(-10,130),ar=br_(10,130))
STOP=dict(fl=1,fr=1)
OSH=[
 (0,P(C0,ar=r(10,128),hR='grip',pr=spoon(152,1),eyes='dot',gx=-.2,gy=1,pitch=.35,lean=.05,mouth='SMILE',hr=4,al=l(-88,96),hl='fist')),
 (6,P(C0,ar=r(96,-56),hR='grip',pr=spoon(196,1),fr=2,eyes='dot',gx=.4,gy=.7,mouth='A',hr=-3,lean=.03,bl=(.6,0),br=(.6,0),al=l(-88,96),hl='fist',hy=6)),
 (13,P(C0,ar=r(84,-62),hR='grip',pr=spoon(194,0),fr=2,eyes='shut',mouth='M',hr=4,sq=.97,hy=10,bl=(.7,0),br=(.7,0),puffc=1.,al=l(-88,96),hl='fist')),
 (20,P(C0,ar=r(136,-70),hR='grip',pr=spoon(-62,0),eyes='happy',mouth='SMILE',hr=-7,sq=1.03,hy=-10,lean=-.05,bl=(1.1,0),br=(1.1,0),puffc=.6,al=l(-128,-58),hl='pinch')),
 (32,P(C0,ar=r(142,-50),hR='grip',pr=spoon(-54,0),eyes='happy',mouth='M',hr=7,hy=4,lean=.06,bl=(1.1,0),br=(1.1,0),puffc=.5,al=l(-140,-24),hl='open')),
 (43,P(C0,ar=r(138,-30),hR='grip',pr=spoon(-80,0),eyes=('half','wide'),mouth='SMIRK',turn=-.25,hr=-5,hy=2,gx=-.4,gy=-.7,bl=(-.4,.6),br=(1.4,0),al=l(30,-34),hl='fist',fl=2)),
 (54,P(C0,ar=r(108,-14),hR='grip',pr=spoon(-84,0),eyes=('half','dot'),mouth='U',turn=-.2,hr=3,gx=-.6,gy=.2,bl=(-.3,.5),br=(1.2,0),al=l(-92,-66),hl='pinch',fl=2)),
 (63,P(C0,ar=r(106,-4),hR='grip',pr=spoon(-88,0),eyes=('squeeze','half'),mouth='A',turn=-.35,hr=-6,lean=-.08,hy=6,sq=.98,bl=(-.4,.7),br=(1.0,0),al=l(-104,-92),hl='pinch',fl=2)),
 (72,P(C0,ar=r(110,2),hR='grip',pr=spoon(-80,0),eyes='half',mouth='A',turn=-.25,hr=5,hy=2,bl=(.2,.2),br=(1.2,0),al=l(-84,-40),hl='pinch',fl=2)),
 (84,P(C0,ar=r(116,-70),hR='grip',pr=jar(-72),eyes='happy',mouth='SMILE',turn=.15,hr=-5,sq=1.04,hy=-8,bl=(1,0),br=(1,0),al=l(-120,20),hl='fist')),
 (92,P(C0,ar=r(130,-104),hR='grip',pr=jar(146),fr=2,eyes='happy',mouth='SMILE',turn=-.2,hr=6,lean=-.08,bl=(1.1,0),br=(1.1,0),al=l(-140,-60),hl='pinch',shake=1)),
 (120,P(C0,ar=r(132,-92),hR='grip',pr=jar(140,0),fr=2,eyes='dot',mouth='SMILE',turn=-.15,hr=3,gx=-.1,gy=1,pitch=.3,bl=(1.2,0),br=(1.2,0),al=l(-138,-40),hl='pinch')),
 (138,P(C0,ar=r(84,-40),hR='open',eyes='tiny',mouth='GASP',sq=1.07,hy=-20,gy=.8,bl=(1.7,-.8),br=(1.7,-.8),al=l(-84,-40),hl='open')),
 (144,P(C0,ar=r(66,-168),hR='open',fr=2,eyes='tiny',mouth='GASP',sq=.95,hy=10,hs=1.06,gy=.5,bl=(1.7,-.9),br=(1.7,-.9),al=l(-66,-168),hl='open',fl=2)),
 (160,P(C0,ar=r(120,60),hR='open',eyes='wide',mouth='GRIT',turn=-.85,hr=-3,gx=-1,bl=(1,-.7),br=(1,-.7),al=l(-120,60),hl='open',sweat=.2)),
 (167,P(C0,ar=r(120,60),hR='open',eyes='wide',mouth='GRIT',turn=.85,hr=3,gx=1,bl=(1,-.7),br=(1,-.7),al=l(-120,60),hl='open',sweat=.4)),
 (173,P(C0,ar=r(-34,62),hR='grip',pr=kapgir(100),al=l(74,112),hl='grip',fl=1,eyes='squeeze',mouth='GRIT',sq=.96,hy=6,lean=0,bl=(0,1),br=(0,1),sweat=.5,stir=1)),
 (222,P(C0,ar=r(150,20,-30),hR='flat',eyes='happy',mouth='A',sq=1.05,hy=-12,hr=-5,bl=(1.4,-.4),br=(1.4,-.4),al=l(-96,-46),hl='thumb',sweat=.2)),
 (232,P(C0,ar=r(158,-24,-20),hR='flat',eyes='happy',mouth='A',sq=.97,hy=6,hr=5,lean=.07,bl=(1.4,-.4),br=(1.4,-.4),al=l(-112,-66),hl='thumb',sweat=.4)),
 (247,P(C0,ar=r(96,-34),hR='point',eyes='wide',mouth='GRIN',turn=-.6,hr=-4,gx=1,gy=.2,bl=(.9,-.9),br=(.9,-.9),al=l(-70,140),hl='fist',sweat=.6)),
 (258,P(C0,ar=r(110,-60),hR='point',eyes='wide',mouth='A',turn=-.35,hr=6,hy=4,gx=.9,gy=.3,bl=(1,-.9),br=(1,-.9),al=l(-70,140),hl='fist',sweat=.9)),
 (272,P(C0,ar=r(-24,112),hR='fist',al=l(24,112),hl='fist',eyes='dot',mouth='M',sq=.92,hy=26,pitch=.3,gy=1,bl=(.6,-.4),br=(.6,-.4))),
 (278,P(C0,ar=r(54,78),hR='grip',al=l(-54,78),hl='grip',fl=2,fr=2,eyes='happy',mouth='A',sq=1.05,hy=-22,hr=-4,bl=(1.5,-.3),br=(1.5,-.3),pot=.95)),
 (288,P(C0,ar=r(54,88),hR='grip',al=l(-54,88),hl='grip',fl=2,fr=2,eyes='happy',mouth='A',sq=.98,hy=-8,hr=6,lean=.06,bl=(1.4,-.3),br=(1.4,-.3),pot=.96,sweat=.3)),
 (299,P(C0,ar=r(54,72),hR='grip',al=l(-54,72),hl='grip',fl=2,fr=2,eyes='happy',mouth='GRIN',sq=1.02,hy=-16,hr=-5,lean=-.05,bl=(1.4,-.3),br=(1.4,-.3),pot=1.04,sweat=.6))]
BOB=[
 (188,P(B0,x=1470,y=1690,lean=.25,al=bl_(-60,70),ar=br_(70,-60),hR='grip',pr=spoon(-62,0),eyes='dot',mouth='SMILE',hr=8,turn=-.4)),
 (190,P(B0,al=bl_(-96,-30),hl='open',ar=br_(112,-66),hR='grip',pr=spoon(-70,0),eyes='happy',mouth='O',sq=1.05,hy=-12,hr=-6,bl=(1.2,0),br=(1.2,0),turn=-.2)),
 (200,P(B0,al=bl_(-70,96),hl='relax',ar=br_(116,-30),hR='grip',pr=spoon(-48,0),eyes='dot',mouth='A',sq=.97,hy=6,hr=6,gx=-.5,bl=(1.4,-.2),br=(1.4,-.2),turn=-.45,lean=-.12)),
 (210,P(B0,al=bl_(-10,104),hl='relax',ar=br_(122,-60),hR='grip',pr=spoon(-66,0),eyes='happy',mouth='A',sq=1.03,hy=-6,hr=-5,bl=(1.4,-.2),br=(1.4,-.2),turn=-.35,lean=-.05,pat=1)),
 (314,P(B0,al=bl_(-30,120),hl='fist',ar=br_(28,96),hR='grip',pr=spoon(165,1),eyes='happy',mouth='SMILE',pitch=.3,hy=8,hr=4)),
 (319,P(B0,al=bl_(-30,120),hl='fist',ar=br_(96,-34),hR='grip',pr=spoon(194,1),fr=2,eyes='happy',mouth='A',hr=-4,hy=-2)),
 (325,P(B0,al=bl_(-30,120),hl='fist',ar=br_(112,-16),hR='grip',pr=spoon(-60,0),eyes='happy',mouth='M',hr=4,sq=.98,hy=6,bl=(1,0),br=(1,0),chew=1)),
 (336,P(B0,al=bl_(-30,120),hl='fist',ar=br_(112,-16),hR='grip',pr=spoon(-60,0),eyes='tiny',mouth='M',sq=1.02,hy=-10,bl=(1.7,-.5),br=(1.7,-.5))),
 (342,P(B0,al=bl_(-104,-60),hl='open',ar=br_(104,-60),hR='open',eyes='squeeze',mouth='WAVE',sq=.90,hy=26,hs=.92,bl=(-.5,1),br=(-.5,1),sweat=.4,shiver=1)),
 (351,P(B0,al=bl_(-40,40),hl='grip',ar=br_(40,40),hR='grip',eyes='wide',mouth='GASP',sq=1.06,hy=-16,gy=.5,bl=(1.4,-.8),br=(1.4,-.8),sweat=.5)),
 (355,P(B0,al=bl_(-2,-70),hl='grip',ar=br_(58,-62),hR='grip',fl=2,fr=2,eyes='squeeze',mouth='O',sq=1.03,hy=-14,hr=-9,lean=-.06,bl=(1.2,-.6),br=(1.2,-.6),drink=1,sweat=.7))]
VO=[('mmm',0,30,12,.62),('mmm',74,112,46,.78),('voy',0,14,121,.5),('voy',19,40,142,.80),('mijoz',0,38,190,.72),('tayyor',8,30,224,.80),('tayyor',50,63,254,.74),('tayyor',80,114,277,.80)]
LIPO=[(17,'M'),(38,None),(49,'U'),(53,'N'),(55,'E'),(59,'N'),(61,'A'),(64,'N'),(67,'N'),(70,'A'),(76,'M'),(80,'SMIRK'),(84,None),(123,'O'),(134,None),(144,'O'),(148,'GASP'),(154,'E'),(159,None),(226,'N'),(228,'A'),(232,'E'),(234,'O'),(243,'N'),(246,None),(255,'N'),(257,'A'),(260,'N'),(262,'A'),(266,'GRIN'),(272,None),(279,'O'),(282,'E'),(285,'N'),(287,'E'),(290,'O'),(292,'M'),(294,'O'),(299,'N'),(300,'E'),(303,'N'),(305,'E'),(309,'N'),(311,'GRIN')]
LIPB=[(191,'O'),(196,'N'),(200,'N'),(202,'A'),(206,'E'),(210,'O'),(214,'M'),(217,'E'),(223,'GRIN'),(314,None)]
STEP=[(0,.40),(1,.84),(2,1.10),(4,1.045),(6,.975),(9,1.)]
SQS=[(0,.05),(1,.02),(2,-.045),(4,-.015),(6,.012),(9,0)]
WR=[(0,-26),(1,-30),(2,12),(4,8),(6,-3),(9,0)]       # panja bilakdan kechikadi
CUTS={0,84,121,138,160,188,224,314}
def sv(T,t):
    v=T[0][1];k=0
    for i,(a,b) in enumerate(T):
        if t>=a:v,k=b,i
    return v,k
def lip(tab,f):
    m=None
    for a,b in tab:
        if a<=f:m=b
    return m
def pose(keys,f,who):
    i=max([j for j,k in enumerate(keys) if k[0]<=f] or [0]);fk,B=keys[i];cut=i==0 or fk in CUTS;A=keys[i-1][1] if i else B;t=f-fk;g,k=sv(STEP,t);p=lerp2(A,B,1. if cut else g);sd=fk*17+k*3
    if cut and t<9 and i:p['sq']+=[.03,.02,-.02,-.01,0,.006,0,0,0][t]
    if not cut:
        gl,_=sv(STEP,t-1) if t>=1 else (.12,0)
        for n in('hr','hx','hy'):p[n]=A[n]+(B[n]-A[n])*gl
        p['sq']+=sv(SQS,t)[0]
        for sd_,n in(('l','al'),('r','ar')):
            a0,a1=math.atan2(A[n][1],A[n][0]),math.atan2(B[n][1],B[n][0]);dd=math.atan2(math.sin(a1-a0),math.cos(a1-a0));am=min(1,abs(dd)/1.1);v=p[n];p[n]=(v[0],v[1],B[n][2] if t>=1 else A[n][2],v[3]+np.sign(dd)*sv(WR,t)[0]*am)
            pk,hk=('pl','hl') if sd_=='l' else ('pr','hR')
            if t==1 and not B.get(pk) and math.hypot(A[n][0]-B[n][0],A[n][1]-B[n][1])>150:
                z=lerp2(A,B,.45);p['smear_'+sd_]=z[n][:2]
            if t==0:p[hk]=A[hk];p[pk]=A.get(pk)
        if t==0:p['mouth'],p['eyes']=A['mouth'],A['eyes']
    if t>11:
        q=(t-11)//4;p['sq']+=.007*math.sin(q*.9);p['hy']+=1.5*math.sin(q*.9-.7);p['hr']+=.7*math.sin(q*.7);sd+=100+q
        for n,s_ in(('al',1),('ar',-1)):v=p[n];p[n]=(v[0]+2.2*math.sin(q*.8+s_),v[1]+2.5*math.sin(q*.9+s_),v[2],v[3]+2.5*math.sin(q*.8))
    if i+1<len(keys) and 0<keys[i+1][0]-f<=3 and keys[i+1][0] not in CUTS and keys[i+1][0]-fk>7:
        Z=lerp2(p,keys[i+1][1],-.13)
        for n in NUM:p[n]=Z[n]
        p['sq']-=.035;sd+=500
    q=f//2
    if B.get('shake'):         # bilakdan sepish: tez pastga, sekin tepaga
        u=((f-94)%8);dy=[0,26,34,20,8,-4,-8,-4][u];v=p['ar'];p['ar']=(v[0]-dy*.3,v[1]+dy,v[2],v[3]);p['pr']=jar(146-dy*.55,f<116);p['hy']+=dy*.12;p['sq']-=dy*.0006;v=p['al'];p['al']=(v[0],v[1]-dy*.35,v[2],v[3]);sd+=f
    if B.get('stir') and t>1:
        a=t*.95;v=p['ar'];cx,cy=math.cos(a)*64,math.sin(a)*20;p['ar']=(v[0]+cx,v[1]+cy,v[2],v[3]);v=p['al'];p['al']=(v[0]+cx,v[1]+cy,v[2],v[3]);p['lean']+=cx*.0016;p['hr']+=cx*.06;p['pr']=kapgir(100-cx*.35);sd+=q
    if B.get('pat') and t>2:v=p['al'];p['al']=(v[0],v[1]+[0,10,14,6][t//2%4],v[2],v[3]);sd+=q
    if B.get('chew') and t>1:p['puffc']=.5;u=t//2%3;p['hy']+=[0,5,2][u];p['mo']=[-1,0,1][u]*.7;sd+=q
    if B.get('shiver'):p['x']+=[-5,5][f%2];p['hr']+=[-1.5,1.5][f%2];sd+=f
    if B.get('drink') and t>2:u=t//3%2;p['hy']+=[-3,4][u];p['sq']+=[.012,-.012][u];sd+=t//3
    if B['eyes']=='dot' and (f+9)%67<3 and t>4:p['eyes']='shut'
    m=lip(LIPO if who==o else LIPB,f)
    if m:p['mouth']=m;p['hy']-={'A':4,'O':2,'E':1,'GASP':4}.get(m,0)
    return p,sd
def ease(t):t=min(max(t,0),1);return 1-(1-t)**3
def lc(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))
def camera(f):
    if f<84:s=1;c=lc((540,1120,1.42),(540,1110,1.52),f/84);c=lc((540,1190,1.62),c,ease(f/9))
    elif f<121:s=2;c=lc((500,1095,1.16),(505,1105,1.24),(f-84)/37)
    elif f<138:s=3;c=lc((540,1235,1.55),(540,1215,1.72),ease((f-121)/17))
    elif f<160:s=4;c=lc((540,1060,1.95),(540,1070,1.82),ease((f-138)/6));c=lc(c,(540,1070,2.0),max(0,(f-146)/14))
    elif f<188:s=5;c=lc((540,1125,1.38),(540,1130,1.46),(f-160)/28)
    elif f<224:s=6;c=lc((1395,1215,1.60),(1390,1210,1.68),(f-188)/36)
    elif f<314:s=7;c=lc((540,1105,1.52),(540,1110,1.62),(f-224)/90);c=lc(c,(540,1085,1.60),ease((f-277)/6))
    else:s=8;c=lc((1395,1225,1.56),(1392,1215,1.66),(f-314)/22);c=lc(c,(1395,1180,1.98),ease((f-335)/5)) if f<352 else lc((1395,1180,1.98),(1390,1205,1.66),ease((f-352)/5))
    for f0,a,dec in((124,16,.16),(142,16,.3),(278,14,.35),(342,8,.12)):
        if 0<=f-f0<18:q=f-f0;k=a*math.exp(-dec*q);c=(c[0]+math.sin(q*2.9)*k*.7/c[2],c[1]+math.cos(q*3.3)*k/c[2],c[2])
    return s,c
PL={1:(540,1130,1.62,1.16),2:(502,1100,1.24,1.09),3:(540,1225,1.72,1.13),4:(540,1068,2.0,1.14),5:(540,1128,1.46,1.08),6:(1392,1212,1.68,1.08),7:(540,1100,1.62,1.16),8:(1393,1203,1.98,1.3)}
_p={}
def plate(s):
    if s not in _p:
        fn=f'{OUT}/plate{s}.png'
        if not os.path.exists(fn):x,y,z,pad=PL[s];cv2.imwrite(fn,yard(z,(x,y),pad)[...,::-1])
        _p[s]=cv2.imread(fn)[...,::-1]
    return _p[s]
VIG=room.vignette()
def bg(s,c):
    im=plate(s);x,y,z=PL[s][:3];h,w=im.shape[:2];k=c[2]/z;M=np.array([[k,0,W/2-k*(w/2+(c[0]-x)*z)],[0,k,H/2-k*(h/2+(c[1]-y)*z)]])
    return (cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if k<.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*VIG).astype(np.uint8)
TXT=[(17,42,"MMMM...",120,0),(49,84,"TUZI SAL KAM",120,0),(142,160,"VOY!",190,1),(191,224,"OSH TAYYORMI?",116,0),(226,248,"TAYYOR!",140,0),(255,274,"FAQAT...",112,0),(278,314,"CHOYNI KO'PROQ\nICHING!",112,0)]
TY={1:270,2:260,3:260,4:235,5:260,6:270,7:270,8:270}
def text(cv,f,s):
    for a,b,t,sz,sh in TXT:
        if a<=f<b:
            k={0:.5,1:1.14,2:1.07}.get(f-a,1.);cv.save();cv.translate(W/2+(math.sin(f*2.6)*6 if sh else 0),TY[s]+(math.cos(f*3.1)*6 if sh else 0));cv.scale(k,k);cv.rotate(-1.5);Ls=t.split('\n')
            for i,x in enumerate(Ls):label(cv,x,sz,0,(i-(len(Ls)-1)/2)*sz*1.04+sz*.35,'#ffffff',25)
            cv.restore()
def lit(cv,fn,top,bot,y0,y1):     # personajga kechki muhit nuri: tepadan ko'k, pastdan olov
    cv.saveLayer(None,None);fn();pn=fillp('#ffffff',1,0,skia.BlendMode.kSrcATop,lin((0,y0),(0,y1),[top,('#ffffff',0.),bot],[0,.45,1]));cv.drawPaint(pn);cv.restore()
def saltlevel(f):
    if f<124:return 0.
    if f<138:return ease((f-123)/13)*1.
    if f<174:return 1.
    return max(0,1-(f-174)/11)**1.3
JM=(664.,1146.)
def grains(cv,f):
    for t0 in(96,104,112):         # har siltashda bir hovuch
        for i in range(16):
            r_=np.random.default_rng(t0*50+i);t=f-t0-r_.uniform(0,2)
            if 0<t<13:x=JM[0]+r_.uniform(-16,10)-t*r_.uniform(1.,6.);y=JM[1]+t*4+.5*4.4*t*t;y<1366 and cv.drawPath(blob(ell(x,y,4.6,4.6)),fillp('#ffffff'))
    if 121<=f<136:                  # ko'chki
        e=min(1,(f-120)/3);w=54 if f<133 else 26;r_=np.random.default_rng(f);x0,y0=JM;y1=min(1380,y0+60+e*330)-saltlevel(f)*180;x1=x0-(x0-572)*e
        xm=lambda u:x0+(x1-x0)*(1-(1-u)**2)
        P=[(x0-w*.5,y0-8),(x0+w*.5,y0+10),(xm(.45)+w*.8,y0+(y1-y0)*.45),(x1+w*1.15+r_.uniform(-8,8),y1),(x1-w*1.15+r_.uniform(-8,8),y1),(xm(.45)-w*.7,y0+(y1-y0)*.45)];M=blob(P,.8);cv.drawPath(M,fillp('#ffffff'));cv.drawPath(M,strokep(LW))
        for i in range(5):u=r_.uniform(.15,.8);x=xm(u)+r_.uniform(-w*.5,w*.5);y=y0+(y1-y0)*u;cv.drawPath(curve([(x,y),(x-4,y+34)]),strokep(5,'#a9c3dc'))
        for i in range(26):a=r_.uniform(math.pi,2*math.pi);d=r_.uniform(60,210);cv.drawPath(blob(ell(x1+math.cos(a)*d,y1+math.sin(a)*d*.55,5.5,5.5)),fillp('#ffffff'))
def lidfall(f):
    if f<116:return None
    t=f-116;t=min(t,26);x=JM[0]-10;y=JM[1]+10.;v=-13.;b=0;a=236.
    x-=t*2.6
    for _ in range(t):
        y+=v;v+=4.4
        lim=1348-saltlevel(f)*118+(22 if t>12 else 0)
        if y>lim and v>0:y=lim;v*=-.42;b+=1
        a+=24*(.45**b)
    return x,y,a
def frame(f):
    s,c=camera(f);im=np.dstack([bg(s,c),np.full((H,W),255,np.uint8)]).copy();sf=skia.Surface(im);cv=sf.getCanvas();cv.save();cam_apply(cv,c)
    if s in(1,2,3,4,5,7):
        p,sd=pose(OSH,f,o);ce='wide' if 122<=f<172 or f>=258 else ('shut' if f<40 or 186<f<235 else 'half');jp=[0,30,46,40,18,0][f-124] if 124<=f<130 else 0
        def pot():
            if p.get('pot'):teapot(cv,2,-240+[0,3][f//4%2],p['pot']*(1.06 if f<281 else 1.),-6 if f<288 else 5)
        steam(cv,540,1330,f,7,1.25)
        lit(cv,lambda:cat(cv,{2:128,3:262,5:222,7:246}.get(s,190),1244,f,ce,jp),('#1d5a80',.26),('#ff8a2a',.16),1000,1260)
        lit(cv,lambda:Fig(cv,o,p,sd).render(pot if p.get('pot') else None),('#1d5a80',.15),('#ff8a2a',.34),820,1400)
        st=(f-174)*.95 if 174<=f<188 else 0
        qozon(cv,f,saltlevel(f) if f<224 else 0,None,st)
        if s in(2,3):
            grains(cv,f);L_=lidfall(f)
            if L_:jarlid(cv,*L_)
        if s in(4,) and f<172:jarlid(cv,650,1262,28)
        if s==5 and f<176:jarlid(cv,650,1258,28)
        if 174<=f<188:
            r_=np.random.default_rng(f//2)
            for i in range(14):a=r_.uniform(math.pi*1.1,math.pi*1.9);d=r_.uniform(60,250);x,y=540+math.cos(a)*d,1340+math.sin(a)*d*.8;t=r_.uniform(0,3);q=curve([(x,y),(x+11*math.cos(t),y+11*math.sin(t))]);cv.drawPath(q,strokep(13));cv.drawPath(q,strokep(7,['#ffdd90','#ffffff','#f07a1e'][i%3]))
    else:
        p,sd=pose(BOB,f,b_);dr=p.get('drink');F_=Fig(cv,b_,p,sd)
        def pot():
            if dr:
                h=F_.Hd([[8,64]])[0];teapot(cv,h[0]-128,h[1]-34,.86,[24,30][f//3%2])
        steam(cv,1400,1420,f,5,1.1) if s==8 else None
        lit(cv,lambda:F_.render(pot if dr else None),('#1d5a80',.10),('#ff9a3a',.22),900,1560)
        table(cv,1400,1500,0. if s==6 else 1. if f<319 else .86)
        if not dr:lit(cv,lambda:teapot(cv,1128,1470,.86),('#1d5a80',.05),('#ff9a3a',.12),1300,1560)
        if dr:
            for i in range(5):
                r_=np.random.default_rng(f//2*9+i);t=(f*1.0+i*3)%9;h=F_.Hd([[8,74]])[0];x=1400+h[0]*1.1+r_.uniform(-24,24);y=1640+h[1]*1.1+20+t*t*1.7;cv.drawPath(blob(ell(x,y,7,10)),fillp('#9fd8f4'));cv.drawPath(blob(ell(x,y,7,10)),strokep(4.5))
        if s==8 and 342<=f<352:
            for a in range(0,360,30):
                a=math.radians(a+f*4);d=235+(f%3)*16;cv.drawPath(curve([(1400+math.cos(a)*d,1150+math.sin(a)*d),(1400+math.cos(a)*(d+70),1150+math.sin(a)*(d+70))]),strokep(13,'#fff3df'))
    cv.restore();text(cv,f,s);return im[...,:3]
if __name__=='__main__':
    if sys.argv[1]=='plates':
        for s in map(int,sys.argv[2:]):plate(s)
        sys.exit()
    if sys.argv[1]=='ev':json.dump(VO,open('events.json','w'));sys.exit()
    k,n=int(sys.argv[1]),int(sys.argv[2]);F=range(0,N,int(sys.argv[3]) if len(sys.argv)>3 else 1)
    for i,f in enumerate(F):
        if i%n==k:cv2.imwrite(f'{OUT}/{f:04d}.png',frame(f)[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1])
