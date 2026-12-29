import sys; from tana import *
def run(out,poses,dogs=(),W=1920,H=1080,cam=None):
    s=skia.Surface(W,H); cv=s.getCanvas(); cv.clear(C((226,190,140))); G.cam=cam or Cam((0,120,900),(0,95,0),16)
    for i,(x,p) in enumerate(poses): LW[0]=2*float(G.cam.k(V(x,90,0))[0])**.5; m=Man(dict(p,x=x)); m.draw(cv)
    for x,p in dogs: Dog(dict(p,x=x)).draw(cv)
    s.makeImageSnapshot().save(out,skia.kPNG)
if __name__=='__main__':
    A=[(-190,dict(yaw=0)),(-125,dict(yaw=45,walk=1,ph=.1)),(-50,dict(yaw=90,walk=1,ph=.35)),(20,dict(yaw=180,hat=0)),
       (95,dict(yaw=60,hat=0,h=52,pf=-10,bp=35,pp=15,ff=22,gf=-18,gp=50,rf=45,ru=-20,rs=5,lf=40,lu_=-30,ls=5,rc=.05,lc=.8,rwr=90,mo=.6,bi=8,sm=.5)),
       (180,dict(yaw=-60,h=80,pf=-22,bp=-14,ff=26,gf=-4,fp=0,hat=2,rf=40,ru=-8,rs=0,lf=28,lu_=-18,ls=2,rc=.95,lc=.95,rth=1,lth=1,mo=.3,lt=.6,bi=-6))]
    run(sys.argv[1],A)
