"""Ikonlar, 2-to'plam: hajmli bo'yoq uslubi (1024x1024, chetigacha to'la). python3 ikon_b.py <papka> [a b c d]"""
import sys,os,math,numpy as np,skia
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
N=1024;INK='#140d14'
def C(h,a=1.):h=h.lstrip('#');return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(255*max(0,min(1,a))))
def P(c='#000000',a=1.,blur=0,w=None,sh=None,mode=None):
    p=skia.Paint(AntiAlias=True,Color=C(c,a))
    if sh:p.setShader(sh)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if w:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if mode:p.setBlendMode(mode)
    return p
def rad(x,y,r,cs,ps=None):return skia.GradientShader.MakeRadial((x,y),r,[C(*c) if isinstance(c,tuple) else C(c) for c in cs],ps)
def lin(a,b,cs,ps=None):return skia.GradientShader.MakeLinear([a,b],[C(*c) if isinstance(c,tuple) else C(c) for c in cs],ps)
def B(pts,k=.5,yop=True):   # silliq egri; nuqtaning 3-elementi 1 bo'lsa o'tkir burchak
    k=min(k,.56)
    q=[np.array(p[:2],float) for p in pts];s=[len(p)>2 and p[2] for p in pts];n=len(q);o=skia.Path();o.moveTo(*q[0])
    for i in range(n if yop else n-1):
        a,b=q[i],q[(i+1)%n];pr=q[i-1] if yop or i else a;nx=q[(i+2)%n] if yop or i+2<n else b;d=np.hypot(*(b-a))
        def t(u,v,w):
            m=w-u;l=np.hypot(*m);return m/l*d*k*.68 if l else m
        c1=a if s[i] else a+t(pr,a,b);c2=b if s[(i+1)%n] else b-t(a,b,nx);o.cubicTo(*c1,*c2,*b)
    if yop:o.close()
    return o
def EL(x,y,a,b=None,r=0):
    p=skia.Path();b=b or a;p.addOval(skia.Rect.MakeXYWH(-a,-b,2*a,2*b));m=skia.Matrix();m.setRotate(r);m.postTranslate(x,y);p.transform(m);return p
def siljit(p,x,y):q=skia.Path(p);q.offset(x,y);return q
def tesk(p):q=skia.Path(p);q.setFillType(skia.PathFillType.kInverseWinding);return q
def hajm(cv,p,och,ort,toq,w=20,d=(34,44),bl=30,rim=None,ich=None,cel=.55):
    """hajmli shakl: gradient, ichki soya, qirra yorug'i, qalin kontur. ich: ustiga detal (kesilgan holda)"""
    if w:cv.drawPath(p,P(INK,w=w))
    b=p.getBounds();cv.drawPath(p,P(sh=lin((b.left(),b.top()),(b.right()*.6+b.left()*.4,b.bottom()),[och,ort,toq],[0,.45,1])))
    cv.save();cv.clipPath(p,True)
    cv.drawPath(tesk(siljit(p,-d[0],-d[1])),P(toq,cel));cv.drawPath(tesk(siljit(p,-d[0]*.6,-d[1]*.6)),P(toq,.85,bl))
    cv.drawPath(tesk(siljit(p,d[0]*.5,d[1]*.5)),P(och,.75,bl*.5))
    if rim:cv.drawPath(tesk(siljit(p,-9,-7)),P(rim,.9,3))
    if ich:ich()
    cv.restore()
def yalt(cv,x,y,a,b,r=0,al=.8,c='#ffffff',bl=4):cv.drawPath(EL(x,y,a,b,r),P(c,al,bl))
def fon(cv,x,y,m,ch,a,b,n=11,ph=.1):   # nurli fon
    cv.drawRect(skia.Rect(0,0,N,N),P(sh=rad(x,y,900,[m,ch])))
    for i in range(n):
        q=ph+i*2*math.pi/n;d=math.pi/n*.5;p=skia.Path();p.moveTo(x,y);p.lineTo(x+1500*math.cos(q-d),y+1500*math.sin(q-d));p.lineTo(x+1500*math.cos(q+d),y+1500*math.sin(q+d));p.close();cv.drawPath(p,P(sh=rad(x,y,900,[(a,.15),(a,1.),(b,1.)],[0,.45,1])))
    cv.drawCircle(x,y,430,P(sh=rad(x,y,430,[('#ffffff',.75),(m,.0)])))
