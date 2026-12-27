"""Instagram muqovasi 9:16; hamma muhim narsa o'rtadagi 3:4 ichida (y 240-1680)."""
from film import *
sys.path.insert(0,'.')
def big(cv,t,sz,y,c,ol=34,rot=-3):
    cv.save();cv.translate(W/2,y);cv.rotate(rot);label(cv,t,sz,0,0,c,ol);cv.restore()
def main():
    S=2;global W,H
    c=(540,1028,1.66);im=yard(c[2]*1.0,c[:2],1.)
    im=(im*VIG).astype(np.uint8);im=cv2.resize(im,(W*S,H*S),interpolation=cv2.INTER_CUBIC)
    a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy();sf=skia.Surface(a);cv=sf.getCanvas();cv.scale(S,S);cv.save();cam_apply(cv,c)
    # nurlar
    for i in range(18):
        t=math.radians(i*20+4);x,y=540,1090;P=[(x+math.cos(t-.05)*230,y+math.sin(t-.05)*230),(x+math.cos(t+.05)*230,y+math.sin(t+.05)*230),(x+math.cos(t+.085)*1300,y+math.sin(t+.085)*1300),(x+math.cos(t-.085)*1300,y+math.sin(t-.085)*1300)];cv.drawPath(poly(P),fillp('#ffd98a',.17))
    p,sd=pose(OSH,150,o);p['sweat']=.35
    steam(cv,540,1330,40,7,1.25);cat(cv,262,1262,0,'wide',26)
    lit(cv,lambda:Fig(cv,o,p,sd).render(None),('#1d5a80',.13),('#ff8a2a',.30),820,1400);qozon(cv,3,1.);jarlid(cv,652,1246,28)
    r_=np.random.default_rng(3)
    for i in range(60):t=r_.uniform(math.pi,2*math.pi);d=r_.uniform(170,340);e=blob(ell(564+math.cos(t)*d,1335+math.sin(t)*d*.42,6.5,6.5));cv.drawPath(e,fillp('#ffffff'));cv.drawPath(e,strokep(3))
    cv.restore();big(cv,'TUZI',200,415,'#ffffff');big(cv,'SAL KAM...',186,592,'#ffd23c')
    cv2.imwrite('cover.png',cv2.resize(a[...,2::-1],(W,H),interpolation=cv2.INTER_AREA))
main()
