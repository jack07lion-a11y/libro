"""Borono joylari: dunyo 1920x1080."""
from heroes import *
VW,VH=1920,1080
def grad(cv,cs,y0=0,y1=1080,pos=None):cv.drawPath(R(-400,-400,2800,2000),fillp('#ffffff',shader=lin2((0,y0),(0,y1),cs,pos)))
def stars(cv,n=160,y1=600,sd=3):
    g=np.random.default_rng(sd)
    for i in range(n):r=g.uniform(1.5,4.5);cv.drawPath(blob(ell(g.uniform(-60,1980),g.uniform(-40,y1),r,r)),fillp('#fff6d8',g.uniform(.3,1)))
def cloud(cv,x,y,s,c='#fff0dc',sh='#e8b08c',a=1.,ink=0):
    q=union(*[blob(ell(x+u*s,y+v*s,r*s,r*s*.72)) for u,v,r in((0,0,90),(95,14,66),(-95,16,70),(38,-46,66),(-42,-38,58),(165,30,42),(-165,32,44))])
    cv.drawPath(q,fillp(sh,a));cv.save();cv.clipPath(q,True);cv.translate(-8*s,-20*s);cv.drawPath(q,fillp(c,a));cv.restore()
    if ink:cv.drawPath(q,strokep(ink,INK2))
def hills(cv,y,amp,c0,c1,sd,ink=8,step=170,sharp=False):
    g=np.random.default_rng(sd);P=[(x,y+g.uniform(-amp,amp)) for x in range(-200,2300,step)]
    p=(poly if sharp else lambda q:curve(q,True,.9))([(-300,y)]+P+[(2300,y),(2400,1500),(-400,1500)]);cv.drawPath(p,fillp('#ffffff',shader=lin2((0,y-amp),(0,y+360),[c0,c1])))
    if ink:rough(cv,[(-300,y)]+P+[(2300,y)],ink,INK2,sd,not sharp)
    return P
def ground(cv,y,c0,c1,sd=5,marks=True):
    cv.drawPath(R(-300,y,2600,900),fillp('#ffffff',shader=lin2((0,y),(0,1080),[c0,c1])));rough(cv,[(-300,y),(700,y+6),(1400,y-4),(2300,y)],11,INK2,sd,True)
    g=np.random.default_rng(sd)
    if marks:
        for i in range(46):x,yy=g.uniform(-40,1960),g.uniform(y+30,1070);w=14+(yy-y)*.12;rough(cv,[(x,yy),(x+w,yy-5),(x+2*w,yy)],4+(yy-y)*.008,mix(c1,'#000000',.3),i,True,.6)
def grass(cv,y0,y1,c,n=70,sd=1):
    g=np.random.default_rng(sd)
    for i in range(n):
        x,y=g.uniform(-40,1960),g.uniform(y0,y1);h=14+(y-y0)*.09+g.uniform(0,10)
        for d in(-1,0,1):rough(cv,[(x+d*5,y),(x+d*12,y-h)],5,c,i*3+d)
def dome(cv,x,y,w,h,c1,c2,sd):
    D=[(x-w/2,y),(x-w*.56,y-h*.36),(x-w*.36,y-h*.74),(x,y-h),(x+w*.36,y-h*.74),(x+w*.56,y-h*.36),(x+w/2,y)];p=curve(D,True,.8);cv.drawPath(p,fillp('#ffffff',shader=lin2((x-w/2,0),(x+w/2,0),[mix(c1,'#ffffff',.35),c1,c2])))
    for k in(-.5,0,.5):rough(cv,[(x+k*w*.8,y-4),(x+k*w*.7,y-h*.45),(x,y-h)],max(2.5,w*.02),c2,sd+int(k*4)+9,True,.8)
    rough(cv,D+[D[0]],max(5,w*.035),INK2,sd);rough(cv,[(x,y-h),(x,y-h*1.5)],max(4,w*.03),INK2,sd+1)
    O(cv,poly([(x,y-h*1.5),(x+w*.42,y-h*1.4),(x,y-h*1.27)]),['#c4473a',GOLD][sd%2],max(4,w*.025))
