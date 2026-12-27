"""muqova uchun alohida kadr: cover.py kenglik namuna  -> cover_bg.png (fonli), cover_fg.png (faqat G'uncha, shaffof)"""
import sys;AR=sys.argv[1:];sys.argv=['r.py'];from r import *
import edit as E
w,spp=int(AR[0]),int(AR[1]);W_=gpath.WORK
p.GROUND=SM.g;K=5     # 5-kadr o'rnida: ko'zoynak + zanjir
def cp(t):
    P=base(t);feet(P,.12,20);hips_hands(P);face(P,.42,.40,.3,.06);P.rot('head','x',3);P.rot('head','y',4);P.rot('head','z',-5);P.gaze=V3(0,-8,2.2);eyes(P,t);return P
Sp=Springs(lambda q:SM.g(q[0],q[1]));Fu=Fur();wd=make_wind((-3.4,.8,.4),.9,1.1,seed=5);z=np.zeros(len(G))
for i in range(75): T=i/30;Pp=cp(1.);wi=lambda x:wd(x,T);M=Sp.step(fk(Pp),1/30,wi,Pp,reset=i==0);o=Fu.step(M,1/30,wi,z,reset=i==0)
F=Film();setup(spp,w)
F.S={5:{0:(M.astype(np.float32),basis(M).astype(np.float32),Pp.k,o)}};E.SH[5].update(look='dusk',sun=14,acc='gc',fs=5.)
import r as R
a=np.radians(-9);tg=V3(0,0,1.72);pos=V3(np.sin(a)*6.4,-np.cos(a)*6.4,.75);R.cam=lambda f,k:(pos.copy(),tg,40.,0.)
F.set(0,5);shot(W_+'/cover_bg.png');F.set(0,5,True);shot(W_+'/cover_fg.png')
