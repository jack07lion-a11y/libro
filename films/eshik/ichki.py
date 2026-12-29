"""Eshik ortida: chol yolg'iz, qo'lida to'p. Devorda yoshlik surati: u ham darvozabon, orqasida ham singan oyna. 5.4 s."""
from film import *; import film
G2=np.random.default_rng(8)
I_=Track({**CH0,'x':505,'y':934,'by':22,'yaw':16,'lean':-16,'neck':440,'pitch':24,'lu':.42,'bi':7,'bo':-1,'hold':2,'rx':-14,'ry':-262,'lx':62,'ly':-262,'rk':'grip','lk':'grip','ra':-8,'la':188,'rf':1,'lf':1,'gy':.7,'gx':.2,'must':-.08,'sadl':.7,'sh':0},[
 (.2,.6,{'sh':13,'neck':450,'pitch':15},'io'),(.85,.75,{'sh':-9,'neck':424,'pitch':30,'lu':.55,'must':-.16},'io'),(.9,.8,{'brot':1.1},'io'),
 (1.55,.12,{'gx':.95,'gy':-.1,'lu':.25},'out'),(1.7,.5,{'yaw':56,'pitch':-3,'bi':12,'bo':0,'neck':440,'sh':0},'ant'),
 (3.6,0,{'yaw':34,'pitch':-5,'gx':.45,'gy':-.12,'lu':.22,'bi':13,'bo':-4,'wet':.6,'quiv':.6,'neck':444},''),(3.7,.8,{'wet':1,'bi':15},'io'),(4.1,.6,{'sm':.45,'must':.35,'ll':.16},'io'),
 (4.72,.1,{'gx':1.0,'gy':-.35},'out'),(4.86,.16,{'yaw':50,'pitch':-9,'lu':0,'bi':14,'bo':13,'sadl':0,'es':1.12,'sm':.9,'must':.8,'sh':10,'neck':456,'ll':.1,'mo':.18},'back')])
SI=[(0,2.3,(700,640,1.72),(850,560,1.62)),(2.3,3.6,(1240,448,2.9),(1240,440,3.5)),(3.6,5.4,(556,430,3.1),(548,422,3.5))]
RM=None
def room():
    global G2; s=skia.Surface(3840,2160); cv=s.getCanvas(); cv.scale(2,2); R=sett.R; da=sett.dabs
    cv.drawPath(R(0,0,1920,930),sett.lin((0,0),(1920,900),hx('3c3050'),hx('6a4a56'))); da(cv,R(0,0,1920,930),[hx('4a3a5a'),hx('7a5660'),hx('33294a')],900,(30,120),.4,.22)
    # so'zana
    q=R(720,210,1060,700); cv.drawPath(q,paint(hx('6a2f44'))); da(cv,q,[hx('7f3a4c'),hx('55263c')],160,(14,50),1.5,.4)
    for x in(805,975):
        for y in(300,455,610):
            for k,(r,c) in enumerate(((58,'a8583e'),(44,'3a2a48'),(33,'c98a4c'),(16,'6a2f44'))): cv.drawPath(circ((x,y),r),paint(hx(c),.8))
            for a in np.linspace(0,6.28,9)[:-1]: cv.drawPath(circ((x+52*math.cos(a),y+52*math.sin(a)),6),paint(hx('c98a4c'),.8))
    cv.drawPath(R(712,202,1068,214),paint(hx('8a5038')))
    # eshik ichkaridan, yorig'idan nur
    cv.drawPath(R(296,112,702,934),paint(hx('2a2238'))); sett_leaf=film.IM[2]; cv.drawImageRect(sett_leaf,skia.Rect.MakeLTRB(332,150,666,930),film.LS); cv.drawPath(R(332,150,666,930),paint((60,44,96),.74,mode=MUL)); cv.drawPath(R(332,150,666,930),paint((40,30,70),.35))
    for a,b in(((332,150),(332,930)),((666,150),(666,930)),((332,930),(666,930)),((499,150),(499,930))): cv.drawPath(poly([a,b],False),paint((255,190,96),.95,w=3.4)); cv.drawPath(poly([a,b],False),paint((255,170,80),.55,w=18,blur=11,mode=SCR))
    # pol, gilam
    f=R(0,930,1920,1200); cv.drawPath(f,paint(hx('3a2736'))); da(cv,f,[hx('4d3340'),hx('2c1e30')],200,(40,120),0,.4)
    cv.drawPath(poly([(420,952),(1560,952),(1700,1080),(300,1080)]),paint(hx('7a2f40'))); cv.drawPath(poly([(450,966),(1536,966),(1640,1060),(360,1060)]),paint(hx('c98a4c'),w=5))
    # surat ramkasi
    cv.drawPath(R(1130+14,300+18,1350+14,600+18),paint((20,10,30),.5,blur=9)); cv.drawPath(R(1130,300,1350,600),paint(hx('b9803f'))); da(cv,R(1130,300,1350,600),[hx('e0ae5c'),hx('8a5a30')],70,(8,34),.8,.5); cv.drawPath(R(1146,316,1334,584),paint(hx('5a3a28')))
    # qoziq, kepka, qo'lqop
    cv.drawPath(R(1430,372,1620,384),paint(hx('8a5038'))); 
    # sandiq
    cv.drawPath(R(1370,730,1760,934),paint(hx('5b3340'))); cv.drawPath(R(1360,708,1770,742),paint(hx('7a4650')))
    for x in(1400,1500,1600,1700): cv.drawPath(blob([(x,750),(x+38,836),(x,922),(x-26,836)],4),paint(hx('c98a4c'),.7)); cv.drawPath(circ((x+4,836),12),paint(hx('3f7a86')))
    return s.makeImageSnapshot()
