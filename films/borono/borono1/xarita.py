"""Dunyo xaritasi: Borono qit'asi (7 o'lka), Tetis okeani, jirkanch qit'asi -> web/xarita.jpg + web/xarita.json. python3 xarita.py"""
import os,sys,json,math
OZI_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.dirname(OZI_),os.path.join(os.path.dirname(OZI_),'sinov/yuklash')]
from qoshin import *
from olam2 import noise,fbm,sm
import numpy as np,cv2
from PIL import Image
W,Hh=2400,1080
yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32)
wx=xx+(fbm(xx/90,yy/90)-.5)*170;wy=yy+(fbm(xx/90+40,yy/90+11)-.5)*170
def ell_(cx,cy,rx,ry):return 1-np.sqrt(((wx-cx)/rx)**2+((wy-cy)/ry)**2)
land=np.maximum.reduce([ell_(930,575,660,400),ell_(560,480,330,290),ell_(1300,640,310,300),ell_(1330,360,280,220)])
enemy=np.maximum.reduce([ell_(2130,520,300,520),ell_(2330,300,330,380),ell_(2300,900,330,300)])
SEED=[('adlan',860,540),('tetis',1360,640),('tog',880,290),('don',590,775),('botqoq',1020,820),('ormon',520,445),('ishgol',1350,350)]
d=np.stack([np.hypot(wx-x,(wy-y)*1.12) for _,x,y in SEED]);reg=np.argmin(d,0)
COL=[(196,176,96),(214,164,88),(170,182,176),(206,190,84),(96,128,92),(70,132,62),(126,70,66)]
def v(c):return np.array(c,np.float32)
# dengiz
dist=cv2.distanceTransform((np.maximum(land,enemy)<=0).astype(np.uint8),cv2.DIST_L2,5)
img=v((26,70,112))+(v((64,142,168))-v((26,70,112)))*(1-sm(0,150,dist))[...,None]
img+=((fbm(xx/28,yy/10)-.5)*22)[...,None]
for k,off in((14,0),(34,1.7),(58,3.1)):
    band=(np.abs(dist-k-(noise(xx/20,yy/20)-.5)*10)<1.6)&(noise(xx/34+off*9,yy/34)>.48);img[band]=img[band]*.45+v((214,240,236))*.55
# jirkanch qit'asi
e=enemy>0;n=fbm(xx/70,yy/70)
ec=v((58,24,34))+(v((112,44,40))-v((58,24,34)))*sm(.3,.7,n)[...,None];lava=sm(.022,0,np.abs(fbm(xx/120+9,yy/120)-.5))
ec=ec+(v((255,128,30))-ec)*(lava*sm(.02,.2,enemy))[...,None];img[e]=ec[e]
# Borono
l=land>0;col=np.array(COL,np.float32)[reg];col=col*(0.86+.3*fbm(xx/45,yy/45))[...,None]+((fbm(xx/9,yy/9,3)-.5)*26)[...,None]
sh=sm(.0,.07,land);col=v((232,214,150))+(col-v((232,214,150)))*sh[...,None];img[l]=col[l]
occ=l&(reg==6);img[occ]=img[occ]*.9+v((90,20,30))*.1
for m,c,w in((l,(30,18,22),7),(e,(14,6,10),7)):
    ed=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((w,w),np.uint8))>0;img[ed]=c
bord=np.zeros_like(l)
bord[1:]|=reg[1:]!=reg[:-1];bord[:,1:]|=reg[:,1:]!=reg[:,:-1];bord=cv2.dilate((bord&l).astype(np.uint8),np.ones((5,5),np.uint8))>0
dash=((xx+yy)%34<22);img[bord&dash&l]=(62,30,20)
front=cv2.dilate(((reg==6)&l).astype(np.uint8),np.ones((13,13),np.uint8)).astype(bool)&l&(reg!=6);img[front]=(196,36,30)
base=np.dstack([np.clip(img,0,255),np.full((Hh,W),255)]).astype(np.uint8)
sf=skia.Surface(W,Hh);cv=sf.getCanvas();cv.drawImage(skia.Image.fromarray(np.ascontiguousarray(base),colorType=skia.kRGBA_8888_ColorType),0,0)
g=np.random.default_rng(5)
def joy(i,n,pad=.06,gap=50,keep=None):
    P=[];t=0
    while len(P)<n and t<6000:
        t+=1;x,y=g.uniform(200,1700),g.uniform(150,1000);a,b=int(y),int(x)
        if reg[a,b]==i and land[a,b]>pad and all(math.hypot(x-p,y-q)>gap for p,q in P) and(keep is None or keep(x,y)):P.append((x,y))
    return sorted(P,key=lambda p:p[1])
def put(fn,x,y,s,flip=1):
    cv.drawPath(blob(ell(x,y,150*s*1.6,34*s*1.6)),fillp('#100808',.3,6));cv.save();cv.translate(x,y);cv.scale(s*flip,s);fn(cv);cv.restore()
