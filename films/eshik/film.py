"""Eshik: 32.8 s, so'zsiz. Chizma: ikkitalik (12/s), tez harakatda birtalik (24/s). Kamera 24/s."""
import sys, subprocess, os
from cast import *; import sett
from sett import DX0,DX1,DY0,DY1,WX0,WX1,WY0,WY1,K
FPS=24; IN0,IN1=22.4,27.8; INS=IN1-IN0; END=33.9
def ez(u,k):
    u=min(1,max(0,u))
    if k=='lin': return u
    if k=='in': return u*u*u
    if k=='out': return 1-(1-u)**3
    if k=='back': return 1+2.9*(u-1)**3+1.9*(u-1)**2
    if k=='ant': return -.13*math.sin(math.pi*u/.28) if u<.28 else ez((u-.28)/.72,'back')
    return u*u*(3-2*u)
class Track:
    def __init__(s,base,keys): s.b=base; s.k=sorted(keys,key=lambda q:q[0])
    def __call__(s,t):
        p=dict(s.b)
        for t0,d,ch,e in s.k:
            if t<t0: break
            for n,v in ch.items():
                a=p.get(n,0)
                p[n]=v if d<=0 or isinstance(v,str) or v is None or a is None or n in('hold','coin','cap','glove') else a+(v-a)*ez((t-t0)/d,e)
        return p
