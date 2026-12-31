"""Borono 2.0 bo'laklari: yangi qurollar, qahramonlar, maxluqlar (oyoqsiz: oyoqlari o'yinda jonli chiziladi), fil, manjaniq, kema, bayroqlar emas.
python3 eksport2.py [ko'rish.png]  ->  web/a5*.webp, atlas.json ga qo'shiladi (eksport.py dan KEYIN yurgiziladi)"""
import os,sys,json,math
OZI_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.dirname(OZI_),os.path.join(os.path.dirname(OZI_),'sinov/yuklash')]
ARGS=sys.argv[1:];sys.argv=sys.argv[:1]
from qoshin import *
from sarkarda import *
from PIL import Image
W=OZI_+'/web';SP=[];CF={}
def part(name,fn,k=.7,R_=900):
    n=int(R_*2*k);sf=skia.Surface(n,n);cv=sf.getCanvas();cv.clear(0);cv.translate(n/2,n/2);cv.scale(k,k);fn(cv);a=sf.toarray(colorType=skia.kRGBA_8888_ColorType)
    ys,xs=np.where(a[...,3]>3);x0,x1,y0,y1=max(0,xs.min()-1),xs.max()+2,max(0,ys.min()-1),ys.max()+2;SP.append((name,a[y0:y1,x0:x1],n/2-x0,n/2-y0,k));del sf
# ---------------- qurollar (ushlash nuqtasi 0,0; uchi o'ngga)
def pichoqlar(cv):
    stick(cv,(-170,0),(-20,0),30,'#6a3a24');[ln(cv,[(x,-14),(x,14)],9,GOLD) for x in(-140,-95,-50)];S(cv,blob(ell(-185,0,24,24)),GOLD,8,6)
    S(cv,poly([(-20,-52),(8,-52),(8,52),(-20,52)]),GOLD,9,6);S(cv,poly([(8,-40),(150,-34),(330,0),(150,34),(8,40)]),'#dfe8f0',10,9);ln(cv,[(30,0),(240,0)],7,'#8a96a8')
def tor(cv):
    S(cv,blob(ell(0,0,130,104,n=18)),'#b89a62',12,18)
    cv.save();cv.clipPath(blob(ell(0,0,130,104,n=18)),True)
    for i in range(-8,9):ln(cv,[(i*34-110,-120),(i*34+110,120)],9,'#5a3a1a');ln(cv,[(i*34+110,-120),(i*34-110,120)],9,'#5a3a1a')
    cv.restore();cv.drawPath(blob(ell(0,0,130,104,n=18)),strokep(12))
    for a in(30,150,270,330,210,90):
        q=math.radians(a);x,y=140*math.cos(q),112*math.sin(q);ln(cv,[(x*.8,y*.8),(x*1.18,y*1.18)],14,'#c8a870');S(cv,blob(ell(x*1.3,y*1.3,30,30)),'#5a6272',9,8)
def disk(cv):
    for i in range(10):
        a=i*math.pi/5;O(cv,poly([(math.cos(a-.3)*96,math.sin(a-.3)*96),(math.cos(a+.12)*172,math.sin(a+.12)*172),(math.cos(a+.34)*92,math.sin(a+.34)*92)]),'#dfe8f0',9)
    S(cv,blob(ell(0,0,112,112,n=24)),'#8a96aa',11,14);S(cv,blob(ell(0,0,68,68,n=20)),GOLD,9,9);S(cv,blob(ell(0,0,28,28)),'#2560b0',8,7)
def raketa(cv):
    stick(cv,(-330,30),(40,30),20,'#8a5a30')
    for sg in(1,-1):S(cv,poly([(-110,sg*40),(-190,sg*130),(-30,sg*104),(30,sg*46)]),'#2560b0',9,8)
    S(cv,blob([(-130,-56),(190,-56),(210,0),(190,56),(-130,56)],.25),'#b3262e',11,14);[S(cv,rr(x,-64,34,128,10),GOLD,8,6) for x in(-100,40,140)]
    S(cv,poly([(200,-52),(330,0),(200,52)]),'#dfe8f0',10,9);S(cv,blob([(-130,-34),(-210,-6),(-160,0),(-230,28),(-130,34)],.6),'#ffb03a',7,8)
