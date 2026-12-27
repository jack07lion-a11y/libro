"""quloq, dum, yung simulyatsiyasi. sekinlashgan vaqt bilan birga. sim.py [kadrlar]"""
import sys,pickle;from edit import *;import summit_g as sg
p.GROUND=sg.g;EXT={1:(10,10)}          # extra frames before / after a shot, for the mask transitions
def run(k):
    a,b=CUT[k],CUT[k+1];e0,e1=EXT.get(k,(0,0));Sp=Springs(lambda q:sg.g(q[0],q[1]));F=Fur();wd=make_wind(*WIND[k][:1],*WIND[k][1:],seed=k);w=lambda x:wd(x,T+k*3.1);out={};z=np.zeros(len(G));t0=tau(a-e0,k)
    for i in range(-40,0): T=t0+i/30;P=pose(t0,k);W=Sp.step(fk(P),1/30,w,P,reset=i==-40);F.step(W,1/30,w,z,reset=i==-40)
    pt=T
    for f in range(a-e0,b+e1):
        T=tau(f,k);dt=float(np.clip(T-pt,.003,.12));pt=T;P=pose(T,k);n=2 if dt>.05 else 1;P0_=fk(P)
        for q in range(n): W=Sp.step(P0_.copy(),dt/n,w,P);o=F.step(W,dt/n,w,z)
        assert np.isfinite(o).all(),(k,f);out[f]=(W.astype(np.float32),basis(W).astype(np.float32),P.k,o.astype(np.float16))
    pickle.dump(out,open(gpath.WORK+f'/s{k:02d}.pkl','wb'));return k
import gpath
if __name__=='__main__':
    [print(run(int(x)),flush=True) for x in sys.argv[1].split(',')]