# ---- BOLA ----
B=Track({**BO0,'x':430,'by':70,'yaw':72,'es':1.05,'rx':-30,'lx':30},[
 (0,1.02,{'x':430},'lin'),(1.45,1.05,{'x':1010},'lin'),(1.45,0,{'lean':26,'mo':.5,'mw':.8,'bi':8,'bo':6,'step':42,'pitch':-4},''),
 (2.5,.22,{'x':1046,'lean':-26,'by':40},'out'),(2.72,.3,{'lean':0,'x':1040},'back'),
 (2.62,.24,{'rx':-62,'ry':-246,'lx':60,'ly':-246,'ra':-40,'la':-140,'rk':'open','lk':'open','by':12,'yaw':52,'mo':1,'mw':1.05,'es':1.22,'ps':.55,'bi':13,'bo':12,'hair':1,'sm':-.4,'sy':1.08},'ant'),(3.0,.4,{'sy':1,'hair':.3},'back'),
 # yaqin: yutinadi
 (2.62,.2,{'arc':-9},'out'),(3.2,.3,{'arc':0},'io'),(5.74,.1,{'arc':13,'sh':12},'out'),(6.0,.4,{'arc':7,'sh':9},'io'),(9.2,0,{'arc':5,'sh':6},''),(9.6,.3,{'ba':3},'io'),(10.3,.3,{'ba':0,'sadl':.6},'io'),(11.4,0,{'arc':-5,'sh':0,'sadl':.8,'quiv':.5},''),(17.86,.08,{'arc':12,'sh':10},'out'),(18.1,.4,{'arc':2,'sh':0},'io'),(19.95,.75,{'arc':11,'sh':-7,'sadl':1},'io'),(19.6,.5,{'wet':1,'wob':1,'quiv':.8},'io'),(24.75,.3,{'arc':0,'sh':0,'wob':0,'quiv':0,'sadl':0},'io'),(25.2,0,{'wet':0},''),(28.45,.3,{'arc':-7,'sh':8,'ba':2},'back'),(29.05,0,{'arc':0,'sh':0,'ba':0},''),(29.5,.3,{'arc':-10},'io'),(29.84,.12,{'arc':10},'out'),(30.1,.3,{'arc':0},'io'),(30.42,.08,{'sh':12},'out'),(31.35,.3,{'sh':3},'io'),(31.75,.3,{'arc':-6,'sh':7},'back'),
 (3.75,.35,{'rx':-14,'ry':-104,'lx':16,'ly':-100,'ra':10,'la':170,'rk':'relax','lk':'relax','mo':.12,'mw':.7,'es':1.1,'sm':-.7,'by':22,'yaw':44,'hair':0},'io'),
 (4.15,.2,{'gx':.6,'gy':-.1},'out'),(4.4,.12,{'mo':0,'pitch':-9,'neck':183},'io'),(4.52,.14,{'pitch':10,'neck':168},'io'),(4.68,.2,{'pitch':0,'neck':176},'back'),
 (4.95,.1,{'neck':184,'es':1.2,'hair':.6},'out'),(5.1,.2,{'neck':174,'hair':.1},'io'),(5.22,.08,{'neck':186,'es':1.25,'hair':.9,'ps':.45},'out'),(5.32,.16,{'neck':170},'io'),
 # eshik ochiladi: sakrab tushadi
 (5.74,.10,{'lean':-34,'x':1000,'lift':30,'mo':1,'mw':1.1,'sy':1.15,'hair':1.4,'es':1.3,'rx':-70,'ry':-150,'lx':40,'ly':-170,'rk':'open','lk':'open','ra':-120,'la':-40},'out'),(5.84,.12,{'lift':0,'sy':.9},'in'),(5.96,.35,{'sy':1,'lean':-14,'neck':160,'mo':.35,'mw':.7,'hair':.2,'rx':-20,'ry':-100,'lx':18,'ly':-104,'ra':10,'la':170,'rk':'relax','lk':'relax'},'back'),
 (6.4,.4,{'pitch':-20,'gy':-.7,'gx':.4,'yaw':40},'io'),(7.2,.1,{'bi':14},''),
 (8.45,.3,{'ry':-215,'rx':-48,'ra':-95,'rk':'open','mo':0,'sm':.5},'ant'),
 # yaqin yuz: qo'rqinchli tabassum
 (9.2,0,{'yaw':34,'pitch':-17,'sm':0,'lean':-6,'neck':168,'rx':-30,'ry':-80,'ra':95,'rk':'relax'},''),(9.45,.3,{'sm':1,'mo':.25,'mw':1.3,'bi':13,'bo':-2,'es':1.12,'ps':.7,'sweat':.05},'back'),(9.6,.9,{'sweat':1},'in'),(10.5,0,{'sweat':0},''),
 (10.3,.3,{'sm':-.7,'mo':0,'mw':.75,'bi':12,'bo':-5},'io'),(10.55,.25,{'pitch':14,'gy':.8,'gx':-.3,'yaw':18,'rx':-34,'ry':-66,'ra':70},'io'),(10.95,.0,{'coin':-1,'rk':'flat','rf':1},''),(10.95,.35,{'rx':34,'ry':-122,'ra':-14,'pitch':6,'yaw':28,'gx':.2,'gy':.3},'back'),
 # uzatadi
 (11.4,0,{'by':30,'yaw':46,'pitch':-14,'gy':-.6,'gx':.5},''),(11.55,.45,{'rx':64,'ry':-150,'ra':-14,'lean':10,'neck':178,'es':1.12,'bi':14,'bo':-6},'ant'),
 (12.6,.4,{'mo':0,'sm':-.3,'mw':.6},'io'),
 # yopildi
 (17.2,0,{'pitch':-10},''),(17.86,.08,{'lean':-22,'neck':162,'lu':1,'hair':1.2,'sy':.9},'out'),(18.0,.5,{'lean':0,'neck':174,'hair':0,'sy':1},'back'),(18.35,.2,{'lu':.05},'io'),
 (19.0,.0,{'es':1.05,'ps':.95},''),(19.25,.45,{'pitch':15,'gy':.9,'gx':.3,'yaw':36,'rx':34,'ry':-122,'ra':0},'io'),
 (19.95,.75,{'neck':160,'lean':8,'pitch':22,'rx':-18,'ry':-66,'ra':88,'sm':-1,'bi':14,'bo':-8,'lu':.38},'io'),(20.35,0,{'rk':'fist','coin':0},''),
 (20.95,.5,{'yaw':-68,'by':-62},'io'),(21.0,.25,{'pitch':26},'io'),(21.4,2.35,{'x':826},'lin'),(21.4,0,{'step':19,'pitch':20},''),
 # to'p tegadi
 (24.62,.12,{'lean':12,'neck':168,'hair':.8,'lu':0,'es':1.15},'out'),(24.74,.3,{'lean':2,'neck':172,'hair':0},'back'),(24.8,.3,{'yaw':58,'pitch':0},'ant'),(24.88,.35,{'by':30},'io'),
 (25.5,0,{'sm':-.2,'bi':11,'bo':3},''),
 # yuzi yorishadi
 (27.6,0,{'yaw':36,'pitch':-3,'gx':.5,'gy':-.1,'lu':.1,'mo':0,'sm':-.1,'mw':.7,'es':1.05,'bi':8,'bo':6,'neck':172,'lean':0},''),(28.0,.28,{'mo':.22,'bi':13,'bo':11,'es':1.2,'pitch':-6},'out'),(28.45,.38,{'sm':1,'mo':.85,'mw':1.35,'ll':.36,'bi':10,'bo':10,'hair':.7,'neck':182,'blush':.75,'es':1.05,'sy':1.05},'ant'),(28.85,.2,{'sy':1,'hair':.3},'back'),
 # tepadi
 (29.05,0,{'yaw':70,'by':70,'mo':.5,'ll':.1,'pitch':0},''),(29.2,.3,{'x':770,'lean':-14},'io'),(29.5,.36,{'x':868,'lean':22},'in'),(29.5,0,{'step':34},''),(29.84,.12,{'flx':78,'fl':62,'lean':-26,'rx':-60,'ry':-150,'lx':40,'ly':-150,'lk':'open','sy':1.08},'out'),(30.02,.35,{'flx':0,'fl':0,'lean':0,'sy':1,'by':26},'back'),
 (30.42,.08,{'lift':16,'neck':184,'es':1.28,'ps':.5,'mo':.9,'mw':.6,'sm':-.3,'bi':14,'bo':13,'hair':1.3,'rx':-24,'ry':-110,'lx':20,'ly':-112},'out'),(30.5,.12,{'lift':0,'neck':166},'in'),
 (31.35,.3,{'mo':.1,'sm':0,'gx':.45,'gy':-.4,'yaw':42,'pitch':-10,'neck':174,'hair':0},'io'),(31.75,.3,{'sm':1,'mo':.8,'mw':1.35,'ll':.38,'bi':9,'bo':9,'es':1.05,'ps':1},'back'),
])
# ---- CHOL ----
O=Track({**CH0,'x':1384,'y':892},[
 (5.6,0,{'by':-14,'yaw':-14,'lean':10,'neck':425,'lt':1,'bi':-8,'bo':8,'mo':0,'hold':1,'lk':'grip','lx':60,'ly':-250,'la':-60,'lf':1},''),
 (5.76,.2,{'lean':-34,'neck':468,'mo':.95,'lx':138,'ly':-545,'la':-75,'rx':-108,'ry':-250,'rk':'fist','ra':120,'must':.45,'sy':1.08,'lu':.12,'ll':.25,'sm':-.2},'back'),(6.0,.3,{'sy':1,'mo':.6},'back'),
 (5.76,.2,{'sh':16},'back'),(6.2,.3,{'sh':5},'io'),(7.65,.3,{'sh':0,'ba':4},'io'),(8.75,.18,{'ba':0,'sh':8},'out'),(11.4,0,{'sh':0},''),(13.1,.3,{'ba':3.5},'io'),(14.75,.5,{'ba':0},'io'),(15.2,.6,{'sadl':.8,'wet':.55,'quiv':.5},'io'),(15.3,0,{'refl':1,'ps':2.1},''),(16.3,0,{'refl':0,'ps':1.,'quiv':0},''),(16.5,.2,{'sadl':0,'wet':0,'sh':12},'out'),(17.2,.3,{'sh':4},'io'),(22,0,{'sh':0},''),(25.6,.3,{'sh':8,'ba':3},'io'),(26.5,.5,{'sh':0,'ba':0},'io'),(27.05,.3,{'sh':12},'back'),(29.05,0,{'sh':6},''),(30.42,.1,{'sh':14},'out'),(31.6,.35,{'sh':6},'back'),
 (6.35,.36,{'yaw':64,'lean':8,'mo':0,'must':0},'ant'),(6.35,.3,{'gx':.7},'out'),(7.0,.42,{'yaw':-66,'lean':-34,'gx':-.8},'ant'),
 (7.65,.3,{'lt':0,'bi':4,'bo':10,'bb':8,'lu':.1,'ll':0,'yaw':-52,'gx':-.2,'ly':-236,'lx':122,'la':-10},'io'),(8.05,.2,{'gy':.9,'gx':-.4},'out'),(8.2,.45,{'pitch':30,'yaw':-46,'lean':-52,'neck':446},'io'),(8.75,.18,{'lt':1,'bi':-8,'bo':7,'bb':5,'ll':.25,'lu':.2},'out'),(8.8,.3,{'neck':430,'lean':-60},'back'),
 (11.4,0,{'lean':-44,'pitch':28,'by':-30,'ly':-230,'lx':92,'la':-30,'rx':-70,'ry':-196,'rk':'relax','ra':100},''),
 (11.95,.2,{'gy':.9,'gx':-.6},'out'),(12.15,.75,{'lean':-104,'neck':392,'pitch':34,'lt':.2,'bi':0,'bo':2},'io'),(13.1,.3,{'lt':0,'bi':8,'bo':1,'lu':.1},'io'),
 # yuzi yumshaydi
 (14.2,0,{'lean':-70,'neck':420,'pitch':20,'yaw':-36,'bi':6,'bo':1,'gx':-.6,'gy':.9,'ly':-320,'lx':122,'la':-60,'by':-6},''),(14.75,.45,{'ly':-352,'lx':52,'la':-72,'yaw':-2,'gx':.45,'gy':.8,'pitch':18},'io'),(15.2,.9,{'bi':14,'bo':-4,'lu':.26,'must':.22,'sm':.45,'roll':7},'io'),
 (16.3,.12,{'gx':-.9,'gy':.5},'out'),(16.5,.2,{'yaw':-34,'lt':1,'bi':-9,'bo':8,'roll':0,'must':-.12,'sm':0,'ps':.9,'lu':.22,'ll':.28,'pitch':10},'ant'),(16.8,.12,{'sy':1.05,'must':.15},'out'),(16.92,.2,{'sy':1,'must':-.1},'back'),
 (17.2,.35,{'lean':0,'neck':452,'pitch':0,'yaw':-24,'by':0,'ly':-240,'la':20},'ant'),(17.5,.3,{'yaw':70,'by':60},'io'),
 # qaytadi: qalpoq, qo'lqop
 (22,0,{**{k:CH0[k] for k in('lean','neck','pitch','roll','bi','bo','lu','ll','lt','mo','sm','must','ps','gy','hold','sy')},'cap':1,'glove':1,'by':8,'yaw':28,'gx':.4,'rx':-70,'ry':-214,'lx':72,'ly':-214,'ra':70,'la':110,'rk':'relax','lk':'relax'},''),
 (25.0,0,{'yaw':34,'gx':.6,'gy':.3,'bi':9,'bo':-1,'pitch':8,'neck':440},''),(25.55,.16,{'gx':-.9,'gy':.1},'out'),(25.95,.14,{'gx':.6,'gy':.4},'out'),(26.25,.45,{'yaw':-34,'gx':-.6,'gy':.1,'pitch':0,'neck':452},'io'),(26.55,.6,{'sm':1,'must':1,'bi':10,'bo':4,'ll':.4,'lu':.06},'io'),(26.9,.25,{'mo':.35},'io'),
 (27.0,.12,{'bi':14,'bo':10},'out'),(27.14,.12,{'bi':5,'bo':1},'io'),(27.27,.12,{'bi':14,'bo':10},'out'),(27.05,.3,{'rx':-128,'ry':-430,'lx':140,'ly':-430,'ra':-80,'la':-100,'rk':'open','lk':'open'},'ant'),
 (29.05,0,{'neck':372,'x':1370,'y':905,'by':-14,'yaw':-52,'lean':-24,'rx':-168,'ry':-300,'lx':150,'ly':-300,'ra':-110,'la':-60,'ft':34,'gx':-.6,'bi':-3,'bo':5,'sm':.6,'mo':.1,'must':.5,'ll':.2,'pitch':6},''),
 (29.95,.2,{'lean':62,'x':1440,'rx':60,'ry':-520,'lx':170,'ly':-500,'ra':-60,'la':-50,'neck':440,'yaw':50,'mo':.8,'sm':0,'sy':1.12,'ll':0,'bi':10,'bo':10},'ant'),(30.2,.3,{'sy':.95,'lean':30},'in'),
 (30.42,.1,{'neck':470,'yaw':60,'bi':14,'bo':12,'es':1.12,'ps':.6,'rx':-74,'ry':-545,'lx':74,'ly':-545,'ra':-60,'la':-120,'lean':0,'must':.6,'sy':1.08},'out'),(30.55,.3,{'sy':1,'neck':440,'mo':.2,'must':0},'back'),
 (31.0,.55,{'yaw':-54,'gx':-.5,'gy':.35,'pitch':10,'by':-10},'io'),(31.0,.4,{'rx':-90,'ry':-200,'lx':90,'ly':-200,'ra':95,'la':85,'rk':'relax','lk':'relax'},'io'),
 (31.68,.4,{'lean':-58,'neck':418,'roll':-7},'back'),(31.6,.35,{'yaw':-38,'sm':1,'mo':.6,'must':1,'ll':.42,'bi':9,'bo':6,'es':1,'ps':1},'back'),
])
DOOR=Track({'o':0},[(5.66,.13,{'o':1},'out'),(17.72,.13,{'o':0},'in'),(22.75,1.1,{'o':.92},'io')])
# kamera: (t0,t1, (cx,cy,z) -> (cx,cy,z))
SH=[(0,3.5,(1190,600,.93),(1215,606,.93)),(3.5,5.5,(1050,775,2.0),(1052,768,2.18)),(5.5,6.42,(1300,590,1.16),(1310,560,1.24)),(6.42,9.2,(1230,610,1.22),(1225,622,1.28)),(9.2,11.4,(1040,708,3.9),(1040,704,4.1)),
    (11.4,12.1,(1086,752,6.2),(1088,750,6.7)),(12.1,14.2,(1190,655,1.62),(1186,660,1.72)),(14.2,15.3,(1335,428,3.2),(1332,422,3.4)),(15.3,16.3,(1324,412,7.4),(1325,409,8.3)),(16.3,17.2,(1322,424,3.5),(1316,420,3.75)),(17.2,18.95,(1240,620,1.3),(1240,620,1.3)),(18.95,20.0,(1040,765,2.0),(1036,765,2.1)),(20.0,20.9,(1022,722,4.3),(1024,726,4.6)),(20.9,22.4,(985,770,2.05),(950,775,2.1)),
    (22.4,25.0,(1130,640,1.1),(1105,650,1.16)),(25.0,27.6,(1392,392,3.05),(1392,384,3.3)),(27.6,29.05,(838,704,3.9),(838,696,4.25)),(29.05,31.0,(1395,612,1.32),(1400,610,1.36)),(31.0,31.62,(1112,632,1.5),(1112,630,1.54)),(31.62,END,(1165,590,1.98),(1165,584,2.2))]
