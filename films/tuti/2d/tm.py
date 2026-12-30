from savdo import *
from qush import Parrot
import time
t=time.time(); S=skia.Surface(1920,1080); cv=S.getCanvas()
P=[dict(rz=0,mood=.8),dict(rz=50,lh=(45,125,30),mood=.3),dict(rz=-90,walk=1,ph=.1),dict(rz=165),dict(rz=20,sit=1,mood=-1,head=(18,0,0)),dict(rz=10,mood=-1,tear=1,face=1),dict(rz=35,mood=.2,mouth=1,face=1),dict(rz=-75,mood=1,face=1,eye=.6)]
for i,p in enumerate(P):
    x,y=i%4*480,i//4*540; cv.save(); cv.clipRect(skia.Rect.MakeXYWH(x,y,480,540)); cv.clear(C((206,190,160))) ; cv.translate(x-960+240,y-540+270)
    f=p.pop('face',0); G.cam=Cam((0,170,300),(0,160,0),30) if f else Cam((0,130,600),(0,88 if not p.get('sit') else 60,0),30); G.cam.f=1700 if f else 1500
    LW[0]=3 if f else 2.0
    Merchant((0,0,0),**p).draw(cv); cv.restore()
S.makeImageSnapshot().save('/tmp/claude-0/s/420907477721/scratchpad/tm.png'); print(time.time()-t)
