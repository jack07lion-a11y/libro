from sheet import *
S=sys.argv[1]
A=[(-170,dict(yaw=75,hat=1,walk=1,ph=.8)),
   (-80,dict(yaw=60,hat=0,h=52,pf=-10,bp=35,pp=15,ff=22,gf=-18,gp=50,rf=45,ru=-20,rs=5,lf=40,lu_=-30,ls=5,rc=.05,lc=.8,rwr=90,mo=.6,bi=8,sm=.5)),]
D=[(40,dict(yaw=70,ear=.2)),(140,dict(yaw=60,ch=12,ph=11,lie=1,hf=24,hu=2,hp=8,a1f=22,a2f=20,b1f=22,b2f=20,spr=2,tail=-10,lu=.45,bi=5,bo=-3,sadl=.6)),(-10,dict(z=60,yaw=0,ch=40,ph=22,len=34,b1f=16,b2f=16,mo=.6,ton=.8,ear=.5,bi=4,bo=4)),(190,dict(z=-60,yaw=-100,walk=1,wph=.3,mo=.4,ton=.5,tail=50))]
run(S+'/b.png',A,D)
# yaqin yuz va qo'l
s=skia.Surface(1920,1080); cv=s.getCanvas(); cv.clear(C((226,190,140))); G.cam=Cam((0,165,300),(0,160,0),17); LW[0]=2*float(G.cam.k(V(0,160,0))[0])**.5
Man(dict(x=-48,yaw=-20,hy=0,rf=22,ru=0,rs=0,rwx=-40,rc=.1,rsp=1,rth=0,mo=.0,sm=.8,lu=.25)).draw(cv); Man(dict(x=48,yaw=25,hy=0,hat=0,rf=26,ru=-6,rs=2,lf=26,lu_=-6,ls=2,rwr=-60,lwr=-60,rc=.35,lc=.35,rsp=.1,lsp=.1,bi=9,bo=-2,sadl=.7,lu=.3,sm=-.6,sweat=2)).draw(cv)
s.makeImageSnapshot().save(S+'/c.png',skia.kPNG)
