"""Borono 1.0 qo'shimcha bo'laklari: yangi jismoniy qurollar va chopayotgan ot -> web/a4.webp, atlas.json ga qo'shiladi.
python3 eksport.py"""
import os,sys,json,math
OZI_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.dirname(OZI_),os.path.join(os.path.dirname(OZI_),'sinov/yuklash')]
from jang import *
from oyin_yangi import *
from PIL import Image
W=OZI_+'/web';SP=[]
def part(name,fn,k=.7,R_=900):
    n=int(R_*2*k);sf=skia.Surface(n,n);cv=sf.getCanvas();cv.clear(0);cv.translate(n/2,n/2);cv.scale(k,k);fn(cv);a=sf.toarray(colorType=skia.kRGBA_8888_ColorType)
    ys,xs=np.where(a[...,3]>3);x0,x1,y0,y1=max(0,xs.min()-1),xs.max()+2,max(0,ys.min()-1),ys.max()+2;SP.append((name,a[y0:y1,x0:x1],n/2-x0,n/2-y0,k))
def zahar(cv):                      # oddiy nayza, uchi zaharga botirilgan: yashil tig', tomchi, bog'ich
    ln(cv,[(-250,0),(200,0)],17);ln(cv,[(-250,0),(200,0)],9,'#8a6a3a');[ln(cv,[(x,-7),(x,7)],6,'#2f6a2a') for x in(-60,-40,-20,0,20)]
    S(cv,poly([(334,0),(232,-30),(192,-9),(192,9),(232,30)]),'#7fdc4a',8,6);ln(cv,[(204,0),(314,0)],4,'#1f5a1a')
    for x,y,r in((232,44,9),(262,30,7),(286,52,6)):S(cv,blob([(x,y-r*2),(x+r,y),(x,y+r),(x-r,y)],.8),'#8dff5a',5,3)
    S(cv,blob([(194,-14),(174,-20),(146,10),(122,42),(158,30),(190,14)],.7),'#3f9a2a',6,5)
def chain(cv,a,b,n):
    for i in range(n):
        p=(a[0]+(b[0]-a[0])*(i+.5)/n,a[1]+(b[1]-a[1])*(i+.5)/n);cv.save();cv.translate(*p);cv.rotate(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])));w,h=(26,15) if i%2 else (26,6)
        cv.drawPath(blob(ell(0,0,w,h,n=12)),strokep(13));cv.drawPath(blob(ell(0,0,w,h,n=12)),strokep(6,'#9aa4b4'));cv.restore()
def shar_(cv,x,y,r):
    for i in range(8):
        a=i*math.pi/4+.2;O(cv,poly([(x+math.cos(a-.22)*r*.9,y+math.sin(a-.22)*r*.9),(x+math.cos(a)*r*1.55,y+math.sin(a)*r*1.55),(x+math.cos(a+.22)*r*.9,y+math.sin(a+.22)*r*.9)]),'#c8ced8',8)
    S(cv,blob(ell(x,y,r,r,n=20)),'#5a6272',10,14)
def zanjir(cv):chain(cv,(-120,0),(120,0),8);shar_(cv,-160,0,58);shar_(cv,160,0,58)
def tutqich(cv):
    S(cv,blob([(-170,30),(-60,0),(130,-6),(130,44),(-40,52),(-120,100),(-180,90)],.4),'#6a4024',10,10)
def ballista(cv):                    # qo'lda ko'tariladigan og'ir ballista
    tutqich(cv);S(cv,poly([(-90,-22),(210,-30),(210,24),(-90,24)]),'#8a5a30',10,8)
    for sg in(1,-1):
        P=[(150,sg*26),(214,sg*120),(176,sg*230),(116,sg*268)];cv.drawPath(curve(P,False),strokep(58));cv.drawPath(curve(P,False),strokep(34,'#75798a'));cv.drawPath(curve(P,False),strokep(8,'#c8d4e2'))
    cv.drawPath(poly([(116,-268),(-40,-8),(116,268)],False),strokep(14));cv.drawPath(poly([(116,-268),(-40,-8),(116,268)],False),strokep(6,'#fff0c8'))
    for x in(-60,60,170):S(cv,rr(x,-38,30,72,8),GOLD,8,5)
    S(cv,blob(ell(-30,62,34,34)),'#9aa4b4',9,8);ln(cv,[(-30,62),(6,96)],12,'#3a2430')
