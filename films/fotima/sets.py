"""Joylar: dunyo 1080x1920, yer ~1560."""
from heroes import *
import turn
INK2='#1b110a'
def R(x,y,w,h):return poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
def box(cv,x,y,w,h,c,lw=9,sd=1,shade=None):
    cv.drawPath(R(x,y,w,h),fillp('#ffffff',shader=lin((x,y),(x+w,y+h),[c,shade or mix(c,'#000000',.28)])))
    if lw:rough(cv,[(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],lw,INK2,sd)
def grad(cv,cs,y0,y1,pos=None):cv.drawPath(R(-900,-700,2900,3400),fillp('#ffffff',shader=lin((0,y0),(0,y1),cs,pos)))
def glow(cv,x,y,r,c,a=.3):cv.drawPath(blob(ell(x,y,r,r)),fillp(c,a,r*.3,skia.BlendMode.kScreen))
def floor(cv,y,c0,c1,planks=True):
    cv.drawPath(R(-900,y,2900,1800),fillp('#ffffff',shader=lin((0,y),(0,y+700),[c0,c1])));rough(cv,[(-900,y),(2000,y)],12,INK2,5)
    if planks:
        for i,x in enumerate(range(-900,2100,210)):rough(cv,[(540+(x-540)*.55,y),(540+(x-540)*1.6,y+760)],5,INK2,i,a=.55)
def tree(cv,x,y,s,c='#4f7d45',seed=0):
    rough(cv,[(x,y),(x-6*s,y-150*s),(x+4*s,y-280*s)],30*s,'#4a2f1c',seed)
    q=union(*[blob(ell(x+a*s,y+b*s,r*s,r*.85*s)) for a,b,r in((0,-340,130),(-100,-280,90),(105,-290,95),(-40,-430,80),(60,-420,75))])
    cv.drawPath(q,fillp(c));cv.drawPath(q,strokep(7,INK2))
    rng=np.random.default_rng(seed)
    for i in range(22):a,b=x+rng.uniform(-130,130)*s,y-rng.uniform(250,440)*s;rough(cv,[(a,b),(a+14*s,b-9*s),(a+28*s,b)],5,mix(c,'#ffffff',.25),i,True,.8)
def rays(cv,P,a=.15):
    for q in P:cv.drawPath(poly(q),fillp('#ffdf9a',a,12,skia.BlendMode.kScreen))
# ---- auditoriya
def hall(cv,board=True):
    grad(cv,['#d9b47a','#b98a55','#8a5c34'],0,1400)
    for i,x in enumerate((-430,1080)):
        box(cv,x,300,430,760,'#6a4022',11,i);box(cv,x+30,330,370,700,'#bfe3ee',7,i+2,'#f4e3b4')
        cv.save();cv.clipPath(R(x+30,330,370,700),True);tree(cv,x+200,1150,1.3,'#d59a3a' if i else '#78994a',i);cv.restore()
        for a,b in(((x+215,330),(x+215,1030)),((x+30,640),(x+400,640))):rough(cv,[a,b],16,'#5e3815',9)
    if board:
        box(cv,100,400,880,520,'#7b4c24',12,3);box(cv,130,430,820,460,'#2f5c4a',7,4,'#1f4236')
        # yozuvsiz: yurak sxemasi va chiziqlar
        H=[(330,560),(380,520),(430,556),(480,520),(532,566),(516,660),(432,744),(346,662),(330,560)]
        rough(cv,H,7,'#dfeee0',5,True,.85);rough(cv,[(330,640),(380,640),(402,590),(432,696),(458,640),(540,640)],6,'#f2c14e',6,a=.9)
        for i in range(5):rough(cv,[(620,540+i*56),(880-(i%2)*60,544+i*56)],6,'#dfeee0',10+i,a=.5)
        rough(cv,[(130,905),(950,905)],20,'#8a5825',7)
    rough(cv,[(-900,235),(2000,235)],22,'#6a4022',20);box(cv,-900,1100,2900,200,'#8a5a34',9,21)
    floor(cv,1300,'#7a4d26','#3a210e');glow(cv,1000,500,500,'#ffd27a',.28)
    rays(cv,[[(1100,360),(1300,520),(420,1900),(60,1900)]],.12)
def desk(cv,x,y,w=520):
    box(cv,x-w/2,y,w,46,'#b9803f',9,int(x)%50);box(cv,x-w/2+30,y+46,w-60,420,'#7b4c24',9,int(x)%40+3)
    for i in range(1,3):rough(cv,[(x-w/2+30+i*(w-60)/3,y+60),(x-w/2+30+i*(w-60)/3,y+440)],5,INK2,i,a=.6)
def book(cv,x,y,c='#2f6f86'):
    box(cv,x-80,y-26,160,26,c,6,2);rough(cv,[(x-70,y-12),(x+74,y-12)],6,'#f4efe2',3)
# ---- o'tmish: bekat (kuzgi shom)
def stop(cv,shelter=True):
    grad(cv,['#54607f','#c97a5a','#f4bd6a'],0,1250,[0,.6,1])
    glow(cv,820,900,420,'#ffcf7a',.5);cv.drawPath(blob(ell(830,930,120,120)),fillp('#ffdf9a',.9))
    for x,h in((-200,420),(60,300),(330,380),(700,260),(950,400),(1220,320)):
        box(cv,x,1250-h,230,h,'#6b4a57',7,x%90,'#4d3444')
        for i in range(2):
            for j in range(3):
                if (x+i+j)%3:cv.drawPath(R(x+40+i*100,1290-h+j*90,46,52),fillp('#ffd47a',.85))
    tree(cv,90,1330,1.2,'#c8732f',4);tree(cv,1040,1320,1.05,'#d8982f',7)
    if shelter:
        for x in(250,790):box(cv,x,690,28,660,'#3f5f66',8,x)
        box(cv,200,640,690,70,'#4f7d82',11,8);box(cv,280,760,510,300,'#a9cfd0',7,9,'#6f9aa0')
        box(cv,300,1190,480,38,'#8a5524',8,10);[box(cv,x,1228,24,130,'#3f3a3a',6,x) for x in(330,730)]
    floor(cv,1345,'#9a8474','#4c3c38',False);rough(cv,[(-900,1600),(2000,1600)],20,'#d8c7a8',30,a=.8)
    rng=np.random.default_rng(5)
    for i in range(60):
        x,y=rng.uniform(-200,1280),rng.uniform(1380,1900);cv.drawPath(blob(ell(x,y,16,8,rng.uniform(0,180),6)),fillp(['#d8772f','#e2a93f','#a8462a'][i%3],.95))
# ---- tun ko'chasi
def night(cv,road=True,house=False,hosp=False):
    grad(cv,['#0e1430','#1f2a56','#3b3f6e'],0,1300)
    rng=np.random.default_rng(8)
    for i in range(70):cv.drawPath(blob(ell(rng.uniform(-300,1400),rng.uniform(-200,700),4,4)),fillp('#fff2c8',.8))
    cv.drawPath(blob(ell(170,260,80,80)),fillp('#fff0c0'));glow(cv,170,260,200,'#fff0c0',.3)
    for x,h in((-260,520),(0,330),(280,440),(640,300),(900,560),(1190,380)):
        box(cv,x,1290-h,250,h,'#232a4a',7,x%77,'#141a32')
        for i in range(2):
            for j in range(4):
                if (x//10+i*3+j)%4==0:cv.drawPath(R(x+40+i*110,1320-h+j*90,52,54),fillp('#ffc766',.9))
    if house:
        box(cv,120,620,840,690,'#b98a5a',11,3);cv.drawPath(poly([(60,640),(540,400),(1020,640)]),fillp('#8a3f2a'));rough(cv,[(60,640),(540,400),(1020,640),(60,640)],13,INK2,4)
        box(cv,430,860,220,450,'#6a3a1c',10,5);cv.drawPath(blob(ell(610,1090,12,12)),fillp('#f2c14e'))
        for x in(190,740):box(cv,x,800,150,190,'#ffd47a',9,x,'#e8953f');rough(cv,[(x+75,800),(x+75,990)],10,INK2,x+1)
        glow(cv,540,860,380,'#ffb050',.25)
    if hosp:
        box(cv,60,420,960,890,'#d9e2e4',11,3,'#9fb4bd')
        for i in range(5):
            for j in range(3):box(cv,120+i*180,490+j*140,100,90,'#ffe6a6' if (i+j)%3 else '#7f9aa8',6,i*7+j)
        box(cv,370,930,340,380,'#bfe9e4',11,5,'#6fb0b0');rough(cv,[(540,930),(540,1310)],10,INK2,6)
        box(cv,440,760,200,130,'#ffffff',9,7)
        cv.drawPath(R(522,775,36,100),fillp('#d8402f'));cv.drawPath(R(490,807,100,36),fillp('#d8402f'))
        glow(cv,540,1080,420,'#bff5e8',.3)
    floor(cv,1310,'#343a56','#15182a',False)
    if road:
        for x in range(-800,1900,330):box(cv,x,1650,180,26,'#c9bd8a',0)
def lamp(cv,x,y=1330):
    rough(cv,[(x,y),(x,y-720),(x+90,y-760)],22,'#10132a',int(x));cv.drawPath(blob(ell(x+100,y-745,42,28)),fillp('#ffe7a0'));glow(cv,x+100,y-720,230,'#ffd87a',.45)
    cv.drawPath(poly([(x+70,y-730),(x+130,y-730),(x+320,y+180),(x-120,y+180)]),fillp('#ffd87a',.10,10,skia.BlendMode.kScreen))
# ---- mashina (o'z dizaynimiz: och feruza eski sedan)
CAR,CAR2='#8fc3b4','#4f8a82'
def car(cv,x,y,who=(),s=1.,lights=True,broken=False,body=CAR):
    cv.save();cv.translate(x,y);cv.scale(s,s)
    cv.drawPath(blob(ell(0,6,520,34)),fillp('#05030a',.5,12))
    B=blob([(-500,-190),(-470,-290),(-330,-308),(-230,-500),(40,-530),(230,-500),(330,-318),(490,-288),(515,-200),(500,-92),(420,-70),(-430,-70),(-505,-100)],.55)
    cv.drawPath(B,fillp('#ffffff',shader=lin((0,-530),(0,-70),[body,mix(body,'#000000',.35)])));cv.drawPath(B,strokep(13))
    W1=blob([(-290,-312),(-205,-468),(-20,-482),(-18,-312)],.25);W2=blob([(20,-312),(18,-482),(200,-466),(285,-316)],.25)
    for i,Wn in enumerate((W1,W2)):
        cv.drawPath(Wn,fillp('#26324a'));cv.save();cv.clipPath(Wn,True)
        if i<len(who) and who[i]:who[i](cv)
        cv.drawPath(poly([(-260+i*280,-500),(-200+i*280,-500),(-290+i*280,-280),(-340+i*280,-280)]),fillp('#dff6ff',.18));cv.restore();cv.drawPath(Wn,strokep(11))
    rough(cv,[(-495,-210),(505,-205)],16,'#f4efe2',3);rough(cv,[(0,-300),(0,-90)],8,INK2,4);rough(cv,[(40,-255),(100,-255)],13,'#f4efe2',5)
    for wx in(-320,330):
        cv.drawPath(blob(ell(wx,-78,104,104,n=16)),fillp('#1b1718'));cv.drawPath(blob(ell(wx,-78,104,104,n=16)),strokep(10))
        cv.drawPath(blob(ell(wx,-78,48,48)),fillp('#cfd3d6'));cv.drawPath(blob(ell(wx,-78,48,48)),strokep(9));cv.drawPath(blob(ell(wx,-78,12,12)),fillp(INK2))
    box(cv,470,-250,40,60,'#ffe7a0',7,6);box(cv,-512,-250,30,60,'#d8402f',7,7)
    if lights:cv.drawPath(poly([(505,-245),(1000,-330),(1000,-60),(505,-195)]),fillp('#ffe7a0',.16,14,skia.BlendMode.kScreen))
    cv.restore()
def photo(cv,x,y,s=1.,rot=0,old=False):
    """yosh Fotimaning surati: hikoya kaliti"""
    cv.save();cv.translate(x,y);cv.rotate(rot);cv.scale(s,s)
    q=R(-150,-190,300,380);cv.drawPath(q,fillp('#e9ddc0' if old else '#fbf6ea'));cv.drawPath(q,strokep(9))
    inner=R(-128,-168,256,300);cv.drawPath(inner,fillp('#c9a97a' if old else '#8fd0cf'));cv.save();cv.clipPath(inner,True)
    A(cv,'fotima',0,300,.82,eyes='happy',mouth='SMILE',al=(-40,150),ar=(40,150))
    cv.restore();cv.drawPath(inner,strokep(7));cv.restore()
# ---- mashina ichi (old oynadan)
def inside(cv,day=False):
    night(cv,road=False) if not day else stop(cv,False)
def cabin(cv):
    box(cv,-200,1420,1500,700,'#3a4f55',12,2,'#1c272c')
    for x in(270,810):pass
    rough(cv,[(-200,1425),(540,1395),(1280,1425)],26,'#8fc3b4',3,True)
    h=ell(300,1600,230,230,n=20);rough(cv,list(h)+[h[0]],46,'#15100e',4,True);rough(cv,[(75,1600),(525,1600)],30,'#15100e',5);cv.drawPath(blob(ell(300,1600,60,60)),fillp('#2a2220'))
    box(cv,690,1500,300,120,'#243338',8,6);[cv.drawPath(blob(ell(x,1560,30,30)),fillp('#f2c14e')) for x in(760,900)]
def frame_win(cv):
    for P in([(-200,0),(70,0),(-10,1500),(-200,1500)],[(1010,0),(1280,0),(1280,1500),(1090,1500)],[(-200,0),(1280,0),(1280,300),(540,250),(-200,300)]):
        cv.drawPath(poly(P),fillp('#5f8f86'));cv.drawPath(poly(P),strokep(14))
def seat(cv,x):
    q=blob([(x-170,1000),(x,960),(x+170,1000),(x+190,1500),(x-190,1500)],.6);cv.drawPath(q,fillp('#7c2f2a'));cv.drawPath(q,strokep(12))
    for d in(-70,0,70):rough(cv,[(x+d,1010),(x+d*1.1,1450)],8,'#5a1f1c',int(x+d))
# ---- uy
def home(cv):
    grad(cv,['#e2a85c','#b5713a','#6a3f22'],0,1400)
    box(cv,-60,420,330,520,'#6a4022',11,1);box(cv,-30,450,270,460,'#1f2a56',7,2,'#3b3f6e');cv.drawPath(blob(ell(150,570,44,44)),fillp('#fff0c0'))
    box(cv,370,330,620,640,'#8a2a26',12,3)
    for m,c in((30,'#e2a93f'),(62,'#1f3a4d')):rough(cv,[(370+m,330+m),(990-m,330+m),(990-m,970-m),(370+m,970-m),(370+m,330+m)],14,c,m)
    for r,c in((190,'#e2a93f'),(140,'#1f3a4d'),(90,'#c4574d'),(40,'#f4efe2')):cv.drawPath(poly([(680-r,650),(680,650-r*1.2),(680+r,650),(680,650+r*1.2)]),fillp(c))
    floor(cv,1300,'#8a5a2c','#3f230f');q=poly([(100,1420),(980,1420),(1200,1760),(-120,1760)]);cv.drawPath(q,fillp('#8a2620'));rough(cv,[(130,1450),(950,1450),(1140,1735),(-60,1735),(130,1450)],10,'#e2a93f',9)
    glow(cv,800,400,520,'#ffc766',.3)
def table(cv,x=540,y=1450):
    cv.drawPath(blob(ell(x,y,330,70)),fillp('#f4efe2'));cv.drawPath(blob(ell(x,y,330,70)),strokep(11))
    for d,c in((-160,'#2d5c94'),(150,'#2d5c94')):cv.drawPath(blob(ell(x+d,y-22,46,34)),fillp(c));cv.drawPath(blob(ell(x+d,y-22,46,34)),strokep(8));cv.drawPath(blob(ell(x+d,y-44,42,12)),fillp('#e6d6b0'))
    cv.drawPath(blob(ell(x,y-28,110,40)),fillp('#d9913f'));cv.drawPath(blob(ell(x,y-28,110,40)),strokep(8))
# ---- rektorat
def corridor(cv,openx=False):
    grad(cv,['#cdbf9a','#a2906c','#6f6046'],0,1500)
    for i,x in enumerate((-160,900)):box(cv,x,420,240,640,'#bfe3ee',10,i,'#f4e3b4')
    box(cv,310,400,460,930,'#5a3018',13,3);box(cv,345,440,390,890,'#8a5025',8,4)
    if openx:box(cv,345,440,390,890,'#ffe2a0',8,4,'#e8a24a');glow(cv,540,860,500,'#ffd27a',.5)
    else:
        for y in(500,860):box(cv,395,y,290,300,'#73401d',7,y)
        cv.drawPath(blob(ell(680,930,22,22)),fillp('#f2c14e'));cv.drawPath(blob(ell(680,930,22,22)),strokep(7))
    floor(cv,1330,'#9a5a4a','#4a241e');
def office(cv):
    grad(cv,['#9c6f4a','#77492a','#4a2a18'],0,1400)
    box(cv,250,300,580,720,'#5a3218',13,1);box(cv,285,335,510,650,'#bfe3ee',8,2,'#ffe6a6')
    cv.save();cv.clipPath(R(285,335,510,650),True);tree(cv,420,1120,1.1,'#d8982f',3);tree(cv,700,1100,.9,'#c8732f',5);cv.restore()
    rough(cv,[(540,335),(540,985)],16,'#5a3218',4);rough(cv,[(285,620),(795,620)],16,'#5a3218',5)
    for x in(-260,860):
        box(cv,x,330,360,960,'#4a2812',12,x)
        for j in range(5):
            y=470+j*170;rough(cv,[(x,y),(x+360,y)],18,'#8a5825',j)
            for i in range(8):h=90+(i*37+j*11)%40;box(cv,x+24+i*40,y-h,32,h,['#a8323a','#2f6f86','#e2a93f','#4d7046'][(i+j)%4],5,i)
    floor(cv,1300,'#6b3f22','#301a0c');glow(cv,540,560,520,'#ffd98a',.3);rays(cv,[[(300,340),(520,340),(420,1900),(-80,1900)]],.12)
def thought(cv,x,y,rx,ry,tail,draw):
    """bosh ustidagi o'y: yozuvsiz, faqat tasvir"""
    tx,ty=tail
    for i,(k,r) in enumerate(((.15,18),(.34,28),(.55,40))):
        q=blob(ell(tx+(x-tx)*k,ty+(y+ry-ty)*k,r,r*.9));cv.drawPath(q,fillp('#fdfaf2'));cv.drawPath(q,strokep(9))
    q=union(*[blob(ell(x+math.cos(a)*rx*.78,y+math.sin(a)*ry*.78,rx*.36,ry*.36)) for a in np.linspace(0,6.283,12,endpoint=False)],blob(ell(x,y,rx*.9,ry*.9,n=20)))
    cv.drawPath(q,fillp('#fdfaf2'));cv.drawPath(q,strokep(11));cv.save();cv.clipPath(blob(ell(x,y,rx*.9,ry*.9,n=24)),True);draw(cv);cv.restore()
