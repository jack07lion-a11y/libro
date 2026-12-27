"""Xona foni: bo'yoqli gradientlar, notekis cho'tka chiziqlar, nur, qorong'i chetlar."""
from toon import *
L='#1a0f08'
def soft(cv,pts,c,a,blur):cv.drawPath(blob(pts),fillp(c,a,blur))
def room(zoom,cam,w=W,h=H,pad=1.25):
    """cam=(x,y,z): shu ko'rinish uchun aniq o'lchamda bir marta chiziladi, pad - kamera zaxirasi"""
    Wd,Hd=int(w*pad),int(h*pad);sf=skia.Surface(Wd,Hd);cv=sf.getCanvas();cv.clear(col('#1a0f08'))
    cv.translate(Wd/2,Hd/2);cv.scale(zoom,zoom);cv.translate(-cam[0],-cam[1])
    rg=np.random.default_rng(3);FL=1235;X0,X1=-700,1800
    R=lambda x,y,w,h:poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
    # devor
    cv.drawPath(R(X0,-500,2500,FL+500),fillp('#ffffff',shader=rad((430,560),1150,['#dba24c','#b57c35','#7a4c20','#452810'],[0,.35,.72,1])))
    for i in range(46):
        x,y=rg.uniform(X0,X1),rg.uniform(120,FL-60);soft(cv,ell(x,y,rg.uniform(60,190),rg.uniform(24,70),rg.uniform(-14,14)),['#f0bd66','#6b3f18'][i%2],.10,18)
    for i in range(34):   # suvoq ostidagi g'isht
        x=rg.uniform(X0,X1);y=round(rg.uniform(150,FL-160)/46)*46;cv.drawPath(blob([(x,y),(x+34,y-3),(x+70,y),(x+72,y+15),(x+68,y+30),(x+30,y+32),(x,y+29),(x-3,y+14)]),fillp('#7a4a1f',.42))
    # shift va to'sinlar
    cv.drawPath(R(X0,-500,2500,640),fillp('#ffffff',shader=lin((0,-200),(0,140),['#1c0f07','#5b3716'])))
    for x in range(-560,1800,250):
        d=(x-540)*.22;P=[(x-34,140),(x+34,140),(x+52+d,-300),(x-52+d,-300)];cv.drawPath(poly(P),fillp('#ffffff',shader=lin((x-40,0),(x+40,0),['#3d220d','#6f441c','#2c1709'])))
        rough(cv,[P[0],P[3]],9,L,x);rough(cv,[P[1],P[2]],9,L,x+1);rough(cv,[(x-8,100),(x-8+d*.4,-20)],4,L,x+2,a=.7)
    cv.drawPath(R(X0,128,2500,46),fillp('#ffffff',shader=lin((0,128),(0,176),['#7b4c20','#3f230d'])));rough(cv,[(X0,128),(X1,128)],10,L,4);rough(cv,[(X0,176),(X1,176)],11,L,5)
    soft(cv,[(X0,180),(540,180),(X1,180),(X1,250),(540,232),(X0,250)],'#2a1406',.55,16)
    # deraza (chapda)
    wx,wy,ww,wh=-38,330,236,360
    cv.drawPath(R(wx-26,wy-26,ww+52,wh+60),fillp('#ffffff',shader=lin((wx,wy),(wx+ww,wy+wh),['#7d4d20','#4a2a10'])))
    cv.drawPath(R(wx,wy,ww,wh),fillp('#ffffff',shader=lin((wx,wy),(wx,wy+wh),['#ffe9a6','#f8c765','#e39a45'])))
    soft(cv,[(wx,wy+wh-70),(wx+70,wy+wh-120),(wx+150,wy+wh-84),(wx+ww,wy+wh-130),(wx+ww,wy+wh),(wx,wy+wh)],'#a9793a',.7,3)
    for a,b in(((wx+ww/2,wy),(wx+ww/2,wy+wh)),((wx,wy+130),(wx+ww,wy+130))):rough(cv,[a,b],20,'#5e3815',9);rough(cv,[(a[0]-10,a[1]) if a[0]==b[0] else (a[0],a[1]-10),(b[0]-10,b[1]) if a[0]==b[0] else (b[0],b[1]-10)],4.5,L,10);rough(cv,[(a[0]+10,a[1]) if a[0]==b[0] else (a[0],a[1]+10),(b[0]+10,b[1]) if a[0]==b[0] else (b[0],b[1]+10)],4.5,L,11)
    for m in(0,26):rough(cv,[(wx-m,wy-m),(wx+ww+m,wy-m),(wx+ww+m,wy+wh+m*1.3),(wx-m,wy+wh+m*1.3),(wx-m,wy-m)],10,L,12+m)
    for sx,d in((wx-60,1),(wx+ww+60,-1)):   # parda
        P=[(sx-26*d,wy-52),(sx+84*d,wy-52),(sx+66*d,wy+120),(sx+30*d,wy+250),(sx+24*d,wy+410),(sx-40*d,wy+410),(sx-34*d,wy+200)]
        cv.drawPath(curve(P,True,.6),fillp('#ffffff',shader=lin((sx-40,0),(sx+80,0),['#7c2a24','#b34a34','#6a201d'])))
        rough(cv,P+[P[0]],9,L,20);
        for u in(6,34):rough(cv,[(sx+u*d,wy-30),(sx+(u-4)*d,wy+100),(sx+(u*.4-6)*d,wy+230)],5,L,21+u,True,.75)
        rough(cv,[(sx-38*d,wy+236),(sx+34*d,wy+244)],13,'#e0ab48',23)
    rough(cv,[(wx-120,wy-56),(wx+ww+120,wy-56)],13,'#2a170a',24)
    # gilam (o'rtada)
    gx,gy,gw,gh=330,290,430,560
    soft(cv,[(gx-10,gy+10),(gx+gw+26,gy+10),(gx+gw+30,gy+gh+34),(gx,gy+gh+34)],'#1c0c04',.5,14)
    cv.drawPath(R(gx,gy,gw,gh),fillp('#ffffff',shader=rad((gx+120,gy+150),620,['#b0392c','#8a2620','#561613'])))
    for m,c,wd in((24,'#1f3a4d',20),(46,'#d9a448',7),(62,'#e8d3a0',4)):rough(cv,[(gx+m,gy+m),(gx+gw-m,gy+m),(gx+gw-m,gy+gh-m),(gx+m,gy+gh-m),(gx+m,gy+m)],wd,c,30+m)
    for i in range(3):
        cx,cy=gx+gw/2,gy+130+i*150
        for r,c in((78,'#d9a448'),(62,'#1f3a4d'),(42,'#b0392c'),(24,'#e8d3a0'),(10,'#8a2620')):
            cv.drawPath(poly([(cx-r*1.35,cy),(cx-r*.6,cy-r*.45),(cx,cy-r*.92),(cx+r*.6,cy-r*.45),(cx+r*1.35,cy),(cx+r*.6,cy+r*.45),(cx,cy+r*.92),(cx-r*.6,cy+r*.45)]),fillp(c,.95))
        rough(cv,[(cx-105,cy),(cx-47,cy-35),(cx,cy-72),(cx+47,cy-35),(cx+105,cy),(cx+47,cy+35),(cx,cy+72),(cx-47,cy+35),(cx-105,cy)],4.5,L,40+i,a=.8)
    for x in np.arange(gx+8,gx+gw,19):rough(cv,[(x,gy+gh),(x+2,gy+gh+24)],5,'#d8bd86',int(x))
    for y in range(gy+30,gy+gh,7):cv.drawPath(poly([(gx+6,y),(gx+gw-6,y+1)],False),strokep(1.2,'#2a0a08',.22))
    rough(cv,[(gx,gy),(gx+gw,gy),(gx+gw,gy+gh),(gx,gy+gh),(gx,gy)],11,L,44)
    # tokcha (o'ngda)
    for ty,th_ in((300,255),(640,255)):
        tx,tw=838,250;A=[(tx,ty+th_),(tx,ty+92),(tx+26,ty+44),(tx+tw/2,ty-6),(tx+tw-26,ty+44),(tx+tw,ty+92),(tx+tw,ty+th_)]
        cv.drawPath(curve(A,True,.45),fillp('#ffffff',shader=lin((tx,ty),(tx+tw,ty+th_),['#2f1909','#6b4119'])));rough(cv,A+[A[0]],11,L,50+ty)
        rough(cv,[(tx-22,ty+th_+8),(tx+tw+22,ty+th_+8)],24,'#8a5825',52);rough(cv,[(tx-24,ty+th_-4),(tx+tw+24,ty+th_-4)],7,L,53);rough(cv,[(tx-24,ty+th_+21),(tx+tw+24,ty+th_+21)],8,L,54)
    def plate(x,y,r,c1,c2):
        cv.drawPath(blob(ell(x,y,r,r)),fillp('#e6d6b0'));cv.drawPath(blob(ell(x,y,r*.82,r*.82)),strokep(r*.16,c1))
        for a in range(0,360,60):t=math.radians(a);cv.drawPath(blob(ell(x+math.cos(t)*r*.34,y+math.sin(t)*r*.34,r*.24,r*.12,a)),fillp(c2))
        q=ell(x,y,r,r,n=20);rough(cv,list(q)+[q[0]],7,L,int(x+y))
    plate(912,452,62,'#2d5c94','#3f8f9c');plate(1018,478,46,'#a34628','#c98a35')
    def pot(x,y,s,c):
        B=[(x-42*s,y),(x-52*s,y-34*s),(x-30*s,y-72*s),(x+30*s,y-72*s),(x+52*s,y-34*s),(x+42*s,y)]
        S=[(x+44*s,y-22*s),(x+70*s,y-44*s),(x+84*s,y-70*s),(x+92*s,y-66*s),(x+80*s,y-28*s),(x+48*s,y-6*s)];cv.drawPath(blob(S),fillp(c));rough(cv,S+[S[0]],6*s,L,8,True)
        h=ell(x-58*s,y-38*s,24*s,24*s);rough(cv,list(h)+[h[0]],13*s,L,6,True);rough(cv,list(h)+[h[0]],5*s,c,7,True)
        cv.drawPath(blob(B),fillp('#ffffff',shader=lin((x-40*s,0),(x+50*s,0),['#e9dab4',c])));rough(cv,B+[B[0]],8*s,L,61,True)
        rough(cv,[(x-34*s,y-74*s),(x+34*s,y-74*s)],12*s,c,62);cv.drawPath(blob(ell(x,y-88*s,10*s,9*s)),fillp(c));q=ell(x,y-88*s,11*s,10*s);rough(cv,list(q)+[q[0]],5*s,L,64,True)
        rough(cv,[(x-34*s,y-80*s),(x+34*s,y-80*s)],5*s,L,63);rough(cv,[(x-46*s,y-30*s),(x,y-22*s),(x+46*s,y-30*s)],8*s,'#2d5c94',65,True)
    pot(930,884,.95,'#5c86a8')
    for i in range(3):
        y=886-i*22;P=[(1012,y-20),(1066,y-20),(1056,y),(1022,y)];cv.drawPath(poly(P),fillp(['#e6d6b0','#4d7f94','#e6d6b0'][i]));rough(cv,P+[P[0]],5.5,L,70+i)
    # pol
    cv.drawPath(R(X0,FL,2500,1500),fillp('#ffffff',shader=lin((0,FL),(0,1960),['#4c2d13','#7a4d22','#3a210e'],[0,.4,1])))
    cv.drawPath(R(X0,FL-44,2500,44),fillp('#3c220e'));rough(cv,[(X0,FL-44),(X1,FL-44)],9,L,80);rough(cv,[(X0,FL),(X1,FL)],13,L,81)
    vp=(540,560)
    for x in range(-1500,2700,170):
        f=lambda y:vp[0]+(x-vp[0])*(y-vp[1])/(1960-vp[1]);rough(cv,[(f(FL),FL),(f(2300),2300)],6.5,L,900+x,a=.85)
        yy=1290+((x*37)%560);k=170*(yy-vp[1])/(1960-vp[1]);rough(cv,[(f(yy),yy),(f(yy)+k,yy)],5,L,x+3000,a=.8)
        for d in(.3,.62):rough(cv,[(f(yy+60)+k*d,yy+66),(f(yy+60)+k*d+rg.uniform(30,60),yy+66)],3.5,L,x+int(d*9),a=.6)
    # poyandoz
    P=[(120,1330),(960,1330),(1120,1610),(-40,1610)];cv.drawPath(poly(P),fillp('#ffffff',shader=rad((480,1430),620,['#9c4030','#7a2a24','#471512'])))
    for t,c,wd in((.07,'#d9a448',8),(.13,'#1f3a4d',15),(.2,'#e2c98f',5)):
        q=[np.array(p)+(np.array([540,1470])-p)*t for p in P];rough(cv,q+[q[0]],wd,c,int(90+t*50))
    for i in range(5):
        cx=540+(i-2)*150;q=[(cx-52,1470),(cx,1428),(cx+52,1470),(cx,1516)];cv.drawPath(poly(q),fillp(['#d9a448','#1f3a4d'][i%2],.9));rough(cv,q+[q[0]],4,L,95+i,a=.7);cv.drawPath(blob(ell(cx,1471,15,12)),fillp('#e2c98f',.9))
    rough(cv,P+[P[0]],10,L,99)
    # chiroq nuri
    for P,a in(([(60,300),(210,340),(980,1980),(330,1980)],.17),([(110,300),(160,330),(700,1980),(480,1980)],.11)):cv.drawPath(poly(P),fillp('#ffd27a',a,7/zoom+3,skia.BlendMode.kScreen))
    cv.drawPath(blob(ell(80,520,420,420)),fillp('#ffc766',.20,120,skia.BlendMode.kScreen))
    img=to_np(sf).astype(np.float32)
    import cv2
    n=np.random.default_rng(1);g=cv2.GaussianBlur(n.normal(0,1,(Hd//2,Wd//2)).astype(np.float32),(0,0),2.2);g=cv2.resize(g/g.std(),(Wd,Hd))
    g2=cv2.resize(cv2.GaussianBlur(n.normal(0,1,(Hd//16+1,Wd//16+1)).astype(np.float32),(0,0),3),(Wd,Hd));g2/=g2.std()
    return np.clip(img*(1+.020*g+.045*g2)[...,None],0,255).astype(np.uint8)
def stand(cv,x,y,k=0,seed=0):
    """vaza kursisi (balandligi 300)"""
    P=[(x-62,y-262),(x+62,y-262),(x+40,y-60),(x+58,y),(x-58,y),(x-40,y-60)];f=lambda Q:[(a+k*(y-b)/300,b) for a,b in Q]
    cv.drawPath(blob(ell(x,y+2,110,16)),fillp('#0a0503',.5,10))
    cv.drawPath(poly(f(P)),fillp('#ffffff',shader=lin((x-60,0),(x+60,0),['#8a5524','#a96d30','#4a2a10'])));rough(cv,f(P+[P[0]]),11,INK,seed+1)
    for s_ in(-20,18):rough(cv,f([(x+s_,y-240),(x+s_*.7,y-70)]),5,L,seed+4,a=.8)
    Q=[(x-98,y-300),(x+98,y-300),(x+90,y-258),(x-90,y-258)];cv.drawPath(poly(f(Q)),fillp('#ffffff',shader=lin((x-90,0),(x+90,0),['#c98a40','#b27434','#6b4019'])));rough(cv,f(Q+[Q[0]]),11,INK,seed+2)
    rough(cv,f([(x-70,y-280),(x+20,y-279)]),4.5,L,seed+3,a=.7)
def vignette():
    y,x=np.mgrid[0:H,0:W].astype(np.float32);d=np.hypot((x-W/2)/(W*.78),(y-H*.47)/(H*.62));v=1-np.clip(d-.55,0,1)**1.3*1.05
    return np.clip(v,.18,1)[...,None]
