"""The valley: mountains, waterfalls, river, forest, timber village, fires.  Everything is generated here."""
from lib import *
from scipy.ndimage import gaussian_filter
CAM=(.35,-14.2,1.35);TGT=(-.15,0,5.05);HF=46.
rg=np.random.default_rng(11)
def vnoise(x,y,seed=0):
    xi,yi=np.floor(x).astype(np.int64),np.floor(y).astype(np.int64);xf,yf=x-xi,y-yi;sm=lambda t:t*t*t*(t*(t*6-15)+10)
    def h(a,b): n=(a*374761393+b*668265263+seed*1274126177)&0xffffffff;n=((n^(n>>13))*1274126177)&0xffffffff;return ((n^(n>>16))&0xffff)/65535.
    u,v=sm(xf),sm(yf);return (h(xi,yi)*(1-u)+h(xi+1,yi)*u)*(1-v)+(h(xi,yi+1)*(1-u)+h(xi+1,yi+1)*u)*v
def fbm(x,y,o=6,s=0,g=.5): 
    a,t,A=0,0,1.
    for i in range(o): a=a+A*vnoise(x*2**i+17.3*i,y*2**i-9.1*i,s+i);t+=A;A*=g
    return a/t
def ridged(x,y,o=7,s=0):
    a,A,t,w=0,1.,0,1.
    for i in range(o): n=(1-np.abs(2*vnoise(x*2**i+31.7*i,y*2**i+5.3*i,s+i)-1))**2;a=a+A*n*w;w=np.clip(n*1.6,0,1);t+=A;A*=.5
    return a/t
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
RV=np.array([(-30,64),(-23,46),(-15,31),(-10.5,18),(-8.6,8),(-7.4,1),(-5.6,-4.4),(-2.2,-7.6),(2.2,-8.7),(6.5,-8.3),(12,-6.6),(24,-5)],float)
from scipy.interpolate import CubicSpline as CS
_s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(RV,axis=0),axis=1))];RC=CS(_s,RV)(np.linspace(0,_s[-1],500));RS=np.linspace(0,_s[-1],500)
from scipy.spatial import cKDTree
RT=cKDTree(RC)
def river(x,y):
    d,i=RT.query(np.stack([np.ravel(x),np.ravel(y)],1));w=np.interp(RS[i],[0,40,70,100],[2.6,1.9,1.45,1.7]);return d.reshape(np.shape(x)),RS[i].reshape(np.shape(x)),w.reshape(np.shape(x))
FALLS=[(-21.,68.,9.,33.),(15.,82.,6.5,38.)]       # x, y of the cliff edge, width, height
def H(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float)
    n=(fbm(x*.35,y*.35,5,3)-.5)*.55*sst(3,9,np.hypot(x,y-.8)+0*x)+(fbm(x*1.8,y*1.8,4,8)-.5)*.10
    side=np.abs(x+2-.05*y)-(12.5+.27*np.maximum(y,0)+4*(fbm(y*.05,x*0+3.3,3,5)-.5));z=n+np.maximum(side,0)**1.25*.36*(.6+.8*fbm(x*.08,y*.08,4,21))
    # cliff terrace with waterfalls, then peaks
    e=66+12*(fbm(x*.035,x*0+1.7,4,31)-.5)+.25*np.abs(x)*0
    for fx,fy,fw,fh in FALLS: k=np.exp(-((x-fx)/9)**2);e=e*(1-k)+fy*k
    cl=sst(0,7.5,y-e+3*(fbm(x*.25,y*.25,4,40)-.5));hc=27+16*fbm(x*.03+4,y*.02,4,33)
    for fx,fy,fw,fh in FALLS: k=np.exp(-((x-fx)/7)**2);hc=hc*(1-k)+fh*k
    z=z+cl*hc*(1+.16*(ridged(x*.09,y*.09,5,44)-.5))
    far=np.maximum(y-88,0);pk=ridged(x*.0095+2.35,y*.0085+.4,8,52);z=z+sst(0,95,far)*pk**1.25*150*(1+.0009*far)*(.55+.45*sst(0,40,np.abs(x-6)))
    for fx,fy,fw,fh in FALLS: z=z-2.2*np.exp(-((x-fx)/(fw*.62))**4)*sst(-1,3,y-e)*(1-sst(30,60,y-e))
    d,_,w=river(x,y);z=z-(.62+.10*(fbm(x*2,y*2,3,60)-.5))*(1-sst(w*.72,w*1.28,d))*(y<66);bank=np.exp(-((d-w*1.25)/.5)**2)*.10*(y<60);return z+bank
