"""O'yin uchun bo'laklar: har personajning boshi (3 yuz), tanasi, panjasi, zirhi, poyabzali; qurollar; fon qabatlari -> oyin1/web/. python3 oyin_eksport.py"""
from sarkarda import *
from PIL import Image
import json,cast,people
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'oyin1/web');os.makedirs(W,exist_ok=True)
person('usta','fat',H=600,heady=428,shy=276,leg=92,hip=140,shw=122,U=112,F=104,aw=(104,96,76),R=58,top='#b9a58a',top2='#7a4a2a',sleeve='short',apron='#6b3f22',pants='#3b3440',shoe='#3a241a',hair='none',haircol='#6a5a52',beard='short',beardcol='#8a7a70',moust='thick',brow='#5a4a42',nose=1.25)
SP=[]          # (nom, rasm, ox, oy, masshtab)
def part(name,fn,k=.5,R_=1400):
    n=int(R_*2*k);sf=skia.Surface(n,n);cv=sf.getCanvas();cv.clear(0);cv.translate(n/2,n/2);cv.scale(k,k);fn(cv);a=sf.toarray(colorType=skia.kRGBA_8888_ColorType)
    ys,xs=np.where(a[...,3]>3);x0,x1,y0,y1=xs.min()-1,xs.max()+2,ys.min()-1,ys.max()+2;SP.append((name,a[max(0,y0):y1,max(0,x0):x1],n/2-max(0,x0),n/2-max(0,y0),k))
def skin(who,fn):
    old=cast.SKIN;c=SK.get(who,'#ffffff')
    for m in(cast,cast2,people):m.SKIN=c
    try:fn()
    finally:
        for m in(cast,cast2,people):m.SKIN=old
def fig(cv,who,lx,cl=None,**k):
    p=base2();p.update(turn=.58,gx=1,gy=.05,eyes='angry',mouth='GRIT');p.update(k);f=CLS.get(who,Person)(cv,who,p,3);f.lx=lx;f.cloth=cl;return f
OUT={}
BOR=['sarkarda','himoyachi','nberuvchi','nberuvchi2','usta','askar1','askar2','askar3'];ORC=['jir','jir3','jir2','jbosh']
for who in BOR+ORC:
    c=CFG[who];orc=who in ORC;lx=-1 if orc else 1;K=.8 if who in('jbosh','askar1') else .7 if who=='sarkarda' else .6;g=lambda cv,**k:fig(cv,who,lx,**k)
    for n,k in(('n',{}),('a',dict(mouth='A')),('h',dict(eyes='shut' if orc else 'squeeze',mouth='GASP'))):part(f'{who}.head_{n}',lambda cv:(cv.translate(0,c['heady']),skin(who,lambda:g(cv,**k).head())),K)
    CL=[(None,'')] if not who.startswith('askar') else [(QC[i],str(i)) for i in range(4)]
    for cl,t in CL:part(f'{who}.body{t}',lambda cv:skin(who,lambda:fig(cv,who,lx,cl).body()),K)
    if who=='himoyachi':part('himoyachi.legs',lambda cv:g(cv).legs(),K)
    w0,w1,w2=c['aw'];R_=c['R'];big=who in('sarkarda','himoyachi')
    for kd in('grip','open','fist'):
        def hand(cv):          # bilak +x bo'ylab, bilagi (0,0) da
            f=g(cv);a=V_(-c['F']*(.66 if big else .5),0);b=V_(-6,0);m=V_(0,1);v=V_(1,0)
            hd,cr=c2.paw(kd,R_,0,1 if kd!='open' else -1,V_(R_*.62,0));s=f.ink;s(hd,cast.SKIN);[f.line(l,LW*.74) for l in cr]
            if orc:
                f.line([(-22,-w2*.52),(-22,w2*.52)],24);f.line([(-22,-w2*.48),(-22,w2*.48)],14,'#75798a');s(poly([(-31,-w2*.5),(-13,-w2*.5),(-22,-w2)]),'#b9bdc9',6)
                if kd=='open':[s(poly([(R_*(x+.62),y*R_-9),(R_*(x+.62),y*R_+9),(R_*(x+.62)+30,y*R_)]),'#efe4c0',5) for x,y in((1.6,.12),(1.3,-.7))]
            else:
                cc=GOLD if who=='sarkarda' else STL if big else '#7a4a2a';plate(f,[a+m*w1*.58,a-v*8,a-m*w1*.58,b-m*w2*.60,b+v*5,b+m*w2*.60],cc,sm=.45)
                for q in(.22,.80):f.line([a+(b-a)*q+m*w1*.54,a+(b-a)*q-m*w1*.54],6,'#8a5a1a' if cc==GOLD else ('#e8c890' if not big else INK))
                if big:s(blob(ell(*(a+(b-a)*.5),12,12)),CR2 if who=='sarkarda' else GOLD,5)
        part(f'{who}.{kd}',lambda cv:skin(who,lambda:hand(cv)),K)
    if who not in('nberuvchi','nberuvchi2','usta') and not orc:
        def pauld(cv):
            f=g(cv);W_=w0*(.80 if big else .84);pc=STL if big else '#8c9caf';u=V_(1,0);n=V_(0,1)
            for i in(2,1,0):o=u*(i*w0*.27-w0*.10);plate(f,[o-n*W_,o-n*W_*.6-u*w0*.44,o+n*W_*.6-u*w0*.44,o+n*W_,o+n*W_*.62+u*w0*.26,o-n*W_*.62+u*w0*.26],pc,sm=.85);i==0 or f.line([o-n*W_*.7+u*w0*.10,o+u*w0*.20,o+n*W_*.7+u*w0*.10],5,GOLD)
            f.ink(blob(ell(-w0*.16,0,16,16)),GOLD,6)
        part(f'{who}.pauld',pauld,K)
    L=LOOK[who]
    def shoe(cv):
        f=g(cv);q=min(84,c['hip']*.72)/84;f.ink(blob([(6+a*q,b*q) for a,b in[(-40,-14),(-28,-31),(0,-33),(28,-31),(40,-14),(50,10),(30,24),(-28,24),(-46,10)]]),L['shoe']);w=84*q
        if not orc:[f.line([(-w*.42,k*60-4),(w*.5,k*60-4)],5,'#d8a860' if k>0 else INK) for k in(-.18,.02)]
        else:[f.ink(poly([(38*q+i*0,6-i*13),(66*q,12-i*13),(40*q,17-i*13)]),'#efe4c0',5) for i in(0,1)]
    part(f'{who}.shoe',shoe,K)
    if who=='sarkarda':
        def shin(cv):f=g(cv);w=84;plate(f,[(-w*.5,-34),(0,-42),(w*.5,-34),(w*.46,30),(0,38),(-w*.46,30)],STL);f.ink(blob(ell(0,-26,19,18)),GOLD,LW*.6);f.line([(0,-6),(0,32)],5)
        part('sarkarda.shin',shin,K)
    sl=c2.SLEEVE[who];OUT[who]=dict({k:c[k] for k in('H','hw','hh','heady','shy','shw','U','F','R','hip','leg')},aw=c['aw'],skin=SK.get(who,'#ffffff'),pants=L['pants'],sleeve=sl[1],short=1 if (sl[0] and not big) else 0,bare=1 if big else 0,cuff=sl[3],orc=int(orc))