def koz(cv,x,y,r,qx=0,qy=0,qovoq=None,yoril=.2,burch=0):   # maxluq ko'zi
    cv.drawPath(EL(x+r*.05,y+r*.07,r*1.17,r*1.15),P('#22401c',.8,r*.09))
    p=EL(x,y,r);cv.drawPath(p,P(INK,w=r*.2))
    cv.drawPath(p,P(sh=rad(x-r*.25,y-r*.3,r*1.5,['#fffff0','#fbf3b8','#d9a83c','#8a5a1c'],[0,.42,.8,1])))
    cv.save();cv.clipPath(p,True)
    ix,iy=x+qx*r,y+qy*r;cv.drawCircle(ix,iy,r*.5,P(sh=rad(ix,iy+r*.12,r*.5,['#ffe23a','#ff9a12','#c23a08'],[0,.6,1])));cv.drawCircle(ix,iy,r*.5,P('#5a1a08',w=r*.07))
    cv.save();cv.translate(ix,iy);cv.rotate(burch);cv.drawPath(B([(0,-r*.42,1),(r*yoril,0),(0,r*.42,1),(-r*yoril,0)],.6),P(INK));cv.restore()
    cv.drawPath(tesk(siljit(p,0,r*.22)),P('#3a2010',.55,r*.09))
    if qovoq:
        q=B(qovoq,.5);cv.drawPath(q,P(INK,w=r*.17));cv.drawPath(q,P(sh=lin((x-r,y-r),(x+r*.6,y+r*.2),['#c8e86a','#7fb236','#4a7a22'])))
    cv.restore();cv.drawPath(EL(ix-r*.2,iy-r*.22,r*.15,r*.12,-30),P('#ffffff'));cv.drawCircle(ix+r*.2,iy+r*.2,r*.06,P('#ffffff',.8))
def tish(cv,x,y,w,h,r=0,ot=0):   # y dan pastga; h<0 yuqoriga
    cv.save();cv.translate(x,y);cv.rotate(r);p=B([(-w/2,0,1),(-w*.42,h*.45),(ot-w*.05,h),(ot+w*.08,h*.98),(w*.44,h*.45),(w/2,0,1)],.5)
    cv.drawPath(p,P(INK,w=15));cv.drawPath(p,P(sh=lin((-w/2,0),(w/2,h),['#fffbe2','#f1dfa6','#b98f4c'])));cv.drawPath(EL(-w*.17,h*.35,w*.07,abs(h)*.2,4),P('#ffffff',.9,2));cv.restore()
def shox(cv,a,b,w,e=0):   # a asos, b uch, e egilish
    a,b=np.array(a,float),np.array(b,float);d=b-a;n=np.array([-d[1],d[0]])/np.hypot(*d);m=a+d*.55+n*e
    p=B([tuple(a+n*w)+(1,),tuple(m+n*w*.55),tuple(b)+(1,),tuple(m-n*w*.5),tuple(a-n*w)+(1,)],.55)
    def ich():
        for k in(.16,.32,.47):
            c=a+(m-a)*k*1.8;cv.drawPath(B([tuple(c+n*w*1.1),tuple(c+d/np.hypot(*d)*16),tuple(c-n*w*1.1)],.5,False),P('#8a6a3c',.75,w=9))
    hajm(cv,p,'#fff6d6','#e2c78a','#8a6234',18,(16,16),12,ich=ich)
TER=('#cdea6c','#84b638','#3f6d22')
def quyosh(cv,x,y,r,c=('#fff3a0','#ffc02e','#c8720e'),w=12):
    p=skia.Path()
    for i in range(16):
        q=i*math.pi/8;R=r if i%2==0 else r*.66;(p.moveTo if i==0 else p.lineTo)(x+R*math.sin(q),y-R*math.cos(q))
    p.close();cv.drawPath(p,P(INK,w=w));cv.drawPath(p,P(sh=lin((x-r,y-r),(x+r,y+r),c)));cv.drawCircle(x,y,r*.4,P(INK,w=w*.8));cv.drawCircle(x,y,r*.4,P(sh=rad(x-r*.12,y-r*.15,r*.5,['#ff8a6a','#d8241c','#7a0c10'])));yalt(cv,x-r*.14,y-r*.17,r*.1,r*.07,-30,.9,bl=2)