WZ=-.26
def terrain_mat():
    s=NT('terrain');g=s.n('NewGeometry');P=g.outputs['Position'];nz=s.xyz(g.outputs['Normal'])[2];z=s.xyz(P)[2];y=s.xyz(P)[1]
    n1=s.noise(P,.35,8.,.62);n2=s.noise(P,2.6,8.,.65);n3=s.noise(P,14.,6.,.65);far=s.rng(y,20,80)
    mud=s.ramp(n2,[(.30,(.020,.014,.010)),(.52,(.052,.037,.025)),(.72,(.090,.068,.047))]);gr=s.ramp(s.noise(P,1.4,7.,.7),[(.30,(.012,.018,.007)),(.55,(.030,.040,.014)),(.75,(.065,.062,.026))])
    st=s.vm('MULTIPLY',P,(1,1,3.2));rn=s.noise(st,.22,10.,.68,.4);rock=s.ramp(rn,[(.28,(.020,.021,.024)),(.50,(.075,.073,.072)),(.74,(.17,.165,.16))]);sn=(.62,.68,.78,1)
    gm=s.math('MULTIPLY',s.rng(n1,.43,.56),s.rng(nz,.70,.90));tr=s.attr('tramp');gm=s.math('MULTIPLY',gm,s.math('SUBTRACT',1.,tr));c=s.mix(gm,mud,gr);rk=s.rng(s.math('ADD',nz,s.math('MULTIPLY',s.math('SUBTRACT',rn,.5),.35)),.80,.62);c=s.mix(rk,c,rock)
    snow=s.math('MULTIPLY',s.rng(s.math('ADD',z,s.math('MULTIPLY',s.math('SUBTRACT',n1,.5),60.)),52,74),s.rng(s.math('ADD',nz,s.math('MULTIPLY',s.math('SUBTRACT',rn,.5),.5)),.42,.66));c=s.mix(snow,c,sn);s.l(c,s.b.inputs['Base Color'])
    wet=s.attr('wet');s.l(s.math('SUBTRACT',s.math('ADD',.72,s.math('MULTIPLY',n3,.25)),s.math('MULTIPLY',wet,.55)),s.b.inputs['Roughness'])
    b1=s.n('Bump',{'Height':s.math('ADD',s.math('MULTIPLY',n2,1.),s.math('MULTIPLY',n3,.35)),'Strength':.8,'Distance':.10}).outputs[0];b2=s.n('Bump',{'Height':rn,'Strength':s.math('MULTIPLY',rk,1.),'Distance':2.2,'Normal':b1}).outputs[0];s.l(b2,s.b.inputs['Normal']);return s.m
def loopcoord(s,z,Lz,k,t):
    """noise coordinates that repeat exactly after the 18 s loop while travelling along z ; t = driven value 0..1"""
    a=s.math('MULTIPLY',s.math('SUBTRACT',s.math('DIVIDE',z,Lz),s.math('MULTIPLY',t,float(k))),2*math.pi);r=Lz/(2*math.pi);return s.math('MULTIPLY',s.math('COSINE',a),r),s.math('MULTIPLY',s.math('SINE',a),r)
TV=[]
def tval(s): x=s.n('Value');TV.append(x);return x.outputs[0]
def set_time(f):
    for v in TV: v.outputs[0].default_value=(f%432)/432.
def water_mat():
    s=NT('water');t=tval(s);u=s.attr('along');v=s.attr('across');a,b=loopcoord(s,u,26.,14,t);p=s.comb(a,b,v);a2,b2=loopcoord(s,u,13.,20,t)
    n=s.math('ADD',s.noise(p,1.7,5.,.55,.5),s.math('MULTIPLY',s.noise(s.comb(a2,b2,v),5.5,4.,.6,.4),.38));s.b.inputs['Base Color'].default_value=(.010,.016,.018,1);s.b.inputs['Roughness'].default_value=.07;s.b.inputs['Specular IOR Level'].default_value=.75
    rp=s.attr('ring');s.l(s.n('Bump',{'Height':s.math('ADD',n,rp),'Strength':.62,'Distance':.13}).outputs[0],s.b.inputs['Normal'])
    fo=s.math('MULTIPLY',s.rng(n,.80,.92),s.math('ADD',.10,s.math('MULTIPLY',s.attr('edge'),.9)));s.l(s.mix(fo,(.010,.016,.018,1),(.42,.47,.52,1)),s.b.inputs['Base Color']);s.l(s.math('ADD',.07,s.math('MULTIPLY',fo,.6)),s.b.inputs['Roughness']);return s.m
def fall_mat():
    s=NT('fall');t=tval(s);u=s.attr('along');v=s.attr('across');a,b=loopcoord(s,u,40.,9,t);n=s.noise(s.comb(s.math('MULTIPLY',a,.26),s.math('MULTIPLY',b,.26),s.math('MULTIPLY',v,1.5)),1.5,7.,.66,.35);e=s.attr('edge')
    al=s.math('MULTIPLY',s.rng(s.math('ADD',n,s.math('MULTIPLY',e,-.42)),.27,.50),1.);s.l(s.ramp(n,[(.35,(.30,.36,.44)),(.62,(.80,.86,.93))]),s.b.inputs['Base Color']);s.b.inputs['Roughness'].default_value=.6;s.l(al,s.b.inputs['Alpha']);s.b.inputs['Emission Color'].default_value=(.45,.6,.85,1);s.b.inputs['Emission Strength'].default_value=.06;return s.m
