"""1-film muqovasi (yangi qo'llar bilan)."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','osh'))
import room
from cast2 import *
from yard import label

def lit(cv,fn,top,bot,y0,y1):
    cv.saveLayer(None,None);fn();cv.drawPaint(fillp('#ffffff',1,0,skia.BlendMode.kSrcATop,lin((0,y0),(0,y1),[top,('#ffffff',0.),bot],[0,.45,1])));cv.restore()
S=2;c=(545,1075,1.17)
im=(room.room(c[2],c,pad=1.)*room.vignette()).astype(np.uint8)
import cv2
im=cv2.resize(im,(W*S,H*S),interpolation=cv2.INTER_CUBIC);a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy();sf=skia.Surface(a);cv=sf.getCanvas();cv.scale(S,S);cv.save();cam_apply(cv,c)
for i in range(18):
    t=math.radians(i*20+4);q=lambda r,d:(560+math.cos(t+d)*r,1120+math.sin(t+d)*r);cv.drawPath(poly([q(200,-.05),q(200,.05),q(1500,.085),q(1500,-.085)]),fillp('#ffe0a0',.16))
D=base2();D.update(x=600,y=1530,s=1.12,al=la('dada',-84,-118),ar=ra('dada',84,-118),hl='open',hR='open',fl=2,fr=2,eyes='tiny',mouth='GASP',bl=(1.7,-.8),br=(1.7,-.8),gx=.7,gy=.5,hy=-8,sweat=.35,turn=.12)
O=base2();O.update(x=285,y=1650,s=1.22,fr=2,al=la('ogil',-50,54),hl='fist',ar=ra('ogil',92,-34),hR='thumb',eyes='half',mouth='SMIRK',bl=(.2,0),br=(1.3,-.3),hr=-6,turn=.1,gx=.5)
room.stand(cv,888,1545,0,seed=5)
lit(cv,lambda:Fig(cv,'dada',D,3).render(),('#7a4a1c',.10),('#ffb050',.16),700,1550)
vase(cv,868,1243,22,.98,1,seed=3)
for ang in(-60,-30,0,30):
    r_=math.radians(ang-20);p=lambda d:(880+math.cos(r_)*d,1085+math.sin(r_)*d);cv.drawPath(curve([p(150),p(205)]),strokep(13,'#fff6dc'))
lit(cv,lambda:Fig(cv,'ogil',O,5).render(),('#7a4a1c',.06),('#ffb050',.14),900,1660)
cv.drawPath(blob(ell(610,1652,82,13)),fillp('#0a0503',.45,6));ball(cv,610,1590,62,-24,1.,90,seed=3)
cv.restore()
for t,sz,y,k in(("UYDA TO'P",170,375,'#ffffff'),("O'YNAMA!",190,548,'#ffd23c')):cv.save();cv.translate(W/2,y);cv.rotate(-3);label(cv,t,sz,0,0,k,34);cv.restore()
cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cover.png'),cv2.resize(a[...,2::-1],(W,H),interpolation=cv2.INTER_AREA))