def house(cv,x,y,w,h,c,sd,roof=None,on=.5):
    p=R(x-w/2,y-h,w,h);cv.drawPath(p,fillp('#ffffff',shader=lin2((x-w/2,0),(x+w/2,0),[mix(c,'#ffffff',.3),c,mix(c,'#5a3060',.35)])));rough(cv,[(x-w/2,y),(x-w/2,y-h),(x+w/2,y-h),(x+w/2,y)],max(5,w*.035),INK2,sd)
    g=np.random.default_rng(sd);nx=max(1,int(w/62));ny=max(1,int(h/95))
    for i in range(nx):
        for j in range(ny):
            X=x-w/2+w*(i+.5)/nx;Y=y-h+h*(j+.55)/ny;ww=min(26,w/nx*.42);q=[(X-ww/2,Y+ww),(X-ww/2,Y-ww*.4),(X,Y-ww),(X+ww/2,Y-ww*.4),(X+ww/2,Y+ww)]
            cv.drawPath(poly(q),fillp('#ffd66b' if g.random()<on else '#4a3a63'));rough(cv,q+[q[0]],max(3,ww*.16),INK2,sd+i*7+j)
    if roof:dome(cv,x,y-h,w*.92,w*.82,roof,mix(roof,'#1a1040',.45),sd+50)
def tree(cv,x,y,s,c='#5f9447',sd=0):
    rough(cv,[(x,y),(x-6*s,y-90*s),(x+4*s,y-170*s)],30*s,'#4a2f1c',sd)
    q=union(*[blob(ell(x+a*s,y+b*s,r*s,r*.85*s)) for a,b,r in((0,-230,120),(-90,-180,80),(95,-190,85),(-40,-300,70),(55,-295,66))])
    cv.drawPath(q,fillp('#ffffff',shader=lin2((x-120*s,y-340*s),(x+130*s,y-90*s),[mix(c,'#ffef9a',.4),c,mix(c,'#1a2040',.4)])));cv.drawPath(q,strokep(max(6,9*s),INK2));g=np.random.default_rng(sd)
    for i in range(14):a,b=x+g.uniform(-110,110)*s,y-g.uniform(150,320)*s;rough(cv,[(a,b),(a+14*s,b-9*s),(a+28*s,b)],5*s,mix(c,'#ffffff',.35),i,True,.8)
def sea(cv,y,c0,c1,crest,sd=2,n=90,amp=1.):
    cv.drawPath(R(-300,y,2600,900),fillp('#ffffff',shader=lin2((0,y),(0,1080),[c0,c1])));rough(cv,[(-300,y),(2300,y)],7,INK2,sd);g=np.random.default_rng(sd)
    for t in np.sort(g.random(n)**1.4):
        yy=y+14+t*(1060-y);x=g.uniform(-140,1920);L_=24+t*120;rough(cv,[(x,yy),(x+L_*.5,yy-(5+t*20)*amp),(x+L_,yy),(x+L_*1.5,yy-(3+t*12)*amp),(x+L_*2,yy)],3+t*6,crest,int(t*9999),True,.75)
def spire(cv,x,y,w,h,sd,c='#2a1e30',on=True):
    g=np.random.default_rng(sd);P=[(x-w/2,y),(x-w*.40,y-h*.5),(x-w*.62,y-h*.62),(x-w*.34,y-h*.66),(x-w*.26,y-h*.86),(x-w*.4,y-h*1.0),(x-w*.12,y-h*.92),(x,y-h*1.22),(x+w*.12,y-h*.92),(x+w*.4,y-h*1.04),(x+w*.26,y-h*.84),(x+w*.34,y-h*.6),(x+w*.6,y-h*.54),(x+w*.42,y-h*.44),(x+w/2,y)]
    cv.drawPath(poly(P),fillp('#ffffff',shader=lin2((x-w/2,0),(x+w/2,0),[mix(c,'#c05a40',.3),c,mix(c,'#000000',.4)])));rough(cv,P,7,'#0d0812',sd)
    if on:
        for a,b in((0,.74),(-.12,.5),(.14,.36),(-.06,.2)):cv.drawPath(blob(ell(x+a*w,y-b*h,w*.055,w*.09)),fillp('#ffb04a'));glow(cv,x+a*w,y-b*h,w*.22,'#ff8a3a',.5)