def fire_mat():
    s=NT('fire');t=tval(s);uv=s.attr('fuv','Vector');x,z,q=s.xyz(uv);rnd=s.n('ObjectInfo').outputs['Random'];z2=s.math('ADD',z,s.math('MULTIPLY',rnd,7.));a,b=loopcoord(s,z2,3.,13,t);p=s.comb(a,b,s.math('ADD',s.math('MULTIPLY',x,1.),s.math('ADD',q,s.math('MULTIPLY',rnd,30.))))
    w=s.noise(p,1.6,2.,.5);xx=s.math('ADD',x,s.math('MULTIPLY',s.math('SUBTRACT',w,.5),s.math('MULTIPLY',z,1.3)));n=s.noise(s.comb(a,b,s.math('ADD',xx,s.math('ADD',q,s.math('MULTIPLY',rnd,30.)))),2.7,5.,.6,.5)
    sh=s.math('SUBTRACT',1.,s.math('POWER',s.math('ABSOLUTE',s.math('DIVIDE',xx,s.math('MAXIMUM',s.math('SUBTRACT',1.02,s.math('MULTIPLY',z,.85)),.05))),2.));d=s.math('MULTIPLY',s.rng(s.math('ADD',s.math('MULTIPLY',n,1.15),s.math('SUBTRACT',s.math('MULTIPLY',sh,.55),s.math('MULTIPLY',z,.62))),.52,.86),s.rng(z,0,.06))
    em=s.n('Emission',{'Color':s.ramp(d,[(0,(.5,.03,.0)),(.35,(1,.16,.012)),(.7,(1,.42,.07)),(1,(1,.72,.30))]),'Strength':s.math('MULTIPLY',s.math('POWER',d,1.4),6.5)}).outputs[0];tr=s.n('BsdfTransparent').outputs[0];ad=s.n('AddShader');s.l(em,ad.inputs[0]);s.l(tr,ad.inputs[1]);s.l(ad.outputs[0],s.out.inputs[0]);s.m.cycles.emission_sampling='NONE';return s.m
def wood_mat(name,c1,c2,c3,moss=.5):
    s=NT(name);lc=s.attr('lc','Vector');rn=s.attr('rnd');g=s.noise(s.vm('MULTIPLY',lc,(2.,26.,26.)),1.6,8.,.68,.7);b=s.noise(lc,2.4,5.);c=s.ramp(g,[(.30,c1),(.52,c2),(.72,c3)]);c=s.mix(1.,c,s.ramp(rn,[(0,(.42,.42,.45)),(1,(1.35,1.2,1.05))]),'MULTIPLY');c=s.mix(s.math('MULTIPLY',s.rng(b,.5,.68),moss),c,(.030,.038,.014,1));s.l(c,s.b.inputs['Base Color']);s.b.inputs['Roughness'].default_value=.80;s.l(s.n('Bump',{'Height':g,'Strength':.9,'Distance':.03}).outputs[0],s.b.inputs['Normal']);return s.m
# --------------------------------------------------------------- timber
class Timber:
    def __init__(s,seed): s.V=[];s.F=[];s.lc=[];s.r=[];s.n=0;s.q=np.random.default_rng(seed)
    U=np.array([(x,y,z) for x in np.linspace(-1,1,5) for y in(-1,1) for z in(-1,1)],float)
    Q=[]
    for i in range(4): a=i*4;Q+=[(a,a+1,a+5,a+4),(a+3,a+2,a+6,a+7),(a+1,a+3,a+7,a+5),(a+2,a,a+4,a+6)]
    Q+=[(0,2,3,1),(16,17,19,18)];Q=np.array(Q)
    def board(s,a,b,w,t,up=(0,0,1),jag=.6,j=.012):
        q=s.q;a,b=np.array(a,float)+q.normal(0,j,3),np.array(b,float)+q.normal(0,j,3);d=b-a;L=np.linalg.norm(d);d/=L;sd=np.cross(up,d);sd/=np.linalg.norm(sd)+1e-9;n=np.cross(d,sd);U=s.U;x=U[:,0]*L/2;e=np.abs(U[:,0])>.9;x=x+np.sign(U[:,0])*e*q.normal(0,1,20)*w*jag*.35;k=1+.10*np.sin(U[:,0]*2.3+q.random()*6);y=U[:,1]*w/2*k;z=U[:,2]*t/2*(1+.2*np.sin(U[:,0]*3+q.random()*6))+.014*L*np.sin(U[:,0]*1.6+q.random()*6)
        s.V.append((a+b)/2+x[:,None]*d+y[:,None]*sd+z[:,None]*n);s.F.append(s.Q+s.n);o=q.random(3)*20;s.lc.append(np.stack([x,y,z],1)+o);s.r.append(np.full(20,q.random()));s.n+=20
    def out(s): return np.concatenate(s.V),np.concatenate(s.F),np.concatenate(s.lc),np.concatenate(s.r)
