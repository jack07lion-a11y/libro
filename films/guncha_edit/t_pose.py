from props import *;import poses as p,sys
C=Char(112000 if 0 else 200000);studio();cycles(10,(420,560),4)
g,_=glasses(C.ao);ch,cv=chain(P0.astype(float))
from kin import *
F=Fur();S=['hips','cross','relax','fists']
for n in sys.argv[1:]:
    k,view,pr=n.split(':');P=p.base(.4);p.feet(P);p.face(P)
    dict(hips=lambda:p.hips_hands(P),cross=lambda:p.crossed(P),relax=lambda:p.relaxed(P),fists=lambda:p.fists(P),wide=lambda:p.wide(P))[k]();p.eyes(P,.4)
    az={'f':-14,'s':-80,'b':150,'q':-45,'c':-10}[view];a=np.radians(az);tg=(0,0,1.45) if view!='c' else (0,-.4,1.75);r=8.2 if view!='c' else 4.6;loc=(np.sin(a)*r,-np.cos(a)*r,1.7);P.gaze=np.array(loc);W=fk(P);sp=Springs(lambda q:0.);[sp.step(W.copy(),1/30,lambda x:np.zeros(np.shape(x)),P,reset=i==0) for i in range(1)];W=sp.step(W,1/30,lambda x:np.zeros(np.shape(x)),P)
    C.apply(basis(W),P.k,np.zeros((len(G),K,3),np.float32))
    H=W[IX['head']]@INV0[IX['head']];g.matrix_world=Matrix(H.tolist());ch.matrix_world=Matrix((W[IX['chest']]@INV0[IX['chest']]).tolist())
    for o in g.children: o.hide_render='g' not in pr
    ch.hide_render='c' not in pr
    camera(loc,tg,60);shot(gpath.WORK+f'/tp_{k}_{view}_{pr}.png')