def barmoq(cv,pts,w,tir,c=TER):   # bo'g'imli barmoq: pts chizig'i, tir=(burchak)
    q=B(pts,.5,False);cv.drawPath(q,P(INK,w=w+26));cv.drawPath(q,P(c[2],w=w+4));cv.save();cv.translate(-w*.09,-w*.1);cv.drawPath(q,P(c[1],w=w*.76));cv.translate(-w*.1,-w*.12);cv.drawPath(q,P(c[0],.75,5,w=w*.24));cv.restore()
    x,y=pts[-1];cv.save();cv.translate(x,y);cv.rotate(tir);p=B([(-w*.4,-w*.1,1),(-w*.36,w*.45),(w*.06,w*1.25,1),(w*.42,w*.4),(w*.4,-w*.1,1),(0,-w*.32)],.5);cv.drawPath(p,P(INK,w=14));cv.drawPath(p,P(sh=lin((-w*.4,0),(w*.4,w),['#fff6d6','#e2c78a','#7a5228'])));cv.restore()
def dog(cv,L,c='#4f8226'):
    for x,y,r in L:cv.drawPath(EL(x,y,r,r*.8,-15),P(c,.6));cv.drawPath(EL(x-r*.15,y-r*.18,r*.62,r*.45,-15),P('#a9d352',.75))

