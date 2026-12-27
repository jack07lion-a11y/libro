"""Kechki choyxona hovlisi, o'choq, qozon va buyumlar."""
import cv2
from cast2 import *
L='#0f0d14'
def glow(cv,x,y,r,c,a):cv.drawPath(blob(ell(x,y,r*2,r*2,n=24)),fillp('#ffffff',a,0,skia.BlendMode.kScreen,rad((x,y),r*2,[(c,1.),(c,.35),(c,0.)],[0,.35,1])))
def poplar(cv,x,y,h,c,sd):
    P=[(x-h*.02,y),(x-h*.10,y-h*.25),(x-h*.085,y-h*.62),(x,y-h),(x+h*.085,y-h*.62),(x+h*.10,y-h*.25),(x+h*.02,y)];cv.drawPath(blob(P),fillp(c));rough(cv,P+[P[0]],5,L,sd,True,.75)
def lantern(cv,x,y,s=1.,sd=0):
    rough(cv,[(x,y-60*s),(x,y-30*s)],4,L,sd);glow(cv,x,y,150*s,'#ff9a3a',.75)
    P=[(x-18*s,y-34*s),(x+18*s,y-34*s),(x+34*s,y-4*s),(x+20*s,y+34*s),(x-20*s,y+34*s),(x-34*s,y-4*s)];cv.drawPath(blob(P,.8),fillp('#ffffff',shader=rad((x,y+4*s),44*s,['#fff3b8','#ffc04d','#e0732a'])))
    rough(cv,P+[P[0]],7*s,L,sd+1,True);rough(cv,[(x-9*s,y-32*s),(x-14*s,y),(x-8*s,y+32*s)],3.5*s,'#8a3a14',sd+2,True,.8);rough(cv,[(x+9*s,y-32*s),(x+14*s,y),(x+8*s,y+32*s)],3.5*s,'#8a3a14',sd+3,True,.8);rough(cv,[(x-20*s,y-37*s),(x+20*s,y-37*s)],9*s,L,sd+4)
