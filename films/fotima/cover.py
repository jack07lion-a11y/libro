import os
from film import *
def sc(cv):
    hall(cv,False)
    A(cv,'ahmad',760,1560,1.15,al=(-60,150),ar=(60,150),mouth='SMILE',eyes='happy')
    A(cv,'fotima',350,1620,1.05,al=(-20,70),ar=(20,70),fl=2,fr=2,mouth='SMILE',eyes='dot')
    photo(cv,225,905,.8,-8)
sf=skia.Surface(W,H);cv=sf.getCanvas();cv.save();cam_apply(cv,(540,1100,1.12));sc(cv);cv.restore()
for t,sz,y,c in(("YAXSHILIK",170,370,'#ffffff'),("QAYTADI",190,560,'#ffd23c')):
    cv.save();cv.translate(W/2,y);cv.rotate(-3);label(cv,t,sz,0,0,c,sz*.18);cv.restore()
out=os.environ.get('OUT','out');cv2.imwrite(f'{out}/cover.jpg',np.clip(to_np(sf)*GRAIN,0,255).astype(np.uint8)[...,::-1],[1,92])