SHAKE=[(1.05,.35,7),(4.95,.2,7),(5.22,.2,10),(5.74,.3,9),(17.85,.4,13),(30.36,.3,6)]
def cam(t):
    a=next(q for q in SH if t<q[1] or q[1]>=END); u=(t-a[0])/(a[1]-a[0]); u=u*u*(3-2*u) if a[0]!=0 else u
    c=np.array(a[2])+(np.array(a[3])-np.array(a[2]))*u; r=np.random.default_rng(int(t*24+.5)); d=np.zeros(2)
    for t0,dd,m in SHAKE:
        if t0<=t<t0+dd: d+=r.normal(size=2)*m*(1-(t-t0)/dd)*.5
    return c[0]+d[0]/c[2],c[1]+d[1]/c[2],c[2]
def ballpos(t):
    if .5<=t<1.05: u=(t-.5)/.55; return (230+1575*u,560-560*u+530*u*u),t*16,1.38,-14+22*u
    if 23.75<=t:
        if t<24.62:
            k=[(23.75,1330,0),(24.05,1165,64),(24.33,1010,36),(24.62,862,14)]
            for (a,xa,_),(b,xb,h) in zip(k,k[1:]):
                if t<=b: u=(t-a)/(b-a); y=(862 if a<23.8 else 896)*(1-u)+896*u-4*h*u*(1-u); return (xa+(xb-xa)*u,y),-t*9,1.+(.16 if u<.12 or u>.9 else 0)*(1 if h>30 else 0),0
        if t<29.9: u=min(1,(t-24.62)/.5); return (862+34*ez(u,'out'),896),-24.62*9+3*ez(u,'out'),1,0
        if t<30.36: u=(t-29.9)/.46; return (896+1055*u,896-760*u+420*u*u),t*18,1.36,-28+24*u
    return None
