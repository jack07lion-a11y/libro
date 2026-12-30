"""O'yin ikonining 3 varianti (1024x1024, chetigacha to'la: APK o'zi yumaloqlaydi). python3 ikon.py <papka>"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
from uslub import *
N=1024
def nur(cv,x,y,a,b,n=14,ph=0,al=1):
    for i in range(n):
        q=ph+i*2*math.pi/n;d=math.pi/n*.5;cv.drawPath(poly([(x,y),(x+1500*math.cos(q-d),y+1500*math.sin(q-d)),(x+1500*math.cos(q+d),y+1500*math.sin(q+d))]),fillp(a if i%2 else b,al))
def fon(cv,c):cv.drawPath(R(-20,-20,1064,1064),fillp('#ffffff',shader=lin2((0,0),(0,N),c)))
def yor(cv,x,y,r,c,a):cv.drawPath(blob(ell(x,y,r,r,n=24)),fillp(c,a,r*.45))
def chet(cv,c):      # pastdan qorayish: rasm chuqur ko'rinsin
    cv.drawPath(R(-20,640,1064,420),fillp('#ffffff',shader=skia.GradientShader.MakeLinear([(0,640),(0,1024)],[skia.Color(*c,0),skia.Color(*c,190)])))
def uchqun(cv,sd,c,n=26):
    g=np.random.default_rng(sd)
    for _ in range(n):x,y,r=g.uniform(0,N),g.uniform(0,N),g.uniform(3,10);cv.drawPath(blob(ell(x,y,r,r)),fillp(c,g.uniform(.5,1)))
def i1(cv):          # sarkarda yuzi, hayqiriq
    fon(cv,['#e8361f','#ff7a1e','#ffc23a']);nur(cv,512,560,'#ffd24a','#ff9a2a',11,.1,.55);yor(cv,512,520,360,'#fff0b0',.8);uchqun(cv,3,'#fff0b0')
    ch(cv,462,1840,2.36,'sarkarda',dict(al=(-150,40),ar=(160,60),lean=0),yell=True,shw_=False)
def i2(cv):          # sarkarda va jirkanch yuzma-yuz
    A=poly([(-20,-20),(600,-20),(470,1064),(-20,1064)]);B=poly([(600,-20),(1064,-20),(1064,1064),(470,1064)])
    for P,c,x,a,b in((A,['#ff9a2a','#e0321f'],200,'#ffd24a','#ffb040'),(B,['#4a2a7a','#1a1030'],850,'#7a4ab0','#5a3490')):
        cv.save();cv.clipPath(P,True);fon(cv,c);nur(cv,x,480,a,b,12,.2,.45);yor(cv,x,470,300,b,.6)
        if P is A:ch(cv,236,1500,1.80,'sarkarda',dict(al=(-150,40),ar=(160,60),lean=4),yell=False,shw_=False)
        else:ch(cv,812,1400,1.86,'jir',dict(al=(-150,40),ar=(160,60),lean=4),None,0,-1,shw_=False)
        cv.restore()
    Z=poly([(626,-30),(578,-30),(500,500),(546,500),(446,1060),(494,1060),(586,470),(540,470)]);cv.drawPath(Z,strokep(40,INK));cv.drawPath(Z,fillp('#fff2a0'))
def i3(cv):          # belgi: quyoshli qalqon va ikki nayza
    fon(cv,['#5a0f1c','#a81e28','#e2452a']);nur(cv,512,512,'#c8302a','#8a1420',14,.1,.6);yor(cv,512,500,430,'#ffb040',.75);uchqun(cv,8,'#ffd070',18)
    for sg in(-1,1):cv.save();cv.translate(512,540);cv.scale(sg,1);cv.rotate(-52);cv.translate(-60,0);cv.scale(1.95,3.4);JAV(cv);cv.restore()
    cv.save();cv.translate(512,528);cv.scale(1.72,1.72);qalqon(cv,0,-6,262,380,NAVY);cv.restore()
    for k in range(3):       # maxluq tirnog'i qoldirgan iz
        x,y=560+k*62,300+k*34;P=blob([(x+34,y),(x+6,y+110),(x-50,y+250),(x-14,y+130)],.6);cv.drawPath(P,strokep(20,INK));cv.drawPath(P,fillp('#8dff5a'))
if __name__=='__main__':
    o=sys.argv[1]
    for i,f in enumerate((i1,i2,i3),1):
        sf=skia.Surface(N,N);cv=sf.getCanvas();f(cv);sf.makeImageSnapshot().save(f'{o}/ikon{i}.png',skia.kPNG)