def tog_(x,y,s,c='#8a8296',snow=True):
    O(cv,poly([(x-60*s,y),(x-6*s,y-96*s),(x+12*s,y-74*s),(x+62*s,y)]),c,4)
    cv.drawPath(poly([(x-6*s,y-96*s),(x+12*s,y-74*s),(x+62*s,y),(x+8*s,y)]),fillp('#2a1c34',.34))
    if snow:O(cv,poly([(x-24*s,y-66*s),(x-6*s,y-96*s),(x+12*s,y-74*s),(x+22*s,y-58*s),(x+6*s,y-64*s),(x-6*s,y-52*s),(x-12*s,y-66*s)]),'#f6fbff',3)
def daraxt_(x,y,s,c):
    cv.drawPath(poly([(x,y),(x,y-14*s)],False),strokep(6*s,'#4a2a18'));O(cv,blob([(x-17*s,y-14*s),(x-12*s,y-40*s),(x,y-50*s),(x+13*s,y-38*s),(x+17*s,y-14*s),(x,y-8*s)],.9),c,3)
    cv.drawPath(blob(ell(x-5*s,y-34*s,6*s,9*s)),fillp('#e8ffb0',.3))
for x,y in joy(2,34,gap=58,keep=lambda x,y:abs(x-880)>110 or abs(y-290)>70):tog_(x,y,g.uniform(.6,1.15))
for x,y in joy(5,95,gap=34):daraxt_(x,y,g.uniform(.75,1.15),('#2f7a34','#4a9a3c','#1f5f36')[g.integers(3)])
for x,y in joy(3,16,gap=84):          # ekin maydonlari
    cv.save();cv.translate(x,y);cv.rotate(g.uniform(-14,14));r=rr(-36,-20,72,40,4);O(cv,r,('#e8c040','#c8a430','#9ab83a')[g.integers(3)],3)
    for k in range(-28,32,9):cv.drawPath(poly([(k,-18),(k,18)],False),strokep(2,'#7a5a1a'))
    cv.restore()
for x,y in joy(4,40,gap=42):
    cv.drawPath(blob(ell(x,y,24,8)),fillp('#2a5a6a',.85))
    for k in(-10,0,9):cv.drawPath(curve([(x+k,y),(x+k+2,y-14),(x+k+6,y-24)],False),strokep(3,'#24401c'))
for i,nn in((0,22),(1,26)):
    for x,y in joy(i,nn,gap=66,keep=lambda x,y:math.hypot(x-860,y-520)>190 and math.hypot(x-1360,y-640)>130):daraxt_(x,y,g.uniform(.6,.9),('#4a9a3c','#7ab044','#e890a8')[g.integers(3)])
def uy(x,y,s=1,c='#c4473a'):
    O(cv,rr(x-16*s,y-20*s,32*s,20*s,2),'#f0e0b8',3);O(cv,poly([(x-22*s,y-19*s),(x,y-38*s),(x+22*s,y-19*s)]),c,3);O(cv,rr(x-4*s,y-12*s,8*s,12*s,1),'#5a3218',2)
for i in(0,1,3,5):
    for x,y in joy(i,3,gap=110,keep=lambda x,y:math.hypot(x-860,y-520)>200):[uy(x+a,y+b,.9) for a,b in((0,0),(34,10),(-30,14))]
cv.save();cv.translate(860,568);cv.scale(.092,.092);adlan_(cv);cv.restore()
# Tetis sohili: minoralar va jang
for x,y in((1500,690),(1470,790),(1540,560)):put(minora,x,y,.072)
for i,(x,y) in enumerate(((1452,610),(1485,640),(1440,665),(1478,712),(1420,730),(1500,600))):askar(cv,x,y,.05,i=i)
# ishgol qilingan yer: yong'in, maxluqlar
def olov(x,y,s):
    for k,c in((1,'#e2492a'),(.66,'#ff9a30'),(.36,'#ffe37c')):cv.drawPath(blob([(x-22*s*k,y),(x-28*s*k,y-30*s*k),(x-8*s*k,y-44*s*k),(x-4*s*k,y-78*s*k),(x+14*s*k,y-44*s*k),(x+26*s*k,y-58*s*k),(x+24*s*k,y)],.7),fillp(c))
    for k in range(3):cv.drawPath(blob(ell(x+10+k*16,y-90*s-k*30,20+k*9,16+k*7)),fillp('#2a1a22',.5-.13*k,8))