def house(seed,w=3.2,d=4.2,h=1.9,ridge=2.1,ruin=0.,wreck=False):
    T=Timber(seed);q=T.q;W,D=w/2,d/2;win=[];bw=.17
    skip=lambda p:q.random()<ruin*p
    openings=[(-1,'y',.0,.0,1.35,.36)]     # door on front (-y)
    def wall(ax,sg):
        L=W if ax=='y' else D;n=int(2*L/bw)
        ho=[]
        if ax=='y' and sg<0: ho=[(-.45*W,0,1.30,.33),(.45*W,.75,1.25,.24)]
        elif ax=='x': ho=[(-.45*D,.75,1.25,.24),(.4*D,.75,1.25,.24)]
        for i in range(n):
            u=-L+(i+.5)*2*L/n
            if skip(.45): continue
            segs=[(0,h)]
            for c,z0,z1,hw in ho:
                if abs(u-c)<hw: segs=[(0,z0),(z1,h)]
            for z0,z1 in segs:
                if z1-z0<.05: continue
                top=z1-(q.random()*h*.7*ruin if z1==h else 0)
                if ax=='y': top2=top+(ridge*(1-abs(u)/W)*.96 if z1==h and not ruin>.5 else 0);T.board((u,sg*D,z0),(u,sg*D,top2),2*L/n*1.03,.045,(0,1,0))
                else: T.board((sg*W,u,z0),(sg*W,u,top),2*L/n*1.03,.045,(1,0,0))
        for c,z0,z1,hw in ho: win.append((ax,sg,c,z0,z1,hw))
        for zz in(.12,h*.98):
            if ax=='y': T.board((-L-.1,sg*(D+.05),zz),(L+.1,sg*(D+.05),zz),.15,.11)
            else: T.board((sg*(W+.05),-L-.1,zz),(sg*(W+.05),L+.1,zz),.15,.11)
        if ax=='x': T.board((sg*(W+.06),-L*.95,.15),(sg*(W+.06),-L*.15,h),.12,.08,(1,0,0));T.board((sg*(W+.06),L*.95,.15),(sg*(W+.06),L*.15,h),.12,.08,(1,0,0))
        elif sg<0: T.board((-L*.95,-(D+.06),h),(0,-(D+.06),h+ridge*.92),.10,.07,(0,1,0));T.board((L*.95,-(D+.06),h),(0,-(D+.06),h+ridge*.92),.10,.07,(0,1,0))
    for ax in'xy':
        for sg in(-1,1): wall(ax,sg)
    for x in(-W,W):
        for y in(-D,0,D): T.board((x,y,-.2),(x,y,h+.05),.19,.19,(0,1,0))
    for y in np.linspace(-D-.25,D+.25,7):
        for sg in(-1,1):
            if not skip(.3): T.board((sg*(W+.35),y,h-.28),(0,y,h+ridge),.11,.10,(0,1,0))
    T.board((0,-D-.4,h+ridge),(0,D+.4,h+ridge),.14,.13)
    rows=11;cols=int((2*D+.9)/.21);sl=np.hypot(W+.45,ridge+.3)
    for sg in(-1,1):
        for r in range(rows):
            for c in range(cols):
                y=-D-.42+(c+.5+.5*(r%2)*.6)*.21
                if skip(.75) or (ruin and vnoise(np.array(y*1.1+sg*9.),np.array(r*.35),seed)<ruin*.75): continue
                a=r/rows;b=min((r+1.65)/rows,1.02);P=lambda t:np.array([sg*(W+.45)*(1-t),y,h-.34+(ridge+.36)*t+.06])
                nrm=np.array([sg*(ridge+.36),0,W+.45])/sl;o=nrm*(.035-.0);T.board(P(a)+o*1.6,P(b)+o*.2,.205,.028,tuple(nrm),.9,.010)
    if wreck:
        for _ in range(60): p=np.array([q.normal(0,W*1.2),q.normal(0,D*1.1),.05+q.random()*.5]);dr=np.array([q.normal(),q.normal(),q.normal(0,.35)]);dr/=np.linalg.norm(dr);T.board(p,p+dr*q.uniform(.6,2.2),q.uniform(.08,.2),.05)
    return T,win,(W,D,h,ridge)
def tree(seed,ht=11.,dens=1.):
    q=np.random.default_rng(seed);V=[];F=[];C=[];n=0;m=9;K=14;lean=q.normal(0,.03,2)
    zs=np.linspace(0,1,K);a=np.linspace(0,2*np.pi,m,endpoint=False);cx=lambda z:np.array([lean[0]*z*ht+.05*np.sin(z*5+seed),lean[1]*z*ht])
    for z in zs: r=.022*ht*(1-z)**.8+.02;r*=1+.5*np.exp(-z*30);c=cx(z);V.append(np.stack([c[0]+r*np.cos(a),c[1]+r*np.sin(a),np.full(m,z*ht)],1))
    I=np.arange(K*m).reshape(K,m);F.append(np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4));C.append(np.zeros(K*m));n=K*m
    z=.13+q.random()*.05
    while z<.985:
        nb=int(q.integers(5,8));R=.23*ht*(1-z)**.78*(.75+.5*q.random())+.12
        for b in range(nb):
            if q.random()>dens: continue
            th=2*np.pi*(b/nb+q.random()*.25)+z*40;L=R*q.uniform(.7,1.15);dirv=np.array([np.cos(th),np.sin(th),0]);sd=np.array([-np.sin(th),np.cos(th),0]);k=max(int(L/.17),4);u=np.linspace(.08,1,k);dr=.10+.38*(1-z);sag=lambda u:-dr*L*u**1.5+.10*L*u**4;c=cx(z);B=np.array([c[0],c[1],z*ht])+dirv*(u*L)[:,None]+np.array([0,0,1])*sag(u)[:,None]
            for sgn in(-1,1):         # needle sprays on both sides, drooping
                ln=.34*L*(1-u*.72)*(.6+.8*q.random(k))+.10;tip=B+sd*(sgn*ln)[:,None]*.80+dirv*(ln*.55)[:,None]-np.array([0,0,1])*(ln*q.uniform(.25,.7,k))[:,None];w=.115+.05*q.random(k)
                P=np.stack([B-dirv*w[:,None]*.75,B+dirv*w[:,None]*.75,tip+dirv*w[:,None]*.25,tip-dirv*w[:,None]*.30],1).reshape(-1,3);V.append(P);F.append(np.arange(4*k).reshape(k,4)+n);C.append(np.full(4*k,.35+.65*q.random()));n+=4*k
            w=.05;P=np.concatenate([B-sd*w*1.6,B+sd*w*1.6]);V.append(P);i=np.arange(k-1);F.append(np.stack([i,i+1,i+1+k,i+k],1)+n);C.append(np.full(2*k,.4));n+=2*k
        z+=(.028+.018*q.random())*(1.1-.35*z)
    return np.concatenate(V),np.concatenate(F),np.concatenate(C)
