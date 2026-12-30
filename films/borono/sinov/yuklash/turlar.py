import sys
from qoshin import *
sf=skia.Surface(3600,2400);cv=sf.getCanvas();cv.clear(skia.Color(214,170,140))
def at(x,y,k,fn):cv.save();cv.translate(x,y);cv.scale(k,k);fn(cv);cv.restore()
at(520,1050,.34,velikan);at(1350,1000,.55,lambda c:orgimchak(c,chavandoz=True));at(2250,1000,.6,it);at(3050,420,.45,korshapalak);at(3150,900,.42,ajdar)
at(420,1650,.34,fil);at(1250,1600,.36,manjaniq);at(1900,1650,.27,minora);at(2800,1650,.45,kema);at(3400,1250,.4,pufak)
at(900,2360,.27,adlan_);at(2300,2200,.6,nogora);at(2800,2200,.6,karnay)
sf.makeImageSnapshot().save(sys.argv[1],skia.kPNG)
