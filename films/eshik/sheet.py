from cast import *; import sys
s=skia.Surface(1920,1360); cv=s.getCanvas(); cv.clear(C(hx('d9b98a')))
for i,y in enumerate((0,35,70,110,180)):
    BOIL[0]=i; chol(cv,dict(x=200+i*380-60,y=690,by=y*.8,yaw=y,hold=1 if i==1 else 0,cap=i==3,glove=i==3))
    bola(cv,dict(x=380+i*380-60,y=690,by=y,yaw=y))
cv.save(); cv.translate(0,1130); 
E1=[dict(lt=1,bi=-9,bo=9,mo=.8,lu=.2,ll=.2,gx=-.5),dict(bi=13,bo=-3,lu=.12,gy=.7,pitch=14,yaw=-20),dict(sm=1,must=1,bi=8,bo=6,ll=.5,lu=.1,mo=.4,cap=1,yaw=-25),dict(lu=1,bi=-2)]
for i,e in enumerate(E1): cholhead(cv,np.array([140+i*220,0]),{**CH0,**e,'hs':1.35})
E2=[dict(lu=0,es=1.12,ps=.6,bi=12,bo=8,mo=.35,mw=.7,sm=-.4,yaw=25),dict(sm=1,mo=.25,mw=1.25,bi=11,bo=-2,sweat=.4,yaw=30,pitch=-14,gy=-.6,gx=.4),dict(sm=-1,bi=13,bo=-6,lu=.35,gy=.8,pitch=16,yaw=-35),dict(sm=1,mo=.9,mw=1.3,ll=.35,bi=8,bo=8,yaw=-20)]
for i,e in enumerate(E2): bolahead(cv,np.array([1040+i*230,0]),{**BO0,**e,'hs':1.35})
cv.restore(); s.makeImageSnapshot().save(sys.argv[1])