def spr(cv,im,x0,y0,q): 
    m=skia.Matrix(); m.setPolyToPoly([skia.Point(0,0),skia.Point(im.width(),0),skia.Point(im.width(),im.height()),skia.Point(0,im.height())],[skia.Point(*map(float,p)) for p in q]); cv.save(); cv.concat(m); cv.drawImage(im,0,0,LS); cv.restore()
LS=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def window(cv,t):
    for i,(x0,x1,tb,c) in enumerate(((WX0,(WX0+WX1)/2-7,1.05,(1806,532)),((WX0+WX1)/2+7,WX1,30.36,(1951,556)))):
        q=sett.R(x0,WY0,x1,WY1); cv.drawPath(q,sett.lin((x0,WY0),(x1,WY1),hx('6a4a68'),hx('f2a86a')))
        cv.save(); cv.clipPath(q,skia.ClipOp.kIntersect,True)
        cv.drawPath(poly([(x0-10,WY0),(x0+44,WY0),(x0+34,WY1),(x0-10,WY1)]),paint(hx('f0dcc0'),.55))
        cv.drawPath(poly([(x0+70,WY0),(x0+104,WY0),(x0+20,WY1),(x0-14,WY1)]),paint((255,246,214),.42)); cv.drawPath(poly([(x0+116,WY0),(x0+126,WY0),(x0+42,WY1),(x0+32,WY1)]),paint((255,246,214),.4))
        if t>=tb:
            r=np.random.default_rng(3+i); P=[(c[0]+math.cos(a)*(66 if k%2 else 38)*r.uniform(.8,1.25),c[1]+math.sin(a)*(82 if k%2 else 44)*r.uniform(.8,1.25)) for k,a in enumerate(np.linspace(0,6.28,19)[:-1])]
            cv.drawPath(poly(P),paint(hx('3a2036'))); cv.drawPath(poly(P),paint((255,250,230),.9,w=2.6))
            for k in range(1,18,4): stroke(cv,[P[k],(P[k][0]*1.9-c[0]*.9,P[k][1]*1.9-c[1]*.9)],.7,c=(255,250,230))
        cv.restore()
    cv.drawPath(sett.R((WX0+WX1)/2-7,WY0,(WX0+WX1)/2+7,WY1),paint(hx('2f6277')))
    for tb,c in((1.05,(1806,532)),(30.36,(1951,556))):
        if tb<=t<tb+.95:
            u=t-tb; r=np.random.default_rng(int(tb*10))
            if u<.1:
                for a in np.linspace(0,6.28,13)[:-1]: d=np.array([math.cos(a),math.sin(a)]); stroke(cv,[c+d*50,c+d*r.uniform(95,150)],2.4,c=(255,246,206))
            for _ in range(22):
                vx,vy=r.normal()*190,r.uniform(-330,40); q=np.array([c[0]+vx*u,c[1]+vy*u+620*u*u]); a=r.uniform(0,6)+u*r.normal()*9; s=r.uniform(6,17)
                if q[1]<930: cv.drawPath(poly([q+s*np.array([math.cos(a+z),math.sin(a+z)*.8]) for z in(0,2.2,3.9)]),paint((222,240,240),.9)); cv.drawPath(poly([q+s*np.array([math.cos(a+z),math.sin(a+z)*.8]) for z in(0,2.2,3.9)]),paint(INK,.8,w=1.8))