def ufo(cv,x,y,s,rot=0,fire=0,broken=False,legs=False):
    """jirkanchlar kemasi: qisqichbaqasimon, tishli, yashil chiroqli (o'zimizniki)"""
    cv.save();cv.translate(x,y);cv.rotate(rot);cv.scale(s,s)
    if fire:
        for k,c in((1,'#e2492a'),(.7,'#ff9a30'),(.38,'#ffe98a')):cv.drawPath(blob([(-190*k,-20),(-170*k,-190*k),(-90*k,-330*k),(-50*k,-560*fire*k),(10*k,-400*k),(80*k,-620*fire*k),(100*k,-320*k),(185*k,-180*k),(190*k,-20)],.9),fillp(c,.95))
    if legs:
        for a in(-1,1):
            for u in(90,190):rough(cv,[(a*u,40),(a*(u+70),130),(a*(u+50),250)],26,INK2,u)
    for a in(-1,1):
        O(cv,blob([(a*150,-20),(a*300,-90),(a*380,-40),(a*400,70),(a*330,20),(a*300,60),(a*250,16),(a*170,50)],.5),'#5a5f73',11)      # qisqich qanot
    D=blob([(-120,-50),(-90,-140),(0,-178),(90,-140),(120,-50)],.9);O(cv,D,'#ffffff',11,lin2((-100,-170),(100,-40),['#c8ff9a','#5fbf5a','#1f5a44']));cv.drawPath(curve([(-78,-84),(-52,-126),(-14,-146)],False),strokep(13,'#f1ffe0'))
    B=blob([(-250,0),(-190,-54),(0,-72),(190,-54),(250,0),(180,58),(60,84),(-60,84),(-180,58)],.8);O(cv,B,'#ffffff',12,lin2((0,-80),(0,90),['#a7adc0','#6b7086','#33344a']))
    cv.drawPath(curve([(-236,2),(-120,26),(0,32),(120,26),(236,2)],False),strokep(7))
    for i in range(-3,4):cv.drawPath(blob(ell(i*62,2-abs(i)*6,15,13)),fillp('#33344a' if broken and i%2 else '#a8ff6a'));cv.drawPath(blob(ell(i*62,2-abs(i)*6,15,13)),strokep(6))
    for i in range(-2,3):O(cv,poly([(i*58-17,70-abs(i)*8),(i*58+17,70-abs(i)*8),(i*58,122-abs(i)*8)]),'#b9bdc9',7)
    if broken:
        for a,b in((-150,-20),(60,30),(140,-24)):O(cv,poly([(a-34,b),(a-8,b-30),(a+20,b-10),(a+40,b+14),(a+4,b+30)]),'#120c1c',8)
    cv.restore()
def ship(cv,x,y,s,sail='#8a2432',hull='#4a2f34',flip=1,det=True):
    """jirkanchlarning dengiz kemasi: suyak tumshuq, yirtiq yelkan"""
    cv.save();cv.translate(x,y);cv.scale(s*flip,s);lw=11
    for mx,h in((-90,430),(90,380)):
        stick(cv,(mx,-40),(mx,-h-40),12,'#3a2420')
        P=[(mx-120,-h+10),(mx+20,-h-16),(mx+136,-h+6),(mx+168,-h*.62),(mx+130,-120),(mx+92,-142),(mx+50,-112),(mx+4,-138),(mx-40,-108),(mx-84,-136),(mx-124,-112),(mx-86,-h*.6)];p=blob(P,.5);O(cv,p,'#ffffff',lw,lin2((mx-120,0),(mx+170,0),[mix(sail,'#ff9a6a',.35),sail,mix(sail,'#10081a',.5)]))
        if det:      # uch ko'z belgisi
            for a,b,r in((-30,-h*.60,22),(56,-h*.60,22),(12,-h*.74,16)):cv.drawPath(blob(ell(mx+a,b,r,r*.8)),fillp('#ffd93a'));cv.drawPath(blob(ell(mx+a,b,r*.28,r*.66)),fillp(INK))
    H=blob([(-280,-96),(-250,-10),(-170,60),(120,64),(230,10),(300,-110),(330,-190),(250,-120),(170,-66),(-190,-60),(-250,-130)],.6);O(cv,H,'#ffffff',12,lin2((0,-100),(0,70),[mix(hull,'#ffb27a',.3),hull,'#1a1020']))
    for k in(-22,14):cv.drawPath(curve([(-240,k-20),(-100,k+12),(110,k+12),(240,k-34)],False),strokep(5))
    for i in range(5):cv.drawPath(blob(ell(-150+i*74,-20,15,15)),fillp('#ff9a3a' if i%2 else '#1a1020'));cv.drawPath(blob(ell(-150+i*74,-20,15,15)),strokep(6))
    for a in(0,1,2):O(cv,poly([(250+a*22,-110-a*26),(300+a*22,-100-a*30),(262+a*20,-140-a*22)]),'#e6d9b4',7)
    cv.restore()