# ---- qurollar: ushlash nuqtasi (0,0)
def SHD(c):return lambda cv:qalqon(cv,0,-10,230,370,c)
for n,f in dict(jav=JAV,spear=SPEAR,axe=AXE,cleaver=CLEAVER,club=CLUB,hammer=HAMMER,pike=PIKE,saber=SABER,shield=SHD(NAVY),shield1=SHD(QC[1]),round0=lambda cv:round_(cv,0,0,104,QC[0]),round1=lambda cv:round_(cv,0,0,104,QC[2])).items():part('w.'+n,f,.8 if n in('hammer','saber','round0','round1','shield') else .62)
def smith(cv):       # sandon va cho'g'li o'choq
    S(cv,blob([(-70,0),(-52,-60),(52,-60),(70,0)],.3),'#6b4320',10,8);S(cv,blob([(-120,-118),(-70,-128),(100,-128),(104,-92),(50,-84),(40,-56),(-40,-56),(-50,-84),(-80,-92)],.35),'#75798a',10,9)
part('w.sandon',smith,.6)
def bolga(cv):stick(cv,(0,60),(0,-110),15,'#7a5232');O(cv,poly([(-52,-160),(48,-160),(48,-100),(-52,-100)]),'#8f96a6',LW)
part('w.bolga',bolga,.6)
# ---- yugurik va uchar: uzluksiz harakat kadrlari
def beast2(cv,t,c='#7a6a94',m='n'):
    a=(1-math.cos(t*2*math.pi))/2;d=mix(c,'#1d1a20',.4);A_=[[(-110,-120),(-210,-100),(-270,-30)],[(120,-120),(200,-90),(290,-50)]];B_=[[(-110,-120),(-90,-60),(-20,-14)],[(120,-120),(90,-70),(20,-20)]]
    up=math.sin(t*2*math.pi)*16
    def leg(i,o,cc,ph):
        k=(1-math.cos((t+ph)*2*math.pi))/2;lf=max(0,math.sin((t+ph)*2*math.pi))*34
        a_,b_,e_=[np.array(p,float)*(1-k)+np.array(q,float)*k+o for p,q in zip(A_[i],B_[i])];e_=e_-(0,lf);b_=b_-(0,lf*.5);O(cv,limb(a_,b_,e_,64,30)[0],cc,13);[O(cv,poly([e_+(q,-8),e_+(q-24,16),e_+(q+4,14)]),'#f1e6bd',5) for q in(-10,6)]
    leg(0,(46,0),d,.12);leg(1,(46,0),d,.12);cv.save();cv.translate(0,-up);cv.rotate(3*math.cos(t*2*math.pi))
    O(cv,blob([(180,-190),(270,-240-up),(360,-220+up),(430,-270-up*2),(380,-190+up),(280,-170),(190,-140)],.8),d,13);S(cv,blob([(-190,-190),(-90,-240),(40,-215),(170,-225),(215,-160),(140,-95),(-20,-100),(-150,-90)],.9),c,15,14)
    for x in(-70,0,70,135):O(cv,poly([(x-20,-222),(x+24,-290),(x+30,-218)]),'#b9bdc9',9)
    for x,y,r in((-20,-180,13),(60,-190,9),(110,-160,12),(-90,-170,8)):O(cv,blob(ell(x,y,r,r*.8)),mix(c,'#ffffff',.2),4)
    cv.drawPath(curve([(-150,-226),(-120,-170),(-140,-110)],False),strokep(26));cv.drawPath(curve([(-150,-226),(-120,-170),(-140,-110)],False),strokep(14,'#7a4a24'));O(cv,blob(ell(-124,-168,15,15)),'#8dff7a',6)
    cv.restore();cv.save();cv.translate(0,-up);leg(0,(0,up),c,0);leg(1,(0,up),c,0)
    S(cv,blob([(-150,-260),(-210,-300),(-300,-270),(-400,-215),(-410,-170),(-300,-150),(-190,-150),(-130,-190)],.8),c,15,13);[O(cv,poly(P),d,11) for P in([(-180,-280),(-130,-370),(-140,-250)],[(-226,-290),(-190,-390),(-184,-280)])]
    o=1 if m=='n' else .4;O(cv,blob([(-396,-196),(-300,-198),(-214,-196),(-230,-196+40*o),(-310,-196+58*o),(-386,-196+34*o)],.6),'#4a1420',10);teeth(cv,[(-384,-194),(-356,-194),(-326,-194),(-296,-194),(-262,-194)],24)
    if m=='n':eyes3(cv,-276,-236,17)
    else:[cv.drawPath(curve([(x-14,-240),(x,-230),(x+14,-242)],False),strokep(9)) for x in(-296,-250)]
    cv.restore()
