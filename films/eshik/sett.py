"""Bo'yoqli fon: kontursiz, mo'yqalam izlari bilan. Dunyo 2400x1200, 2 barobar o'lchamda chiziladi."""
from ink import *; import os
G=np.random.default_rng(5); K=2
def lin(a,b,c0,c1,al=1.): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(*a),skia.Point(*b)],[C(c0,al),C(c1,al)]))
def dabs(cv,path,cols,n,size,ang=0,al=.3,asp=.25,spread=.3):
    b=path.getBounds(); cv.save(); cv.clipPath(path,skia.ClipOp.kIntersect,True)
    for _ in range(n):
        x,y=G.uniform(b.left(),b.right()),G.uniform(b.top(),b.bottom()); s=G.uniform(*size); a=ang+G.normal()*spread; c=np.array(cols[G.integers(len(cols))])+G.normal(size=3)*6
        d=np.array([math.cos(a),math.sin(a)])*s; m=np.array([-d[1],d[0]])*G.normal()*.25
        cv.drawPath(line([(x-d[0],y-d[1]),(x+m[0],y+m[1]),(x+d[0],y+d[1])]),paint(np.clip(c,0,255),al*G.uniform(.4,1),w=s*asp*2))
    cv.restore()
R=lambda x0,y0,x1,y1: poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
DX0,DX1,DY0,DY1=1225,1535,262,888
WX0,WX1,WY0,WY1=1730,2030,410,690
def leaf(cv,c,s,a,col,vein=True):
    q=[(0,-1),(.35,-.55),(.95,-.6),(.65,-.05),(.9,.45),(.35,.45),(0,1),(-.35,.45),(-.9,.45),(-.65,-.05),(-.95,-.6),(-.35,-.55)]
    k,z=math.cos(a),math.sin(a); P=np.array(q)*s; P=np.c_[P[:,0]*k-P[:,1]*z,P[:,0]*z+P[:,1]*k]+c; cv.drawPath(blob(P,3),paint(col))
    if vein: cv.drawPath(poly([c+np.array([z,-k])*s*.8,c-np.array([z,-k])*s*.8],False),paint(np.clip(np.array(col)*1.25+12,0,255),.6,w=s*.09))
