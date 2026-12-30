"""Fotima filmi - 41 kadr jonli. python3 film.py sheet [n...] | render [n...] | video"""
import sys,os,cv2,math,subprocess,numpy as np
from multiprocessing import Pool
from anim_lib import *
from board import money,clock,bundle,bird,tear,ride as _ride
F={};CAM={}
def shot(n,*ck):
    def d(fn):F[n]=fn;CAM[n]=cam(*ck) if ck else None;return fn
    return d
def studs(cv,x,y=1860,s=.82,xs=(160,470,790),look=0.,mood='smile',back=False):
    for i,(w,px) in enumerate(zip(('yigit','qiz','uyatchan'),xs)):
        k=dict(al=(-50,140),ar=(50,140),mouth=dict(smile='SMILE',tear='SAD',wow='O')[mood],eyes=dict(smile='dot',tear='shut',wow='wide')[mood])
        if mood!='smile':k.update(bl=(.6,-.8),br=(.6,-.8))
        yw=(180-(i-1)*22) if back else (look if look else 0)
        C(cv,w,x,[(0,k)],seed=i+7,x=lambda t,px=px:px,y=lambda t,y=y,i=i:y+(i%2)*40,s=lambda t:s,
          yaw=lambda t,i=i,yw=yw:yw+math.sin(t*.9+i*2)*7,gx=lambda t,i=i:math.sin(t*.7+i)*.4)
def at(x,y,s,**k):return dict(x=x,y=y,s=s,**k)
# ===== auditoriya
@shot(1,(0,(540,1000,.86)),(4,(540,1120,.98)))
def f(cv,x):
    hall(cv)
    C(cv,'prof',x,K(**at(850,1420,.85,al=(-60,140),mouth='SMILE',turn=-.4,gx=-.8)),
      x=lambda t:ramp(t,0,2.6,1350,830),foot=lambda t:walk(t)[0] if t<2.6 else None,yaw=lambda t:ramp(t,2.3,3.0,-90,-22),
      ar=lambda t:(90,90+math.sin(t*9)*25) if 2.9<t<3.9 else None)
    studs(cv,x,back=True);desk(cv,230,1640,460);desk(cv,830,1660,460);leaves(cv,x.t,7,1,.6)
@shot(2,(0,(540,1060,1.45)),(3,(540,1040,1.62)))
def f(cv,x):
    hall(cv)
    C(cv,'prof',x,[(0,at(540,1420,1.05,al=(-60,140),ar=(60,150),eyes='dot',mouth='SMILE')),(.3,dict(ar=(-10,70),hR='flat',fr=2,eyes='happy',hr=8,sq=.97)),(1.5,dict(hr=0,eyes='dot',sq=1.)),(2.4,dict(eyes='happy',hr=4))])
@shot(3,(0,(540,1090,1.3)),(5.5,(540,1030,1.55)))
def f(cv,x):
    hall(cv)
    C(cv,'prof',x,[(0,at(540,1430,1.1,al=(-60,140),ar=(30,80),hR='open',fr=2,mouth='SMILE',eyes='dot',gx=-.3,bl=(.7,-.3),br=(.7,-.3))),(.8,dict(al=(-150,60),hl='flat',turn=-.2)),(2.4,dict(al=(-60,130),turn=.25,gx=.4)),(3.9,dict(al=(-10,70),hl='flat',fl=2,turn=0,gx=0,hr=-4))],
      yaw=lambda t:ramp(t,.5,1.6,0,-28)+ramp(t,2.3,3.4,0,56)+ramp(t,3.9,4.6,0,-28))
@shot(4,(0,(380,1150,1.6)),(.5,(380,1120,1.75)),(4,(390,1120,1.8)))
def f(cv,x):
    hall(cv,False)
    C(cv,'qiz',x,[(0,at(760,1560,.9,al=(-50,140),ar=(50,140),eyes='dot',mouth='SMILE',turn=-.3)),(1.8,dict(ar=(40,70),mouth='GRIN',eyes='happy',fr=2,turn=-.8))])
    C(cv,'yigit',x,[(0,at(380,1520,1.05,al=(-60,150),ar=(60,150),mouth='SMIRK',eyes='sly',turn=.3)),(.35,dict(ar=(150,-150),hR='open',br=(1.3,0),hr=-8)),(2.2,dict(br=(.2,0),hr=6)),(2.6,dict(br=(1.3,0),hr=-6,mouth='GRIN'))],
      ar=lambda t:(150+math.sin(t*9)*18,-150) if .6<t<2.2 else None,yaw=lambda t:ramp(t,2.2,2.7,14,-18))
@shot(5,(0,(540,960,1.9)),(5.5,(540,940,2.1)))
def f(cv,x):
    hall(cv)
    C(cv,'prof',x,[(0,at(540,1400,1.15,al=(-60,150),ar=(60,150),eyes='happy',mouth='GRIN',hr=-5,turn=.1)),(1.0,dict(eyes='dot',mouth='SMILE',hr=4,turn=-.25)),(2.6,dict(eyes='happy',hr=-4,turn=.2,ar=(20,80),hR='open',fr=2))])
@shot(6,(0,(560,1180,1.4)),(1.2,(570,1120,1.45)),(5,(570,1100,1.55)))
def f(cv,x):
    hall(cv,False)
    C(cv,'yigit',x,K(**at(180,1620,.85,mouth='O')),yaw=lambda t:ramp(t,.1,.6,0,62),gx=lambda t:1.)
    C(cv,'uyatchan',x,K(**at(940,1640,.85)),yaw=lambda t:ramp(t,.3,.9,0,-62),gx=lambda t:-1.)
    C(cv,'qiz',x,[(0,at(570,1660,1.08,al=(-20,60),ar=(20,60),hl='relax',fl=2,fr=2,mouth='SMILE',turn=.3)),(.3,dict(mouth='O',bl=(.8,-.5),br=(.8,-.5),gx=.7)),(2.4,dict(al=(-90,90),hl='open',turn=.5))],
      y=lambda t:ramp(t,0,.7,1660,1520))
    desk(cv,570,1620,520);book(cv,480,1620)