def tree_mat():
    s=NT('tree');c=s.attr('leaf');rn=s.n('ObjectInfo').outputs['Random'];P=s.n('TexCoord').outputs['Object'];n=s.noise(P,9.,4.);bark=s.ramp(s.noise(s.vm('MULTIPLY',P,(6,6,1.2)),2.,5.),[(.35,(.016,.012,.009)),(.65,(.065,.050,.040))]);g=s.mix(c,(.007,.014,.008,1),(.030,.052,.022,1));g=s.mix(s.math('MULTIPLY',rn,.5),g,(.040,.040,.016,1));g=s.mix(s.math('MULTIPLY',n,.5),g,(.006,.010,.006,1));s.l(s.mix(s.math('GREATER_THAN',c,.01),bark,g),s.b.inputs['Base Color']);s.b.inputs['Roughness'].default_value=.62;return s.m
HOUSES=[(-6.6,5.2,.35,1,0),(6.9,5.0,-.45,2,1),(-9.6,13.5,.5,3,1),(9.8,13.,-.35,4,0),(-5.0,18.5,.1,5,0),(4.6,19.5,-.2,1,0),(12.5,22,-.5,2,0),(-13.5,24,.4,4,0),(1.0,29,.05,3,1),(8.2,31,-.3,5,0),(-8.,33,.25,2,0),(16.5,33,-.5,1,0),(6.9,-1.6,-.75,6,0)]
FIRES=[]
def build(plate=True):
    sc=bpy.context.scene;out={}
    # terrain in camera space so that detail is even on screen
    a=np.radians(np.linspace(-36,36,560));r=np.concatenate([np.geomspace(2.2,60,560),np.geomspace(60.6,520,330)]);A,Rr=np.meshgrid(a,r,indexing='ij');X=CAM[0]+Rr*np.sin(A);Y=CAM[1]+Rr*np.cos(A);Z=H(X,Y);d,_,w=river(X,Y);tramp=np.clip(sst(9.5,5.5,np.hypot(X*.8,Y-1))*1.+.0,0,1);tramp=np.clip(tramp*.75+.6*sst(3.,1.2,np.abs(X-1.2*np.sin(Y*.22)-.5)),0,1)
    I=np.arange(X.size).reshape(X.shape);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)[:,::-1]
    g=mesh('terrain',np.stack([X,Y,Z],-1).reshape(-1,3),[F],dict(tramp=tramp.ravel(),wet=np.clip(1.25-(Z.ravel()-WZ)/.30,0,1)*(np.abs(d-w).ravel()<3)),terrain_mat());out['terrain']=g
    # river
    n=len(RC);m=34;t=np.gradient(RC,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);nr=np.stack([-t[:,1],t[:,0]],1);W=np.interp(RS,[0,40,70,100],[2.6,1.9,1.45,1.7])*1.35;q=np.linspace(-1,1,m);fine=np.linspace(0,n-1,1400);ii=fine.astype(int);cX=np.stack([np.interp(fine,np.arange(n),RC[:,k]) for k in(0,1)],1);nX=np.stack([np.interp(fine,np.arange(n),nr[:,k]) for k in(0,1)],1);wX=np.interp(fine,np.arange(n),W);sX=np.interp(fine,np.arange(n),RS);Pw=cX[:,None]+nX[:,None]*(q[None]*wX[:,None])[...,None];Vw=np.concatenate([Pw,np.full((1400,m,1),WZ)],-1).reshape(-1,3);I=np.arange(1400*m).reshape(1400,m);F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)
    out['water']=mesh('water',Vw,[F],dict(along=np.repeat(sX,m),across=(q[None]*wX[:,None]).ravel(),edge=(np.abs(q)[None]**5+0*wX[:,None]).ravel(),ring=np.zeros(1400*m)),water_mat())
    fm=fall_mat()
    for k,(fx,fy,fw,fh) in enumerate(FALLS):
        U,Q=np.meshgrid(np.linspace(0,1,90),np.linspace(-1,1,26),indexing='ij');xx=fx+Q*fw*.5*(.75+.45*U)+.35*np.sin(U*6+Q*2);yy=fy+1.8-7.0*np.sqrt(np.clip(U,0,1))*.95-.5*np.cos(Q*5+U*2)*.6;zz=H(np.array(fx),np.array(fy+7.))*.98*(1-U**1.25)+1.;I=np.arange(U.size).reshape(U.shape);F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4);out[f'fall{k}']=mesh(f'fall{k}',np.stack([xx,yy-1.0,zz],-1).reshape(-1,3),[F],dict(along=(U*fh).ravel(),across=(Q*fw).ravel(),edge=(np.abs(Q)**3).ravel()),fm)
    # houses
    wm=wood_mat('timber',(.012,.010,.009),(.048,.038,.030),(.115,.094,.075));glow=NT('glow');glow.b.inputs['Base Color'].default_value=(0,0,0,1);glow.b.inputs['Emission Color'].default_value=(1,.42,.10,1);glow.b.inputs['Emission Strength'].default_value=1.1;glow.m.cycles.emission_sampling='NONE';dark=NT('dark');dark.b.inputs['Base Color'].default_value=(.004,.004,.004,1)
    HM={}
    for i in range(1,7):
        T,win,dim=house(i*13,w=[3.2,3.6,3.0,3.8,3.3,3.4][i-1],d=[4.2,4.6,5.0,4.4,3.8,4.2][i-1],h=[1.9,2.2,1.8,2.3,1.9,1.9][i-1],ridge=[2.1,2.3,2.0,2.5,2.2,2.0][i-1],ruin=[0.05,.35,.12,.0,.22,.62][i-1],wreck=i==6);V,F,lc,rr=T.out();me=mesh(f'house{i}',V,[F],dict(lc=lc,rnd=rr),wm,smooth=False,link=False)
        P=[]
        for ax,sg,c,z0,z1,hw in win:
            o=.06
            P.append([(c-hw,sg*(dim[1]-o),z0),(c+hw,sg*(dim[1]-o),z0),(c+hw,sg*(dim[1]-o),z1),(c-hw,sg*(dim[1]-o),z1)] if ax=='y' else [(sg*(dim[0]-o),c-hw,z0),(sg*(dim[0]-o),c+hw,z0),(sg*(dim[0]-o),c+hw,z1),(sg*(dim[0]-o),c-hw,z1)])
        gm=mesh(f'win{i}',np.array(P).reshape(-1,3),[np.arange(4*len(P)).reshape(-1,4)],{},glow.m if i not in(6,) else dark.m,False,False);HM[i]=(me,gm,dim)
    fmat=fire_mat();out['fires']=[]
    def flame(p,s_,k=5,seed=0):
        q=np.random.default_rng(seed);V=[];U=[];F=[]
        for i in range(k):
            a=np.pi*i/k+q.random()*.3;o=q.normal(0,.22*s_,2);hh=s_*q.uniform(1.4,2.3);ww=s_*q.uniform(.45,.75);G,Zq=np.meshgrid(np.linspace(-1,1,5),np.linspace(0,1,7),indexing='ij');b=sum(len(v) for v in V);V.append(np.stack([o[0]+G*ww*np.cos(a),o[1]+G*ww*np.sin(a),Zq*hh],-1).reshape(-1,3));U.append(np.stack([G,Zq,0*G+i*1.7],-1).reshape(-1,3));I=np.arange(35).reshape(5,7);F.append(np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)+b)
        o=mesh('fire',np.concatenate(V),[np.concatenate(F)],dict(fuv=np.concatenate(U)),fmat);o.location=p;o.visible_shadow=False;out['fires'].append(o);return o
    for j,(x,y,rz,k,fire) in enumerate(HOUSES):
        me,gm,dim=HM[k];z=float(H(x,y))
        for m_ in(me,gm):
            o=bpy.data.objects.new(f'H{j}',m_);sc.collection.objects.link(o);o.location=(x,y,z-.06);o.rotation_euler=(0,0,rz)
        if fire:
            c,s_=math.cos(rz),math.sin(rz);q=np.random.default_rng(j+70)
            for e in range(9): u,v=q.uniform(-.8,.8)*dim[0],q.uniform(-.9,.9)*dim[1];zz=dim[2]+dim[3]*(1-abs(u)/dim[0])*.86-.25;flame((x+c*u-s_*v,y+s_*u+c*v,z+zz),q.uniform(.65,1.15)*(1 if y<20 else 1.35),5,j*20+e)
            FIRES.append(((x,y-dim[1]*.55-.3,z+dim[2]+1.5),1.));FIRES.append(((x,y,z+dim[2]+dim[3]+1.2),.8))
    # standing torches / bonfire near the hands so the belly is lit from below
    tm=Timber(5)
    for i,(x,y,s_) in enumerate([(-4.6,-2.2,.30),(4.35,-3.9,.30),(-.7,-4.9,.42),(-2.9,8.,.35),(5.2,9.5,.35)]):
        z=float(H(x,y))
        if i!=2: tm.board((x,y,z-.2),(x+.05,y,z+1.45),.085,.085,(0,1,0));flame((x+.05,y,z+1.40),s_*.62,4,300+i);FIRES.append(((x+.05,y-.05,z+1.8),.16))
        else:
            for e in range(9): a_=e*.7;tm.board((x+.55*math.cos(a_),y+.55*math.sin(a_),z),(x-.10*math.cos(a_),y-.1*math.sin(a_),z+.55),.10,.10,(.3,.2,1))
            for e in range(3): flame((x+.12*math.cos(e*2.1),y+.12*math.sin(e*2.1),z+.12),s_*1.25,5,320+e)
            FIRES.append(((x,y-.1,z+1.15),.24))
    # fences and scattered planks, broken cart
    q=np.random.default_rng(8)
    for x0,y0,x1,y1 in[(-9,2.2,-4.9,.6),(3.9,2.4,8.8,1.2),(-3.8,-9.6,-1.2,-10.1),(3.6,-10.4,6.2,-9.9),(-12,9,-7.8,9.6)]:
        L=math.hypot(x1-x0,y1-y0);k=int(L/.85)+1;p=[np.array([x0+(x1-x0)*i/k,y0+(y1-y0)*i/k]) for i in range(k+1)]
        for a_ in p: z=float(H(*a_));tm.board((*a_,z-.2),(a_[0]+q.normal(0,.06),a_[1]+q.normal(0,.06),z+.95),.09,.09,(0,1,0))
        for a_,b_ in zip(p[:-1],p[1:]):
            for hh in(.38,.74):
                if q.random()<.8: tm.board((*a_,float(H(*a_))+hh+q.normal(0,.04)),(*b_,float(H(*b_))+hh+q.normal(0,.06)),.10,.04,(0,1,0))
    for _ in range(110):
        x,y=q.uniform(-7,7),q.uniform(-6.5,6)
        if river(np.array(x),np.array(y))[0]<2.2 or np.hypot(x,y-1)<2.2: continue
        an=q.random()*6.3;L=q.uniform(.4,1.6);z=float(H(x,y));tm.board((x,y,z+.03),(x+L*math.cos(an),y+L*math.sin(an),float(H(x+L*math.cos(an),y+L*math.sin(an)))+.03+q.random()*.10),q.uniform(.06,.17),.035)
    V,F,lc,rr=tm.out();mesh('timber_bits',V,[F],dict(lc=lc,rnd=rr),wm,smooth=False)
    # forest
    tmt=tree_mat();TM=[mesh(f'tree{i}',V_,[F_],dict(leaf=C_),tmt,True,False) for i,(V_,F_,C_) in enumerate([tree(i*5+1,1*[11.,13.5,9.,12.,15.][i],[1,.95,1,.8,1][i]) for i in range(5)])];q=np.random.default_rng(21);cnt=0;pts=[]
    HP=np.array([(h_[0],h_[1]) for h_ in HOUSES])
    while cnt<1500:
        y=q.uniform(-9,150)**1. if q.random()<.45 else q.uniform(4,66);hw=(y-CAM[1])*math.tan(math.radians(27))+4;x=q.uniform(-hw,hw);d_,_,w_=river(np.array(x),np.array(y))
        edge=abs(x+2-.05*y)-(9.4+.25*max(y,0))
        if edge<0 and not(q.random()<.02 and y>12): continue
        if d_<w_*1.6 or np.min(np.hypot(*(HP-[x,y]).T))<3.4 or (y<4 and abs(x)<6.8): continue
        if pts and np.min(np.hypot(*(np.array(pts)-[x,y]).T))<(1.35 if y>10 else 2.2): continue
        z=float(H(x,y));gz=abs(float(H(x+1,y))-z)+abs(float(H(x,y+1))-z)
        if gz>2.6 or z>70: continue
        pts.append((x,y));o=bpy.data.objects.new('tree',TM[q.integers(5)]);sc.collection.objects.link(o);k=q.uniform(.62,1.12)*(1.0 if y<60 else 1.25);o.scale=(k*q.uniform(.9,1.1),k*q.uniform(.9,1.1),k);o.location=(x,y,z-.15);o.rotation_euler=(q.normal(0,.03),q.normal(0,.03),q.random()*6.28);cnt+=1
    # stones and grass
    st=NT('stone');P=st.n('TexCoord').outputs['Object'];nn=st.noise(P,2.2,8.,.65);rn=st.n('ObjectInfo').outputs['Random'];st.l(st.mix(1.,st.ramp(nn,[(.3,(.022,.022,.024)),(.7,(.13,.125,.12))]),st.ramp(rn,[(0,(.6,.6,.65)),(1,(1.2,1.1,1.))]),'MULTIPLY'),st.b.inputs['Base Color']);st.b.inputs['Roughness'].default_value=.55;st.l(st.n('Bump',{'Height':nn,'Strength':.7,'Distance':.15}).outputs[0],st.b.inputs['Normal'])
    sys_p=S_+'kuh/3_code'
    def rock(seed):
        q=np.random.default_rng(seed);k=12;L=np.linspace(-1,1,k);fs=[];V=[];b=0
        for ax in range(3):
            for sg in(-1,1): U,W_=np.meshgrid(L,L,indexing='ij');p=np.zeros((k,k,3));p[...,ax]=sg;p[...,(ax+1)%3]=U;p[...,(ax+2)%3]=W_;V.append(p.reshape(-1,3));I=np.arange(k*k).reshape(k,k)+b;f=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4);fs.append(f if sg>0 else f[:,::-1]);b+=k*k
        V=np.concatenate(V);V/=np.linalg.norm(V,axis=1,keepdims=True)**.75
        for _ in range(16): n_=q.normal(size=3);n_/=np.linalg.norm(n_);h_=q.uniform(.55,.9);kk=np.maximum(V@n_-h_,0);V=V-kk[:,None]*n_
        return V*[1,.85,.65],np.concatenate(fs)
    RM=[mesh(f'rock{i}',*(lambda r_:(r_[0],[r_[1]]))(rock(i)),{},st.m,False,False) for i in range(7)];q=np.random.default_rng(31)
    for i in range(1500):
        if i<750: k_=int(q.integers(60,500));s0=RC[k_];off=q.normal(0,1.)*1.0+np.sign(q.normal())*W[k_]*.80;x,y=s0+nr[k_]*off;r_=min(q.gamma(1.3,.085)+.035,.55)
        else: y=q.uniform(-11.5,26);x=q.uniform(-1,1)*((y-CAM[1])*.5+1);r_=min(q.gamma(1.1,.04)+.02,.30)
        if np.hypot(x,y-.8)<3 and r_>.08: continue
        if y<-11.2 and abs(x)<2.2: r_*=.4
        o=bpy.data.objects.new('rock',RM[q.integers(7)]);sc.collection.objects.link(o);o.location=(x,y,float(H(x,y))+r_*.12);o.scale=(r_,)*3;o.rotation_euler=(q.normal(0,.3),q.normal(0,.3),q.random()*6.28)
    gm=NT('grass');rn=gm.n('ObjectInfo').outputs['Random'];gm.l(gm.ramp(rn,[(0,(.018,.026,.008)),(.6,(.045,.050,.018)),(1,(.095,.080,.035))]),gm.b.inputs['Base Color']);gm.b.inputs['Roughness'].default_value=.6
    def tuft(seed):
        q=np.random.default_rng(seed);V=[];F=[]
        for i in range(34):
            a_=q.random()*6.28;r_=q.random()**.5*.16;b=np.array([r_*np.cos(a_),r_*np.sin(a_),-.03]);h_=q.uniform(.16,.42);ln=q.uniform(.05,.24);dv=np.array([np.cos(a_+q.normal(0,.6)),np.sin(a_+q.normal(0,.6)),0]);sd=np.array([-dv[1],dv[0],0])*.0085;n_=len(V)*8
            t_=np.linspace(0,1,4);c=b+dv*(ln*t_**2)[:,None]+np.array([0,0,1])*(h_*(t_-.25*t_**2))[:,None];w_=(1-t_**1.6)[:,None]*sd;V.append(np.concatenate([c-w_,c+w_]));F+=[(n_+j,n_+j+1,n_+j+5,n_+j+4) for j in range(3)]
        return np.concatenate(V),np.array(F)
    GM=[mesh(f'tuft{i}',*(lambda r_:(r_[0],[r_[1]]))(tuft(i)),{},gm.m,True,False) for i in range(5)];k=0
    while k<5200:
        y=CAM[1]+1.6+45*q.random()**1.7;x=CAM[0]+q.uniform(-1,1)*((y-CAM[1])*.5+.6)
        if fbm(np.array(x*.35),np.array(y*.35),4,71)<.47: continue
        d_,_,w_=river(np.array(x),np.array(y))
        if d_<w_*1.02 or np.hypot(x*.8,y-1)<5.2: continue
        o=bpy.data.objects.new('tuft',GM[q.integers(5)]);sc.collection.objects.link(o);kk=q.uniform(.55,1.25)*(.62 if y>-10 else .9);o.scale=(kk,kk,kk*q.uniform(.7,1.2));o.location=(x,y,float(H(x,y)));o.rotation_euler=(0,0,q.random()*6.28);k+=1
    return out