def photo(cv):
    q=sett.R(1152,322,1328,578); cv.save(); cv.clipPath(q,skia.ClipOp.kIntersect,True)
    M=[.42,.62,.16,0,.03,.34,.56,.14,0,.0,.24,.42,.12,0,-.03,0,0,0,1,0]; cv.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(M)))
    cv.drawPath(q,paint(hx('f2dcae'))); cv.drawPath(sett.R(1152,520,1328,578),paint(hx('c99a70')))
    cv.drawPath(sett.R(1256,350,1322,430),paint(hx('5a7a86'))); cv.drawPath(sett.R(1263,357,1315,423),paint(hx('dfe6e0')))
    cv.drawPath(poly([(1289+(22 if k%2 else 10)*math.cos(a),390+(24 if k%2 else 11)*math.sin(a)) for k,a in enumerate(np.linspace(0,6.28,17)[:-1])]),paint(hx('2c2030')))
    cv.translate(1220,566); cv.scale(.80,.80); a=LW[0]; LW[0]=3.
    bola(cv,{**BO0,'x':0,'y':0,'cap':1,'nose':1,'sm':1,'mo':.75,'mw':1.3,'ll':.3,'bi':8,'bo':8,'yaw':-10,'by':-6,'rx':-62,'ry':-196,'rk':'open','ra':-105,'lx':40,'ly':-88,'lk':'grip','la':60,'roll':-4})
    ball(cv,(58,-70),25,.5); hand(cv,(-62,-196),-105,'open',-1,.8,hx('b5743c'),glove=True); hand(cv,(36,-92),52,'grip',1,.7,hx('b5743c'),glove=True); LW[0]=a; cv.restore(); cv.restore()