def shadow(cv,x,y,w): cv.drawPath(circ((x+w*.35,y),w,w*.17),paint((70,34,76),.42,blur=5,mode=MUL))
RUNS=[(1.45,2.5,3.2),(21.4,23.72,1.12),(29.5,29.84,3.2)]
BLB=[3.6,4.8,7.1,10.35,12.9,19.6,21.05,25.2,31.3]; BLO=[8.0,12.05,13.6,14.7,16.42,25.75,26.3,31.05]
def alive(tr,t,bl,off):
    p=tr(t); q0=tr(t-.05); q1=tr(t+.03); v=(q1['yaw']-q0['yaw'])/.08
    if abs(v)>170: p['sx']=p['sx']*(1+min(.26,abs(v)/1900)); p['sy']*=.95; p['lu']=max(p['lu'],.8)
    for b in bl:
        if b<=t<b+.17: p['lu']=max(p['lu'],1. if b+.04<=t<b+.12 else .55)
    vy=(tr(t+.03)['neck']-tr(t-.09)['neck']); vx=(q1['x']+q1['lean']-q0['x']-q0['lean'])
    if 'hair' in p: p['hair']+=float(np.clip(-vy*.045,-.8,.9))+float(np.clip(-v*.0011,-.5,.5))
    if 'sway' in p: a_=tr(t-.13); p['sway']+=float(np.clip((a_['x']+a_['lean']-p['x']-p['lean'])*.42,-26,26)); p['must']+=float(np.clip(vy*.007,-.25,.25)); p['roll']+=float(np.clip(-(p['lean']-a_['lean'])*.12,-7,7))
    p['neck']+=1.7*math.sin(t*2.3+off); p['roll']+=.9*math.sin(t*1.7+off); return p