def yomgir(cv):
    for i in range(5):
        y=-64+i*32;stick(cv,(-210,y),(190,y*.7),10,'#c99a5a');O(cv,poly([(262,y*.7),(190,y*.7-22),(206,y*.7),(190,y*.7+22)]),'#e2ebf2',7)
        for k in(-1,1):O(cv,poly([(-205,y+k*3),(-232,y+k*24),(-168,y+k*22),(-146,y+k*3)]),'#2560b0' if i%2 else '#c4473a',5)
    S(cv,rr(-60,-86,70,172,18),'#7a4a2a',10,10);S(cv,rr(-64,-30,78,60,10),GOLD,8,7)
def bolgham(cv):
    stick(cv,(-280,0),(90,0),34,'#6a4a2a');[ln(cv,[(x,-17),(x+18,17)],10,'#b3262e') for x in(-260,-222,-184,-146)];S(cv,blob(ell(-300,0,34,34)),GOLD,9,8)
    S(cv,blob([(60,-150),(230,-164),(262,-60),(262,60),(230,164),(60,150),(44,0)],.2),'#7a879c',13,20);[S(cv,rr(56,y,200,36,8),GOLD,8,7) for y in(-118,82)]
    for x,y in((262,-90),(262,0),(262,90)):O(cv,poly([(x-6,y-28),(x+74,y),(x-6,y+28)]),'#c8d2e0',9)
    S(cv,blob(ell(152,0,42,42)),'#b3262e',9,8)
def titan(cv):
    stick(cv,(-430,0),(180,0),38,'#7a1c24');[S(cv,rr(x,-30,30,60,7),GOLD,8,6) for x in(-390,-250,-100,60)]
    S(cv,blob([(180,-44),(226,-106),(290,-72),(480,0),(290,72),(226,106),(180,44),(212,0)],.15),'#eef4fa',12,13);ln(cv,[(230,0),(430,0)],10,'#e2a93f')
    for sg in(1,-1):S(cv,blob([(150,sg*20),(120,sg*128),(210,sg*96),(196,sg*40)],.3),GOLD,9,8);S(cv,blob([(120,sg*18),(20,sg*104),(-70,sg*74),(20,sg*60),(60,sg*18)],.6),'#c4262e',9,10)
for n,f,k in(('pichoqlar',pichoqlar,.6),('tor',tor,.6),('disk',disk,.6),('raketa',raketa,.6),('yomgir',yomgir,.6),('bolgham',bolgham,.6),('titan',titan,.65)):part('w.'+n,f,k,700)
# ---------------- qahramonlar: Mergan (ozg'in), Pahlavon (yirik), Chaqqon
MAN=dict(hw=140,hh=122)
person('nbermergan','man',hw=126,hh=126,H=740,heady=546,shy=380,shw=112,U=136,F=124,aw=(78,72,56),R=54,hip=92,leg=156,top='#3f7a44',top2='#e8d8a0',belt=None,sleeve='short',pants='#3a3426',shoe='#4a2a1c',hair='short',haircol='#2a1812',brow='#2a1812',moust='thick',nose=1.)
person('pahlavon','man',hw=150,hh=128,H=740,heady=540,shy=392,shw=196,U=140,F=124,aw=(160,142,100),R=78,hip=140,leg=136,top='#8a5a38',sleeve='short',pants='#3b2a24',shoe='#3a2a1c',hair='short',haircol='#1c1110',brow='#1c1110',beard='short',beardcol='#1c1110',nose=1.2,belt=None)
person('nberchaqqon','man',hw=132,hh=118,H=690,heady=506,shy=350,shw=108,U=122,F=112,aw=(72,66,52),R=52,hip=96,leg=136,top='#6a3f8a',top2='#ffd9a0',belt=None,sleeve='short',pants='#2a2438',shoe='#5a2a2a',hair='curly',haircol='#1c1018',brow='#1c1018',nose=.75)
HQ={'nbermergan':'#3f7a44','pahlavon':'#8a5a38','nberchaqqon':'#6a3f8a'}
for n in HQ:CLS[n]=Bor2;c2.SLEEVE[n]=(True,'#ffffff',(),'#ffffff')
def fig(cv,who,**k):
    p=base2();p.update(turn=.58,gx=1,gy=.05,eyes='angry',mouth='GRIT');p.update(k);f=CLS[who](cv,who,p,3);f.lx=1;f.cloth=None;return f