def gigant(cv):                      # ballista o'qi: yo'g'on, po'lat uchli
    stick(cv,(-240,0),(200,0),30,'#6a4a2a');[O(cv,rr(x,-24,22,48,6),'#75798a',8) for x in(-150,60)]
    S(cv,poly([(330,0),(208,-58),(232,-18),(180,-20),(180,20),(232,18),(208,58)]),'#dfe6ee',11,10);ln(cv,[(210,0),(316,0)],5)
    for sg in(1,-1):S(cv,poly([(-250,sg*10),(-286,sg*62),(-176,sg*56),(-140,sg*12)]),'#b3262e',9,6)
def sandiq(cv):                      # yetti nayzali sandiq: bir tortishda yetti nayza
    for i in range(7):
        y=-96+i*32;stick(cv,(40,y),(230+(i%2)*26,y),12,'#a8743a');x=230+(i%2)*26;O(cv,poly([(x+74,y),(x,y-17),(x+10,y),(x,y+17)]),'#e2ebf2',7)
    tutqich(cv);S(cv,rr(-130,-124,250,248,22),'#8a4a2a',12,16)
    for y in(-84,62):S(cv,rr(-138,y,266,30,8),GOLD,8,6)
    S(cv,blob(ell(-6,0,46,46)),'#24507f',10,8);[ln(cv,[(-6+math.cos(a)*16,math.sin(a)*16),(-6+math.cos(a)*38,math.sin(a)*38)],7,GOLD) for a in np.arange(0,6.28,.785)];O(cv,blob(ell(-6,0,14,14)),GOLD,6)