for x,y in joy(6,9,gap=74):olov(x,y,g.uniform(.55,.95))
put(velikan,1400,372,.092,-1);put(lambda c:orgimchak(c),1270,335,.1,-1);put(lambda c:it(c),1330,430,.1,-1);put(lambda c:orgimchak(c,'#2f4a6e'),1475,410,.085,-1);put(lambda c:it(c,'#4a6a52'),1240,420,.085,-1)
# qit'a: qora qasr, maxluqlar, qora bulut
for x,y,s in((2060,430,1.6),(2140,470,2.3),(2250,420,1.7),(2120,830,1.2),(2230,800,1.5)):tog_(x,y,s,'#3a1c28',False)
for x,y in((2000,560),(1990,780),(2200,620),(2100,300)):olov(x,y,1)
put(velikan,2010,690,.14,-1);put(lambda c:orgimchak(c),1960,470,.12,-1);put(lambda c:it(c),1900,620,.12,-1);put(lambda c:orgimchak(c,'#2f4a6e'),2100,580,.12,-1);put(lambda c:velikan(c),2110,930,.11,-1);put(lambda c:it(c),1975,860,.11,-1)
for x,y,r in((1960,190,70),(2060,160,100),(2180,190,90),(2300,150,110),(2390,230,100),(2130,230,70)):
    cv.drawPath(blob(ell(x,y,r*1.3,r*.7)),fillp('#160a18',.92,8));cv.drawPath(blob(ell(x-10,y+18,r*.9,r*.34)),fillp('#8a2a40',.5,10))
for pts in([(2060,200),(2040,270),(2070,280),(2036,356)],[(2250,190),(2276,250),(2250,262),(2272,330)]):cv.drawPath(poly(pts,False),strokep(9,'#f8d8ff'));cv.drawPath(poly(pts,False),strokep(3,'#ffffff'))
def ship(x,y,s,f=1,c=True):
    for k in range(4):cv.drawPath(curve([(x-f*(70+k*30)*s*2,y+10+k*5),(x-f*(40+k*28)*s*2,y+4+k*4),(x-f*(20+k*20)*s*2,y+9+k*4)],False),strokep(3,'#d8f0f0',.6))
    cv.save();cv.translate(x,y);cv.scale(s*f,s);kema(cv);cv.restore()
for x,y,s in((1760,330,.06),(1830,430,.075),(1740,540,.05),(1720,800,.062),(1810,880,.052)):ship(x,y,s,-1)
for x,y,s,u in((1700,240,.085,.8),(1760,200,.065,.2),(1640,290,.055,-.4)):put(lambda c:korshapalak(c,u),x,y,s,-1)
def flag(x,y,c,s=1):
    cv.drawPath(poly([(x,y),(x,y-52*s)],False),strokep(5));O(cv,poly([(x,y-52*s),(x+36*s,y-44*s),(x,y-34*s)]),c,3)
for x,y in((860,370),(1010,500),(560,720),(1000,780),(440,400),(930,250),(1340,560)):flag(x,y,'#2a5ac0')
for x,y in((1310,290),(1450,330),(1360,500),(2180,520),(2060,760)):flag(x,y,'#8a1a22')
# yo'nalish o'qlari: dushman yurishi
for P in([(1860,360),(1700,300),(1520,330)],[(1800,620),(1680,650),(1580,640)],[(1270,430),(1230,500),(1250,560)]):
    cv.drawPath(curve(P,False),strokep(17,'#100408'));cv.drawPath(curve(P,False),strokep(9,'#e83a2a'));a=math.atan2(P[-1][1]-P[-2][1],P[-1][0]-P[-2][0]);x,y=P[-1]
    O(cv,poly([(x+math.cos(a)*24,y+math.sin(a)*24),(x+math.cos(a+2.4)*24,y+math.sin(a+2.4)*24),(x+math.cos(a-2.4)*24,y+math.sin(a-2.4)*24)]),'#e83a2a',5)
# kompas va chet soyasi
cx,cy=340,900
for i in range(8):
    a=i*math.pi/4;r=86 if i%2==0 else 50;O(cv,poly([(cx,cy),(cx+math.cos(a-.35)*22,cy+math.sin(a-.35)*22),(cx+math.cos(a)*r,cy+math.sin(a)*r),(cx+math.cos(a+.35)*22,cy+math.sin(a+.35)*22)]),'#e8c060' if i%2==0 else '#c4473a',4)
O(cv,blob(ell(cx,cy,14,14)),'#fff0c0',4)
a=sf.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(np.float32)
vg=1-.5*sm(.62,1.25,np.sqrt(((xx-1200)/1300)**2+((yy-540)/640)**2));a*=vg[...,None]
a+=((noise(xx/1.7,yy/1.7)-.5)*10)[...,None]
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(OZI_+'/web/xarita.jpg',quality=90,subsampling=0,optimize=True)
grid=np.where(l,reg,np.where(e,7,-1))[5::10,5::10]
json.dump(dict(k=10,w=240,g=''.join('.' if q<0 else str(q) for q in grid.ravel())),open(OZI_+'/web/xarita.json','w'),separators=(',',':'))