def frame(u,i,scale):
    global RM; film.bake()
    if RM is None: RM=room()
    ones=1.65<u<2.1 or 4.7<u<5.2; td=u if ones else math.floor(u*12+.002)/12+1e-4; BOIL[0]=int(td*12+.5)+400
    sh=next(q for q in SI if u<q[1]+1e-3); k=(u-sh[0])/(sh[1]-sh[0]); k=k*k*(3-2*k); cx,cy,z=np.array(sh[2])+(np.array(sh[3])-np.array(sh[2]))*k; td=max(td,sh[0]+1e-4)
    W,H=int(1920*scale),int(1080*scale); S=skia.Surface(W,H); cv=S.getCanvas(); cv.scale(scale,scale); cv.save(); cv.translate(960,540); cv.scale(z,z); cv.translate(-cx,-cy); LW[0]=3.6*z**-.38
    p=skia.Paint()
    if z>3 and sh[0]>3: s=5*scale; T=skia.Surface(W,H); c2=T.getCanvas(); c2.setMatrix(cv.getTotalMatrix()); c2.drawImageRect(RM,skia.Rect.MakeWH(1920,1080),film.LS); cv.save(); cv.resetMatrix(); cv.drawImage(T.makeImageSnapshot(),0,0,skia.SamplingOptions(),skia.Paint(ImageFilter=skia.ImageFilters.Blur(s,s,skia.TileMode.kClamp))); cv.restore()
    else: cv.drawImageRect(RM,skia.Rect.MakeWH(1920,1080),film.LS)
    if u<3.6:
        photo(cv); v=Vol((1482,470),-24,0,-6,.8); kepka(cv,v); hand(cv,(1560,386),96,'relax',1,.9,hx('b5743c'),glove=True); hand(cv,(1604,386),84,'relax',-1,.9,hx('b5743c'),glove=True)
    a=film.alive(I_,td,[.05,1.62,4.45],2.); 
    if u<2.3 or u>=3.6:
        cv.drawPath(circ((520,944),120,20),paint((14,8,26),.6,blur=8,mode=MUL)); P=film.pic(lambda c:chol(c,a)); T=skia.BlendMode.kSrcATop
        cv.saveLayer(None,None); cv.drawPicture(P); cv.drawPaint(skia.Paint(BlendMode=T,Shader=skia.GradientShader.MakeLinear([skia.Point(400,500),skia.Point(640,420)],[C((44,32,78),.52),C((44,32,78),.34),C((255,196,116),.34)],[0,.5,1]))); cv.restore()
        # nur tomondagi qirra
        q=skia.Paint(ColorFilter=skia.ColorFilters.Blend(C((255,204,130),.9),skia.BlendMode.kSrcIn)); cv.saveLayer(None,None); cv.drawPicture(P,None,q); cv.translate(-4.5,1.5); cv.drawPicture(P,None,skia.Paint(BlendMode=skia.BlendMode.kDstOut)); cv.restore()
    # singan oynadan tushgan nur
    if u<3.6:
        for q,al in(([(1920,60),(1920,330),(1100,660),(1070,280)],.34),([(1920,330),(1920,420),(1180,930),(1040,930)],.16)): cv.drawPath(poly(q),paint((255,196,112),al,blur=16,mode=SCR))
    if 2.3<=u<3.6:      # suratning oynasida o'zining aksi
        al=.10+.24*ez((u-2.45)/.8,'io'); cv.saveLayer(None,skia.Paint(Alphaf=al)); cv.save(); cv.clipPath(sett.R(1152,322,1328,578),skia.ClipOp.kIntersect,True); cholhead(cv,np.array([1300-10*k,420]),{**CH0,'yaw':-26,'pitch':4,'bi':12,'bo':-3,'lu':.25,'hs':.95,'sadl':.7}); cv.restore(); cv.restore()
        cv.save(); cv.clipPath(sett.R(1152,322,1328,578),skia.ClipOp.kIntersect,True); x=1120+110*k; cv.drawPath(poly([(x,322),(x+34,322),(x-60,578),(x-94,578)]),paint((255,246,214),.30,blur=2,mode=SCR)); cv.restore()
    cv.restore(); film.motes(cv,u+40,70,.75)
    cv.drawPaint(skia.Paint(BlendMode=MUL,Shader=skia.GradientShader.MakeRadial(skia.Point(1000,480),1150,[C((255,255,255)),C((244,236,250)),C((128,106,158))],[0,.5,1])))
    a=S.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3]; return np.clip(a.astype(np.int16)+film.GR[(i//2)%4][:H,:W][...,None],0,255).astype(np.uint8)