for i in range(8):part(f'yug.{i}',lambda cv:beast2(cv,i/8),.52)
part('yug.h',lambda cv:beast2(cv,.1,m='h'),.52)
def flier2(cv,t,c='#8a4a5e',m='n'):
    d=mix(c,'#1d1a20',.35);u=math.cos(t*2*math.pi)*.85-.2
    for sg in(1,-1):
        P=[(sg*40,-20),(sg*150,130*u),(sg*330,150*u-30),(sg*300,60*u+40),(sg*230,40*u+40),(sg*190,30*u+80),(sg*120,40),(sg*50,60)];O(cv,blob(P,.35),d if sg>0 else mix(d,'#ff9a6a',.2),14);[cv.drawPath(poly([(sg*150,130*u),q],False),strokep(8)) for q in(P[3],P[5])]
    for x in(-20,30):O(cv,limb(np.array((x,60.)),np.array((x+22,110.)),np.array((x-6+10*u,150.)),26,14)[0],c,10);[O(cv,poly([(x-12+q+10*u,146),(x+q+10*u,146),(x-10+q+10*u,172)]),'#f1e6bd',5) for q in(-4,8)]
    S(cv,blob([(-90,-40),(-30,-84),(50,-66),(90,0),(50,76),(-40,80),(-96,30)],.9),c,14,12);[O(cv,poly([(x,-66),(x+dx,-150),(x+40,-62)]),'#e6d9b4',9) for x,dx in((-50,-20),(16,50))]
    O(cv,blob([(-92,18),(-20,14),(40,24),(0,66 if m=='n' else 40),(-66,62 if m=='n' else 36)],.6),'#4a1420',10);teeth(cv,[(-74,20),(-46,18),(-16,18),(14,22)],26)
    if m=='n':eyes3(cv,-50,-14,17)
    else:[cv.drawPath(curve([(x-14,-22),(x,-12),(x+14,-24)],False),strokep(9)) for x in(-60,-14)]
