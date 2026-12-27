"""python3 scene.py <ish papkasi> <chiqish papkasi> kadr[,kadr..] | a:b:qadam   (ish papkasi: fr/ mk/ rig.npz cam.npz)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from art import *; import cv2
cv2.setNumThreads(1); WD=sys.argv[1]; OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
W,H=1080,1920; K=1.5; NF=529; FPS=24
rig=np.load(WD+'/rig.npz'); EYE=rig['eye']*K; SH=rig['sh']*K; ANG=rig['ang']; SC=rig['sc']; cam=np.load(WD+'/cam.npz')
def chain(X):
    C=[np.eye(3)]
    for a in X: C.append(np.vstack([a,[0,0,1]])@C[-1])
    return C
CW,CD=chain(cam['W']),chain(cam['D'])
B0,BP=.10,.5125; beat=lambda f:(f/FPS-B0)/BP
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); ss=lambda x:(lambda q:q*q*(3-2*q))(cl(x))
def back(x,k=1.9): x=cl(x)-1; return 1+x*x*((k+1)*x+k)
def pulse(n,d=3.0): return math.exp(-d*(n%1))
# ---- raqs: (zarb, x, y, kaft burchagi, holat, tirsak) yelkadan; F = narigi qo'l (qush ortida), N = berigi qo'l
N_=[(2,120,-165,-60,'splay',-1),(3,62,92,60,'fist',-1.2),(4.5,66,88,60,'fist',-1.2),(5,140,-140,-58,'snap',-1),(5.5,150,-128,-50,'fist',-1),(6,62,92,60,'fist',-1.2),(7,140,-140,-58,'snap',-1),(8,80,86,55,'fist',-1.2),(9.5,80,86,55,'fist',-1.2),
 (10,'hatB',0,-120,'pinch',-1),(10.8,'hatB',0,-120,'pinch',-1),(11.5,95,-178,-84,'open',-1),(12,95,-190,-88,'splay',-1),(12.7,95,-184,-88,'splay',-1),(13,120,-205,-72,'point',-.8),(14,150,95,38,'point',-1),(15,120,-205,-72,'point',-.8),(16,150,95,38,'point',-1),(17,70,92,60,'fist',-1.3),
 (18,140,-120,-50,'snap',-1),(19,72,92,60,'fist',-1.3),(20,140,-120,-50,'snap',-1),(21,190,-50,-10,'flat',-.5),(24.4,190,-50,-10,'flat',-.5),(25,122,-118,-90,'flat',1.7),(26,122,62,90,'flat',-1.7),(27,122,-118,-90,'flat',1.7),(28,40,150,95,'point',-1),(29,60,95,60,'fist',-1.3),(30,140,-140,-55,'snap',-1),
 (31,72,92,60,'fist',-1.3),(32,120,-175,-62,'splay',-1),(33.6,125,-160,-55,'open',-1),(34,150,-170,-48,'splay',-1),(35,95,-190,-85,'fist',-1),(35.5,95,-150,-85,'fist',-1),(36,95,-200,-85,'fist',-1),(37,75,92,60,'fist',-1.3),(38,'judge',0,0,'point',-.6),(39.4,'judge',0,0,'point',-.6),(40,150,-120,-45,'splay',-1),(41,175,-95,-28,'splay',-.7),(60,175,-95,-28,'splay',-.7)]
F_=[(2,-150,-150,-125,'splay',1),(3,-60,-60,-120,'fist',1),(4,-140,-140,-122,'snap',1),(4.5,-150,-125,-130,'fist',1),(5,-60,-60,-120,'fist',1),(6,-140,-140,-122,'snap',1),(6.6,-40,-50,-100,'open',1),(7.4,90,10,20,'grip',1),(7.7,90,10,20,'grip',1),(8.35,-10,-235,-95,'grip',1),(9,'hatF',0,-60,'grip',1),(9.4,'hatF',0,-60,'grip',1),(10,'hatF',0,-60,'pinch',1),(10.8,'hatF',0,-60,'pinch',1),
 (11.5,-160,-60,-150,'open',1),(13,-150,-40,-160,'fist',1),(14,-165,-150,-125,'point',1),(15,-150,-40,-160,'fist',1),(16,-165,-150,-125,'point',1),(17,-150,-215,-95,'grip',1),(17.45,-150,-215,-95,'grip',1),(18,-150,-80,-100,'grip',1),(18.4,-150,-80,-100,'grip',1),(19,-150,-215,-95,'grip',1),(19.45,-150,-215,-95,'grip',1),(20,-150,-70,-100,'grip',1),(20.3,-150,-75,-100,'open',1),
 (21,-205,-85,-172,'flat',.5),(24.4,-205,-85,-172,'flat',.5),(25,-150,20,-270,'flat',1.7),(26,-150,-150,-90,'flat',-1.7),(27,-150,20,-270,'flat',1.7),(28,-165,-120,-140,'splay',1),(29,'hatF',0,-60,'pinch',1),(31.4,'hatF',0,-60,'pinch',1),(32,-120,-225,-95,'splay',.7),(33.6,-120,-190,-100,'open',.8),(34,-165,-165,-128,'splay',.8),(35,-150,-60,-160,'open',1),(36,-150,-150,-125,'fist',1),(37,-150,-60,-160,'open',1),(38.6,-150,-70,-150,'open',1),
 (39.5,'hatF',0,-60,'pinch',1),(39.9,'hatF',0,-60,'pinch',1),(41,-105,-245,-92,'pinch',.8),(60,-105,-245,-92,'pinch',.8)]
def dyn(f,n):
    """shu kadrdagi holatlar"""
    s=SC[f]; S=SH[f]; e=EYE[f]; a=ANG[f]; sw=math.radians(-8+2.5*math.sin(n*math.pi))
    head=np.array([e[0]+25*s,e[1]-37*s]); tilt=-9.0
    if 9.6<n<11.2: tilt-=11*math.sin(math.pi*cl((n-9.6)/1.6))
    if 28.8<n<31.4: tilt-=9*math.sin(math.pi*((n*1)%1))
    def loc(x): # shlyapa nuqtasi (soyabon)
        r=math.radians(tilt); return head+s*.78*np.array([x*math.cos(r),x*math.sin(r)])
    dN=S; dF=S+s*np.array([-14,-34])
    def judge():
        x,y=worm_pos(1,f)[:2]; v=np.array([x,y-330])-S; d=np.hypot(*v); return S+v/d*185,math.degrees(math.atan2(v[1],v[0]))
    def ev(T,O,idx):
        k=0
        while k+1<len(T) and T[k+1][0]-min(.5,(T[k+1][0]-T[k][0]))<=n: k+=1
        def get(q):
            ha=q[3]
            if q[1]=='hatF': p=loc(-84)+np.array([-6,16])*s-(0 if 0 else 0)
            elif q[1]=='hatB': p=loc(90)+np.array([10,20])*s
            elif q[1]=='judge': p,ha=judge()
            else:
                r=math.radians(cl(a,-12,30)*.35); x,y=q[1],q[2]; p=O+s*np.array([x*math.cos(r)-y*math.sin(r),x*math.sin(r)+y*math.cos(r)])
                p=p+np.array([0,s*5*math.cos(2*math.pi*n)])
            return p,ha,np.array(POSE[q[4]]),q[5]
        cur=get(T[k])
        if k==0: prev=(O,cur[1],np.array(POSE['fist']),cur[3]); d=.35; t0=T[0][0]-.35
        else: prev=get(T[k-1]); d=min(.5,T[k][0]-T[k-1][0]); t0=T[k][0]-d
        x=cl((n-t0)/max(d,1e-3)); u=back(x,1.3 if d>.3 else .3); v=ss(x)
        p=prev[0]*(1-u)+cur[0]*u; mid=(1-(2*x-1)**2)*.0
        ha=mix(prev[1],cur[1],back(x,2.2)); po=prev[2]*(1-v)+cur[2]*v; el=mix(prev[3],cur[3],v)
        ty=T[k][4]
        if ty=='snap' and x>=1: # qarsillatish
            q=cl((n-T[k][0])/.3); po=np.array(POSE['snap'])*(1-ss(q*2))+np.array(POSE['fist'])*ss(q*2)
        if 20.9<n<24.45: # to'lqin: chap barmoqdan o'ng barmoqqa
            w=lambda q:math.sin(math.pi*(n-21)-q)*cl((n-20.9)*2)*cl((24.45-n)*3)
            if idx==0: p=p+np.array([0,-46*w(0)]); ha+=38*w(-.7); el=.9*w(1.0)
            else: p=p+np.array([0,-46*w(3.4)]); ha+=-38*w(4.1); el=-.9*w(2.4)
        return p,math.radians(ha),tuple(po),el
    def ik(O,p,el):
        v=p-O; d=np.hypot(*v)+1e-6; L=112*s; h=math.sqrt(max(0,L*L-(d/2)**2)); h=max(h,16*s); pr=np.array([-v[1],v[0]])/d; return (O+p)/2+pr*h*cl(el,-1.6,1.6)*.9
    Fp=ev(F_,dF,0); Np=ev(N_,dN,1)
    return dict(s=s,S=S,e=e,F=(dF,ik(dF,Fp[0],Fp[3]),*Fp),N=(dN,ik(dN,Np[0],Np[3]),*Np),head=head,tilt=tilt)
DREF=528
def worm_pos(k,f):
    A=CD[f]@np.linalg.inv(CD[DREF]); x=[150,465,790][k]; p=np.array([x/K,1500/K,1]); q=(A@p)[:2]*K
    return q[0],H+20,[32,28,27][k]
def hatpos(f,n,D):
    """pos, burchak, siqilish, qatlam(0 yo'q,1 qush ortida,2 ustida)"""
    s=D['s']; h,t=D['head'],D['tilt']; Fh=D['F'][2]; off=np.array([66,-14])*s*.95
    if n<7.45: return None
    if n<9:
        u=ss((n-8.4)/.6); p0=Fh+np.array([10,-40])*s if 0 else Fh+off*np.array([.9,1]); r0=mix(60,-25,ss((n-7.6)/.7)); return p0*(1-u)+h*u,mix(r0,t,u),1,1 if n<8.05 else 2
    sq=1-.28*math.exp(-5*(n-9))*math.cos(12*(n-9)) if n<11 else 1
    if 31.75<n<34:
        q=(n-31.75)/2.25; return h+np.array([26*math.sin(math.pi*q),-4*360*q*(1-q)]),t+360*ss(q)*1,1,2
    if 34<=n<36: sq=1-.33*math.exp(-5*(n-34))*math.cos(12*(n-34))
    if n>39.9:
        u=ss((n-39.9)/.35); return h*(1-u)+(Fh+np.array([62,-30])*s)*u,mix(t,-24,u)+4*math.sin(n*math.pi)*u,1,2
    return h,t,sq,2
def surf(w=W,h=H):
    a=np.zeros((h,w,4),np.uint8); return a,skia.Surface(a,colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over(bg,a,m=None):
    al=a[...,3:].astype(np.float32)/255; c=a[...,:3].astype(np.float32)
    if m is not None: al=al*m; c=c*m
    return bg*(1-al)+c
DT=([10,11,13,14,15,16,17,18,19,20,21,22],[341,340,345,350,350,345,338,342,345,348,335,322])
NEON=[(255,70,190),(60,210,255),(255,205,60),(150,110,255),(90,255,150)]
def frame(f):
    n=beat(f); t=f/FPS; D=dyn(f,n); s=D['s']
    src=cv2.imread(f'{WD}/fr/{f:04d}.png'); bg=cv2.resize(src,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); bg=np.clip(bg+.35*(bg-cv2.GaussianBlur(bg,(0,0),2)),0,255)
    m=cv2.resize(cv2.imread(f'{WD}/mk/{f:04d}.png',0),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255; m=np.clip((m-.3)/.45,0,1); inv=(1-m)[...,None]
    lit=ss((n-20.6)/.4); dim=ss((n-19.6)/1.2); e=D['e']; S=D['S']; kick=pulse(n)
    # ---- yorug'lik xaritasi
    if dim>0:
        a,sf=surf(270,480); c=sf.getCanvas(); c.scale(.25,.25); c.clear(0xFF000000); cx,cy=S[0]+25,S[1]+40
        c.save(); c.translate(cx,cy+70); c.scale(1,.62); c.drawCircle(0,0,430,P(AntiAlias=True,Shader=rad((0,0),430,[0xFFB4A894,0xFF8A8070,0xFF000000],[0,.5,1]))); c.restore()
        spin=(n-20.6)*.055; r=np.random.RandomState(11)
        if lit>0:
            for i in range(64):
                u=r.uniform(); y=170+1230*r.uniform()**.8; sc=(y-60)/900 if y>420 else .42; rx=(20+16*r.uniform())*sc*1.25; x=((u+spin/max(sc,.4)*.8)%1)*(W+300)-150; k=NEON[i%5]
                c.save(); c.translate(x,y); c.rotate(-12); c.scale(1,.42 if y>420 else .9); g=lit*(.62+.38*kick); q=[int(v*g*.8) for v in k]
                c.drawCircle(0,0,rx,P(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=rad((0,0),rx,[0xFF000000|q[0]<<16|q[1]<<8|q[2]]*2+[0xFF000000],[0,.7,1]))); c.restore()
        L=cv2.resize(a[...,:3],(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255
        amb=1-dim*(.50-.05*kick*lit); tint=np.array([1.12,.98,.95],np.float32); tint=1+(tint-1)*dim
        bg=bg*(amb*tint+L*dim*(1-.35*m[...,None])+0)
        # ---- yonuvchi plitkalar
        if lit>0:
            a,sf=surf(); c=sf.getCanvas(); A=CW[f]@np.linalg.inv(CW[400]); ys,xs=np.where(m[int(max(0,S[1])):]>.6); feet=S[1]+(np.percentile(ys,99.3) if len(ys) else 120)
            dt=np.interp(t,DT[0],DT[1])*4-8; c.clipRect(skia.Rect.MakeWH(W,dt),True)
            def g2s(X,j): y=80+645/(1+.083*j); x=285+(X)*150*(y-80)/645; q=A@np.array([x,y,1]); return q[0]*K,q[1]*K
            cb=int(math.floor(n)); 
            for j in range(-3,6):
                for i in range(-8,8):
                    q=[g2s(i+.03,j+.03),g2s(i+.97,j+.03),g2s(i+.97,j+.97),g2s(i+.03,j+.97)]; qx=sum(p[0] for p in q)/4; qy=sum(p[1] for p in q)/4
                    if qx<-150 or qx>W+150: continue
                    dd=math.hypot(qx-cx,(qy-feet)*2.6); fade=cl(1.25-dd/620)*ss((n-20.6)*1.6-dd/700)*cl((dt+20-qy)/60)
                    if fade<=0: continue
                    hsh=lambda z:(math.sin(i*127.1+j*311.7+z*74.7)*43758.5453)%1
                    on=hsh(cb)>.68; under=q[3][0]<cx-5<q[2][0] and q[3][1]-12<feet-6<q[0][1]+12
                    v=(1. if under else .75 if on else .13)*(.35+.65*kick if (on or under) else 1)*fade; k=NEON[int(hsh(cb+.5)*50)%5]; pt=skia.Path(); pt.addPoly([skia.Point(*p) for p in q],True); cc=0xFF000000|k[0]<<16|k[1]<<8|k[2]
                    c.drawPath(pt,P(AntiAlias=True,Shader=rad((qx,qy),130,[col(cc,.66*v),col(cc,.40*v)]))); c.drawPath(pt,stroke(col(0xFFFFFFFF if v>.4 else cc,cl(.25*fade+.55*v)),2.6))
            gl=cv2.resize(cv2.GaussianBlur(cv2.resize(a[...,:3],(270,480),interpolation=cv2.INTER_AREA),(0,0),7),(W,H)).astype(np.float32)
            fx0=np.median(xs) if len(xs) else cx; yy,xx=np.ogrid[:H,:W]; gsh=(1-.62*np.exp(-(((xx-fx0)/120)**2+((yy-feet+4)/26)**2)))[...,None].astype(np.float32)
            T=a[...,:3].astype(np.float32); bg=bg+(T*1.9*(.12+bg/150)*gsh+gl*.4)*inv+gl*.10*m[...,None]
        bg=np.clip(bg,0,255)
    hp=hatpos(f,n,D); hs=.80*s
    def drawhat(c):
        c.save(); c.translate(*hp[0]); c.rotate(hp[1]); hat(c,hs,hp[2],t); c.restore()
    # ---- ortki qatlam
    a,sf=surf(); c=sf.getCanvas(); Fh=D['F'][2]
    if 16.2<n<21.6: # arqon
        q=ss((n-16.2)/.7); x=Fh[0]+18*s if n>16.9 else mix(Fh[0]+30,SH[f][0]-164+18,1)
        if n<17: yb=mix(-60,S[1]-34-215+95,back(q,1.4)); x=S[0]-14-150+4
        elif n<20.35: yb=Fh[1]+95; x=Fh[0]+4
        else: yb=mix(Fh[1]+95,-120,ss((n-20.35)/.9)); x=S[0]-160
        p=skia.Path(); p.moveTo(x-30,-20); p.cubicTo(x-20,yb*.4,x+8*math.sin(n*5),yb*.7,x,yb-34); c.drawPath(p,stroke(INK,14)); c.drawPath(p,stroke(0xFFE0B04A,8)); c.drawPath(p,P(AntiAlias=True,Color=0xFF9A6A1E,Style=P.kStroke_Style,StrokeWidth=8,PathEffect=skia.DashPathEffect.Make([4,8],0)))
        c.drawCircle(x,yb-30,11,fill(INK)); c.drawCircle(x,yb-30,8,fill(0xFFFFD766)); 
        for z in range(-3,4): c.drawLine(x+z*2,yb-22,x+z*4.5+3*math.sin(n*6+z),yb+16,stroke(INK,7))
        for z in range(-3,4): c.drawLine(x+z*2,yb-22,x+z*4.5+3*math.sin(n*6+z),yb+16,stroke(0xFFE63A3A if z%2 else 0xFFFFC94A,3.6))
    if hp and hp[3]==1: drawhat(c)
    if n>1.62:
        O,E,pw,ha,po,_=D['F']; arm(c,O,E,pw,ha,po,-1,.9*s,0,t,False)
    bg=over(bg,a,inv)
    # ---- berigi qo'l soyasi qush ustida
    gv=ss((n-11.95)/.12)
    if n>1.62:
        a,sf=surf(); c=sf.getCanvas(); O,E,pw,ha,po,_=D['N']; arm(c,O,E,pw,ha,po,1,.95*s,gv,t,True); near=a
        sh=np.roll(np.roll(cv2.resize(cv2.GaussianBlur(cv2.resize(a[...,3],(540,960),interpolation=cv2.INTER_AREA),(0,0),4),(W,H)),int(15*s),0),int(7*s),1).astype(np.float32)/255; bg*=1-.42*(sh*m)[...,None]
    if hp and hp[3]==2 and np.hypot(*(hp[0]-D['head']))<12:
        a,sf=surf(); drawhat(sf.getCanvas()); sh=np.roll(cv2.GaussianBlur(a[...,3],(0,0),5),int(13*s),0).astype(np.float32)/255; bg*=1-.5*(sh*m)[...,None]
    # ---- ustki qatlam
    a,sf=surf(); c=sf.getCanvas()
    if n>17.4: # disko shar
        q=.45*back((n-17.5)/.5,2.4)+.55*back((n-19.5)/.5,2.4); y=mix(-170,322,q); dx=((CD[f]-CD[300])[0,2]*K)*.10; sw=math.sin((n-17.5)*2.2)*22*math.exp(-.35*max(0,n-20)); ball(c,790+dx+sw,y,108,t*.9,lit*(.75+.25*kick),-10)
    if hp and hp[3]==2: drawhat(c)
    if n>1.62: bg=over(bg,a); bg=over(bg,near); a,sf=surf(); c=sf.getCanvas()
    # paydo bo'lish, qarsillatish, yaltirash
    def burst(x,y,q,r0,r1,k,cc=0xFFFFFFFF,rot=0.,wd=6):
        if 0<=q<1:
            for i in range(k):
                g=rot+2*math.pi*i/k; u0,u1=mix(r0,r1,ss(q*1.1)),mix(r0*1.2,r1*1.35,1-(1-q)**2.5); c.drawLine(x+u0*math.cos(g),y+u0*math.sin(g),x+u1*math.cos(g),y+u1*math.sin(g),stroke(col(INK,1-q*.6),(wd+5)*(1-q)*s)); c.drawLine(x+u0*math.cos(g),y+u0*math.sin(g),x+u1*math.cos(g),y+u1*math.sin(g),stroke(col(cc,1-q*.5),wd*(1-q)*s))
    burst(*(S+np.array([0,-20])*s),(n-1.75)/.7,90*s,190*s,14,0xFFFFE27A)
    for T,h in((N_,D['N']),(F_,D['F'])):
        for q in T:
            if q[4]=='snap' and 0<=n-q[0]<.5:
                p=h[2]+62*s*np.array([math.cos(h[3]),math.sin(h[3])]); burst(*p,(n-q[0])/.5,26*s,52*s,7,0xFFFFE27A,h[3]-1.2)
    gx=D['N'][2]+34*s*np.array([math.cos(D['N'][3]),math.sin(D['N'][3])])
    if 11.95<n<13:
        q=(n-11.95)/1.05; burst(*gx,q*1.5,60,120,12,0xFFCFE4FF)
        for i in range(9): g=i*.7; star(c,gx[0]+(40+110*q)*math.cos(g*1.0+q),gx[1]+(40+110*q)*math.sin(g+q),26*(1-q)*(1+(i%3)*.4),1-q,rot=q*2+i)
    if n>13 and (n%2)<.6: q=(n%2)/.6; star(c,gx[0]+10,gx[1]-14,40*math.sin(math.pi*q),math.sin(math.pi*q),rot=q)
    if 10<=n<10.8: q=(n-10)/.8; p=D['head']+np.array([-60,-14]); star(c,*p,56*math.sin(math.pi*q),1,rot=q*1.2)
    if 34<=n<34.7: burst(*(D['head']+np.array([5,-40])),(n-34)/.7,80,140,12,0xFFFFE27A)
    # ---- hakamlar
    SCO=[('10',0xFF1E9A4A,35),('9',0xFFD0342C,36),('10',0xFF1E9A4A,37)]
    for k in(2,1,0):
        x,yb,n0=worm_pos(k,f)
        if n<n0-.5: continue
        up=back((n-n0+.5)/.55,2.2); hh=365*up; hx=x; hy=yb-hh; look=math.atan2(e[1]-hy,e[0]-hx); mood=0
        if k==1: mood=1 if n<38.15 else 2 if n<39.7 else 0
        ex=ss((n-40)*2)*abs(math.sin(math.pi*n))*-26; nod=(0,9*math.cos(2*math.pi*n)+ex)
        if k==1 and 38.1<n<39.6: nod=(4*math.sin(n*60),14)
        txt,cc,n1=SCO[k]; u=back((n-n1+.4)/.45,1.8) if n>n1-.4 else 0
        fx=1
        if k==1 and n>39: 
            q=cl((n-39)/.6); fx=math.cos(math.pi*q); 
            if q>.5: txt,cc='10',0xFF1E9A4A
        if u>0: card(c,x+[118,122,112][k],mix(H+130,1500+[0,-14,6][k],u)+ex*.7+4*math.cos(2*math.pi*n+k),txt,[5,-4,6][k]+3*math.sin(math.pi*n+k),fx,cc,.86)
        worm(c,x,yb,hh,k,look,t,nod,mood,.98)
        if u>0 and n<n1+.7: burst(x+[118,122,112][k],1500,(n-n1)/.6,105,160,12,0xFFFFE27A)
    if 38<=n<39.2: # ogohlantirish chizig'i
        p=gx+30*np.array([math.cos(D['N'][3]),math.sin(D['N'][3])]); burst(*p,((n-38)*1.6)%1,30,60,6,0xFFFF6A5A,D['N'][3]-1.2)
    if n>39.9: # konfetti
        r=np.random.RandomState(7); T=(n-40)*BP
        for i in range(190):
            side=-1 if i%2 else 1; x0=W/2+side*(W/2+20); d0=r.uniform(0,.35); vx=-side*r.uniform(150,900); vy=-r.uniform(1100,3700); w0,h0,ph,sp=r.uniform(12,22),r.uniform(8,13),r.uniform(0,6),r.uniform(5,13); q=T-d0; k=NEON[r.randint(5)]
            if q<0: continue
            dr=(1-math.exp(-1.6*q))/1.6; x=x0+vx*dr+18*math.sin(ph+q*5); y=1500+vy*dr+260*q*q+90*q
            c.save(); c.translate(x,y); c.rotate(math.degrees(ph+q*sp*.5)); c.scale(1,max(.12,abs(math.cos(ph+q*sp)))); rr=skia.Rect.MakeXYWH(-w0/2,-h0/2,w0,h0); cc=0xFF000000|k[0]<<16|k[1]<<8|k[2]; c.drawRect(rr,stroke(col(INK,.75),4)); c.drawRect(rr,fill(cc)); c.restore()
    bg=over(bg,a)
    if dim>0: # chet qorong'iligi
        yy,xx=np.mgrid[-1:1:H*1j,-1:1:W*1j].astype(np.float32); bg*=(1-.28*dim*np.clip(xx**2*.6+yy**2*.7-.35,0,1))[...,None]
    fl=math.exp(-((n-20.62)*9)**2)*.35 if n>20.5 else 0
    bg=bg+(255-bg)*fl*.6
    return np.clip(bg,0,255).astype(np.uint8)
if __name__=='__main__':
    q=sys.argv[3]; F=range(*map(int,q.split(':'))) if ':' in q else [int(v) for v in q.split(',')]
    for f in F:
        if f<NF: cv2.imwrite(f'{OUT}/{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
