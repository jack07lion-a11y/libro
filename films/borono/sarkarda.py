"""SARKARDA: o'yinning yangilangan kadri. Uzoq plan, keng joy, orqada uch qabat urush. python3 sarkarda.py <papka>"""
from uslub import *
import sys
L=('#ffb468',1,.17)
def spr(fn,w=360,h=420,k=.5):
    """bir marta chizilgan jangchi: uzoq lashkarda ko'p marta qo'yiladi"""
    sf=skia.Surface(w,h);cv=sf.getCanvas();cv.clear(0);cv.translate(w/2,h-20);cv.scale(k,k);fn(cv);return sf.makeImageSnapshot(),w,h
def put(cv,I,x,y,s,flip=1):
    im,w,h=I;cv.save();cv.translate(x,y);cv.scale(s*flip,s);cv.drawImageRect(im,skia.Rect.MakeXYWH(-w/2,-(h-20),w,h),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),skia.Paint(AntiAlias=True));cv.restore()
def plain(cv,y,c0,c1,sd,amp=20,h=300,edge=None):
    """yumshoq tepalik: qalin chiziqsiz, qirrasida yorug'"""
    g=np.random.default_rng(sd);P=[(-60,y+g.uniform(-amp,amp))]+[(x,y+g.uniform(-amp,amp)) for x in range(240,2000,300)]+[(2060,y)];q=curve(P,False);r=skia.Path(q);r.lineTo(2060,1300);r.lineTo(-60,1300);r.close();cv.drawPath(r,fillp('#ffffff',shader=lin2((0,y-amp),(0,y+h),[c0,c1])));cv.drawPath(q,strokep(5,edge or mix(c0,'#fff0c0',.5),.8))
    for i in range(34):x=g.uniform(0,1920);v=y+20+g.random()**1.3*h*.8;w=g.uniform(20,90);cv.drawPath(blob(ell(x,v,w,3+w*.05)),fillp(c1 if i%2 else mix(c0,'#ffe0b0',.4),.35))
def rock(cv,x,y,s,c):S(cv,blob([(x-40*s,y),(x-34*s,y-26*s),(x-8*s,y-42*s),(x+24*s,y-30*s),(x+42*s,y-4*s),(x+30*s,y+6*s),(x-30*s,y+6*s)],.4),c,max(2,6*s),10*s)
def haze(cv,fn,c,a,blur=0):lay(cv,fn,c,a,blur)
def cloudd(cv,x,y,s,c,a):[cv.drawPath(blob(ell(x+dx*s,y+dy*s,r*s*1.5,r*s*.8)),fillp(c,a,13*s)) for dx,dy,r in((-50,4,26),(-14,-12,34),(30,-6,30),(66,6,20))]
OW=[('jir',(1,1)),('jir3',(1,1)),('jir2',(.9,1.08)),('jir',(1.22,.92)),('jir3',(.86,1.12))]
def orc(cv,x,y,s,po,w=None,a=0,i=0,who=None,tr=None,**k):n,t=OW[i%5];ch(cv,x,y,s,who or n,po,w,a,-1,tr=tr or t,**k)
def bor(cv,x,y,s,po,w=None,a=0,cl=NAVY,i=0,**k):ch(cv,x,y,s,('askar1','askar2','askar3','askar2')[int(x+i)%4],po,w,a,1,cloth=cl,**k)
def rider(cv,x,y,s,c,cl,ph=0):shadow(cv,x,y+3,330*s);horse(cv,x,y,s,c,ph,lambda q:ch(q,-10,-175,.86,'askar1',dict(al=(-50,60),ar=(170,-30),lean=8),SPEAR,72,cloth=cl,shw_=False),cl)
DU=[(('chop',SABER,34,dict(sh='dumaloq')),('chop',AXE,14,{}),390),(('sanch',SPEAR,80,{}),('yiqil',None,0,{}),470),(('yugur',SABER,40,{}),('sanch',SPEAR,74,{}),560),
 (('tur',SPEAR,14,dict(sh='baland')),('chop',CLUB,14,{}),400),(('yiqil',None,0,{}),('chop',CLEAVER,24,{}),440),(('sanch',SABER,62,dict(sh='dumaloq')),('yugur',AXE,34,{}),470)]
def duel2(cv,x,y,s,k,i=0):
    B,E,D=DU[k%6];D*=s;orc(cv,x+D/2,y+5*s,s*.96,*E[:3],i=i+k,**E[3]);bor(cv,x-D/2,y,s,*B[:3],cl=QC[(i*2+k)%6],i=k,**B[3])
    if k%6==1:splat(cv,x+D*.16,y-250*s,40*s,k,GRN,-20,False)
    if k%6==0:[cv.drawPath(poly([(x+math.cos(q)*26*s,y-600*s+math.sin(q)*26*s),(x+math.cos(q)*72*s,y-600*s+math.sin(q)*72*s)],False),strokep(max(2,11*s),'#fff0a0')) for q in np.arange(0,6.2,.785)]