def a(cv):      # maxluq Borono qalqonini yeyapti
    fon(cv,470,430,'#8fe6ff','#2b6fe8','#6a4be0','#4a2cc0',10,.25)
    # yelka
    hajm(cv,B([(-60,1100),(-40,900),(90,800),(300,790),(560,830),(700,1100)],.5),'#8a5a78','#5a3450','#2c1630',20)
    for x,y,r in((40,868,-24),(170,815,-10)):cv.save();cv.translate(x,y);cv.rotate(r);tish(cv,0,8,72,-120);cv.restore()
    shox(cv,(205,200),(60,-20),62,-40);shox(cv,(700,185),(905,22),66,46)
    # pastki jag'
    jag=B([(118,560),(330,600),(600,600),(790,540),(806,690),(716,850),(540,930),(340,915),(190,815)],.5);hajm(cv,jag,*TER,20,(26,40),30)
    og=B([(168,560),(400,570),(770,520),(750,680),(650,800),(480,850),(330,820),(222,720)],.5)
    cv.drawPath(og,P(INK,w=18));cv.drawPath(og,P(sh=rad(470,760,330,['#d8342c','#7c1220','#2a0410'],[0,.55,1])));cv.save();cv.clipPath(og,True)
    t=B([(300,860),(330,745),(450,705),(560,740),(640,860)],.5);cv.drawPath(t,P(INK,w=14));cv.drawPath(t,P(sh=lin((330,700),(560,880),['#ff9aa0','#e0506a','#8a1c3c'])));cv.drawPath(B([(455,730),(462,790),(455,860)],.5,False),P('#9a2444',.7,3,w=12));yalt(cv,390,752,36,13,-20,.75);cv.restore()
    for x,y,w,h,r in((262,770,74,-108,-12),(372,840,70,-92,-4),(520,850,78,-104,4)):tish(cv,x,y,w,h,r)
    # bosh
    bosh=B([(88,440),(112,280),(220,160),(400,98),(575,100),(725,175),(815,310),(822,450),(780,560),(640,600),(480,575),(330,610),(190,622),(112,560)],.5)
    def ich():
        dog(cv,[(180,300,40),(145,360,20),(690,215,42),(745,280,22),(330,148,26),(770,480,28)])
        for q in([(330,300),(400,322),(455,300)],[(345,272),(400,288),(440,272)]):cv.drawPath(B(q,.5,False),P('#47731f',.9,w=12))
        cv.drawPath(EL(470,560,340,60),P('#2f5a1c',.45,26));yalt(cv,470,140,130,22,-3,.55,'#ffffff',10)
    hajm(cv,bosh,*TER,22,(34,46),36,ich=ich)
    koz(cv,585,345,150,-.12,.06,[(400,150),(780,150),(770,262),(600,232),(425,206)],.13,8)
    koz(cv,248,412,98,.12,.02,[(120,280),(370,280),(350,372),(250,342),(140,338)],.13,-8)
    koz(cv,402,214,46,0,.05,None,.2)
    for x,r in((372,-20),(436,16)):cv.drawPath(EL(x,478,17,29,r),P(INK));cv.drawPath(EL(x-8,455,20,9,r),P('#dcf28c',.7,4))
    for x,y,w,h,r in((205,606,66,92,8),(305,602,86,140,4),(420,578,62,84,-3),(716,570,60,86,-8)):tish(cv,x,y,w,h,r)
    # qalqon
    cv.save();cv.translate(735,775);cv.rotate(13)
    q=B([(-205,-245,1),(-60,-262),(0,-292,1),(60,-262),(205,-245,1),(212,-40),(150,160),(0,300,1),(-150,160),(-212,-40)],.5)
    tishlam=B([(-300,-300,1),(-96,-300,1),(-120,-236,1),(-66,-214,1),(-112,-170,1),(-60,-118,1),(-124,-92,1),(-104,-22,1),(-176,-30,1),(-190,44,1),(-300,40,1)],.0)
    qq=skia.Op(q,tishlam,skia.kDifference_PathOp)
    def ichq():
        s=skia.Path(q);m=skia.Matrix();m.setScale(.78,.79);s.transform(m);cv.drawPath(s,P(INK,w=16));cv.drawPath(s,P(sh=lin((-150,-200),(120,240),['#4f9bff','#1d4fc0','#0a1c60'])));cv.save();cv.clipPath(s,True);cv.drawPath(tesk(siljit(s,-20,-26)),P('#06103c',.7,16));quyosh(cv,18,20,128);cv.restore()
        for x,y in((178,-205),(186,-40),(130,140),(0,262),(-130,140)):cv.drawCircle(x,y,13,P(INK));cv.drawCircle(x-2,y-2,9,P('#fff2a8'))
        cv.drawPath(B([(60,-262),(120,40),(100,90)],0,False),P('#ffffff',.0,w=2));cv.save();cv.rotate(24);cv.drawRect(skia.Rect(40,-420,86,420),P('#ffffff',.28,3));cv.drawRect(skia.Rect(100,-420,114,420),P('#ffffff',.28,3));cv.restore()
    hajm(cv,qq,'#fff0a0','#ffb822','#a8560c',22,(16,20),14,ich=ichq);cv.restore()
    for x,y,r,s in((520,640,30,18),(478,690,70,12),(560,560,10,11),(505,590,120,9)):
        cv.save();cv.translate(x,y);cv.rotate(r);k=B([(-s,-s*.7,1),(s*.8,-s,1),(s,s*.6,1),(-s*.5,s,1)],0);cv.drawPath(k,P(INK,w=11));cv.drawPath(k,P('#ffc83a'));cv.restore()
    # panjalar
    for pts,w,t in(([(1060,640),(1000,560),(915,566),(868,628)],62,24),([(1080,730),(1020,664),(945,672),(898,730)],60,24),([(1080,830),(1035,770),(975,778),(930,826)],54,26)):barmoq(cv,pts,w,t)
    for pts,w,t in(([(420,1090),(440,965),(530,905),(602,900)],64,-72),([(500,1110),(530,1012),(610,975),(676,978)],60,-76)):barmoq(cv,pts,w,t)