for who in HQ:
    c=CFG[who];g=lambda cv,**k:fig(cv,who,**k);K=.7
    for n,k in(('n',{}),('a',dict(mouth='A')),('h',dict(eyes='squeeze',mouth='GASP'))):part(f'{who}.head_{n}',lambda cv:(cv.translate(0,c['heady']),g(cv,**k).head()),K,1100)
    part(f'{who}.body',lambda cv:fig(cv,who).body(),K,1100)
    w0,w1,w2=c['aw'];R_=c['R'];L=LOOK[who]
    for kd in('grip','open','fist'):
        def hand(cv):
            f=g(cv);a=V_(-c['F']*.55,0);b=V_(-6,0);m=V_(0,1);v=V_(1,0);hd,cr=c2.paw(kd,R_,0,1 if kd!='open' else -1,V_(R_*.62,0));f.ink(hd,c1.SKIN);[f.line(l,LW*.74) for l in cr]
            plate(f,[a+m*w1*.58,a-v*8,a-m*w1*.58,b-m*w2*.60,b+v*5,b+m*w2*.60],STL if who=='pahlavon' else '#7a4a2a',sm=.45)
            for q in(.22,.80):f.line([a+(b-a)*q+m*w1*.54,a+(b-a)*q-m*w1*.54],6,'#e8c890')
        part(f'{who}.{kd}',hand,K,500)
    def shoe(cv):
        f=g(cv);q=min(84,c['hip']*.72)/84;f.ink(blob([(6+a*q,b*q) for a,b in[(-40,-14),(-28,-31),(0,-33),(28,-31),(40,-14),(50,10),(30,24),(-28,24),(-46,10)]]),L['shoe']);w=84*q;[f.line([(-w*.42,k*60-4),(w*.5,k*60-4)],5,'#d8a860' if k>0 else INK) for k in(-.18,.02)]
    part(f'{who}.shoe',shoe,K,300)
    if who=='pahlavon':
        def pauld(cv):
            f=g(cv);W_=w0*.84;u=V_(1,0);n=V_(0,1)
            for i in(2,1,0):o=u*(i*w0*.27-w0*.10);plate(f,[o-n*W_,o-n*W_*.6-u*w0*.44,o+n*W_*.6-u*w0*.44,o+n*W_,o+n*W_*.62+u*w0*.26,o-n*W_*.62+u*w0*.26],STL,sm=.85)
            f.ink(blob(ell(-w0*.16,0,18,18)),GOLD,6)
        part(f'{who}.pauld',pauld,K,500)
    CF[who]=dict({k:c[k] for k in('H','hw','hh','heady','shy','shw','U','F','R','hip','leg')},aw=c['aw'],skin='#ffffff',pants=L['pants'],sleeve=HQ[who],short=0,bare=1,cuff='#7a4a2a',orc=0)