def shipd(cv,x,y,s):ship(cv,x,y,s,sail='#6a1c2c',hul='#3a2430') if 0 else ship(cv,x,y,s,sail='#74202e',flip=-1)
def hitorc(cv,x,y,s):
    q=V_(x-8*s,y-222*s)
    def j(c):c.save();c.translate(*q);c.rotate(9);c.scale(s*1.25,s*1.25);JAV(c);c.restore()
    j(cv);ch(cv,x,y,s,'jir2','yiqil',None,0,-1,light=L);cv.save();cv.clipPath(R(q[0]-500,q[1]-300,500-20*s,600),True);j(cv);cv.restore()
    blood(cv,.20,[jet((q[0]+50*s,q[1]+10*s),-16,560,n=80,spread=14,r=5.5,seed=4),jet((q[0]-20*s,q[1]),205,230,n=36,spread=24,r=5,seed=8)],y,JIR,sig=2.4)
def scene(cv):
    grad(cv,['#33204a','#8a3a52','#ee7a48','#ffc878','#ffe6a8'],0,520);glow(cv,1180,440,560,'#ffe0a0',.75);cv.drawPath(blob(ell(1180,420,74,74,n=28)),fillp('#fff6d0'))
    for x,y,s,a in((300,190,1.5,.5),(820,130,1.2,.4),(1560,180,1.7,.5),(1180,290,1.,.35)):cloud(cv,x,y,s,'#ffb888','#a8486a',a)
    hills(cv,440,34,'#b8607a','#8a4468',5,0,170);sea(cv,462,'#d88a78','#6a3a5a','#ffe0b0',4,60,.45);cv.drawPath(R(-20,452,1960,16),fillp('#b8607a'));cv.drawPath(R(-20,464,1960,4),fillp('#ffe0b0',.8))
    haze(cv,lambda c:[shipd(c,x,508,s) for x,s in((900,.24),(1090,.3),(1330,.36),(1580,.42),(1830,.38))],'#d07868',.45,.6)
    smoke(cv,1600,420,.9,'#4a2238',.6);fires(cv,((1560,478,.24),(1846,470,.22)))
    BS=[spr(lambda c,cl=cl:bor(c,0,0,.8,'tur',SPEAR,4,cl,sh='dumaloq',shw_=False)) for cl in QC[:4]];OS=[spr(lambda c,i=i,w=w:ch(c,0,0,.8,OW[i][0],'yur',w,6,1,shw_=False)) for i,w in enumerate((SPEAR,CLUB,AXE,SPEAR))]
    # ---- 3-qabat: ikki ulkan lashkar
    def far(c):
        plain(c,540,'#d89a72','#b87860',1,10,90);g=np.random.default_rng(2)
        for r in range(5):
            y=552+r*13;k=.135+r*.018
            for j in range(4):
                cl=(j+0)%4
                for i in range(9):put(c,BS[cl],60+j*215+i*20+(r%2)*10,y+g.uniform(-1,1),k)
            for j in range(4):
                for i in range(9):put(c,OS[int(g.integers(4))],1010+j*238+i*23+g.uniform(-4,4)-(r%2)*11,y+g.uniform(-3,3),k,-1)
        for j in range(4):banner(c,150+j*215,560,.17,QC[j])
        volley(c,420,540,1420,540,46,2,105,1.8)
    haze(cv,far,'#e8946a',.42,.5);mist(cv,520,120,'#ffd0a0',.45)
    # ---- 2-qabat: otliqlar, qalqon devori, yakkama-yakka
    def mid(c):
        plain(c,640,'#cc8a60','#a8684c',2,12,120);s=.158
        for x,y,h_,cl in((300,692,'#8a5230',2),(440,704,'#c8a070',0),(580,690,'#4a3024',1)):rider(c,x,y,.15,h_,QC[cl])
        cloudd(c,250,694,.8,'#ffd8a8',.45);orc(c,700,700,s*.86,'yiqil',None,0,0);orc(c,790,692,s*.86,'sanch',SPEAR,74,1)
        [bor(c,1000+i*46,694+(i%2)*5,s*.86,'sanch',SPEAR,80,QC[1],i=i,sh='baland') for i in range(3)];[orc(c,1215+i*72,692+(i%2)*9,s*.86,('chop','yugur','sanch')[i%3],(CLUB,CLEAVER,SPEAR)[i%3],(14,34,74)[i%3],i+1) for i in range(3)]
        duel2(c,1530,696,s*.86,0,1);duel2(c,1790,694,s*.86,2,3);banner(c,972,694,.2,QC[1]);duel2(c,110,698,s*.86,5,1)
    haze(cv,mid,'#d8805a',.27);mist(cv,650,110,'#ffc890',.35)
    # ---- 1-qabat: yaqin jang, keng oraliq
    def near(c):
        plain(c,752,'#b87650','#8a5240',3,12,130);s=.225;[rock(c,x,y,q,'#8a6a68') for x,y,q in((610,806,.7),(1475,800,.8),(60,812,.6))]
        duel2(c,745,800,s*.86,0,0);duel2(c,1010,812,s*.86,1,1);duel2(c,1310,806,s*.86,3,2);duel2(c,1600,810,s*.86,5,3)
        fires(c,((1425,800,.26),(760,800,.2)))
    haze(cv,near,'#b8604a',.24)
    # ---- asosiy maydon
    mist(cv,770,120,'#ffb880',.30);plain(cv,868,'#c08458','#4a2a2a',5,9,230,'#ffd8a0');g=np.random.default_rng(12)
    for x,y,s in((760,905,.5),(1180,1010,.9),(1730,985,.8),(700,1030,.6)):rock(cv,x,y,s,'#8a6460')
    for i in range(46):x,y=g.uniform(720,1910),g.uniform(890,1060);[cv.drawPath(curve([(x+k*5,y),(x+k*7,y-10),(x+k*11,y-17)],False),strokep(3,'#5a3a2a',.8)) for k in(-1,0,1)]
    G=936;s=.31
    for i in range(6):cv.save();cv.translate(30+i*10,G-84+(i%2)*5);cv.rotate(-86+i*2);cv.scale(.31,.31);JAV(cv);cv.restore()
    S(cv,rr(16,G-58,80,16,5),'#7a4a24',4,4);S(cv,rr(16,G-18,80,16,5),'#7a4a24',4,4)
    ch(cv,72,G-14,s*.92,'nberuvchi',dict(al=(-60,90),ar=(150,-170),lean=8,foot=(-20,0,24,0)),JV(-24,1.25,40),0,k=1.,light=L);ch(cv,172,G+10,s*.92,'nberuvchi2',dict(al=(-70,60),ar=(170,-60),lean=10,foot=(-20,0,24,0)),JV(-50,1.1),0,k=1.,light=L)
    ch(cv,322,G,s*1.10,'sarkarda',HERO,yell=False,light=L,wind=60)
    for x,dy,a,m in((530,-20,70,False),(626,14,77,True)):ch(cv,x,G+dy,s*1.08,'himoyachi',dict(al=(-90,100),ar=(180,30),lean=3),PIKE,a,sh='baland',k=.6,yell=m,light=L)
    H=lambda x,y,w,v,c:mini(cv,x,y,w,v,c);H(330,G-346,84,.82,'#ff4a4a');H(524,G-264,62,.45,'#4ab0ff');H(624,G-230,62,.9,'#4ab0ff')
    # jirkanchlar: har biri boshqa shakl, tezlik, yurish, qurol; oralari ochiq
    E=[(905,G+12,.17,'jir3','yugur',CLEAVER,34,(.95,.95),.7),(1010,G-14,.165,'jir','yugur',AXE,30,(.9,1.),1.),(1455,G-10,.25,'jir2','yur',SPEAR,58,(.78,1.3),.9),(1590,G+14,.25,'jir','yur',CLUB,30,(1.4,.98),.85)]
    for x,y,q,n,p,w,a,tr,hp in E:ch(cv,x,y,q,n,p,w,a,-1,1.,tr=tr,light=L);H(x-4,y-(CFG[n]['H']+90)*q*tr[1],50,hp,'#8ad03a')
    hitorc(cv,1150,G+2,.25);Bst(cv,1300,G+22,.27,0,'#7a6a94',.9);ch(cv,1800,G,.42,'jbosh','yur',HAMMER,16,-1,1.05,light=L);H(1790,G-372,104,.95,'#8ad03a')
    Fly(cv,1130,570,.28,0,gy=G);Fly(cv,1400,520,.23,1,'#5a6a8a',G)
    cloudd(cv,900,G+8,.7,'#ffd0a0',.4);cloudd(cv,1350,G+24,.7,'#ffd0a0',.4)
    # uchayotgan nayzalar
    for x,y,a in((560,590,-20),(790,548,2),(965,640,26)):
        t=math.radians(a);d=V_(math.cos(t),math.sin(t));p=V_(x,y);cv.drawPath(poly([tuple(p-d*300),tuple(p-d*90)],False),strokep(7,'#ffffff',.4));cv.save();cv.translate(x,y);cv.rotate(a);cv.scale(.34,.34);JAV(cv);cv.restore()
    swipe(cv,((300,560),(420,440),(640,400)));T(cv,'-60',1145,G-222,42,'#ffe04a',.5);T(cv,'+15',1217,G-196,29,GOLD,.5)
    parts(cv,1.2,46,'#ffc060',5,.6,(2,5),-160);fgr(cv,'#2a1414')
    ui(cv,3,'240',.82,.45,.9,5,.45,'TETIS SOHILI')
    P=blob(ell(84,84,64,64,n=24));cv.drawPath(P,fillp('#8a3a3a'));cv.save();cv.clipPath(P,True);cv.restore();cv.save();cv.clipPath(P,True);ch(cv,80,266,.33,'sarkarda','tur',shw_=False,yell=False);cv.restore();cv.drawPath(P,strokep(13,DK));cv.drawPath(P,strokep(5,'#e8b84a'))
if __name__=='__main__':
    sf=skia.Surface(3840,2160);cv=sf.getCanvas();cv.scale(2,2);scene(cv);sf.makeImageSnapshot().save(sys.argv[1]+'/sarkarda.png',skia.kPNG)