def b(cv):      # maxluq og'zining ichidan: qarshida yolg'iz sarkarda
    from uslub import ch,JAV
    cv.drawRect(skia.Rect(0,0,N,N),P(sh=lin((0,200),(0,860),['#ff5a1e','#ffb02a','#fff0a0'])));fon(cv,512,560,'#fff3b0','#ff7a1c','#ffc23c','#f04a1a',12,.13)
    for x,h,w in((190,250,150),(330,330,130),(700,300,150),(850,240,140)):cv.drawPath(B([(x-w,760,1),(x-w*.3,760-h*.6),(x,760-h,1),(x+w*.4,760-h*.5),(x+w,760,1)],.4),P('#c8421c',.45))
    cv.drawPath(B([(-20,740,1),(300,716),(700,716),(1050,740,1),(1050,1050,1),(-20,1050,1)],.4),P(sh=lin((0,710),(0,900),['#8a3a1c','#3a1218'])));cv.drawPath(EL(512,772,170,26),P('#1c0810',.6,10))
    cv.save();cv.translate(512,560);cv.drawPath(EL(0,0,250,250),P('#fffbe0',.75,50));cv.restore()
    cv.save();cv.translate(726,560);cv.rotate(-62);cv.translate(-30,0);cv.scale(1.15,1.9);JAV(cv);cv.restore()
    ch(cv,512,800,.66,'sarkarda',dict(al=(-150,40),ar=(160,60),lean=0),yell=True,shw_=False)
    # og'iz
    og=B([(512,150),(760,185),(905,330),(930,520),(890,720),(730,870),(512,900),(294,870),(134,720),(94,520),(119,330),(264,185)],.5)
    t=tesk(og);cv.save();cv.clipPath(t,True);cv.drawRect(skia.Rect(0,0,N,N),P(sh=rad(512,520,720,['#ff5a50','#c01c30','#4a0618','#1a0208'],[.55,.68,.86,1])))
    for k,(s,al) in enumerate(((1.12,.5),(1.27,.55),(1.43,.6))):
        m=skia.Matrix();m.setTranslate(-512,-525);m.postScale(s,s);m.postTranslate(512,525);q=skia.Path(og);q.transform(m);cv.drawPath(q,P('#4a0414',al,7,w=26));q.offset(0,14);cv.drawPath(q,P('#ff8a7a',al*.7,6,w=9))
    cv.restore();cv.save();cv.clipPath(og,True);cv.drawPath(t,P('#5a0a10',.8,34));cv.restore()
    til=B([(180,1060),(230,900),(400,838),(512,872),(624,838),(794,900),(850,1060)],.5);hajm(cv,til,'#ff9aa4','#e24a68','#7a1236',20,(20,20),30);cv.drawPath(B([(512,880),(505,960),(512,1040)],.5,False),P('#8a1a3c',.8,4,w=16));yalt(cv,360,890,70,16,-16,.8);yalt(cv,690,892,44,11,16,.6)
    for x,y,w,h,r in((250,196,120,170,14),(385,158,116,210,5),(512,146,96,130,0),(640,158,116,215,-5),(775,196,120,165,-14)):tish(cv,x,y-14,w,h,r)
    for x,y,w,h,r in((150,330,92,120,42),(874,330,92,120,-42),(160,742,104,-150,-34),(262,850,112,-190,-14),(864,742,104,-150,34),(762,850,112,-190,14)):tish(cv,x,y,w,h,r)
    for y0,L in((0,[(225,206,100,-34),(377,150,84,-12),(512,130,70,0),(647,150,84,12),(799,206,100,34)]),(1,[(112,356,70,-62),(912,356,70,62),(118,764,84,-125),(248,874,86,-160),(906,764,84,125),(776,874,86,160)])):
        for x,y,w,q in L:
            cv.save();cv.translate(x,y);cv.rotate(q);m=B([(-w,-70),(-w*.95,8),(-w*.45,34),(0,14),(w*.45,34),(w*.95,8),(w,-70)],.5);cv.drawPath(m,P(INK,w=14));cv.drawPath(m,P(sh=lin((0,-60),(0,34),['#7a0c20','#d83048','#ff8a90'])));yalt(cv,-w*.4,2,w*.2,7,8,.7,bl=2);cv.restore()
    for x0,y0,x1,y1 in((330,300,322,470),(700,300,712,440)):cv.drawPath(B([(x0,y0),((x0+x1)/2-5,(y0+y1)/2),(x1,y1)],.5,False),P('#e8ffd0',.75,1,w=7));cv.drawPath(EL(x1,y1,11,17),P('#e8ffd0',.9))
    cv.drawRect(skia.Rect(0,0,N,N),P(sh=rad(512,540,760,[('#000000',0),('#000000',0),('#120006',.75)],[0,.72,1])))

def sark(cv,x,y):
    from uslub import ch,JAV
    cv.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.80,.10,.0,0,.03, .10,.52,.0,0,.0, .05,.06,.30,0,.0, 0,0,0,1,0])))
    cv.save();cv.translate(x+2,y-236);cv.rotate(-14);cv.translate(-14,0);cv.scale(1.05,1.9);JAV(cv);cv.restore()
    ch(cv,x,y,.43,'sarkarda',dict(al=(-150,40),ar=(160,60),lean=0),yell=True,shw_=False);cv.restore()