# ---------------- maxluqlar (CHAPGA qaraydi), oyoq tagi (0,0)
part('org.body',lambda cv:orgimchak(cv,legs=False),.34,1300)
part('org.dead',lambda cv:orgimchak(cv,c='#4a3a52',belgi='#7a3a3a',legs=False),.34,1300)
part('it.body',lambda cv:it(cv,legs=False),.34,1300)
part('dev.body',lambda cv:velikan(cv,legs=False),.2,3300)
def devor(cv):                      # uch jirkanch ko'taradigan qalqon devori (boshlari o'yinda orqasidan chiqadi)
    for i,x in enumerate((-300,0,300)):
        S(cv,blob([(x-170,-560),(x,-620),(x+170,-560),(x+180,-260),(x+150,-40),(x,0),(x-150,-40),(x-180,-260)],.3),['#6a5040','#5c4636','#6a5040'][i],16,26)
        for q in(-90,0,90):ln(cv,[(x+q,-570),(x+q+4,-40)],11)
        for y in(-440,-150):ln(cv,[(x-176,y),(x+176,y+8)],52);ln(cv,[(x-170,y),(x+170,y+8)],30,IRON)
        for y in(-440,-150):[S(cv,poly([(x+dx,y-28),(x+dx-92,y),(x+dx,y+28)]),BONE,9,7) for dx in(-120,)]
        eye(cv,x-40,-300,42,1);eye(cv,x+50,-300,38,-1);eye(cv,x+4,-380,22)
part('devor',devor,.34,800)
def devor_s(cv):
    cv.save();cv.translate(300,0);cv.clipRect(skia.Rect.MakeLTRB(-490,-700,-110,40));devor(cv);cv.restore()
part('devor.bolak',devor_s,.34,800)
# ---------------- katta lahzalar: fil, manjaniq (O'NGGA), dushman kemasi (CHAPGA)
# fil: tana, minora (orqa/old), bosh, quloq va ustidagilar alohida; oyoq, xartum, dum o'yinda jonli
for b in('tana','orqa','old','bosh','quloq'):part('fil.'+b,lambda cv:fil(cv,bolak=b),.26,2400)
def otryad(cv,f):f()
part('fil.kamon',lambda cv:kamonchi(cv,0,0,.56,-24),.3,800)
part('fil.askar',lambda cv:askar(cv,0,0,.6,SPEAR,62,QC[1],1,dict(al=(-110,-60),ar=(170,-150),lean=-4,mouth='A')),.3,1000)
part('fil.haydovchi',lambda cv:askar(cv,0,0,.5,SPEAR,58,QC[2],2),.3,900)
for b,k in(('gildirak',.24),('ramka',.24),('dasta',.24),('yuk',.24)):part('mj.'+b,lambda cv:manjaniq(cv,bolak=b),k,1900)
part('kema.korpus',lambda cv:kema(cv,1,False,eshkak=False,yelkan=()),.27,1750)
for i in range(3):part('kema.yelkan%d'%i,lambda cv:kema(cv,1,False,korpus=False,yelkan=(i,)),.27,1750)
A=json.load(open(W+'/atlas.json'));A['cfg'].update(CF)
for k in('fil','manjaniq','kema2'):A['sp'].pop(k,None)
base=5;MW=2048;x=y=h=0;pages=[np.zeros((MW,MW,4),np.uint8)]
for n,a,ox,oy,k in sorted(SP,key=lambda s:-s[1].shape[0]):
    hh,ww=a.shape[:2];assert ww<MW and hh<MW,(n,ww,hh)
    if x+ww+2>MW:x=0;y+=h+2;h=0
    if y+hh>MW:pages.append(np.zeros((MW,MW,4),np.uint8));x=y=h=0
    pages[-1][y:y+hh,x:x+ww]=a;A['sp'][n]=[base+len(pages)-1,x,y,ww,hh,round(float(ox),1),round(float(oy),1),k];x+=ww+2;h=max(h,hh)
used=[int(np.where(p[...,3].max(1)>0)[0].max())+2 for p in pages]
for i,p in enumerate(pages):Image.fromarray(p[:used[i]]).save(f'{W}/a{base+i}.webp',lossless=True,method=4)
A['pages']=base+len(pages);json.dump(A,open(W+'/atlas.json','w'),separators=(',',':'))
if ARGS:
    sheet=Image.new('RGB',(2048,sum(used)),(190,150,110));yy=0
    for p,u in zip(pages,used):im=Image.fromarray(p[:u]);sheet.paste(im,(0,yy),im);yy+=u
    sheet.save(ARGS[0])
print(len(SP),'bo\'lak',len(pages),'varaq',A['pages'])