@shot(7,(0,(540,900,2.3)),(2.5,(560,880,2.6)),(4.2,(530,1030,3.2)),(5.3,(511,1022,7.0)))
def f(cv,x):
    hall(cv,False)
    C(cv,'prof',x,[(0,at(540,1360,1.2,al=(-60,150),ar=(60,150),eyes='happy',mouth='SMILE')),(.7,dict(eyes='dot',mouth='rest')),(1.4,dict(eyes='half',gx=.9,gy=-.2,bl=(.3,-.6),br=(.3,-.6))),(2.8,dict(al=(-5,105),hl='pinch',fl=2,hr=7,hy=10,mouth='SMILE',gy=.5))],
      yaw=lambda t:ramp(t,1.0,2.2,0,48)+ramp(t,3.0,3.9,0,-48))
@shot(8,(0,(509,1185,7.0)),(1.6,(540,1000,1.7)),(5,(540,1040,1.55)))
def f(cv,x):
    stop(cv,False)
    C(cv,'fotima',x,[(0,at(540,1500,1.3,al=(-30,70),ar=(30,70),hl='grip',hR='grip',fl=2,fr=2,mouth='SMILE',eyes='dot',gy=-.4)),(2.6,dict(gy=0,eyes='happy',hr=-5))],yaw=lambda t:math.sin(t*1.1)*16)
    for dx in(-44,0,44):book(cv,540+dx*.3,1330+dx*.7,['#2f6f86','#a8323a','#4d7046'][dx//44+1])
    leaves(cv,x.t,12,4)
# ===== o'tmish
@shot(9,(0,(520,1090,1.15)),(2,(540,1070,1.3)),(3.2,(470,1160,1.3)))
def f(cv,x):
    office(cv)
    C(cv,'xodim',x,[(0,at(740,1500,1.15,al=(-60,130),ar=(50,150),mouth='M',eyes='angry',bl=(-.3,.8),br=(-.3,.8),turn=-.5,gx=-1,gy=.6)),(.7,dict(al=(-130,10),hl='point')),(2.2,dict(al=(-150,30),sq=1.03))],
      mid=None)
    C(cv,'fotima',x,[(0,at(270,1640,.82,al=(-20,60),ar=(20,60),fl=2,fr=2,mouth='SAD',eyes='dot',gy=-.8,gx=.7,turn=.6,bl=(.6,-1),br=(.6,-1))),(2.9,dict(eyes='shut',hr=12,hy=18,mouth='WAVE'))],y=lambda t:ramp(t,.7,1.4,1640,1665))
    clock(cv,150,520,90,9+x.t*1.6,x.t*140)
@shot(10,(0,(540,1020,.9)),(5,(500,1150,1.3)))
def f(cv,x):
    stop(cv)
    def walkin(t):return walk(t,1.3,.7)[0] if t<2.6 else None
    C(cv,'fotima',x,[(0,at(480,1330,.8,al=(-10,90),ar=(10,90),eyes='half',mouth='SAD',gy=.9,fl=2,fr=2)),(3.0,dict(hr=12,hy=20))],
      x=lambda t:ramp(t,0,2.6,900,480),foot=walkin,yaw=lambda t:ramp(t,2.6,3.3,-90,0))
    leaves(cv,x.t,26,5,1.4)
@shot(11,(0,(520,1150,1.1)),(2.5,(600,1150,1.3)))
def f(cv,x):
    stop(cv);cx=ramp(x.t,0,1.3,1650,780)
    drv=lambda c:C(c,'ahmad',x,[(0,at(-150,-90,.72,al=(-90,60),ar=(40,100),mouth='SMILE',eyes='dot',gx=-1)),(1.0,dict(mouth='O',bl=(.8,-.8),br=(.8,-.8)))],live=False,yaw=lambda t:ramp(t,.6,1.3,-85,-32))
    car(cv,cx,1560,(drv,None),.9,False)
    C(cv,'fotima',x,[(0,at(230,1620,.9,al=(-10,90),ar=(10,90),eyes='half',mouth='SAD',hr=10,fl=2,fr=2)),(1.5,dict(hr=0,eyes='dot',mouth='M'))],yaw=lambda t:ramp(t,1.1,1.8,0,45),gx=lambda t:ramp(t,1.1,1.6,0,.8))
    leaves(cv,x.t,14,6)
@shot(12,(0,(540,990,1.7)),(8,(540,930,2.2)))
def f(cv,x):
    stop(cv);t2=x.line(0)+2.2
    C(cv,'fotima',x,[(0,at(540,1360,1.2,al=(-5,50),ar=(5,50),hl='pinch',hR='pinch',fl=2,fr=2,eyes='half',mouth='SAD',gy=.8,hr=8,bl=(.5,-1),br=(.5,-1))),(t2,dict(eyes='shut',hr=13,hy=14)),(t2+2.0,dict(eyes='dot',hr=3,hy=0,gy=-.3))],
      yaw=lambda t:ramp(t,.2,1,30,0)+ramp(t,t2,t2+.6,0,-20)+ramp(t,t2+2,t2+2.8,0,38),al=lambda t:(-5+math.sin(t*5)*9,50),ar=lambda t:(5-math.sin(t*5)*9,50))
    k=(x.t-1.8)/1.6
    if 0<k:tear(cv,462,918+min(k,1)*70,12*min(1,k*3))
    leaves(cv,x.t,10,8)
@shot(13,(0,(540,1100,1.45)),(2,(560,1060,1.75)),(6,(500,1040,1.7)))
def f(cv,x):
    stop(cv)
    C(cv,'fotima',x,[(0,at(300,1500,1.0,eyes='half',mouth='SAD',turn=.6,al=(-30,100),ar=(30,100),hr=10)),(3.0,dict(eyes='dot',mouth='rest',hr=0)),(4.2,dict(eyes='happy',mouth='SMILE',hr=-5))])
    C(cv,'ahmad',x,[(0,at(720,1520,1.02,al=(-60,150),ar=(60,150),eyes='dot',mouth='SMILE',turn=-.6,bl=(.9,0),br=(.9,0))),(.5,dict(al=(-175,60),hl='pinch',hr=-6,eyes='happy')),(3.3,dict(al=(-60,150),hl='relax',ar=(-30,50),hR='fist',fr=2))],
      x=lambda t:ramp(t,0,.6,860,720),ar=lambda t:(-30,50+abs(math.sin((t-3.4)*9))*30) if 3.4<t<4.6 else None)
    leaves(cv,x.t,10,9)
@shot(14,(0,(400,1050,.95)),(6,(680,1100,1.1)))
def f(cv,x):
    night(cv);lamp(cv,150);lamp(cv,830);cx=ramp(x.t,0,x.d,-300,1150)
    car(cv,cx,1640+math.sin(x.t*17)*3,(lambda c:C(c,'ahmad',x,K(**at(-150,-90,.72,eyes='half',mouth='M',gx=.9,al=(-40,90),ar=(80,80),yaw=40))),None),.85)
@shot(15,(0,(540,1120,1.55)),(5,(560,1060,1.6)))
def f(cv,x):
    night(cv,False);seat(cv,540)
    p=C(cv,'ahmad',x,[(0,at(540,1660,1.15,al=(-70,70),ar=(70,70),hl='grip',hR='pinch',fl=2,fr=2,eyes='half',mouth='rest',bl=(.2,-.6),br=(.2,-.6),hr=8,gy=.7)),(.6,dict(mouth='GASP',eyes='squeeze',hr=-6,sq=1.04)),(1.8,dict(mouth='M',eyes='half',hr=8,sq=1.)),(3.2,dict(eyes='dot',gy=-.8,gx=.6,mouth='SMILE',hr=-4))],
         y=lambda t:1660+math.sin(t*13)*3)
    money(cv,455,1420,-15);money(cv,620+math.sin(x.t*8)*8*(x.t<2.6),1420,12);frame_win(cv)
    bubble(cv,x.t,2.8,670,660,165,140,(630,900),lambda c:C(c,'fotima',x,K(**at(670,930,.58,eyes='happy',mouth='GRIN')),yaw=lambda t:math.sin(t*2)*20))
@shot(16,(0,(540,1150,1.0)),(5,(520,1130,1.35)))
def f(cv,x):
    night(cv);lamp(cv,900);k=ramp(x.t,0,x.d,.72,1.05)
    C(cv,'rektor',x,[(0,at(480,1560,.95,al=(-160,-120),ar=(150,-160),hl='open',hR='open',mouth='A',eyes='wide',bl=(1,-.8),br=(1,-.8),sweat=1))],
      s=lambda t:k,al=lambda t:(-160+math.sin(t*11)*30,-120),ar=lambda t:(150+math.sin(t*11)*30,-160),y=lambda t:ramp(t,0,x.d,1420,1590)-abs(math.sin(t*7))*14,x=lambda t:480+math.sin(t*3)*30)
    cv.drawPath(poly([(1300,1500),(520,1050),(440,1620),(1300,1900)]),fillp('#ffe7a0',.14,30,skia.BlendMode.kScreen));frame_win(cv)
@shot(17,(0,(540,1100,1.3)),(2,(480,1100,1.5)),(3,(460,1090,1.6)),(8,(540,1090,1.45)))
def f(cv,x):
    night(cv);lamp(cv,120);r=x.line(1)
    car(cv,1000,1560,(lambda c:C(c,'ahmad',x,[(0,at(-150,-90,.72,gx=-1,mouth='SMILE',bl=(.8,0),br=(.8,0),yaw=-45)),(r+1.5,dict(mouth='O',eyes='wide'))],live=False),None),.85,False)
    C(cv,'rektor',x,[(0,at(300,1600,1.0,al=(-30,110),ar=(30,110),hl='open',hR='open',mouth='M',turn=.7,gx=1,bl=(.8,-1),br=(.8,-1),sweat=.6,lean=.1)),(r,dict(al=(-10,60),ar=(70,40),fl=2,fr=2,lean=.25)),(r+1.9,dict(ar=(150,-30),eyes='wide',fr=1)),(r+3.2,dict(al=(5,55),ar=(-5,55),fl=2,fr=2,eyes='half',lean=.35))])
@shot(18,(0,(540,1150,1.1)),(9,(540,1150,1.25)))
def f(cv,x):
    night(cv,False,True);a=x.line(0);b=x.line(1)
    out=max(0,b-1.4)
    sh=math.sin(x.t*31)*4 if x.t>out else 0
    cv.save();cv.translate(sh,0)
    if x.t<out:
        C(cv,'rektor',x,K(**at(540,1600,1.0,al=(-60,140),ar=(60,140),eyes='wide',mouth='O',sweat=.5,bl=(1,-.8),br=(1,-.8))),
          x=lambda t:ramp(t,a+1.0,out,540,540),foot=lambda t:walk(t,3)[0] if t>a+1.0 else None,yaw=lambda t:ramp(t,a+.7,a+1.2,0,180),
          s=lambda t:ramp(t,a+1.0,out,1.0,.55),y=lambda t:ramp(t,a+1.0,out,1600,1330))
    else:
        s=ramp(x.t,out,out+1.2,.6,1.05);y=ramp(x.t,out,out+1.2,1350,1650);run=x.t<out+1.2
        cv.save();cv.translate(540,y);cv.scale(s,s);cv.translate(-540,-1620)
        C(cv,'rektor',x,K(**at(540,1620,1.0,al=(40,100),ar=(-40,100),hl='grip',hR='grip',fl=2,fr=2,mouth='M',eyes='wide',bl=(1,-.8),br=(1,-.8),lean=-.2,sweat=.5)),
          foot=lambda t:walk(t,3.2)[0] if run else None,yaw=lambda t:ramp(t,b-.1,b+.3,0,35))
        bundle(cv,520,1400)
        for px in(440,640):q=blob(ell(px,1420,48,42));cv.drawPath(q,fillp('#ffffff'));cv.drawPath(q,strokep(11))
        cv.restore()
    cv.restore()
@shot(19,(0,(540,1150,1.0)),(3.5,(520,1120,1.12)))
def f(cv,x):
    night(cv,False,False,True)
    C(cv,'rektor',x,K(**at(540,1330,.7,al=(-30,80),ar=(30,80),fl=2,fr=2,lean=.2,sweat=.6)),
      x=lambda t:ramp(t,.2,2.4,430,560),y=lambda t:ramp(t,.2,2.4,1600,1260),s=lambda t:ramp(t,.2,2.4,.85,.5),foot=lambda t:walk(t,3.4)[0] if t<2.6 else None,yaw=lambda t:180.)
    car(cv,260,1720,(lambda c:C(c,'ahmad',x,K(**at(-150,-90,.72,gx=1,gy=-.5,mouth='SAD',bl=(.5,-1),br=(.5,-1),yaw=48)),live=False),None),.7,False)
@shot(20,(0,(650,940,1.35)),(1.9,(660,950,1.45)),(2.6,(540,1100,1.3)),(7.5,(540,1100,1.45)))
def f(cv,x):
    night(cv,False,False,True);t0=x.line(0);spin=ramp(x.t,0,t0-.4,0,1)
    clock(cv,540,620,110,8+spin*3,spin*2000)
    wait=x.t<t0-.5
    C(cv,'ahmad',x,[(0,at(760,1560,.95,al=(-10,70),ar=(10,70),hl='relax',eyes='half',mouth='M',turn=-.2,gy=-.6,fl=2,fr=2)),(t0-.3,dict(eyes='dot',gy=0,mouth='O',turn=-.6)),(t0+1.2,dict(al=(-150,100),ar=(30,110),hl='grip',fl=1,fr=1,eyes='happy',mouth='SMILE'))])
    if not wait:
        C(cv,'rektor',x,[(0,at(370,1580,1.0,al=(60,150),ar=(60,150),eyes='happy',mouth='SMILE',turn=.6)),(t0,dict(al=(110,120),ar=(170,90),hl='grip',hR='grip',fl=2,fr=2,hr=8))],
          x=lambda t:ramp(t,t0-.5,t0+.3,-60,370),foot=lambda t:walk(t,2.6)[0] if t<t0+.3 else None,yaw=lambda t:ramp(t,t0,t0+.4,85,32),
          al=lambda t:(110,120+math.sin(t*12)*14) if t0+1<t<t0+2.6 else None,ar=lambda t:(170,90+math.sin(t*12)*14) if t0+1<t<t0+2.6 else None)
# ---- mashina ichi
def ride(cv,x,a,r,ak={},rk={}):
    night(cv,False)
    for i,px in enumerate((60,900,1500)):lamp(cv,(px-x.t*420)%1900-400,1250-i%2*50)
    seat(cv,310);seat(cv,790);bump=math.sin(x.t*13)*3
    C(cv,'ahmad',x,a,y=lambda t:1630+bump,**ak);C(cv,'rektor',x,r,y=lambda t:1680+bump,**rk);cabin(cv);frame_win(cv)
def sway(x):return math.sin(x.t*3.1)*5
def hang(cv,x,px,py,s,top,rot=0):
    a=sway(x);rough(cv,[(px-10,top),(px+a*3,py-140*s)],7,INK2,1);photo(cv,px+a*3,py,s,rot+a)
@shot(21,(0,(540,1100,1.0)),(1.0,(540,1000,1.08)),(3.5,(550,860,1.35)))
def f(cv,x):
    ride(cv,x,[(0,at(320,1630,1.02,al=(-30,90),ar=(60,90),hl='grip',hR='grip',eyes='dot',mouth='SMILE')),(2.2,dict(eyes='happy',yaw=30))],
         [(0,at(790,1680,.96,al=(-60,150),ar=(30,120),mouth='M',eyes='dot',yaw=-10)),(.3,dict(eyes='wide',gy=-.8,gx=-.6,bl=(.8,0),br=(.8,0),yaw=-35)),(.9,dict(al=(-130,-30),hl='point',eyes='dot',mouth='SMILE'))])
    hang(cv,x,550,640,.72,260,6)
@shot(22,(0,(470,800,1.55)),(5,(520,780,1.75)))
def f(cv,x):
    night(cv,False)
    for px in(60,900):lamp(cv,(px-x.t*420)%1900-400)
    C(cv,'ahmad',x,[(0,at(390,1420,1.25,eyes='dot',mouth='SMILE',gx=.8)),(.5,dict(eyes='happy',hr=-5)),(2.4,dict(eyes='half',gx=1,hr=3))],yaw=lambda t:ramp(t,.1,.8,0,34))
    hang(cv,x,700,760,1.05,200,-7)
@shot(23,(0,(540,1050,1.05)),(3,(540,880,1.2)),(9,(540,800,1.3)))
def f(cv,x):
    ride(cv,x,[(0,at(320,1630,1.02,al=(-30,90),ar=(70,60),hl='grip',hR='open',eyes='half',mouth='rest',gy=-.3,bl=(.4,-.8),br=(.4,-.8),yaw=12)),(5.0,dict(eyes='dot',hr=-4,yaw=34,bl=(0,0),br=(0,0))),(6.8,dict(eyes='happy',yaw=10))],
         [(0,at(790,1680,.96,al=(-30,120),ar=(30,120),eyes='dot',mouth='rest',gx=-1,yaw=-30)),(3.5,dict(mouth='SMILE',hr=5)),(6,dict(hr=-4,eyes='happy'))])
    def dr(c):
        grad(c,['#cfeee6','#8fc9c0'],200,720)
        C(c,'fotima',x,[(0,at(440,760,.75,eyes='happy',mouth='SMILE',al=(-40,110),ar=(90,50))),],yaw=lambda t:30+math.sin(t*1.4)*14,ar=lambda t:(100+math.sin(t*3)*20,50))
        C(c,'bola',x,[(0,at(660,770,.6,eyes='shut',mouth='SAD')),(3.6,dict(eyes='happy',mouth='GRIN',hr=-6))],yaw=lambda t:-24.)
        box(c,398,560,84,190,'#ffffff',8,3)
    bubble(cv,x.t,1.0,540,520,330,230,(380,880),dr)
@shot(24,(0,(360,1080,1.7)),(4,(350,1060,1.85)),(5.2,(620,1100,1.45)),(8,(700,1100,1.6)))
def f(cv,x):
    r=x.line(1)
    ride(cv,x,[(0,at(320,1630,1.02,al=(-20,80),ar=(30,80),hl='fist',hR='fist',fl=2,fr=2,eyes='dot',mouth='M',bl=(-.2,.5),br=(-.2,.5),yaw=8)),(1.6,dict(eyes='squeeze',hr=5)),(2.3,dict(eyes='dot',hr=-3)),(r+.4,dict(yaw=40,mouth='SMILE',bl=(0,0),br=(0,0)))],
         [(0,at(790,1680,.96,al=(-30,120),ar=(30,120),eyes='half',mouth='rest',gx=-1,yaw=-20)),(r-.4,dict(eyes='dot',mouth='O',yaw=-42,bl=(.6,0),br=(.6,0)))])
@shot(25,(0,(540,1030,1.2)),(1.3,(560,990,1.4)),(4,(580,970,1.5)))
def f(cv,x):
    night(cv,False)
    C(cv,'rektor',x,[(0,at(300,1600,1.15,eyes='dot',mouth='rest',gx=1,gy=-.3)),(x.line(0)+1.0,dict(eyes='half',mouth='SMILE',hr=-4))],yaw=lambda t:ramp(t,.1,1,0,40))
    hang(cv,x,760,930,1.0,300,5)
    glow(cv,760,930,260,'#ffe2a0',.25*sm((x.t-x.line(0))/.6))
@shot(26,(0,(540,1150,1.15)),(3,(600,1130,1.35)),(11,(580,1120,1.45)))
def f(cv,x):
    night(cv,False,True);car(cv,1040,1520,(),.8,False);a=x.line(1)
    C(cv,'rektor',x,[(0,at(310,1600,1.0,al=(-40,130),ar=(60,150),mouth='SMILE',gx=1,bl=(.9,-.3),br=(.9,-.3),yaw=40)),(.2,dict(ar=(170,20),hR='pinch')),(a+1.0,dict(eyes='wide',mouth='O')),(a+3.6,dict(eyes='dot',mouth='rest',ar=(80,110))),(a+5.6,dict(ar=(10,60),hR='flat',fr=2,eyes='half',mouth='SMILE',hr=6))])
    C(cv,'ahmad',x,[(0,at(760,1600,1.02,al=(-60,150),ar=(60,150),eyes='dot',mouth='SMILE',yaw=-40)),(a,dict(al=(-130,30),hl='flat',eyes='happy',hr=-6)),(a+2.2,dict(al=(-90,80),eyes='dot',hr=0)),(a+3.4,dict(ar=(-60,50),hR='open',fr=2,gy=-.7,yaw=-15)),(a+5.4,dict(gy=0,eyes='happy',al=(-140,40),yaw=-40,hr=-5))])
    if x.t>.35:money(cv,ramp(x.t,a+.6,a+1.6,535,470),ramp(x.t,a+.6,a+1.6,1335,1330),-10) if x.t<a+3.6 else money(cv,ramp(x.t,a+3.6,a+4.2,470,450),ramp(x.t,a+3.6,a+4.2,1330,1400),10)
@shot(27,(0,(540,1100,1.5)),(1.5,(540,1050,1.7)),(3.6,(540,1050,1.75)),(5.6,(540,500,.95)))
def f(cv,x):
    night(cv,False,True);b=x.line(0)+x.sh['lines'][0]['dur']
    pumpk=lambda t:math.sin((t-b-.3)*11)*10 if b+.3<t<b+2 else 0
    C(cv,'rektor',x,[(0,at(300,1550,1.05,al=(-60,150),ar=(60,150),eyes='dot',mouth='SMILE',yaw=34)),(.3,dict(ar=(128,168),hR='grip')),(b+.3,dict(eyes='happy',mouth='GRIN',hr=-5))],y=lambda t:1550+pumpk(t))
    C(cv,'ahmad',x,[(0,at(740,1550,1.08,al=(-60,150),ar=(60,150),eyes='dot',mouth='rest',yaw=-34,fl=2)),(b-1.1,dict(al=(-122,88),hl='grip',eyes='happy',mouth='SMILE',hr=5))],y=lambda t:1550+pumpk(t))
# ---- rektorat
@shot(28,(0,(540,1100,1.15)),(1.5,(580,1090,1.35)),(2.3,(420,1150,1.55)),(4,(700,1100,1.5)),(8,(540,1130,1.25)),(11,(380,1150,1.55)))
def f(cv,x):
    hall(cv);q=x.line(1);r=x.line(2);z=x.line(3)
    C(cv,'xodim',x,[(0,at(800,1480,1.0,al=(-60,140),ar=(40,140),mouth='M',gx=-1,br=(.6,0),bl=(.6,0),hl='grip',yaw=-30)),(.3,dict(al=(-90,60))),(r,dict(al=(-130,40),hl='point',eyes='angry',bl=(-.2,.6),br=(-.2,.6),hr=6)),(z,dict(eyes='dot',hr=0))],
      x=lambda t:ramp(t,0,.6,1100,800),foot=lambda t:walk(t,2.4)[0] if t<.6 else None,yaw=lambda t:ramp(t,.4,.8,-85,-28))
    C(cv,'fotima',x,[(0,at(330,1600,1.0,al=(-30,90),ar=(30,90),hl='open',hR='open',eyes='dot',mouth='SMILE',yaw=0)),(q-.3,dict(eyes='wide',mouth='M',yaw=34)),(q,dict(al=(-20,70),ar=(20,70),fl=2,fr=2,bl=(.8,-1),br=(.8,-1))),(r+1.0,dict(al=(-110,30),ar=(70,50),eyes='tiny',mouth='WAVE',sweat=1,lean=-.15)),(z,dict(hr=8,al=(-60,90),ar=(40,80)))],
      x=lambda t:330+(math.sin(t*34)*4 if t>r+1 else 0))
    f=sm((x.t-r-1.2)/.5)
    book(cv,ramp(f,0,1,520,580),ramp(f,0,1,1430,1650));book(cv,ramp(f,0,1,430,490),ramp(f,0,1,1470,1740),'#a8323a')
@shot(29,(0,(540,1000,1.6)),(2.5,(620,900,1.65)),(5,(540,950,1.8)))
def f(cv,x):
    hall(cv,False);a=x.line(0)
    C(cv,'fotima',x,[(0,at(480,1420,1.15,al=(-30,40),ar=(30,40),hl='fist',hR='fist',fl=2,fr=2,eyes='tiny',mouth='SAD',bl=(.8,-1),br=(.8,-1),sweat=.5)),(a+2.2,dict(eyes='dot',mouth='M',sweat=0))],x=lambda t:480+math.sin(t*31)*3*(t<a+2))
    def fear(c):
        grad(c,['#4a4f6a','#23263a'],200,800);box(c,690,430,130,320,'#5a3018',10,2)
        C(c,'fotima',x,K(**at(610,740,.45,eyes='shut',mouth='SAD',hr=14,al=(-20,100),ar=(20,100))),x=lambda t:ramp(t,.4,2,740,610))
    bubble(cv,x.t,.5,690,640,210,165,(600,900),fear,a+1.6)
@shot(30,(0,(540,1100,1.0)),(5.5,(600,1050,1.3)))
def f(cv,x):
    corridor(cv)
    C(cv,'rektor',x,K(**at(660,1340,.72,al=(-20,110),ar=(20,110),eyes='happy',mouth='SMILE',yaw=-14)),al=lambda t:(-150,40) if t>3.2 else None)
    C(cv,'fotima',x,K(**at(300,1800,1.05,al=(-20,90),ar=(20,90),fl=2,fr=2)),
      x=lambda t:ramp(t,0,x.d-.6,250,450),y=lambda t:ramp(t,0,x.d-.6,1860,1560),s=lambda t:ramp(t,0,x.d-.6,1.15,.82),
      foot=lambda t:walk(t,1.25,.7)[0] if t<x.d-.6 else None,yaw=lambda t:172+math.sin(t*1.6)*14)
@shot(31,(0,(520,1100,1.25)),(1.5,(420,1020,1.9)),(2.6,(540,1000,1.6)),(5,(540,1000,1.65)))
def f(cv,x):
    corridor(cv,x.t>x.line(0)+.8);a=x.line(0)
    C(cv,'rektor',x,[(0,at(720,1560,1.05,al=(-60,140),ar=(40,120),eyes='dot',mouth='rest',yaw=-35)),(.9,dict(eyes='wide',mouth='O',bl=(.8,0),br=(.8,0))),(a,dict(al=(-160,40),hl='flat',eyes='happy',mouth='SMILE',bl=(0,0),br=(0,0),hr=-5))])
    C(cv,'fotima',x,[(0,at(330,1600,.95,al=(-20,80),ar=(20,80),fl=2,fr=2,gx=1,gy=-.6,eyes='dot',mouth='M',bl=(.5,-1),br=(.5,-1))),(a+1.0,dict(gy=0,hr=-3))],yaw=lambda t:ramp(t,.1,.8,0,30))
    bubble(cv,x.t,.4,660,620,140,150,(700,830),lambda c:photo(c,660,620,.7),a-.1)
@shot(32,(0,(540,1100,1.15)),(4,(620,1080,1.4)),(9.5,(520,1090,1.45)))
def f(cv,x):
    office(cv)
    C(cv,'rektor',x,[(0,at(720,1530,1.05,al=(-60,140),ar=(10,60),hR='flat',fr=2,eyes='half',mouth='SMILE',yaw=-24,gx=-.8)),(1.4,dict(al=(-120,40),hl='open',eyes='dot',bl=(.3,-.6),br=(.3,-.6))),(3.6,dict(eyes='half',al=(-10,80),hl='flat',fl=2)),(6.4,dict(al=(-100,60),hl='open',fl=1,eyes='shut',hr=7)),(7.6,dict(eyes='dot',hr=0))],
      x=lambda t:ramp(t,2.8,3.8,720,650),foot=lambda t:walk(t,2,.6)[0] if 2.8<t<3.8 else None,yaw=lambda t:ramp(t,2.6,3.0,-24,-70)+ramp(t,3.7,4.2,0,42))
    C(cv,'fotima',x,[(0,at(300,1600,.95,al=(-20,80),ar=(20,80),fl=2,fr=2,hr=10,hy=16,eyes='half',mouth='M',yaw=18)),(1.9,dict(hr=15,hy=24,eyes='shut')),(2.4,dict(hr=4,hy=4)),(2.9,dict(hr=14,hy=22)),(3.6,dict(hr=0,hy=0,eyes='dot',gx=.8,gy=-.5,yaw=38))])
    desk(cv,830,1640,520)
@shot(33,(0,(540,1000,1.6)),(7,(540,930,2.15)))
def f(cv,x):
    office(cv);a=x.line(0)
    C(cv,'rektor',x,[(0,at(540,1460,1.1,al=(-60,140),ar=(50,140),eyes='dot',mouth='SMILE')),(a+2.6,dict(al=(100,10),hl='point',fl=2,hr=-6,eyes=('happy','dot'))),(a+4.2,dict(al=(-60,140),hl='relax',fl=1,eyes='shut',hr=6)),(a+5.2,dict(eyes='dot',hr=0,ar=(-10,60),hR='flat',fr=2,gy=-.6))])
@shot(34,(0,(600,1100,1.35)),(4.5,(600,1090,1.45)),(5.6,(420,1080,1.7)),(10,(440,1070,1.8)))
def f(cv,x):
    office(cv);a=x.line(1)
    C(cv,'rektor',x,[(0,at(780,1540,1.0,al=(-60,120),ar=(30,130),eyes='happy',mouth='SMILE',yaw=-30)),(3.0,dict(eyes='dot',hr=-5,al=(-90,70),hl='open')),(a+.5,dict(eyes='happy',al=(-60,120),hr=5))])
    C(cv,'fotima',x,[(0,at(340,1560,1.05,al=(-20,80),ar=(20,80),fl=2,fr=2,eyes='wide',mouth='O',yaw=26,gx=1,gy=-.4,bl=(1,0),br=(1,0))),(a-.3,dict(al=(30,50),hl='flat',ar=(130,-40),hR='open',fr=1,eyes='happy',mouth='GRIN'))],
      y=lambda t:1560-abs(math.sin((t-a)*7))*40*(a<t<a+1.3))
    if x.t<a:tear(cv,290,1115+max(0,x.t-1)*14,8*sm(x.t-1))
@shot(35,(0,(540,1100,1.05)),(1.5,(540,900,.95)),(4,(540,700,.82)))
def f(cv,x):
    stop(cv,False);hop=abs(math.sin(x.t*4.4))
    C(cv,'fotima',x,K(**at(520,1500,.95,al=(-190,-60),ar=(190,-60),hl='open',hR='open',eyes='happy',mouth='A',hr=-8)),
      y=lambda t:1520-hop*190,yaw=lambda t:ramp(t,.8,2.6,0,360)%360,foot=lambda t:(-40,-40*hop,50,-70*hop),
      al=lambda t:(-190,-60+math.sin(t*8)*30),ar=lambda t:(190,-60-math.sin(t*8)*30))
    for i,(bx,by,s,d) in enumerate(((260,900,1.3,.2),(800,800,.9,.5),(650,1050,.6,.9),(150,700,.55,1.4),(950,1000,.7,1.7))):
        k=x.t-d
        if k>0:
            cv.save();cv.translate(bx+math.sin(k*2+i)*40,by-k*220);cv.scale(1,1-.35*abs(math.sin(k*9+i)));bird(cv,0,0,s);cv.restore()
    leaves(cv,x.t,22,11,2.)
@shot(36,(0,(470,1150,1.15)),(2.0,(470,1150,1.25)),(4,(640,1120,1.5)),(12,(690,1060,1.9)))
def f(cv,x):
    home(cv);a=x.line(0)
    C(cv,'fotima',x,[(0,at(250,1560,.85,al=(-30,100),ar=(90,60),hR='open',eyes='happy',mouth='A',yaw=40)),(.5,dict(al=(-100,40),ar=(60,90),hl='open',mouth='GRIN')),(1.0,dict(al=(-20,60),ar=(110,30),eyes='wide',mouth='O')),(1.6,dict(al=(-30,100),ar=(30,100),eyes='happy',mouth='SMILE',hR='relax',hl='relax'))])
    C(cv,'ahmad',x,[(0,at(690,1560,1.05,al=(-60,150),ar=(60,150),eyes='dot',mouth='SMILE',yaw=-30)),(a-.7,dict(al=(30,55),ar=(-30,55),hl='flat',hR='flat',fl=2,fr=2,eyes='shut',mouth='M',bl=(.8,-1),br=(.8,-1),hr=-7,hy=-10,yaw=0)),(a+6.6,dict(al=(-20,30),ar=(20,30),hr=6,hy=6)),(a+8.2,dict(hr=-10,hy=-14))])
    k=x.t-a-.8
    if k>0:
        for px,py,o in((625,1102,0),(772,1110,.9)):
            u=(k-o)%2.6
            if k>o:tear(cv,px,py+u*40,12*min(1,u*2))
    table(cv,540,1640)
    for i in range(3):
        rough(cv,[(380+i*6,1590-j*30-(x.t*40+i*20)%40) for j in range(2)],5,'#f4efe2',i)
# ===== hozir
@shot(37,(0,(540,1150,1.1)),(1.5,(440,1120,1.45)),(4.5,(420,1110,1.55)))
def f(cv,x):
    hall(cv,False);a=x.line(0)
    C(cv,'qiz',x,[(0,at(790,1580,.92,al=(-20,50),ar=(40,140),fl=2,eyes='shut',mouth='SAD',bl=(.6,-.8),br=(.6,-.8))),(1.6,dict(al=(40,-20),eyes='shut')),(2.8,dict(al=(-20,50),eyes='dot'))])
    C(cv,'yigit',x,[(0,at(350,1560,1.02,al=(-60,150),ar=(60,150),eyes='half',mouth='SAD',bl=(.6,-1),br=(.6,-1))),(.2,dict(ar=(30,-30),hR='fist',fr=2,eyes=('dot','shut'))),(a+.7,dict(ar=(60,150),hR='relax',fr=1,eyes='dot',mouth='rest'))],
      ar=lambda t:(30+math.sin(t*12)*14,-30) if .4<t<a+.5 else None)
    if .5<x.t:tear(cv,290,1035+min(x.t,2)*20,11)
@shot(38,(0,(540,1020,1.5)),(1.3,(540,980,1.75)),(3.3,(500,1000,1.95)),(5.5,(480,1010,2.05)))
def f(cv,x):
    hall(cv);a=x.line(0);k=sm((x.t-.2)/.9)
    C(cv,'prof',x,[(0,at(600,1400,1.15,al=(-60,150),ar=(60,150),eyes='half',mouth='SMILE',bl=(.4,-.5),br=(.4,-.5),gy=.6)),(.3,dict(al=(-90,80),hl='grip')),(a-.2,dict(eyes='dot',gy=0,hr=-4)),(a+1.6,dict(eyes='half',hr=4,mouth='SMILE'))])
    photo(cv,ramp(k,0,1,470,345),ramp(k,0,1,1330,1150),.3+.32*k,-8*k,True)
@shot(39,(0,(540,1100,1.15)),(4,(540,1020,1.3)),(10,(540,1060,1.45)))
def f(cv,x):
    hall(cv,False);a=x.line(0)
    C(cv,'prof',x,[(0,at(540,1460,1.08,al=(-60,150),ar=(60,150),mouth='SMILE',eyes='dot',bl=(.5,-.3),br=(.5,-.3))),(a+3.4,dict(al=(-20,70),ar=(20,70),hl='flat',hR='flat',fl=2,fr=2,eyes='shut',hr=5)),(a+5.2,dict(eyes='dot',hr=-3,al=(-140,60),ar=(130,50),fl=1,fr=1)),(a+7.6,dict(al=(-130,50),ar=(10,60),fr=2))],
      yaw=lambda t:ramp(t,a+5.0,a+5.8,0,-25)+ramp(t,a+6.6,a+7.6,0,50)+ramp(t,a+8.2,a+9,0,-25))
    def diploma(c):
        grad(c,['#f6e7c1','#e2c98a'],300,800);box(c,190,520,240,180,'#fbf6ea',8,3)
        for yy in(565,600,635):rough(c,[(225,yy),(395,yy)],9,'#8d8680',yy)
        c.drawPath(blob(ell(385,670,30,30)),fillp('#a8323a'));c.drawPath(blob(ell(385,670,30,30)),strokep(7))
    def coat(c):
        grad(c,['#cfeee6','#8fc9c0'],300,800)
        C(c,'prof',x,K(**at(820,790,.55,eyes='happy',mouth='SMILE',al=(-40,120),ar=(40,120))),yaw=lambda t:math.sin(t*2)*24)
        box(c,776,640,88,180,'#ffffff',8,3)
    bubble(cv,x.t,a+.2,335,600,185,155,(470,860),diploma,a+3.0);bubble(cv,x.t,a+1.4,810,620,180,170,(640,860),coat,a+3.2)
@shot(40,(0,(540,920,1.9)),(6,(540,880,2.6)))
def f(cv,x):
    hall(cv,False);a=x.line(0)
    C(cv,'prof',x,[(0,at(540,1360,1.2,eyes='dot',mouth='SMILE',al=(-60,150),ar=(60,150))),(a-.6,dict(eyes='shut',hr=4)),(a+x.sh['lines'][0]['dur']+.4,dict(eyes='half',hr=-3,mouth='SMILE'))])
    glow(cv,540,800,520,'#ffd98a',.1*sm(x.t/3))
@shot(41,(0,(500,1100,1.2)),(3.5,(540,1100,1.4)),(7,(520,1100,1.4)),(10,(540,900,.9)))
def f(cv,x):
    hall(cv)
    C(cv,'prof',x,[(0,at(700,1520,1.02,al=(-40,140),ar=(40,140),eyes='half',mouth='SMILE',yaw=25)),(2.6,dict(eyes='dot',yaw=-32)),(3.6,dict(eyes='happy',hr=-6,al=(-10,95),hl='pinch',fl=2)),(5.0,dict(al=(-170,50),hl='open',fl=1,ar=(30,130)))])
    C(cv,'uyatchan',x,[(0,at(300,1600,.98,al=(-5,60),ar=(5,60),hl='pinch',hR='pinch',fl=2,fr=2,eyes='half',mouth='SAD',bl=(.6,-1),br=(.6,-1))),(3.4,dict(eyes='dot',gx=1,gy=-.6,mouth='M',hr=-4)),(5.4,dict(eyes='happy',mouth='SMILE',bl=(0,0),br=(0,0),hr=5))],
      x=lambda t:ramp(t,.3,3.0,-180,300),foot=lambda t:walk(t,1.4,.6)[0] if .3<t<3 else None,yaw=lambda t:ramp(t,2.8,3.4,80,34))
    leaves(cv,x.t,9,13,.7)
FADE_IN={1,9,28,37};FADE_OUT={8:0,27:.6,36:.7,41:1.6}
# ===== kadr va video
VIG=vignette()*.6+.4
_n=np.random.default_rng(1)
_g=cv2.resize(cv2.GaussianBlur(_n.normal(0,1,(H//2,W//2)).astype(np.float32),(0,0),2.2),(W,H));_b=cv2.resize(cv2.GaussianBlur(_n.normal(0,1,(H//16+1,W//16+1)).astype(np.float32),(0,0),3),(W,H))
GRAIN=((1+.012*_g/_g.std()+.028*_b/_b.std())[...,None]*VIG).astype(np.float32)
def frame(n,t):
    sh=SHOTS[n-1];x=X(sh,t);sf=skia.Surface(W,H);cv=sf.getCanvas();cv.clear(col('#1a0f08'));c=CAM[n](t)
    c=(c[0]+math.sin(t*1.3+n)*3/c[2],c[1]+math.cos(t*1.7+n)*3/c[2],c[2])
    cv.save();cam_apply(cv,c);F[n](cv,x);cv.restore()
    im=np.clip(to_np(sf)*GRAIN,0,255)
    k=1.
    if n in FADE_IN:k=min(k,t/.5)
    if FADE_OUT.get(n):k=min(k,(sh['dur']-t)/FADE_OUT[n])
    return (im*max(0,k)).astype(np.uint8)
def seg(n):
    sh=SHOTS[n-1];out=f'{OUT}/seg{n:02d}.mp4';N=int(round(sh['dur']*FPS))
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    for f in range(N):p.stdin.write(frame(n,f/FPS).tobytes())
    p.stdin.close();assert p.wait()==0;os.replace(out+'.tmp.mp4',out);print('seg',n,N,flush=True)
OUT=os.environ.get('OUT',os.path.join(HERE,'out'))
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);a=sys.argv[1:] or ['video'];ns=[int(v) for v in a[1:]] or list(range(1,len(SHOTS)+1))
    print('jami sekund',round(TOTAL,1))
    if a[0]=='sheet':       # har kadrdan 3 lahza
        cells=[]
        for n in ns:
            for k in(.12,.5,.88):
                q=cv2.resize(frame(n,SHOTS[n-1]['dur']*k)[...,::-1],(270,480),interpolation=cv2.INTER_AREA);cv2.putText(q,f'{n}',(8,470),0,.9,(0,255,255),2);cells.append(q)
        for i in range(0,len(cells),24):
            row=cells[i:i+24];row+=[np.zeros_like(row[0])]*(-len(row)%6)
            cv2.imwrite(f'{OUT}/sheet{i//24+1}.jpg',np.vstack([np.hstack(row[j:j+6]) for j in range(0,len(row),6)]))
    else:
        if a[0]!='join':
            with Pool(4) as P_:P_.map(seg,ns,chunksize=1)
        lst=f'{OUT}/list.txt';open(lst,'w').write(''.join(f"file 'seg{s['n']:02d}.mp4'\n" for s in SHOTS))
        if all(os.path.exists(f"{OUT}/seg{s['n']:02d}.mp4") for s in SHOTS):
            subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',f'{OUT}/video.mp4'],check=True);print('video.mp4 tayyor')