for n,f,k in(('zahar',zahar,.7),('zanjir',zanjir,.7),('ballista',ballista,.7),('gigant',gigant,.8),('sandiq',sandiq,.7)):part('w.'+n,f,k)
# ---- ot: 10 kadrli chopish (o'ngga), egari ustiga chavandoz o'yinda qo'yiladi
def ot(cv,t,c='#7a4426',cloth='#24507f',mane='#24140e'):
    w=14;dk=mix(c,'#1a1020',.4);bob=-math.sin(t*2*math.pi)*26
    def leg(front,ph,cc,off):
        q=(t+ph)%1;a=math.sin(q*2*math.pi);lift=max(0,math.cos(q*2*math.pi))
        hip=np.array((160.,-215.) if front else (-180.,-235.))+(off,bob*.6)
        foot=np.array((hip[0]+(60 if front else -30)+a*230,-12-lift*(150 if front else 120)))
        knee=(hip+foot)/2+np.array(((70*lift+14) if front else -(60+40*lift),-10-30*lift))
        O(cv,limb(hip,knee,foot,96,40)[0],cc,w);v=(foot-knee)/np.hypot(*(foot-knee));n=np.array([-v[1],v[0]])
        O(cv,poly([foot-v*12+n*24,foot+v*34+n*32,foot+v*34-n*28,foot-v*12-n*22]),'#2a2024',w*.8)
    leg(True,.12,dk,40);leg(False,.62,dk,40)
    cv.save();cv.translate(0,bob);cv.rotate(math.sin(t*2*math.pi+1)*3)
    wv=math.sin(t*4*math.pi)*30
    O(cv,blob([(-215,-330),(-330,-390),(-480,-350+wv),(-600,-250-wv),(-470,-270),(-420,-210+wv),(-320,-270),(-220,-270)],.8),mane,w)
    sh=lin2((0,-420),(0,-150),[mix(c,'#ffe0b0',.34),c,dk])
    O(cv,blob([(150,-190),(230,-300),(300,-470),(330,-560),(392,-622),(404,-560),(500,-470),(520,-420),(480,-392),(404,-420),(350,-360),(290,-230)],.75),'#ffffff',w,sh)
    O(cv,blob([(-235,-290),(-190,-372),(-60,-352),(80,-352),(210,-380),(270,-300),(240,-200),(110,-160),(-90,-168),(-200,-190)],.9),'#ffffff',w,sh)
    O(cv,blob([(384,-640),(330,-620),(290,-560),(210,-560+wv),(262,-510),(170,-470-wv),(232,-430),(130,-390+wv),(214,-370),(262,-430),(304,-520),(344,-580)],.6),mane,w)
    cv.drawPath(blob(ell(418,-530,12,16)),fillp(INK));cv.drawPath(curve([(394,-562),(420,-552),(444,-532)],False),strokep(10));cv.drawPath(blob(ell(496,-440,8,10)),fillp(INK));cv.drawPath(curve([(470,-404),(486,-414),(500,-412)],False),strokep(8))
    S(cv,blob([(386,-618),(420,-590),(470,-500),(430,-490),(396,-540)],.6),'#aebccb',9,6);O(cv,poly([(400,-612),(428,-668),(432,-590)]),GOLD,7)
    cv.drawPath(curve([(372,-590),(420,-480),(410,-424)],False),strokep(13,'#c4473a'));cv.drawPath(curve([(430,-430),(300,-380),(120,-400)],False),strokep(9,'#5a2a1c'))
    S(cv,blob([(180,-372),(280,-330),(262,-220),(180,-190),(130,-260)],.6),'#aebccb',11,8);O(cv,blob(ell(206,-280,24,24)),GOLD,7)
    O(cv,blob([(-130,-372),(110,-372),(140,-220),(10,-190),(-150,-222)],.4),cloth,w);cv.drawPath(curve([(-124,-238),(4,-212),(126,-238)],False),strokep(12,GOLD));O(cv,blob(ell(-6,-290,34,34)),GOLD,7)
    O(cv,blob([(-90,-400),(70,-400),(86,-356),(-96,-356)],.4),'#5a3218',10)
    cv.restore()
    leg(True,0,c,0);leg(False,.5,c,0)
for i in range(10):part(f'ot8.{i}',lambda cv:ot(cv,i/10),.56,1100)
A=json.load(open(W+'/atlas.json'))
MW=2048;x=y=h=0;pages=[np.zeros((MW,MW,4),np.uint8)];base=4
for n,a,ox,oy,k in sorted(SP,key=lambda s:-s[1].shape[0]):
    hh,ww=a.shape[:2]
    if x+ww+2>MW:x=0;y+=h+2;h=0
    if y+hh>MW:pages.append(np.zeros((MW,MW,4),np.uint8));x=y=h=0
    pages[-1][y:y+hh,x:x+ww]=a;A['sp'][n]=[base+len(pages)-1,x,y,ww,hh,round(float(ox),1),round(float(oy),1),k];x+=ww+2;h=max(h,hh)
for i,p in enumerate(pages):
    used=np.where(p[...,3].max(1)>0)[0].max()+2;Image.fromarray(p[:used]).save(f'{W}/a{base+i}.webp',lossless=True,method=5)
A['pages']=base+len(pages);json.dump(A,open(W+'/atlas.json','w'),separators=(',',':'))
if len(sys.argv)>1:          # ko'rish uchun varaq
    sheet=Image.new('RGB',(2048,sum(int(np.where(p[...,3].max(1)>0)[0].max())+2 for p in pages)),(190,150,110));yy=0
    for p in pages:
        u=int(np.where(p[...,3].max(1)>0)[0].max())+2;im=Image.fromarray(p[:u]);sheet.paste(im,(0,yy),im);yy+=u
    sheet.save(sys.argv[1])
print(len(SP),'bo\'lak',len(pages),'varaq')