def sky(strength=1.):
    """moonlit storm sky"""
    w=bpy.data.worlds.new('sky');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree
    class W(NT):
        def __init__(s): s.t=t
    s=W();bg=t.nodes['Background'];D=s.n('TexCoord').outputs['Generated'];x,y,z=s.xyz(D);md=np.array(MOON);md=md/np.linalg.norm(md);dt=s.n('VectorMath',operation='DOT_PRODUCT');s.l(D,dt.inputs[0]);s.l(tuple(md),dt.inputs[1]);c=dt.outputs['Value']
    zz=s.math('MAXIMUM',s.math('ADD',z,.12),.06);ta=s.math('MULTIPLY',tval(s),2*math.pi);p=s.comb(s.math('ADD',s.math('DIVIDE',x,zz),s.math('MULTIPLY',s.math('SINE',ta),.10)),s.math('DIVIDE',y,zz),s.math('MULTIPLY',s.math('COSINE',ta),.13));n=s.noise(s.vm('MULTIPLY',p,(1.,.75,1)),1.25,9.,.60,.35);n2=s.noise(p,3.4,8.,.62,.3);dn=s.rng(s.math('ADD',s.math('MULTIPLY',n,.75),s.math('MULTIPLY',n2,.25)),.40,.64)
    gl=s.math('POWER',s.math('MAXIMUM',c,0.),42.);gl2=s.math('POWER',s.math('MAXIMUM',c,0.),7.);base=s.mix(s.rng(z,.0,.75),(.060,.078,.105,1),(.010,.016,.030,1));base=s.mix(s.math('MULTIPLY',dn,.85),base,s.mix(gl2,(.014,.018,.026,1),(.070,.090,.125,1)))
    ed=s.math('MULTIPLY',s.math('MULTIPLY',dn,s.math('SUBTRACT',1.,dn)),4.);base=s.mix(1.,base,s.mix(s.math('MULTIPLY',gl,s.math('ADD',.25,s.math('MULTIPLY',ed,.9))),(0,0,0,1),(.55,.66,.85,1)),'ADD')
    disc=s.rng(c,math.cos(math.radians(2.05)),math.cos(math.radians(1.95)));mt=s.noise(s.vm('MULTIPLY',D,(1,1,1)),38.,5.,.55);mc=s.ramp(mt,[(.38,(.50,.52,.56)),(.62,(1.35,1.35,1.30))]);lp=s.n('LightPath').outputs['Is Camera Ray'];base=s.mix(s.math('MULTIPLY',disc,s.math('MULTIPLY',lp,s.math('SUBTRACT',1.,s.math('MULTIPLY',dn,.72)))),base,mc)
    s.l(base,bg.inputs[0]);bg.inputs[1].default_value=strength
MOON=(.262,.80,.80)