def adlan(cv,x,y,s,on=.3):
    cv.save();cv.translate(x,y);cv.scale(s,s);T,Gd,Rd='#2c9a98',GOLD,'#c8553d'
    for a in((-520,100,170,'#e8c79a',T),(-400,110,250,'#f0d8ae',Rd),(400,110,250,'#f0d8ae',T),(520,100,170,'#e8c79a',Rd),(-270,130,340,'#f3e0b8',T),(270,130,340,'#f3e0b8',T),(-130,100,420,'#ecd0a0',Rd),(130,100,420,'#ecd0a0',Rd)):house(cv,a[0],0,a[1],a[2],a[3],int(a[0])+900,a[4],on)
    house(cv,0,0,220,430,'#f7e8c6',77,Gd,on)
    for a in((-460,130,110,'#f3dcb0',None),(-340,120,130,'#e8c69a',Rd),(-205,120,120,'#f3dcb0',None),(205,120,120,'#f3dcb0',None),(340,120,130,'#e8c69a',T),(460,130,110,'#f3dcb0',None)):house(cv,a[0],24,a[1],a[2],a[3],int(a[0])+1700,a[4],on)
    p=R(-640,-60,1280,130);cv.drawPath(p,fillp('#ffffff',shader=lin2((0,-60),(0,70),['#f3e0b8','#c39a6a'])));rough(cv,[(-640,70),(-640,-60),(640,-60),(640,70)],10,INK2,3)
    for i in range(-10,10):O(cv,R(i*64+8,-92,40,34),'#f0d8ae',7)
    for i in range(-9,10):
        for j in range(2):rough(cv,[(i*66+j*30,-24+j*42),(i*66+36+j*30,-24+j*42)],4,'#a07a4a',i*9+j+200,a=.7)
    O(cv,poly([(-66,72),(-66,-20),(-40,-66),(0,-88),(40,-66),(66,-20),(66,72)]),'#7a4a24',10);rough(cv,[(0,-84),(0,70)],7,INK2,8)
    cv.restore()
def bird(cv,x,y,s):rough(cv,[(x-34*s,y-12*s),(x-14*s,y-20*s),(x,y),(x+16*s,y-20*s),(x+36*s,y-10*s)],7*s,INK2,int(x),True)
def rockp(cv,P,c0='#8f8a9c',c1='#4a4558',sd=1,w=12):
    ys=[b for _,b in P];cv.drawPath(blob(P,.45),fillp('#ffffff',shader=lin2((0,min(ys)),(0,max(ys)),[c0,c1])));cv.drawPath(blob(P,.45),strokep(w))
def smoke(cv,x,y,s,c='#3a2c3a',a=.9):
    for i,(u,v,r) in enumerate(((0,0,60),(30,-90,80),(-20,-190,100),(40,-310,125),(-10,-440,150))):cv.drawPath(blob(ell(x+u*s,y+v*s,r*s,r*.8*s)),fillp(mix(c,'#ffffff',.04*i),a*(1-i*.1),8*s))