IM=None
def bake():
    global IM
    if IM is None: IM=sett.load()
def world(cv,t,td):
    BOIL[0]=int(td*12+.5)
    # eshik ichi
    o=DOOR(t)['o']; cv.save(); cv.clipPath(sett.R(DX0,DY0,DX1,DY1),skia.ClipOp.kIntersect,True); cv.drawImageRect(IM[3],skia.Rect.MakeLTRB(DX0,DY0,DX1,DY1),LS)
    vis=5.62<=t<17.86 or t>=22.75; inside=t>17.55 and t<18 or 22.7<t<25 or 5.6<t<5.72
    op=alive(O,td,BLO,1.) if vis else None
    if vis and inside: chol(cv,op)
    w=(DX1-DX0)*(1-o)+36*o; k=o
    if o<.995 or True:
        q=[(DX0,DY0),(DX0+w,DY0+44*k),(DX0+w,DY1-30*k),(DX0,DY1)]; spr(cv,IM[2],0,0,q)
        if k>.05: cv.drawPath(poly(q),paint((60,30,70),.42*k,mode=MUL))
    if o>.02: cv.drawPath(sett.R(DX0,DY0,DX1,DY0+30),paint((50,20,50),.5,blur=12,mode=MUL))
    cv.restore()
    if o>.3: cv.drawPath(poly([(DX0,888),(DX1,888),(DX1+60,945),(DX0-90,945)]),paint((255,190,100),.30*o,blur=9,mode=SCR))
    bl=ballpos(td if t>1.1 and not 23.7<t<24.7 and not 29.8<t<30.4 else t)
    if bl and t>=29.9 or (bl and t<2): pass
    if vis and not inside:
        shadow(cv,op['x'],op['y']+6,100); lit(cv,lambda c:chol(c,op),(op['x'],560),t); smear(cv,O,td,op,62)
    p=alive(B,td,BLB,0)
    if t>=1.4:
        for a,b,f in RUNS:
            if a<=t<b: p['ph']=(td-a)*f; k_=1 if f>2 else .45; p['neck']+=abs(math.sin(p['ph']*2*math.pi))*7*k_; z=math.sin(p['ph']*2*math.pi)*34*k_; p['rx'],p['lx']=-14-z,14+z; p['ry']=p['ly']=-96 if f>2 else -72; p['rk']=p['lk']='fist' if f>2 else 'relax'
        shadow(cv,p['x'],p['y']+2,42-p['lift']*.3)
        if 11.4<=t<14.2: p['ry']+=math.sin(td*47)*1.6; p['rx']+=math.sin(td*39)*1.1
        lit(cv,lambda c:bola(c,p),(p['x'],770),t,wall=(o<.02 or p['x']<1010)); smear(cv,B,td,p,44)
    if bl:
        (x,y),r,sq,d=bl; 
        if t>2 and t<29.9: shadow(cv,x,914,22)
        if sq>1.3:
            for q in(-14,0,14): e=np.array([math.cos(math.radians(d)),math.sin(math.radians(d))]); m=np.array([-e[1],e[0]]); stroke(cv,[np.array([x,y])-e*46+m*q,np.array([x,y])-e*(150-abs(q)*3)+m*q],1.6,c=(255,238,200),a=.75)
        ball(cv,(x,y),25,r,sq,d)
    # chang
    for t0,xs,n in((2.5,(1040,1100),7),(17.87,(1210,1560),12),(29.5,(760,800),5)):
        u=(td-t0)/.7
        if .07<=u<1:
            r=np.random.default_rng(int(t0*7))
            for _ in range(n):
                c=(r.uniform(*xs)+r.normal()*60*u,918-r.uniform(8,60)*u); s=r.uniform(8,17)*(1+u*1.3)*(1-u*.4); cv.drawPath(rough(circ(c,s,s*.8),1.6),paint(hx('f2cfa0'),.75*(1-u))); cv.drawPath(rough(circ(c,s,s*.8),1.6),paint(hx('b07a62'),.7*(1-u),w=2))
    # barglar
    r=np.random.default_rng(2)
    L=[(r.uniform(-2,33),r.uniform(700,2150),r.uniform(0,6)) for _ in range(13)]+[(17.95,1130,.5),(18.1,1330,2.),(18.0,1420,4.),(19.3,1090,1.)]
    for t0,x,ph in L:
        u=t-t0
        if 0<=u<6.5 and cam(t)[2]<2.2:
            y=170+u*118; 
            if y<905: q=np.array([x-u*26+math.sin(u*2.6+ph)*42,y+math.cos(u*5.2+ph)*9]); sett.leaf(cv,q,15,math.sin(u*2.6+ph)*1.1+ph,[hx('d9793f'),hx('d9b855'),hx('a5ad55')][int(ph*7)%3])
    # chol eshik taqillab yurgani: shovqin chiziqlari
    for a in(4.95,5.22):
        if a<=t<a+.16 and False: pass
