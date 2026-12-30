from qush import *
import time
t=time.time(); S=skia.Surface(1920,1080); cv=S.getCanvas()
P=[dict(rz=0),dict(rz=90),dict(rz=-45,head=(0,20,0)),dict(rz=200),dict(rz=20,wing=1,beak=.6),dict(rz=70,lie=1,eye=0,dull=True),dict(rz=-30,puff=1.2,wing=.4,eye=.3,beak=.7,brow=-1),dict(rz=100,wing=1)]
for i,p in enumerate(P):
    x,y=i%4*480,i//4*540; cv.save(); cv.clipRect(skia.Rect.MakeXYWH(x,y,480,540)); cv.clear(C((206,190,160))) ; cv.translate(x-960+240,y-540+270)
    G.cam=Cam((0,40,330),(0,18 if not p.get('lie') else 5,0),30); G.cam.f=2150 if not p.get('wing',0)>.9 else 1300
    if p.get('wing',0)<.9: seg(cv,[V(-30,-1.6,0),V(30,-1.6,0)],3,(110,70,40))
    q=Parrot((0,0,0),sc=1,**p); q.draw(cv); cv.restore()
S.makeImageSnapshot().save('/tmp/claude-0/s/420907477721/scratchpad/tq.png'); print(time.time()-t)