def c(cv):      # ulkan ko'z, qorachig'ida sarkarda
    cv.drawRect(skia.Rect(0,0,N,N),P(sh=lin((0,0),(N,N),['#a8d84a','#5f9a2c','#1f4a22'])))
    g=np.random.default_rng(5)
    for j in range(13):           # tangachali teri
        for i in range(12):
            x=i*98-30+(j%2)*49;y=j*86-20;d=math.hypot((x-512)/1.25,y-512)
            if d<330:continue
            q=B([(x-52,y-30),(x,y-50),(x+52,y-30),(x+34,y+34),(x,y+56,1),(x-34,y+34)],.5);u=.35+.65*(1-(x+y)/2100);cv.drawPath(q,P('#16331c',.95,w=11));cv.drawPath(q,P(sh=lin((x-40,y-50),(x+30,y+56),['#cdee70' if u>.65 else '#94c446','#6ca534' if u>.5 else '#3f7a2a','#28562a'])));yalt(cv,x-15,y-26,14,6,-20,.45,bl=3)
    k=B([(-10,560,1),(150,330),(400,190),(660,200),(890,350),(1034,500,1),(880,720),(640,846),(380,836),(140,720)],.5)
    cv.drawPath(k,P('#0e2412',.85,40,w=90));cv.drawPath(k,P(INK,w=74));cv.drawPath(siljit(k,0,-4),P('#b9e05a',w=30));cv.drawPath(k,P(INK,w=20))
    cv.drawPath(k,P(sh=rad(480,470,560,['#fff8c8','#ffe08a','#e09a3a','#7a2c18'],[0,.5,.8,1])));cv.save();cv.clipPath(k,True)
    for i in range(26):
        q=g.uniform(0,6.28);r0=g.uniform(500,640);p=[(512+math.cos(q+u*g.uniform(-.1,.1))*(r0-u*220)*1.1,515+math.sin(q+u*.1)*(r0-u*220)*.75) for u in(0,.35,.7,1)];cv.drawPath(B(p,.5,False),P('#c8281c',.75,1,w=g.uniform(4,9)))
    X,Y,R=512,520,318;cv.drawCircle(X,Y,R+10,P(INK,1,3));cv.drawCircle(X,Y,R,P(sh=rad(X,Y+50,R*1.05,['#fff27a','#ffc01e','#ff6a10','#a81c08'],[0,.42,.75,1])))
    for i in range(90):
        q=i*2*math.pi/90+g.normal(0,.02);a0=g.uniform(130,190);b0=g.uniform(240,308);cv.drawLine(X+a0*math.cos(q),Y+a0*math.sin(q),X+b0*math.cos(q),Y+b0*math.sin(q),P('#fff6a0' if i%2 else '#8a1c06',.6,1.5,w=g.uniform(4,10)))
    # qorachiq
    qr=B([(X,Y-306,1),(X+134,Y-160),(X+176,Y+20),(X+124,Y+185),(X,Y+306,1),(X-124,Y+185),(X-176,Y+20),(X-134,Y-160)],.5);cv.drawPath(qr,P('#ffef9a',.9,16,w=26));cv.drawPath(qr,P(INK))
    cv.save();cv.clipPath(qr,True);cv.drawRect(skia.Rect(0,0,N,N),P(sh=rad(X,Y+90,240,['#fff0a0','#ff9a1c','#b8280c','#1a0508'],[0,.35,.7,1])));cv.drawRect(skia.Rect(0,Y+182,N,N),P('#14060a'));cv.save();cv.translate(X-4,Y+190);cv.scale(1.12,1.36);cv.restore();sark(cv,X,Y+196);cv.restore()
    cv.drawPath(tesk(siljit(k,0,56)),P('#2a0a08',.7,30));cv.restore()
    yalt(cv,322,372,60,40,-38,1,bl=2);yalt(cv,680,690,26,18,-32,.85,bl=2)
    q=B([(-20,560,1),(150,330),(400,190),(660,200),(890,350),(1044,500,1),(1044,300,1),(880,150),(640,40),(390,30),(140,150),(-20,330,1)],.5)
    cv.drawRect(skia.Rect(0,0,N,N),P(sh=rad(512,520,760,[('#000000',0),('#000000',0),('#04140a',.8)],[0,.68,1])))