def pic(f):
    r=skia.PictureRecorder(); f(r.beginRecording(skia.Rect.MakeLTRB(-300,-300,2700,1500))); return r.finishRecordingAsPicture()
_r=np.random.default_rng(11); DAP=[(_r.uniform(-260,260),_r.uniform(-330,330),_r.uniform(22,52),_r.uniform(0,6)) for _ in range(17)]
def lit(cv,f,c,t,wall=True,warm=(255,196,110),cool=(92,70,160),k=.34):
    """devorga tushgan soya + gavdadagi nur va barg soyalari"""
    p=pic(f)
    if wall:
        cv.save(); cv.clipPath(sett.R(822,96,2400,884),skia.ClipOp.kIntersect,True)
        q=skia.Paint(ColorFilter=skia.ColorFilters.Blend(C((104,56,108),.40),skia.BlendMode.kSrcIn),ImageFilter=skia.ImageFilters.Blur(5,5),BlendMode=MUL); cv.translate(58,-6); cv.saveLayer(None,q); cv.drawPicture(p); cv.restore(); cv.restore()
    cv.saveLayer(None,None); cv.drawPicture(p); x,y=c; T=skia.BlendMode.kSrcATop
    cv.drawPaint(skia.Paint(BlendMode=T,Shader=skia.GradientShader.MakeLinear([skia.Point(x-95,y-160),skia.Point(x+110,y+150)],[C(warm,k),C(warm,0),C(cool,k)],[0,.5,1])))
    for dx,dy,r,ph in DAP: cv.drawPath(circ((x+dx+math.sin(t*.9+ph)*7,y+dy+math.cos(t*.7+ph)*5),r,r*.7,ph),paint((84,44,104),.15,blur=6,mode=T))
    cv.restore()
def smear(cv,tr,t,p,R_):
    """tez burilishda quruq mo'yqalam izlari"""
    a=tr(t-.055)['yaw']; v=(p['yaw']-a)/.055
    if abs(v)<260: return
    hc=np.array([p['x']+p['lean'],p['y']-p['neck']-(58 if R_>50 else 44)]); r=np.random.default_rng(BOIL[0]); d=1 if v>0 else -1
    for k in range(9):
        yy=r.uniform(-.75,.75)*R_; x1=math.sin(math.radians(p['yaw']))*R_*.9; L_=r.uniform(.6,1.5)*R_; col=[(255,236,205),(160,92,80),(246,240,228)][k%3]
        stroke(cv,[hc+[x1-d*L_,yy+4],hc+[x1-d*L_*.5,yy-2],hc+[x1-d*6,yy]],r.uniform(.6,1.7),c=col,a=.75)
def motes(cv,t,n=46,a=.5):
    r=np.random.default_rng(4)
    for _ in range(n):
        x,y,s,ph=r.uniform(0,1920),r.uniform(0,1080),r.uniform(1,3.4),r.uniform(0,6); x=(x+t*14*s*.5+math.sin(t*.8+ph)*22)%1920; y=(y-t*7*s*.5+math.cos(t*.6+ph)*16)%1080
        cv.drawPath(circ((x,y),s),paint((255,232,170),a*(.4+.6*abs(math.sin(t*1.3+ph))),blur=1.2,mode=SCR))
def persp(cv,kind):
    D_={'past':[(250,-30),(1670,-30),(2070,1080),(-150,1080)],'baland':[(-170,0),(2090,0),(1710,1110),(210,1110)]}[kind]
    m=skia.Matrix(); m.setPolyToPoly([skia.Point(0,0),skia.Point(1920,0),skia.Point(1920,1080),skia.Point(0,1080)],[skia.Point(*q) for q in D_]); cv.concat(m)