def yard(z,cam,pad=1.1):
    Wd,Hd=int(W*pad),int(H*pad);sf=skia.Surface(Wd,Hd);cv=sf.getCanvas();cv.clear(col('#0f2740'));cv.translate(Wd/2,Hd/2);cv.scale(z,z);cv.translate(-cam[0],-cam[1]);rg=np.random.default_rng(5);X0,X1=-500,2300
    R=lambda x,y,w,h:poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
    cv.drawPath(R(X0,-400,2800,1500),fillp('#ffffff',shader=lin((0,-100),(0,1010),['#0c2038','#15405a','#3f7480','#d9965a','#f2b56a'],[0,.38,.66,.92,1])))
    for i in range(80):x,y=rg.uniform(X0,X1),rg.uniform(-200,560);r=rg.uniform(1.2,3.6);cv.drawPath(blob(ell(x,y,r,r)),fillp('#fff4cf',rg.uniform(.4,.95)))
    glow(cv,770,410,150,'#ffe9a8',.55);m=skia.Op(blob(ell(770,410,50,50,n=24)),blob(ell(792,398,44,44,n=24)),skia.kDifference_PathOp);cv.drawPath(m,fillp('#fff0bd'))
    for i in range(6):x=rg.uniform(X0,X1);y=rg.uniform(560,780);soft_=ell(x,y,rg.uniform(140,300),rg.uniform(12,26));cv.drawPath(blob(soft_),fillp('#e8a56b',.28,14))
    for c,y0,a,sd in(('#2f5a69',800,90,1),('#214554',880,60,2)):
        xs=np.arange(X0,X1+90,90);rr=np.random.default_rng(sd);P=[(x,y0-a*abs(math.sin(x*.0061+sd))-rr.uniform(0,40)) for x in xs];cv.drawPath(poly([(X0,1100)]+P+[(X1,1100)]),fillp(c));rough(cv,P,5,L,sd+7,a=.6)
    # gumbaz va minora
    cv.drawPath(R(210,790,210,240),fillp('#2a4a55'));D=[(222,792),(214,740),(240,672),(315,620),(390,672),(416,740),(408,792)];cv.drawPath(curve(D,True,.9),fillp('#ffffff',shader=lin((220,0),(410,0),['#2c8a96','#1c5d70','#123e50'])));rough(cv,D,7,L,20,True)
    for x in(250,283,316,349,382):rough(cv,[(x,790),(315+(x-315)*.8,700),(315,626)],3.5,'#0f3444',int(x),True,.7)
    rough(cv,[(315,620),(315,588)],6,L,21);rough(cv,[(206,796),(424,796)],12,'#c98f4a',22);rough(cv,[(206,804),(424,804)],5,L,23)
    P=[(96,1000),(106,640),(142,640),(152,1000)];cv.drawPath(poly(P),fillp('#ffffff',shader=lin((96,0),(152,0),['#5d6d62','#2c4650'])));rough(cv,P,6,L,24)
    for y in(690,760,830):rough(cv,[(102,y),(148,y)],10,'#2c8a96',int(y))
    for x,h in((-60,430),(10,520),(480,470),(560,560),(640,480),(700,400)):poplar(cv,x,1030,h,'#16333c',int(x)+90)
    # devor (paxsa)
    cv.drawPath(R(X0,930,2800,330),fillp('#ffffff',shader=lin((0,930),(0,1250),['#a87044','#7a4a2d','#432a22'])))
    for i in range(50):x,y=rg.uniform(X0,X1),rg.uniform(950,1230);cv.drawPath(blob(ell(x,y,rg.uniform(30,120),rg.uniform(8,24))),fillp(['#d9995a','#4a2c20'][i%2],.14,8))
    rough(cv,[(X0,930),(200,922),(600,934),(1000,926),(X1,932)],11,L,30);rough(cv,[(X0,956),(X1,958)],5,L,31,a=.6)
    for i in range(26):x=rg.uniform(X0,X1);y=rg.uniform(990,1210);rough(cv,[(x,y),(x+rg.uniform(20,60),y+rg.uniform(-6,6))],4,L,100+i,a=.5)
    # yer: g'isht
    cv.drawPath(R(X0,1240,2800,1200),fillp('#ffffff',shader=lin((0,1240),(0,1960),['#3a2a2c','#6d4531','#2a1a1e'],[0,.45,1])));rough(cv,[(X0,1240),(X1,1240)],12,L,33)
    ys=[1240,1290,1350,1424,1514,1624,1760,1920]
    for i,(a,b) in enumerate(zip(ys[:-1],ys[1:])):
        rough(cv,[(X0,b),(X1,b)],5.5,L,40+i,a=.75)
        for x in np.arange(X0+(i%2)*(60+i*14),X1,120+i*28):rough(cv,[(x,a),(x-(540-x)*.03,b)],5,L,int(x)+i*999,a=.7)
    # ayvon (o'ngda)
    cv.drawPath(R(1040,420,1300,830),fillp('#ffffff',shader=rad((1400,800),760,['#f0b257','#b97434','#6b3c1f','#3a2016'],[0,.4,.8,1])))
    for i in range(16):x,y=rg.uniform(1050,2100),rg.uniform(520,1200);cv.drawPath(blob(ell(x,y,rg.uniform(50,130),rg.uniform(16,40))),fillp(['#ffd07a','#5a3018'][i%2],.13,12))
    for wx in(1130,1590):     # panjarali deraza
        A=[(wx,960),(wx,660),(wx+34,590),(wx+100,552),(wx+166,590),(wx+200,660),(wx+200,960)];pth=curve(A,True,.5);cv.drawPath(pth,fillp('#ffffff',shader=lin((0,560),(0,960),['#234a5e','#16303f'])));cv.save();cv.clipPath(pth,True)
        for k in range(-8,12):rough(cv,[(wx+k*36,540),(wx+k*36+260,970)],8,'#6b3f1c',200+k);rough(cv,[(wx+k*36+60,540),(wx+k*36-200,970)],8,'#6b3f1c',230+k)
        cv.restore();rough(cv,A+[A[0]],16,'#7d4a20',61);rough(cv,A+[A[0]],7,L,62)
    # so'zana
    gx,gy,gw,gh=1362,560,196,330;cv.drawPath(R(gx,gy,gw,gh),fillp('#efe0ba'))
    for yy in(gy+82,gy+165,gy+248):
        for r,c in((36,'#a8323a'),(24,'#e2a93f'),(12,'#1f6a70')):cv.drawPath(blob(ell(gx+gw/2,yy,r,r)),fillp(c))
        for sx in(-66,66):cv.drawPath(blob(ell(gx+gw/2+sx,yy,14,24)),fillp('#1f6a70'));cv.drawPath(blob(ell(gx+gw/2+sx,yy,7,14)),fillp('#a8323a'))
    rough(cv,[(gx+12,gy+12),(gx+gw-12,gy+12),(gx+gw-12,gy+gh-12),(gx+12,gy+gh-12),(gx+12,gy+12)],8,'#a8323a',63);rough(cv,[(gx,gy),(gx+gw,gy),(gx+gw,gy+gh),(gx,gy+gh),(gx,gy)],9,L,64)
    cv.drawPath(R(1010,330,1400,110),fillp('#ffffff',shader=lin((0,330),(0,440),['#8a5426','#3f2412'])));rough(cv,[(1010,330),(2300,330)],11,L,65);rough(cv,[(1010,440),(2300,440)],11,L,66)
    for x in range(1040,2200,64):
        q=[(x,440),(x+16,474),(x+32,484),(x+48,474),(x+64,440)];cv.drawPath(curve(q,True),fillp('#7d4a20'));rough(cv,q,6,L,x,True)
    for x in(1064,1770):
        P=[(x-26,440),(x+26,440),(x+22,700),(x+34,1100),(x+30,1250),(x-30,1250),(x-34,1100),(x-22,700)];cv.drawPath(poly(P),fillp('#ffffff',shader=lin((x-30,0),(x+30,0),['#a86a30','#7d4a20','#3a2010'])));rough(cv,P+[P[0]],9,L,x)
        for y in(500,520,1090,1112):rough(cv,[(x-28,y),(x+28,y)],7,L,x+y)
        for y in range(560,1070,56):cv.drawPath(blob([(x,y-20),(x+13,y),(x,y+20),(x-13,y)]),fillp('#3f2412',.8))
    # ishkom (uzum)
    for y in(330,372):rough(cv,[(X0,y+10),(1010,y)],20,'#4a2c16',70+y);rough(cv,[(X0,y),(1010,y-10)],5,L,71+y);rough(cv,[(X0,y+20),(1010,y+10)],5,L,72+y)
    for i in range(150):
        x=rg.uniform(X0,1040);y=330+rg.normal(20,46);r=rg.uniform(20,38);a=rg.uniform(0,360);q=[]
        for k in range(10):t=math.radians(a+k*36);rr=r*(1 if k%2==0 else .62);q.append((x+math.cos(t)*rr,y+math.sin(t)*rr))
        cv.drawPath(blob(q,.7),fillp(['#2f6a3c','#3f8348','#1f4d35','#5b9a4a'][i%4]))
        if i%2:rough(cv,q+[q[0]],4,L,300+i,True,.8)
    for gx_,gy_ in((60,452),(330,470),(640,452),(900,470)):
        for r_ in range(5):
            for k in range(5-r_):
                X=gx_+(k-(4-r_)/2)*25;Y=gy_+r_*22;cv.drawPath(blob(ell(X,Y,14,14)),fillp('#ffffff',shader=rad((X-4,Y-5),17,['#a77cc0','#5c2f78','#341a4c'])));qq=ell(X,Y,14,14);rough(cv,list(qq)+[qq[0]],3.2,L,int(X+Y),True)
    rough(cv,[(X0,300),(-100,420),(200,470),(520,500),(800,470),(1060,400)],5,L,80,True)
    for x,y,s in((-60,498,1.),(200,548,1.1),(505,574,1.2),(812,546,1.05),(1410,528,1.25),(1880,528,1.1)):lantern(cv,x,y,s,int(x)+700)
    # o'tin va savat
    for i,(x,y) in enumerate(((-20,1360),(50,1364),(118,1358),(14,1312),(84,1310),(50,1264))):
        qq=ell(x,y,36,28);cv.drawPath(blob(qq),fillp('#ffffff',shader=rad((x-6,y-6),40,['#d9a05a','#a86a34','#5d3518'])));rough(cv,list(qq)+[qq[0]],8,L,500+i,True);q2=ell(x,y,17,12);rough(cv,list(q2)+[q2[0]],4,'#6b3c1a',520+i,True)
    glow(cv,540,1500,420,'#ff7a22',.40);glow(cv,1400,760,420,'#ffb04d',.22)
    im=to_np(sf).astype(np.float32);n=np.random.default_rng(1);g=cv2.GaussianBlur(n.normal(0,1,(Hd//2,Wd//2)).astype(np.float32),(0,0),2.2);g=cv2.resize(g/g.std(),(Wd,Hd))
    g2=cv2.resize(cv2.GaussianBlur(n.normal(0,1,(Hd//16+1,Wd//16+1)).astype(np.float32),(0,0),3),(Wd,Hd));g2/=g2.std();return np.clip(im*(1+.018*g+.04*g2)[...,None],0,255).astype(np.uint8)
QX,QY=540,1372
def rice(cv,x,y,rx,h,seed,n=420):
    """palov uyumi"""
    P=[(x-rx,y+8),(x-rx*.62,y-h*.66),(x-rx*.2,y-h*.97),(x+rx*.25,y-h),(x+rx*.66,y-h*.62),(x+rx,y+8),(x+rx*.6,y+h*.75),(x,y+h),(x-rx*.6,y+h*.75)];M=blob(P);cv.drawPath(M,fillp('#ffffff',shader=rad((x-rx*.2,y-h*.6),rx*1.3,['#ffd47c','#f0a63f','#c06a22'])));cv.save();cv.clipPath(M,True);r=np.random.default_rng(seed);k=rx/250
    for i in range(n):
        a,b=x+r.uniform(-rx,rx),y+r.uniform(-h,h);t=r.uniform(0,3.14);l=9*k**.5;cv.drawPath(curve([(a,b),(a+math.cos(t)*l,b+math.sin(t)*l*.6)]),strokep(5.2*k**.5,['#fff0c0','#ffdd90','#f6bb58','#d98a30'][i%4]))
    for i in range(int(n/9)):
        a,b=x+r.uniform(-rx,rx),y+r.uniform(-h,h);t=r.uniform(-.7,.7);c=curve([(a,b),(a+math.cos(t)*26*k,b+math.sin(t)*20*k)]);cv.drawPath(c,strokep(12*k**.6,'#8a3a10'));cv.drawPath(c,strokep(7.5*k**.6,'#f07a1e'))
    for u,v,s_ in((-.52,-.12,1.),(.10,-.42,1.15),(.55,.02,.95),(-.12,.30,1.),(.33,.46,.8),(-.70,.28,.8)):
        c=np.array([x+u*rx,y+v*h]);q=blob(c+np.array([(-34,6),(-22,-18),(6,-24),(32,-12),(34,10),(8,20),(-20,18)])*k*s_);cv.drawPath(q,fillp('#7a3d1e'));cv.drawPath(q,strokep(7*k**.6));cv.drawPath(curve([c+[-16*k,-6*k],c+[6*k,-12*k]]),strokep(5*k,'#b9683a'))
    c=np.array([x-.30*rx,y-.62*h]);q=blob(c+np.array([(-28,10),(-26,-12),(-8,-24),(0,-36),(8,-24),(26,-12),(28,10),(0,18)])*k);cv.drawPath(q,fillp('#f7ecd8'));cv.drawPath(q,strokep(7*k**.6));[cv.drawPath(curve([c+[d*k,12*k],c+[d*.4*k,-20*k]]),strokep(4*k)) for d in(-11,11)]
    q=curve([(x+.42*rx,y-.60*h),(x+.60*rx,y-.44*h),(x+.72*rx,y-.12*h)]);cv.drawPath(q,strokep(24*k**.8));cv.drawPath(q,strokep(14*k**.8,'#d02a22'))
    cv.restore();cv.drawPath(M,strokep(LW*.9))
def fire(cv,x,y,f,s=1.):
    r=np.random.default_rng(f//2)
    for c,k in(('#e2471c',1.),('#ff9a26',.72),('#ffe37a',.42)):
        P=[(x-88*k*s,y)]
        for i in range(5):P+=[(x+(-70+i*35)*k*s+r.uniform(-9,9),y-(62+38*(1-abs(i-2)/2)+r.uniform(-14,22))*k*s),(x+(-52+i*35)*k*s,y-24*k*s)]
        P[-1]=(x+88*k*s,y);cv.drawPath(blob(P,.8),fillp(c))
def qozon(cv,f,salt=0.,lid=None,stir=0.):
    x,y=QX,QY
    # o'choq
    P=[(x-330,y+96),(x+330,y+96),(x+372,y+470),(x-372,y+470)];cv.drawPath(poly(P),fillp('#ffffff',shader=rad((x,y+300),420,['#d98a4c','#a8623a','#5d3428'])));rough(cv,P+[P[0]],13,INK,1)
    for a,b,c in((-300,170,60),(-318,300,90),(230,180,64),(240,330,84),(-270,400,50)):rough(cv,[(x+a,y+b),(x+a+c,y+b+4)],5.5,L,abs(a),a=.7)
    A=[(x-122,y+470),(x-126,y+330),(x-84,y+262),(x,y+232),(x+84,y+262),(x+126,y+330),(x+122,y+470)];m=curve(A,True,.8);cv.drawPath(m,fillp('#1c0d0a'));cv.save();cv.clipPath(m,True);glow(cv,x,y+440,130,'#ff7a22',.9);fire(cv,x,y+462,f,1.35)
    for d,a_ in((-50,.25),(46,-.3)):q=curve([(x+d-60,y+458+a_*30),(x+d+60,y+458-a_*30)]);cv.drawPath(q,strokep(36));cv.drawPath(q,strokep(22,'#7a4320'))
    cv.restore();rough(cv,A,12,INK,2,True)
    # qozon
    B=[(x-292,y+4),(x-286,y+70),(x-222,y+150),(x-110,y+196),(x,y+206),(x+110,y+196),(x+222,y+150),(x+286,y+70),(x+292,y+4)];cv.drawPath(curve(B,True),fillp('#ffffff',shader=lin((x-290,0),(x+290,0),['#4b4a55','#2a2932','#16151b'])));cv.drawPath(curve(B),strokep(LW*1.1))
    cv.drawPath(curve([(x-246,y+74),(x-190,y+132),(x-100,y+168)]),strokep(12,'#7d7c8c',.8));cv.drawPath(blob(ell(x,y+150,190,46)),fillp('#ff7a22',.20,16))
    for sg in(-1,1):e=ell(x+sg*312,y+34,34,26);cv.drawPath(blob(e),strokep(30));cv.drawPath(blob(e),strokep(11,'#3b3a45'))
    cv.drawPath(blob(ell(x,y,300,64,n=28)),fillp('#24232b'));cv.drawPath(blob(ell(x,y,300,64,n=28)),strokep(LW*1.1));cv.drawPath(blob(ell(x,y,272,50,n=28)),fillp('#0e0d12'));cv.drawPath(blob(ell(x,y,272,50,n=28)),strokep(6,'#5b5a68'))
    rice(cv,x+math.sin(stir)*10,y-2,252,58+math.sin(stir*2)*5,3+int(stir*3)%7)
    if salt>0:saltheap(cv,x+24,y-34,150*salt**.5,150*salt**.8,f//3)
def saltheap(cv,x,y,w,h,sd=0):
    if h<8:return
    P=[(x-w,y+14),(x-w*.62,y-h*.30),(x-w*.26,y-h*.82),(x,y-h),(x+w*.28,y-h*.78),(x+w*.66,y-h*.28),(x+w,y+14),(x+w*.4,y+26),(x-w*.4,y+26)];M=blob(wob(P,sd,1.6));cv.drawPath(M,fillp('#ffffff',shader=lin((x-w*.4,y-h),(x+w,y+10),['#ffffff','#f3f8ff','#a9c3dc'])));cv.save();cv.clipPath(M,True);r=np.random.default_rng(4)
    for i in range(int(w*.8)):a,b=x+r.uniform(-w,w),y-r.uniform(-20,h);cv.drawPath(blob(ell(a,b,2.6,2.6)),fillp(['#7fa3c4','#ffffff'][i%2],.8))
    cv.restore();cv.drawPath(M,strokep(LW))
def steam(cv,x,y,f,n=5,s=1.):
    q=f//2*2
    for i in range(n):
        t=((q*.9+i*37)%60)/60;X=x+(i-(n-1)/2)*95*s+math.sin(t*5+i)*26;Y=y-t*330*s;r=(20+46*t)*s;a=.34*math.sin(math.pi*t)
        cv.drawPath(blob(wob(ell(X,Y,r*1.15,r,n=8),q+i,3)),fillp('#fff3df',a,5))
# ---- qo'ldagi buyumlar (0: panja ostida, 1: ustida)
def _tr(cv,hc,ang):cv.save();cv.translate(*map(float,hc));cv.rotate(ang)
def spoon(ang,load=True):
    def g(s,hc,fa,mir,st):
        if st:return
        cv=s.cv;_tr(cv,hc,ang);p=capsule((-58,0),(92,0),19,17);b=blob(ell(122,0,44,31));q=union(p,b);cv.drawPath(q,fillp('#c98a45'));cv.drawPath(q,strokep(LW*.85));cv.drawPath(blob(ell(124,-2,29,18)),fillp('#8a5424'))
        if load:rice(cv,124,-8,34,19,9,40)
        cv.restore()
    return g
def kapgir(ang):
    def g(s,hc,fa,mir,st):
        if st:return
        cv=s.cv;_tr(cv,hc,ang);p=capsule((-120,0),(150,0),17,17);b=blob(ell(206,0,66,48));cv.drawPath(union(p,b),fillp('#b9bfca'));cv.drawPath(union(p,b),strokep(LW*.85))
        for a in range(0,360,60):t=math.radians(a);cv.drawPath(blob(ell(206+math.cos(t)*32,math.sin(t)*23,6,6)),fillp(INK))
        cv.restore()
    return g
_tf={}
def label(cv,t,sz,x,y,c='#ffffff',ol=0):
    F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../top/fonts/bangers-latin-400-normal.ttf');fo=skia.Font(_tf.setdefault(1,skia.Typeface.MakeFromFile(F)),sz);b=skia.TextBlob.MakeFromString(t.replace("'",'’'),fo);x-=fo.measureText(t)/2
    if ol:cv.drawTextBlob(b,x+ol*.12,y+ol*.3,strokep(ol*1.05,INK));cv.drawTextBlob(b,x,y,strokep(ol,INK))
    cv.drawTextBlob(b,x,y,fillp(c))
def jarlid(cv,x,y,ang):
    _tr(cv,(x,y),ang);q=blob([(-40,14),(-42,-6),(-22,-24),(22,-24),(42,-6),(40,14)],.7);cv.drawPath(q,fillp('#c9953f'));cv.drawPath(q,strokep(LW*.8))
    for d in(-16,0,16):cv.drawPath(blob(ell(d,-11,4.5,3.5)),fillp(INK))
    cv.restore()
JS=1.35
def jarmouth(hc,ang,d=156):a=math.radians(ang);return hc[0]+math.cos(a)*d,hc[1]+math.sin(a)*d
def jar(ang,lid=True):
    """'TUZ' idishi: og'zi +x tomonda, qo'l pastki yarmidan ushlaydi"""
    def g(s,hc,fa,mir,st):
        if st:return
        cv=s.cv;_tr(cv,hc,ang);cv.translate(78,0);cv.scale(JS,JS);q=blob([(-64,-48),(-70,0),(-64,48),(10,54),(56,38),(62,0),(56,-38),(10,-54)],.75);cv.drawPath(q,fillp('#ffffff',shader=lin((0,-50),(0,50),['#ffffff','#e9f2f8','#a9c3dc'])));cv.save();cv.clipPath(q,True)
        cv.drawPath(curve([(47,-70),(52,0),(47,70)]),strokep(11,BLU));cv.restore();cv.drawPath(q,strokep(LW*.8))
        cv.save();cv.translate(14,0);cv.rotate(90 if math.sin(math.radians(ang))<0 else -90);label(cv,'TUZ',40,0,15,'#a8323a');cv.restore();cv.restore()
        if lid:jarlid(cv,*jarmouth(hc,ang,176),ang+90)
    return g
def teapot(cv,x,y,s=1.,ang=0):
    cv.save();cv.translate(x,y);cv.rotate(ang);cv.scale(s,s);S=blob([(74,20),(120,-6),(142,-62),(172,-84),(186,-66),(166,-40),(152,20),(96,66)]);cv.drawPath(S,fillp('#2f6fb8'));cv.drawPath(S,strokep(LW))
    h=blob(ell(-122,-4,52,54));cv.drawPath(h,strokep(38));cv.drawPath(h,strokep(17,'#2f6fb8'));B=blob([(-104,0),(-86,-66),(-36,-96),(36,-96),(86,-66),(104,0),(78,72),(0,88),(-78,72)]);cv.drawPath(B,fillp('#ffffff',shader=lin((-90,-60),(100,60),['#4a94da','#2a62ac','#173a78'])));cv.save();cv.clipPath(B,True)
    for a in range(0,360,45):t=math.radians(a);cv.drawPath(blob(ell(math.cos(t)*34,2+math.sin(t)*34,22,12,a)),fillp('#fbf6ea'))
    cv.drawPath(blob(ell(0,2,14,14)),fillp('#e2a93f'));cv.drawPath(curve([(-110,-58),(0,-46),(110,-58)]),strokep(9,'#fbf6ea'));cv.drawPath(curve([(-110,62),(0,74),(110,62)]),strokep(9,'#fbf6ea'))
    cv.restore();cv.drawPath(B,strokep(LW));K=blob([(-52,-92),(-40,-116),(0,-126),(40,-116),(52,-92),(0,-84)]);cv.drawPath(K,fillp('#2f6fb8'));cv.drawPath(K,strokep(LW*.9));cv.drawPath(blob(ell(0,-136,15,14)),fillp('#e2a93f'));cv.drawPath(blob(ell(0,-136,15,14)),strokep(LW*.8));cv.drawPath(curve([(-74,-34),(-62,-58),(-40,-74)]),strokep(10,'#ffffff',.85));cv.restore()
def holdpot(s_=1.,ang=0,dx=0,dy=0):
    def g(s,hc,fa,mir,st):
        if not st:teapot(s.cv,hc[0]+dx,hc[1]+dy,s_,ang)
    return g
def cat(cv,x,y,f,eyes='half',jump=0.):
    y-=jump;q=f//3;tw=math.sin(q*.55)*20
    tail=curve([(x+52,y-14),(x+104,y-6),(x+126,y-46+tw*.3),(x+112+tw*.6,y-92)]);cv.drawPath(tail,strokep(38));cv.drawPath(tail,strokep(18,'#e8893a'))
    B=blob(wob([(x-52,y+4),(x-58,y-50),(x-34,y-104),(x+34,y-104),(x+62,y-50),(x+60,y+4),(x,y+12)],q,.8));cv.drawPath(B,fillp('#e8893a'));cv.drawPath(B,strokep(LW));cv.drawPath(blob(ell(x-2,y-34,26,36)),fillp('#fff3df'))
    for d in(-20,20):cv.drawPath(blob(ell(x+d,y+2,19,13)),fillp('#fff3df'));cv.drawPath(blob(ell(x+d,y+2,19,13)),strokep(LW*.7))
    hy=y-132+math.sin(q*.4)*2;H_=blob(wob([(x-72,hy+8),(x-66,hy-34),(x-62,hy-84),(x-26,hy-54),(x+26,hy-54),(x+62,hy-84),(x+66,hy-34),(x+72,hy+8),(x+40,hy+46),(x,hy+52),(x-40,hy+46)],q,.7),.8);cv.drawPath(H_,fillp('#e8893a'));cv.save();cv.clipPath(H_,True)
    for d in(-16,0,16):cv.drawPath(curve([(x+d,hy-60),(x+d*.8,hy-34)]),strokep(8,'#a8541c'))
    cv.drawPath(blob(ell(x,hy+34,36,24)),fillp('#fff3df'));cv.restore();cv.drawPath(H_,strokep(LW))
    for sg in(-1,1):
        X=x+sg*27
        if eyes=='wide':cv.drawPath(blob(ell(X,hy-8,20,24)),fillp('#fff8c8'));cv.drawPath(blob(ell(X,hy-8,20,24)),strokep(LW*.65));cv.drawPath(blob(ell(X+2,hy-4,6,8)),fillp(INK))
        elif eyes=='half':cv.drawPath(blob(ell(X,hy-3,10,9)),fillp(INK));cv.drawPath(curve([(X-15,hy-11),(X+15,hy-11)]),strokep(LW*.6))
        else:cv.drawPath(curve([(X-14,hy-6),(X,hy+3),(X+14,hy-6)]),strokep(LW*.75))
        for k in(-6,8):cv.drawPath(curve([(x+sg*46,hy+24+k*.6),(x+sg*88,hy+20+k*1.5)]),strokep(4.5))
    cv.drawPath(blob([(x-8,hy+16),(x+8,hy+16),(x,hy+25)]),fillp('#d95f5f'))
    if eyes=='wide':cv.drawPath(blob(ell(x,hy+37,8,10)),fillp(INK))
    else:cv.drawPath(curve([(x-14,hy+31),(x-6,hy+36),(x,hy+27),(x+6,hy+36),(x+14,hy+31)]),strokep(LW*.5))
def table(cv,x,y,osh=1.):
    P=[(x-420,y),(x+420,y),(x+470,y+110),(x-470,y+110)];cv.drawPath(poly([(x-470,y+110),(x+470,y+110),(x+460,y+500),(x-460,y+500)]),fillp('#ffffff',shader=lin((0,y+110),(0,y+420),['#7d2a2c','#3a1218'])));cv.drawPath(poly(P),fillp('#ffffff',shader=lin((x-400,0),(x+400,0),['#e0a052','#c07a36','#8a5024'])));rough(cv,P+[P[0]],12,INK,3);rough(cv,[(x-470,y+132),(x+470,y+132)],16,'#e2a93f',4)
    for i in range(-5,6):cv.drawPath(blob([(x+i*86,y+176),(x+i*86+26,y+214),(x+i*86,y+252),(x+i*86-26,y+214)]),fillp('#e2a93f' if i%2 else '#1f6a70'))
    e=ell(x,y+34,190,46,n=24);cv.drawPath(blob(e),fillp('#f7f1e2'));cv.drawPath(blob(ell(x,y+34,166,36,n=24)),strokep(12,BLU));cv.drawPath(blob(e),strokep(LW));osh>0 and rice(cv,x,y+16,136*osh**.5,52*osh,5,200)
    q=blob(ell(x+318,y+52,88,30));cv.drawPath(q,fillp('#ffffff',shader=rad((x+300,y+40),100,['#f7cf84','#d98f3c','#a8602a'])));cv.drawPath(q,strokep(LW));cv.drawPath(blob(ell(x+318,y+48,38,12)),strokep(6,'#a8602a'))