for i in range(8):part(f'uch.{i}',lambda cv:flier2(cv,i/8),.52)
part('uch.h',lambda cv:flier2(cv,.35,m='h'),.52)
def hr(cv,ph):horse(cv,0,0,1,'#8a5230',ph,None,QC[2])
for i in(0,1):part(f'ot.{i}',lambda cv:hr(cv,i),.3)
# ---- uzoq lashkar qatorlari
def row(fn,n,dx,k):
    def f(cv):
        g=np.random.default_rng(4)
        for i in range(n):cv.save();cv.translate((i-n/2)*dx+g.uniform(-10,10),g.uniform(-8,8));fn(cv,i);cv.restore()
    return f
for q in range(4):part(f'qator.b{q}',row(lambda c,i:ch(c,0,0,1,('askar1','askar2')[i%2],'tur',SPEAR,4,cloth=QC[q],sh='dumaloq',shw_=False),7,150,.1),.36,1500)
for q in range(2):part(f'qator.j{q}',row(lambda c,i:ch(c,0,0,1,OW[(i+q)%3][0],'yur',(SPEAR,CLUB,AXE)[(i+q)%3],6,-1,1,shw_=False),6,185,.1),.36,1500)
# ---- fon bo'laklari
for i,(s,c,sh) in enumerate(((1.7,'#ffb888','#d0707a'),(1.2,'#ffc89a','#d8807c'),(.9,'#ffd4a4','#e08a7a'))):part(f'bulut.{i}',lambda cv:cloud(cv,0,0,s,c,sh,1),1.4)
part('kema',lambda cv:shipd(cv,0,0,1),.66)
[part(f'tosh.{i}',lambda cv:rock(cv,0,0,1,c),1.5) for i,c in enumerate(('#8a6460','#8a6a68'))]
def pack(sp,MW=2048):
    sp=sorted(sp,key=lambda s:-s[1].shape[0]);pages=[];x=y=h=0;pg=0;pos={}
    for n,a,ox,oy,k in sp:
        H_,W_=a.shape[:2]
        if x+W_+2>MW:x=0;y+=h+2;h=0
        if y+H_>MW:pg+=1;x=y=h=0
        while len(pages)<=pg:pages.append(np.zeros((MW,MW,4),np.uint8))
        pages[pg][y:y+H_,x:x+W_]=a;pos[n]=[pg,x,y,W_,H_,round(float(ox),1),round(float(oy),1),k];x+=W_+2;h=max(h,H_)
    return pages,pos
pages,pos=pack(SP)
for i,p in enumerate(pages):
    Image.fromarray(p).save(f'{W}/a{i}.webp',lossless=True,quality=80,method=5)
json.dump(dict(cfg=OUT,sp=pos,pages=len(pages)),open(W+'/atlas.json','w'),separators=(',',':'))
# ---- katta fon rasmlari 2400 keng
def big(name,fn,h,y0,alpha=True,k=1.4):
    sf=skia.Surface(int(2400*k),int(h*k));cv=sf.getCanvas();cv.clear(0);cv.scale(k,k);cv.translate(0,-y0);fn(cv);im=Image.fromarray(sf.toarray(colorType=skia.kRGBA_8888_ColorType))
    im.save(f'{W}/{name}.webp',quality=93,method=5) if alpha else im.convert('RGB').save(f'{W}/{name}.jpg',quality=94,subsampling=0)
def wide(fn):return lambda cv:(cv.save(),cv.scale(1.25,1),fn(cv),cv.restore())
def sky(cv):
    grad(cv,['#33204a','#8a3a52','#ee7a48','#ffc878','#ffe6a8'],0,520);glow(cv,1450,440,620,'#ffe0a0',.75);cv.drawPath(blob(ell(1450,420,76,76,n=28)),fillp('#fff6d0'));wide(lambda c:hills(c,440,34,'#b8607a','#8a4468',5,0,170))(cv)
    cv.drawPath(R(-20,464,2500,200),fillp('#ffffff',shader=lin2((0,464),(0,590),['#e8a088','#c07078','#8a4a64'])));cv.drawPath(R(-20,462,2500,4),fillp('#ffe0b0',.9))
big('sky',sky,620,0,False)
big('p3',wide(lambda c:plain(c,540,'#e29a72','#c8805e',1,10,90)),200,515)
big('p2',wide(lambda c:(plain(c,640,'#d08a62','#b0705a',2,12,120),mist(c,630,80,'#ffc890',.25))),220,612)
def p1(c):plain(c,752,'#b87650','#8a5240',3,12,130);[rock(c,x,y,q,'#8a6a68') for x,y,q in((490,806,.7),(1475,800,.8),(60,812,.6),(1040,815,.5))]
big('p1',wide(p1),240,722)
def p0(c):
    plain(c,868,'#c08458','#4a2a2a',5,9,230,'#ffd8a0')
    for x,y,s in((760,905,.4),(1180,1020,.9),(1730,1000,.8),(640,1035,.6)):rock(c,x,y,s,'#8a6460')
big('p0',wide(p0),236,844)
print(len(SP),'bo\'lak',len(pages),'varaq')