FX=None
def frame(i,scale=1.):
    bake(); T_=i/FPS+1e-4
    if IN0<=T_<IN1: import ichki; return ichki.frame(T_-IN0,i,scale)
    t=T_ if T_<IN0 else T_-INS; ones=any(a<=t<b for a,b in((.45,1.3),(2.45,2.95),(5.6,6.05),(6.35,6.7),(7.0,7.4),(16.45,16.8),(17.2,18.05),(24.6,25.0),(29.4,30.7))) or 1.45<t<2.5 
    td=t if ones else math.floor(t*12+.002)/12+1e-4; a0=max(q[0] for q in SH if q[0]<=t); td=max(td,a0+1e-4)
    W,H=int(1920*scale),int(1080*scale); S=skia.Surface(W,H); cv=S.getCanvas(); cv.scale(scale,scale); cx,cy,z=cam(t); cv.save()
    if 5.5<=t<6.42: persp(cv,'past')
    elif 9.2<=t<11.4: persp(cv,'baland')
    cv.translate(960,540)
    if 5.5<=t<6.42: cv.rotate(-3.5)
    cv.scale(z,z); cv.translate(-cx,-cy)
    LW[0]=3.6*z**-.38; bp=skia.Paint()
    if z>1.5: s=min(7,(z-1.4)*3.6)*scale; bp.setImageFilter(skia.ImageFilters.Blur(s,s,skia.TileMode.kClamp))
    BOIL[0]=int(td*12+.5); window(cv,td)
    if z>1.5:   # orqa fon bir oz xira: diqqat yuzda
        T=skia.Surface(W,H); c2=T.getCanvas(); c2.setMatrix(cv.getTotalMatrix()); c2.drawImageRect(IM[0],skia.Rect.MakeWH(2400,1200),LS); cv.save(); cv.resetMatrix(); cv.drawImage(T.makeImageSnapshot(),0,0,skia.SamplingOptions(),bp); cv.restore()
    else: cv.drawImageRect(IM[0],skia.Rect.MakeWH(2400,1200),LS)
    world(cv,t,td); cv.restore()
    # oldingi plan
    if z<1.5: 
        cv.save(); cv.translate(960,540); k=z*1.16; cv.scale(k,k); cv.translate(-cx-0,-cy); 
        cv.translate(cx-960/k*1.0,cy-540/k); cv.translate(-(cx-1200)*.25,0); cv.scale(.86,.92); cv.drawImage(IM[1],0,0,LS); cv.restore()
    motes(cv,t)
    # iliq nur, vinyetka
    cv.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kSoftLight,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(1920,700)],[C((255,214,140),.42),C((120,80,150),.30)])))
    sad=ez((t-18.2)/2,'io')*(1-ez((t-26.3)/1.2,'io'))
    if sad>0: cv.drawPaint(paint((150,150,205),.30*sad,mode=MUL))
    cv.drawPaint(skia.Paint(BlendMode=MUL,Shader=skia.GradientShader.MakeRadial(skia.Point(960,520),1250,[C((255,255,255)),C((255,255,255)),C((150,110,150))],[0,.55,1])))
    if t>32.95:
        u=ez((t-32.95)/.7,'io'); r=1250*(1-u); q=skia.Path(); q.addRect(skia.Rect.MakeWH(1920,1080)); q.addCircle(930,560,max(r,.5)); q.setFillType(skia.PathFillType.kEvenOdd); cv.drawPath(q,paint((24,12,20)))
    a=S.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3]
    g=GR[(i//2)%4][:H,:W]; return np.clip(a.astype(np.int16)+g[...,None],0,255).astype(np.uint8)
GR=[np.random.default_rng(k).normal(0,2.6,(1080,1920)).astype(np.int16) for k in range(4)]
if __name__=='__main__':
    import film as _f; frame=_f.frame; END,INS=_f.END,_f.INS; m=sys.argv[1]
    if m=='sheet':
        ts=[float(x) for x in sys.argv[3].split(',')]; n=int(sys.argv[4]) if len(sys.argv)>4 else 4; im=[cv2.resize(frame(int(t*FPS+.01),.5),(640,360),interpolation=cv2.INTER_AREA) for t in ts]
        for a,t in zip(im,ts): cv2.putText(a,f'{t:.2f}',(8,24),0,.7,(255,255,255),2)
        while len(im)%n: im.append(im[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(im[k:k+n]) for k in range(0,len(im),n)]))
    else:
        k,n=int(m),int(sys.argv[2]); T=int((END+INS)*FPS); a,b=T*k//n,T*(k+1)//n
        P=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r {FPS} -i - -c:v libx264 -crf 12 -preset veryfast -threads 1 -pix_fmt yuv420p {sys.argv[3]}/p{k:02d}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(a,b): P.stdin.write(frame(i).tobytes())
        P.stdin.close(); P.wait()