def background():
    S=skia.Surface(2400*K,1200*K); cv=S.getCanvas(); cv.scale(K,K)
    sky=R(0,0,2400,760); cv.drawPath(sky,lin((0,0),(0,560),hx('6f86b8'),hx('ffc98a'))); 
    for i in range(12):
        y=i*46; k=min(1,y/380); a=np.array(hx('7d90bd'))*(1-k)+np.array(hx('ffd79a'))*k; b=np.array(hx('c9a2b4'))*(1-k)+np.array(hx('f9b48c'))*k
        dabs(cv,R(-60,y-50,960,y+90),[a,b,(a+b)/2],46,(30,95),0,.17,spread=.12)
    for x,y,s in((180,190,1.),(560,120,.8),(420,330,.6)):
        for _ in range(46): 
            u=G.normal()*70*s; cv.drawPath(circ((x+u,y+G.normal()*13*s-abs(70*s-abs(u))*.18),G.uniform(12,34)*s,G.uniform(8,20)*s),paint([hx('ffdcae'),hx('f3b5a0'),hx('c99fb5')][G.integers(3)],.3,blur=4))
    cv.drawPath(circ((300,520),52),paint((255,244,205),.95,blur=5)); cv.drawPath(circ((300,520),190),paint((255,214,130),.35,blur=60))
    for base,col,am in((600,hx('b48fae'),95),(655,hx('94749c'),70)):
        xs=np.arange(-20,960,34); P=[(x,base-am*abs(math.sin(x*.0071+base))-G.uniform(0,26)) for x in xs]; m=poly(P+[(960,800),(-20,800)]); cv.drawPath(m,paint(col)); dabs(cv,m,[np.array(col)+18,np.array(col)-14,hx('e2a99a')],200,(14,50),-.8,.28)
    # uzoq qishloq
    for x,w,h in((60,130,74),(210,96,58),(330,150,92),(520,120,66),(660,170,86)):
        y=776; q=R(x,y-h,x+w,y); cv.drawPath(q,paint(hx('d79a72'))); dabs(cv,q,[hx('f2bb85'),hx('b9776a')],60,(10,30),0,.35); cv.drawPath(R(x-6,y-h-7,x+w+6,y-h+2),paint(hx('8a5560'))); 
        for k in range(int(w//50)): cv.drawPath(R(x+18+k*46,y-h+22,x+34+k*46,y-h+44),paint(hx('ffd77a') if G.random()<.5 else hx('6b4458')))
    for x,h in((30,300),(188,350),(470,330),(505,280),(640,370),(770,300)):   # teraklar
        q=blob([(x,784-h),(x+17,790-h*.7),(x+23,790-h*.3),(x+8,790),(x-8,790),(x-23,790-h*.3),(x-17,790-h*.7)]); cv.drawPath(q,paint(hx('566b4e'))); dabs(cv,q,[hx('8d9a52'),hx('d2b45c'),hx('3f5650')],150,(6,16),-1.4,.55)
    # yer
    g=poly([(0,770),(900,770),(900,860),(2400,860),(2400,1200),(0,1200)]); cv.drawPath(g,lin((0,770),(0,1200),hx('dca070'),hx('8b5a5c'))); dabs(cv,g,[hx('f0bd84'),hx('c08362'),hx('a06a60')],900,(20,110),0,.25,asp=.12,spread=.08)
    p=blob([(330,776),(420,776),(760,880),(1230,900),(1560,900),(1500,1010),(900,1010),(300,960),(200,860)]); cv.drawPath(p,paint(hx('e8b684'),.8,blur=8))
    for _ in range(150):
        x=G.uniform(0,2400); y=G.uniform(935,1195); s=(y-800)/230; cv.drawPath(circ((x,y),G.uniform(4,13)*s,G.uniform(2,6)*s),paint([hx('b98066'),hx('f3cb98'),hx('97666a')][G.integers(3)],.75)); cv.drawPath(circ((x+3,y+4*s),9*s,2.5*s),paint((90,50,80),.18,blur=2))
    for _ in range(150):
        x=G.uniform(0,820); y=G.uniform(790,1190); s=(y-740)/260
        for k in range(6): cv.drawPath(line([(x,y),(x+G.normal()*5*s,y-14*s),(x+G.normal()*14*s,y-G.uniform(18,34)*s)]),paint([hx('8a8c4c'),hx('c2a552'),hx('5c6b4a')][G.integers(3)],.85,w=2.2*s))
    # devor
    w=poly([(820,96),(2400,60),(2400,880),(820,880)]); cv.drawPath(w,lin((820,0),(2400,300),hx('fbd193'),hx('cf8f68')))
    dabs(cv,w,[hx('ffe2ab'),hx('eab27a'),hx('d99a6c'),hx('f5c88c')],1500,(26,120),.35,.2,asp=.22,spread=.9)
    def bricks(c,rx,ry):
        q=blob([(c[0]+rx*G.uniform(.75,1.15)*math.cos(a),c[1]+ry*G.uniform(.75,1.15)*math.sin(a)) for a in np.linspace(0,6.28,13)[:-1]],4); cv.drawPath(q,paint(hx('8f5650'))); cv.save(); cv.clipPath(q,skia.ClipOp.kIntersect,True)
        for j,y in enumerate(np.arange(c[1]-ry*1.2,c[1]+ry*1.2,17)):
            for x in np.arange(c[0]-rx*1.3+(j%2)*21,c[0]+rx*1.3,43): cv.drawPath(blob([(x+2,y+2),(x+39,y+1),(x+40,y+14),(x+1,y+14)],3),paint(np.array(hx('c9795a'))+G.normal(size=3)*10))
        cv.restore(); z=skia.Path(q); z.offset(-3,-4); cv.save(); cv.clipPath(z,skia.ClipOp.kDifference,True); cv.clipPath(q,skia.ClipOp.kIntersect,True); cv.drawPaint(paint((255,232,180),.6)); cv.restore()
    bricks((960,300),62,40); bricks((1650,800),64,46); bricks((2230,420),70,52); bricks((880,790),44,62)
    for P in([(1100,230),(1118,300),(1096,360),(1120,410)],[(1620,300),(1604,370),(1632,420)],[(2130,700),(2150,760),(2136,830)]): cv.drawPath(line(P),paint(hx('9a6256'),.7,w=2.4))
    cv.drawPath(poly([(812,836),(2400,836),(2400,884),(806,890)]),paint(hx('a86e62'))); dabs(cv,poly([(812,836),(2400,836),(2400,884),(806,890)]),[hx('c98d72'),hx('85545c')],160,(16,50),0,.4)
    cv.drawPath(poly([(800,70),(2400,30),(2400,92),(800,124)]),paint(hx('7d4c50'))); 
    for x in np.arange(812,2400,58): cv.drawPath(R(x,98-(x-800)*.021,x+30,146-(x-800)*.021),paint(hx('5d3743'))); cv.drawPath(R(x,98-(x-800)*.021,x+7,144-(x-800)*.021),paint(hx('c98a62')))
    # eshik romi
    f=poly([(DX0-46,DY0-58),(DX1+46,DY0-58),(DX1+40,890),(DX0-40,890)]); cv.drawPath(f,paint(hx('2f6277'))); dabs(cv,f,[hx('4f8a94'),hx('244c66'),hx('7db0a6')],380,(16,60),1.57,.4,spread=.1)
    for x in(DX0-24,DX1+22):
        for y in np.arange(DY0-24,860,54): cv.drawPath(blob([(x,y-19),(x+12,y),(x,y+19),(x-12,y)],4),paint(hx('8fc0b0'),.85)); cv.drawPath(circ((x,y),4.5),paint(hx('224658')))
    for x in np.arange(DX0,DX1+10,44): cv.drawPath(circ((x,DY0-31),13),paint(hx('8fc0b0'),.85)); cv.drawPath(circ((x,DY0-31),6),paint(hx('e8b650')))
    cv.drawPath(poly([(DX0-60,DY0-72),(DX1+60,DY0-72),(DX1+48,DY0-54),(DX0-48,DY0-54)]),paint(hx('244c66')))
    # ostona
    cv.drawPath(poly([(DX0-70,886),(DX1+70,886),(DX1+92,922),(DX0-92,922)]),paint(hx('e6c39c'))); dabs(cv,poly([(DX0-70,886),(DX1+70,886),(DX1+92,922),(DX0-92,922)]),[hx('fbe0b4'),hx('c99a82')],90,(16,60),0,.5); cv.drawPath(poly([(DX0-92,922),(DX1+92,922),(DX1+88,944),(DX0-88,944)]),paint(hx('9a6b6c')))
    # deraza romi, tokcha, gullar
    cv.drawPath(R(WX0-26,WY0-26,WX1+26,WY1+22),paint(hx('2f6277'))); dabs(cv,R(WX0-26,WY0-26,WX1+26,WY1+22),[hx('4f8a94'),hx('7db0a6')],110,(14,50),0,.4)
    cv.drawPath(R(WX0,WY0,WX1,WY1),paint((0,0,0),0,mode=skia.BlendMode.kSrc))
    cv.drawPath(poly([(WX0-44,WY1+20),(WX1+44,WY1+20),(WX1+36,WY1+44),(WX0-36,WY1+44)]),paint(hx('8a5a58')))
    for s,x in((-1,WX0-28),(1,WX1+28)):
        q=poly([(x,WY0-24),(x+s*84,WY0-40),(x+s*84,WY1+42),(x,WY1+20)]); cv.drawPath(q,paint(hx('3f7a86'))); dabs(cv,q,[hx('64a09c'),hx('2c5b70')],80,(14,44),0,.45,spread=.05)
        for y in np.arange(WY0,WY1+10,22): cv.drawPath(poly([(x+s*12,y),(x+s*72,y-8)],False),paint(hx('244c66'),.8,w=5))
    for x in(WX0+10,WX1-20,WX1+160):
        gy=WY1+20 if x<WX1 else 890; cv.drawPath(poly([(x-34,gy-52),(x+34,gy-52),(x+24,gy),(x-24,gy)]),lin((x-34,0),(x+34,0),hx('e08a5a'),hx('a0504c'))); cv.drawPath(R(x-39,gy-62,x+39,gy-46),paint(hx('c86c4c')))
        for _ in range(38): leaf(cv,np.array([x+G.normal()*32,gy-84+G.normal()*20]),G.uniform(9,16),G.uniform(0,6),[hx('4f7a4a'),hx('7d9a50'),hx('355c4c')][G.integers(3)],False)
        for _ in range(15):
            c=np.array([x+G.normal()*32,gy-98+G.normal()*18])
            for a in np.linspace(0,6.28,6)[:-1]: cv.drawPath(circ(c+5*np.array([math.cos(a),math.sin(a)]),4.6),paint(hx('e4503c')))
            cv.drawPath(circ(c,2.8),paint(hx('ffd76a')))
    # o'rindiq
    cv.drawPath(R(890,800,1090,818),paint(hx('9a5f48'))) if 0 else None
    # tok soyasi va tok
    V=[]; 
    for x in np.arange(790,2420,10): V.append((x+G.normal()*8,118+38*math.sin(x*.013)+26*math.sin(x*.041)+G.normal()*24))
    for x,L in((1140,330),(1600,300),(2110,250),(850,420)):
        for u in np.linspace(0,1,34): V.append((x+math.sin(u*7+x)*16+G.normal()*15,130+u*L))
    for x,y in V: 
        c=np.array([x+58,y+72]); a=G.uniform(0,6.28); s=G.uniform(17,30); P=np.array([(math.cos(q)*s*G.uniform(.6,1.1),math.sin(q)*s*G.uniform(.6,1.1)) for q in np.linspace(0,6.28,8)[:-1]])+c; cv.drawPath(blob(P,4),paint((120,66,110),.16,blur=4))
    cv.drawPath(line([(780,150),(1100,112),(1500,140),(1900,100),(2420,120)]),paint(hx('5a3a3c'),w=13)); 
    order=sorted(V,key=lambda q:G.random())
    for i,(x,y) in enumerate(order):
        t=i/len(order); col=[(hx('3d5c48'),hx('48684a')),(hx('63824c'),hx('7d9550')),(hx('a5ad55'),hx('d9b855'))][min(2,int(t*3))][G.integers(2)]
        if G.random()<.07: col=hx('d9793f')
        leaf(cv,np.array([x,y]),G.uniform(17,31),G.normal()*.9+3.14,col)
    for x,y in((1010,196),(1460,176),(1690,206),(2080,190),(2300,200)):
        for r in range(6):
            for q in range(6-r): 
                c=(x+(q-(5-r)/2)*15+G.normal()*2,y+r*14); cv.drawPath(circ(c,9.5),paint([hx('5b3567'),hx('74427a'),hx('46305e')][G.integers(3)])); cv.drawPath(circ((c[0]-3,c[1]-3),2.8),paint((230,190,230),.7))
    # quyosh nuri
    for x,wd in((500,120),(760,70),(980,170)): cv.drawPath(poly([(x-420,330),(x-400+wd*.4,330),(x+wd*2.2+420,1000),(x+300,1000)]),paint((255,226,150),.10,blur=22,mode=SCR))
    return S.makeImageSnapshot()
def foreground():
    S=skia.Surface(2400,1200); cv=S.getCanvas()
    for _ in range(120):
        x=G.uniform(-20,420); y=G.uniform(-30,60)+max(0,(260-x))*.55*G.random(); leaf(cv,np.array([x,y]),G.uniform(34,62),G.uniform(0,6.28),[hx('2c3a40'),hx('3a4a44'),hx('4d5a48')][G.integers(3)],False)
    for _ in range(80):
        x=G.uniform(2080,2420); y=1200-G.uniform(0,1)**2*(x-2060)*.5; cv.drawPath(line([(x,1210),(x+G.normal()*12,y-40),(x+G.normal()*44,y-120)]),paint([hx('3a3440'),hx('54503f')][G.integers(2)],w=9))
    im=S.makeImageSnapshot(); S=skia.Surface(2400,1200); S.getCanvas().drawImage(im,0,0,skia.SamplingOptions(),skia.Paint(ImageFilter=skia.ImageFilters.Blur(9,9))); return S.makeImageSnapshot()
DW,DH=DX1-DX0,DY1-DY0
def doorleaf():
    S=skia.Surface(DW*K,DH*K); cv=S.getCanvas(); cv.scale(K,K); q=R(0,0,DW,DH); cv.drawPath(q,paint(hx('3b7f8f'))); dabs(cv,q,[hx('5fa3a4'),hx('2b6179'),hx('8cc0b0')],420,(18,90),1.57,.35,asp=.12,spread=.05)
    for y0,y1 in((26,190),(214,430),(454,600)):
        for x0,x1 in((24,146),(164,286)):
            cv.drawPath(R(x0,y0,x1,y1),paint(hx('234f66'))); cv.drawPath(R(x0+7,y0+7,x1,y1),paint(hx('4a919b'))); m=np.array([(x0+x1)/2+3,(y0+y1)/2+3]); a,b=(x1-x0)/2-16,(y1-y0)/2-16
            for k in(1.,.62): cv.drawPath(blob([m+[0,-b*k],m+[a*k,0],m+[0,b*k],m+[-a*k,0]],3) if k<1 else poly([m+[0,-b],m+[a,0],m+[0,b],m+[-a,0]]),paint(hx('8fc0b0') if k==1 else hx('2b6179'),.9))
            for z in np.linspace(0,6.28,9)[:-1]: cv.drawPath(circ(m+17*np.array([math.cos(z),math.sin(z)]),6.5),paint(hx('e8b650')))
            cv.drawPath(circ(m,8),paint(hx('c8452f')))
    cv.drawPath(R(151,0,159,DH),paint(hx('1f4358'))); cv.drawPath(circ((262,338),17),paint(hx('5b3a30'))); cv.drawPath(circ((262,352),15),paint(hx('e8b650'),w=6)); return S.makeImageSnapshot()
def interior():
    S=skia.Surface(DW*K,DH*K); cv=S.getCanvas(); cv.scale(K,K); cv.drawPath(R(0,0,DW,DH),lin((0,0),(0,DH),hx('5a3240'),hx('7a4440'))); dabs(cv,R(0,0,DW,DH),[hx('8a5048'),hx('4a2a40')],260,(20,80),.5,.3)
    cv.drawPath(circ((200,120),190),paint((255,176,84),.55,blur=60)); cv.drawPath(line([(200,0),(200,70)]),paint(INK,w=3)); cv.drawPath(poly([(168,112),(182,72),(218,72),(232,112)]),paint(hx('c8452f'))); cv.drawPath(circ((200,116),14),paint((255,240,190),blur=3))
    cv.drawPath(poly([(0,500),(DW,500),(DW,DH),(0,DH)]),paint(hx('4a2834'))); dabs(cv,poly([(0,500),(DW,500),(DW,DH),(0,DH)]),[hx('a03a3c'),hx('6a3040'),hx('c98a4c')],120,(20,60),0,.4)
    cv.drawPath(R(26,150,126,290),paint(hx('d79a4c'))); cv.drawPath(R(37,161,115,279),paint(hx('ead9b0'))); 
    cv.drawPath(circ((76,196),13),paint(hx('a4785a'))); cv.drawPath(circ((76,187),14,8),paint(hx('7a4a3a'))); cv.drawPath(limb([(76,210),(76,245)],[13,11]),paint(hx('6a7a5a'))); cv.drawPath(limb([(70,216),(52,190)],[5,5]),paint(hx('6a7a5a'))); cv.drawPath(limb([(82,216),(100,190)],[5,5]),paint(hx('6a7a5a'))); cv.drawPath(circ((102,178),11),paint(hx('8a5a48'))); cv.drawPath(limb([(71,245),(66,274)],[5,5]),paint(hx('4a3a40'))); cv.drawPath(limb([(82,245),(88,274)],[5,5]),paint(hx('4a3a40')))
    cv.drawPath(R(14,330,140,342),paint(hx('8a5038'))); cv.drawPath(poly([(60,300),(92,300),(84,322),(80,330),(72,330),(68,322)]),paint(hx('f0c04a'))); return S.makeImageSnapshot()
def load():
    import tempfile; o=[]
    for n,f in(('bg',background),('fg',foreground),('leaf',doorleaf),('in',interior)):
        p=f'{tempfile.gettempdir()}/eshik_{n}.png'
        if not os.path.exists(p): f().save(p,skia.kPNG)
        o.append(skia.Image.open(p).makeRasterImage() if hasattr(skia.Image,'makeRasterImage') else skia.Image.open(p))
    return o
if __name__=='__main__':
    import sys; s=skia.Surface(1920,960); s.getCanvas().scale(.4,.4); s.getCanvas().drawImage(background(),0,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); s.makeImageSnapshot().save(sys.argv[1])