def d(cv):      # nayza tig'ida maxluq aksi
    fon(cv,512,500,'#ffd24a','#d81e1e','#ff7a1e','#8a0c1c',12,.05)
    cv.save();cv.translate(498,520);cv.rotate(34);cv.scale(1.09,1.09)
    # dasta
    hajm(cv,B([(-44,300,1),(44,300,1),(44,1000,1),(-44,1000,1)],0),'#d88a4a','#8a4a22','#3a1a10',22,(16,0),12)
    for y in range(470,900,52):cv.drawPath(B([(-46,y+18),(0,y+4),(46,y-16)],.4,False),P(INK,w=15));cv.drawPath(B([(-40,y+14),(0,y+1),(40,y-15)],.4,False),P('#f2c04a',w=6))
    # popuk
    for sg in(-1,1):
        for i,(x,y) in enumerate(((215,560),(165,640),(100,690))):hajm(cv,B([(sg*40,400,1),(sg*x*.85,440),(sg*x,y,1),(sg*x*.5,520),(sg*20,440,1)],.5),'#ff7a5a','#d8201c','#6a0814',16,(10,14),10)
    tig=B([(0,-560,1),(120,-360),(232,-110),(222,60),(120,200),(62,300,1),(-62,300,1),(-120,200),(-222,60),(-232,-110),(-120,-360)],.5)
    def ich():
        cv.save();m=skia.Path(tig);t=skia.Matrix();t.setTranslate(0,60);t.postScale(.80,.84);t.postTranslate(0,-60);m.transform(t);cv.drawPath(m,P('#1a2238',w=12));cv.clipPath(m,True)
        cv.drawRect(skia.Rect(-400,-700,400,400),P(sh=lin((-200,-400),(200,300),['#2c4a7c','#142444','#080c1e'])))
        cv.rotate(-34);cv.translate(-6,-34);cv.scale(.76,.76)
        # aks: maxluq yuzi
        shox(cv,(-112,-190),(-190,-345),34,-22);shox(cv,(128,-176),(218,-320),34,22)
        hajm(cv,B([(-250,-20),(-215,-140),(-90,-215),(80,-215),(215,-135),(255,-10),(225,130),(110,230),(-60,245),(-205,150)],.5),*TER,16,(20,28),22)
        og=B([(-170,62),(-60,40),(60,38),(190,50),(160,160),(40,214),(-90,200)],.5);cv.drawPath(og,P(INK,w=14));cv.drawPath(og,P(sh=rad(0,180,170,['#d8342c','#7c1220','#2a0410'])))
        for x,w,h in((-120,44,66),(-55,40,50),(20,44,56),(92,42,64),(150,34,46)):tish(cv,x,50 if x>-100 else 58,w,h)
        for x,w,h in((-80,40,-56),(0,42,-48),(80,40,-60)):tish(cv,x,204-abs(x)*.12,w,h)
        koz(cv,-104,-52,64,.22,.1,[(-200,-150),(-30,-150),(-24,-50),(-104,-98),(-190,-112)],.15,-6);koz(cv,96,-58,74,-.2,.1,[(10,-160),(200,-160),(190,-118),(96,-104),(12,-44)],.15,6)
        for x in(-20,14):cv.drawPath(EL(x,10,7,12,x),P(INK))
        cv.restore()
        for x,w,al in((-150,44,.42),(-84,14,.42),(120,60,.16)):cv.save();cv.rotate(-14);cv.drawRect(skia.Rect(x,-800,x+w,600),P('#ffffff',al,2));cv.restore()
    hajm(cv,tig,'#ffffff','#a9bdd4','#46587a',26,(20,16),14,'#ffd890',ich)
    # oltin bo'g'in
    hajm(cv,B([(-92,250,1),(92,250,1),(76,346),(92,440,1),(-92,440,1),(-76,346)],.4),'#fff0a0','#ffb822','#a8560c',22,(20,8),12);quyosh(cv,0,345,58,w=9)
    cv.restore()
    for x,y,s in((742,128,64),(300,250,30),(842,420,24)):
        p=skia.Path()
        for i in range(8):q=i*math.pi/4;R=s if i%2==0 else s*.17;(p.moveTo if i==0 else p.lineTo)(x+R*math.sin(q),y-R*math.cos(q))
        p.close();cv.drawPath(p,P('#fff4c0',.8,14));cv.drawPath(p,P('#ffffff'))
if __name__=='__main__':
    for n in(sys.argv[2:] or list('abcd')):
        sf=skia.Surface(N,N);globals()[n](sf.getCanvas());sf.makeImageSnapshot().save(f'{sys.argv[1]}/ikon_{n}.png',skia.kPNG)
