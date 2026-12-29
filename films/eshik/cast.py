from ink import *
SK1,SK2=hx('dc9c78'),hx('efb48a')
WH=hx('f6f0e4')
def hand(cv,H,ang,kind,flip=1,s=1.,col=SK1,w=.9,glove=False):
    """ang: bilakdan barmoq tomonga, gradus. flip: bosh barmoq tomoni"""
    a=math.radians(ang); M=np.array([[math.cos(a),-math.sin(a)*flip],[math.sin(a),math.cos(a)*flip]])*s*(1.32 if glove else 1)
    T=lambda P: np.asarray(P,float)@M.T+np.asarray(H,float); K=s*(1.32 if glove else 1)
    f=lambda P,W: limb(T(P),[k*K*(1.18 if glove else 1) for k in W])
    palm=blob(T([(-4,-10),(10,-14),(22,-11),(25,2),(21,13),(8,14),(-4,9)]))
    F={'open':[[(20,-10),(33,-17),(45,-22)],[(23,-3),(38,-6),(52,-6)],[(23,4),(37,6),(49,9)],[(18,10),(29,16),(38,22)]],
       'flat':[[(18,-4),(34,-4),(48,-1)],[(20,2),(34,3),(45,5)]],
       'relax':[[(20,-9),(32,-9),(41,-1)],[(22,-2),(34,0),(41,9)],[(21,6),(31,9),(36,17)],[(15,11),(24,16),(27,23)]],
       'grip':[[(18,-11),(33,-17),(44,-9)],[(22,-4),(38,-6),(48,3)],[(21,5),(35,8),(42,17)]],
       'fist':[]}[kind]
    if kind=='fist':
        p=U(blob(T([(-4,-10),(8,-16),(24,-14),(31,-3),(28,10),(14,16),(-2,11)]))); shape(cv,p,col,w,sh=(4,4))
        for y in(-6,1,8): stroke(cv,T([(15,y-1),(22,y),(29,y+1)]),.7)
        shape(cv,f([(4,-13),(14,-10),(20,-3)],[5.5,5.5,5]),col,w*.8,sh=(2,2)); return
    if kind=='flat':
        p=U(blob(T([(-4,-7),(10,-9),(22,-7),(24,3),(12,9),(-4,8)])),*[f(q,[5.5,5,4]) for q in F]); shape(cv,p,col,w,sh=(3,4))
        shape(cv,f([(4,-6),(12,-15),(21,-18)],[5.5,5,4]),col,w*.8,sh=(2,2)); return
    p=U(palm,*[f(q,[5.8,5.4,4.4]) for q in F],f([(4,-9),(12,-22),(22,-28)] if kind!='grip' else [(2,-8),(10,-23),(24,-30)],[6.4,5.8,4.6]))
    shape(cv,p,col,w,sh=(4,4),rnd=2)
    for q in F[1:]: stroke(cv,T([(q[0][0]-4,q[0][1]-3.5),(q[0][0]+3,q[0][1]-4)]),.6)
    if glove:
        for y in(-6,0,6): stroke(cv,T([(4,y),(16,y)]),.6)
def ball(cv,c,r,rot=0,sq=1.,dirn=0):
    cv.save(); cv.translate(float(c[0]),float(c[1])); cv.rotate(dirn); cv.scale(sq,1/sq); cv.rotate(-dirn)
    def deco(v):
        for k in range(5):
            a=rot+k*2*math.pi/5; q=np.array([math.cos(a),math.sin(a)])
            v.drawPath(poly([(q[0]*r*.93+math.cos(a+b)*r*.36,q[1]*r*.93+math.sin(a+b)*r*.36) for b in np.linspace(0,6.28,6)[:-1]]),paint((74,46,50)))
            stroke(v,[q*r*.36,q*r*.62],.8)
        v.drawPath(poly([(math.cos(rot+.63+b)*r*.36,math.sin(rot+.63+b)*r*.36) for b in np.linspace(0,6.28,6)[:-1]]),paint((74,46,50)))
    shape(cv,circ((0,0),r),hx('e9d3a8'),.95,sh=(r*.24,r*.2),deco=deco); cv.restore()
def eyes(cv,v,ex,ey,ez,rx,ry,p,skin,pup,iris=None,w=.85,crease=True):
    """p: gx gy -1..1, lu ll qovoq 0..1, lt qovoq qiyaligi (+ jahl)"""
    o=sorted((-1,1),key=lambda s:v.z((s*ex,ey,ez)))
    for s in o:
        if p.get('only') and s!=p['only']: continue
        n=np.array([s*.32,0,1.]); f=float((v.R@(n/np.linalg.norm(n)))[2])
        if f<.12: continue
        c=v.p((s*ex,ey,ez))[0]; k=v.k; rr=rx*k*min(1,f*1.05)*p.get('es',1); r2=ry*k*p.get('es',1); rot=math.atan2(v.M[1,0],v.M[0,0])
        E=circ(c,rr,r2,rot); q=rough(E,.35); cv.drawPath(q,paint(WH)); cv.save(); cv.clipPath(q,skia.ClipOp.kIntersect,True)
        cv.drawPath(circ(c+[0,-r2*1.25],rr*1.5,r2*.8),paint((150,110,140),.35))
        ux,uy=v.M[:,0]/k,v.M[:,1]/k
        g=c+ux*(p['gx']*rr*.58)+uy*(p['gy']*r2*.5)
        pr=pup*k*p.get('ps',1)
        if iris: cv.drawPath(circ(g,pr*1.55*min(1,f*1.1),pr*1.6,rot),paint(iris)); cv.drawPath(circ(g,pr*1.55*min(1,f*1.1),pr*1.6,rot),paint(INK,w=1.6))
        if p.get('quiv'): r_=np.random.default_rng(BOIL[0]*7+s); g=g+r_.normal(size=2)*.45*k*p['quiv']
        cv.drawPath(circ(g,pr*min(1,f*1.1),pr*1.08,rot),paint((30,18,24)))
        if p.get('refl'):       # ko'zidagi aks: to'p
            q_=g+[pr*.05,pr*.12]; cv.drawPath(circ(q_,pr*.62),paint((236,206,150))); cv.drawPath(circ(q_,pr*.62),paint((120,80,60),w=.5))
            for z in range(5): cv.drawPath(circ(q_+pr*.44*np.array([math.cos(z*1.257+.4),math.sin(z*1.257+.4)]),pr*.13),paint((74,46,50)))
            cv.drawPath(circ(q_,pr*.17),paint((74,46,50)))
        cv.drawPath(circ(g+[-pr*.35,-pr*.45],pr*.32),paint((255,255,255)))
        if p.get('wet'):
            we=p['wet']; wb=math.sin(BOIL[0]*1.1)*.06; cv.drawPath(circ(g+[pr*.42,pr*(.40+wb)],pr*.24*we),paint((255,255,255),.9)); 
            cv.drawPath(circ(c+uy*(r2*(1.32-.22*we)),rr*1.0,r2*.52),paint((206,232,246),.85)); cv.drawPath(circ(c+uy*(r2*(1.30-.22*we))+[-rr*.3,-r2*.42],rr*.2,r2*.06),paint((255,255,255),.95))
        lu,ll,lt=min(1,max(0,p['lu']+p.get('las',0)*s)),p['ll'],p.get('lt',0)
        def lid(y0,y1,up):
            a=c+ux*(-rr*1.3)+uy*(y0*r2); b=c+ux*(rr*1.3)+uy*(y1*r2); m=(a+b)/2+uy*(-.22*r2 if up else .16*r2)*(-1 if up and lu>.8 else 1); e=uy*r2*3*(-1 if up else 1)
            L=cr([a,m,b]); cv.drawPath(poly(np.r_[L,[b+e,a+e]]),paint(skin)); stroke(cv,L[::2],1.05,taper=False)
        yy=-1.02+2*lu; sl=p.get('sadl',0)*.38    # g'amgin qovoq: tashqi burchagi past
        if lu>.02 or lt: lid(yy+(sl if s<0 else -sl*.5),yy+(sl if s>0 else -sl*.5),True) if not lt else lid(yy+(lt*.55 if s>0 else -lt*.25),yy+(lt*.55 if s<0 else -lt*.25),True)
        if ll>.02: lid(1.02-1.5*ll,1.02-1.5*ll,False)
        cv.restore(); cv.drawPath(q,paint(INK,w=LW[0]*w))
def brow(cv,v,s,x0,x1,y,z,inn,out,bend,w,col,asy=0):
    inn+=asy*s; out+=asy*s
    P=[(s*x0,y-inn,z),(s*(x0+x1)/2,y-(inn+out)/2-bend,z*.97),(s*x1,y-out,z*.72)]
    if v.z((s*(x0+x1)/2,0,z))<6: return
    shape(cv,limb(v.p(P),[w*v.k*.8,w*v.k,w*v.k*.45]),col,.85,sh=(2,2),shade=.2)

# ===================== CHOL =====================
CH0=dict(x=0,y=905,neck=452,lean=0,by=0,yaw=0,pitch=0,roll=0,sx=1,sy=1,bi=0,bo=0,bb=5,lu=.18,ll=.12,lt=0,gx=0,gy=0,ps=1,es=1,mo=0,sm=0,must=0,
         rx=-80,ry=-190,lx=80,ly=-190,ra=95,la=85,rk='relax',lk='relax',hold=0,cap=0,glove=0,sway=0,ft=0,hs=1.,bend=1)
def chol(cv,p,layer='all'):
    p={**CH0,**p}; x,y=p['x'],p['y']; by=math.radians(p['by'])
    N=np.array([x+p['lean'],y-p['neck']]); hip=np.array([x+p['lean']*.22,y-250.]); hem=np.array([x+p['sway'],y-58.])
    # oyoq
    for s in(-1,1):
        fx=x+s*30*math.cos(by)+(p['ft']*s); a=np.array([fx,y-70]); f=np.array([fx,y-12])
        shape(cv,limb([a,f],[15,13]),hx('e9e1d2'),.9,sh=(6,2))
        d=math.sin(by)*24 or 0; shape(cv,blob([(fx-17,y-16),(fx+d*.3,y-26),(fx+17,y-17),(fx+17+max(d,0),y-4),(fx+d,y+2),(fx-17+min(d,0),y-3)]),hx('4a2f38'),.95,sh=(5,3))
    # chopon
    sp=cr([N+[0,16],(N+hip)/2+[-p['lean']*.10,0],hip,hem],n=10); hw=np.interp(np.linspace(0,1,len(sp)),[0,.10,.30,.60,.72,1],[24,50,55,62,60,74])*(.86+.14*abs(math.cos(by)))
    d=np.gradient(sp,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); Pn=np.c_[-d[:,1],d[:,0]]*-1
    at=lambda a,i0=0,i1=None:(sp+Pn*(hw*math.sin(a-0))[:,None])[i0:i1]
    out=poly(np.r_[at(math.pi/2),at(-math.pi/2)[::-1]])
    def near(s): return s*math.sin(by)
    S={s:N+[s*44*math.cos(by)+math.sin(by)*-6,34-p.get('sh',0)] for s in(-1,1)}
    def arm(s):
        H=np.array([x+p['rx' if s<0 else 'lx'],y+p['ry' if s<0 else 'ly']]); E,H2=ik(S[s],H,112,104,0,s)
        an=p['ra' if s<0 else 'la']; u=(H2-E)/np.linalg.norm(H2-E); cuff=H2-u*20
        if p['hold']==s: ball(cv,H2+np.array([math.cos(math.radians(an)),math.sin(math.radians(an))])*34*1.0,40,p.get('brot',.4))
        hand(cv,H2-u*1,an,p['rk' if s<0 else 'lk'],flip=p.get('rf' if s<0 else 'lf',s),s=1.08,col=SK1 if not p['glove'] else hx('b5743c'),glove=bool(p['glove']))
        sl=limb([S[s],E,cuff-u*16],[24,24,26])
        def dc(v):
            for q in(-14,-5,5,14): v.drawPath(line([S[s]+[q,0],E+[q,0],cuff+[q*1.1,0]]),paint(hx('e4b04a') if abs(q)<9 else hx('8c2f4f'),w=5))
        shape(cv,sl,hx('2f6f73'),1.,deco=dc,sh=(8,6)); m=np.array([-u[1],u[0]]); shape(cv,blob([cuff-u*9+m*29,cuff+u*4+m*31,cuff+u*9,cuff+u*4-m*31,cuff-u*9-m*29,cuff-u*4]),hx('8c2f4f'),.85,sh=(6,5),rnd=2)
    far=1 if by>.12 else(-1 if by<-.12 else 0)
    if far: arm(far)
    def dec(v):
        for k,a in enumerate(np.arange(-3.1,3.1,.31)):
            r=a+by
            if math.cos(r)<=.03: continue
            cl=[hx('e4b04a'),hx('8c2f4f'),hx('e9dcc0'),hx('8c2f4f')][k%4]; v.drawPath(poly(at(r),False),paint(cl,w=max(1.5,(9 if k%2 else 5)*math.cos(r))))
        if math.cos(by)>-.2:       # yoqa va old qirra
            o=at(by*.95); L=poly(np.r_[at(by-.42)[:12],at(by+.42)[:12][::-1]])
            tri=poly([sp[0]+Pn[0]*hw[0]*math.sin(by-.7),sp[0]+Pn[0]*hw[0]*math.sin(by+.7),o[13]]); v.drawPath(tri,paint(hx('f0e6d2')))
            for q in(-1,1): v.drawPath(poly([sp[0]+Pn[0]*hw[0]*math.sin(by+q*.9),o[13]],False),paint(hx('8c2f4f'),w=13))
            v.drawPath(poly(o[13:],False),paint(INK,w=3)); v.drawPath(poly(o[13:]+[7,0],False),paint(hx('8c2f4f'),w=9))
    shape(cv,out,hx('2f6f73'),1.12,sh=(20,4),deco=dec,rnd=8)
    i=int(len(sp)*.60); bl=limb([sp[i]-Pn[i]*(hw[i]+1),sp[i]+[0,5],sp[i]+Pn[i]*(hw[i]+1)],[11,13,11]); shape(cv,bl,hx('c8452f'),1.,sh=(4,5))
    k=sp[i]+Pn[i]*hw[i]*math.sin(by-.35)
    if math.cos(by)>.1: shape(cv,limb([k,k+[-7+p['sway']*.3,26],k+[-10+p['sway']*.6,48]],[7,9,12]),hx('c8452f'),.85,sh=(3,3)); shape(cv,circ(k,10),hx('c8452f'),.85,sh=(3,3))
    if p['hold']==2: ball(cv,[x+(p['rx']+p['lx'])/2,y+(p['ry']+p['ly'])/2],34,p.get('brot',.4))
    # bo'yin va bosh
    hc=N+np.array([math.sin(math.radians(p['roll']))*66,-58*p['sy']+0*p['pitch']]); 
    if p['by']!=0 or p['yaw']!=0: hc=hc+[7*math.sin(math.radians(p['yaw'])),0]
    shape(cv,limb([N+[0,24],hc+[0,20]],[21,20]),SK1,.95,sh=(8,6),shade=.42)
    def head(): cholhead(cv,hc,p)
    raised=lambda s: p['ry' if s<0 else 'ly']<-p['neck']+60
    for s in(-1,1):
        if s!=far and not raised(s): arm(s)
    head()
    for s in(-1,1):
        if s!=far and raised(s): arm(s)
def cholhead(cv,hc,p):
    v=Vol(hc,p['yaw'],p['pitch'],p['roll'],p['hs'],p['sx'],p['sy']); jd=p['mo']*20
    def ear(s):
        shape(cv,v.e((s*47,6,-6),(9,18,13)),SK1,.9,sh=(4,4)); 
        if abs(v.z((s*1,0,0)))>.35: stroke(cv,v.p([(s*52,-4,-4),(s*55,4,-12),(s*52,14,-6)]),.7)
    es=[s for s in(-1,1) if v.z((s*47,6,-6))<16]
    for s in es: ear(s)
    H=U(v.e((0,-16,0),(46,50,49)),v.e((0,34+jd*.5,8),(35,34+jd*.5,36)),v.e((23,24,20),(20,18,19)),v.e((-23,24,20),(20,18,19)))
    shape(cv,H,SK1,1.1,sh=(13,7),rnd=9)
    for s in(-1,1):
        if v.z((s*46,-4,-16))>-14 or True:
            if v.z((s*46,0,-14))>-30:
                shape(cv,U(*[v.e((s*(45-abs(a)*.1),-6+a*.55,-16+b),(9,11,13)) for a,b in((-18,-4),(0,4),(16,-6))]),WH,.85,sh=(4,4),shade=.22)
        if s not in es: ear(s)
    if v.z((0,0,1))<-.1:
        shape(cv,v.e((0,6,-32),(36,26,20)),WH,.85,sh=(6,5),shade=.22)
    F=v.z((0,0,1))
    if F>-.15:
        # yonoq, ajin
        for s in(-1,1):
            c=v.p((s*28,22-p['sm']*4,38))[0]
            if v.z((s*28,22,38))>14: cv.drawPath(circ(c,13*p['hs']),paint((216,96,80),.35,blur=5))
        # og'iz
        mw=15+p['sm']*9; my=47+jd*.4
        if p['mo']>.04 or p['sm']>.3:
            o=p['mo']*17+max(0,p['sm'])*5
            M=[(-mw,my-p['sm']*7-2,36),(0,my-2,44),(mw,my-p['sm']*7-2,36),(mw*.62,my+o*.8,40),(0,my+o+2,42),(-mw*.62,my+o*.8,40)]
            q=blob(v.p(M)); shape(cv,q,(92,30,42),.85,shade=0,rim=0)
            cv.save(); cv.clipPath(q,skia.ClipOp.kIntersect,True); cv.drawPath(blob(v.p([(-mw,my-9,38),(0,my-6,44),(mw,my-9,38),(mw*.8,my+3,42),(0,my+4,44),(-mw*.8,my+3,42)])),paint(WH)); cv.drawPath(circ(v.p((0,my+o+5,42))[0],12*p['hs'],9*p['hs']),paint((206,90,92))); cv.restore()
        elif F>.05: stroke(cv,v.p([(-9,60,38),(0,62-p['sm']*4,41),(9,60,38)]),.8)
        eyes(cv,v,15.5,-13,42,15,19.5,p,SK1,5.2)
        # ko'z osti xaltasi
        for s in(-1,1):
            if v.z((s*17,0,42))>14: stroke(cv,v.p([(s*8,9-p['ll']*7,47),(s*18,12-p['ll']*7,44),(s*28,6-p['ll']*7,36)]),.7)
        if p['lt']>.3 and F>.5:
            for q in(-3,3): stroke(cv,v.p([(q,-34,48),(q*.7,-26,50)]),.8)
        if p['bi']>7:
            for q in(0,7): stroke(cv,v.p([(-18,-41-q,44),(0,-45-q,48),(18,-41-q,44)]),.6)
        for s in(-1,1):
            if v.z((s*22,24,44))>16: stroke(cv,v.p([(s*17,16,50),(s*(27+p['sm']*3),22-p['sm']*3,46),(s*(33+p['sm']*4),34-p['sm']*5,40)]),.7)
            if p['sm']>.45 and v.z((s*36,-8,30))>10:
                for q in(-7,0,7): stroke(cv,v.p([(s*35,-12+q*.7,34),(s*42,-13+q*1.3,24)]),.6)
        if p['bi']<=7 and abs(p['lt'])<.3: stroke(cv,v.p([(-15,-41,45),(0,-43,48),(15,-41,45)]),.5)
        # mo'ylov
        def half(s):
            m=p['must']; P=[(s*2,29,52),(s*18,31-m*3,51),(s*36,41-m*15,38),(s*(47+m*4),52-m*36,24)]
            return limb(v.p(P),[9*p['hs'],13*p['hs'],10*p['hs'],2])
        hs=[s for s in(-1,1) if v.z((s*26,38,46))>4]
        if hs:
            shape(cv,U(*[half(s) for s in hs]),WH,1.,sh=(5,6),shade=.24,rnd=2)
            for s in hs:
                for q in(-4,4): stroke(cv,v.p([(s*10,32+q,53),(s*24,35+q-p['must']*5,48),(s*36,42+q-p['must']*15,40)]),.55,c=(150,130,140))
        # burun
        nz=shape(cv,U(v.e((0,-1,48),(8,14,12)),v.e((0,14,58),(16.5,17,21)),v.e((10,19,50),(8,9,10)),v.e((-10,19,50),(8,9,10))),hx('d98468'),1.05,sh=(7,6),shade=.32)
        g=v.p((-5,7,70))[0]; cv.save(); cv.clipPath(nz,skia.ClipOp.kIntersect,True); cv.drawPath(circ(g+[1,0],4.2,3),paint((255,240,220),.75)); cv.restore()
        for s in(-1,1): brow(cv,v,s,5,33,-37+(5 if p['cap'] else 0),47,p['bi'],p['bo'],p['bb'],7.2,WH,p.get('ba',0))
    a=np.linspace(0,2*math.pi,48,endpoint=False)
    if not p['cap']:   # do'ppi
        b=np.c_[np.cos(a)*47,np.full(48,-43),np.sin(a)*49]; t=np.c_[np.cos(a)*38,np.full(48,-84),np.sin(a)*40]
        def dc(cv2):
            for y,r in((-49,47),(-56,45.5)): 
                q=[(math.cos(z)*r,y,math.sin(z)*r*1.04) for z in np.linspace(0,6.28,60)]; cv2.drawPath(poly(v.p([w for w in q if v.z(w)-(-math.sin(math.radians(p['pitch']))*0)>-6] or q[:2]),False),paint(WH,w=2.4)) if 0 else None
            for k in range(8):
                z=k*math.pi/4+math.pi/2; c=(math.cos(z)*43,-66,math.sin(z)*45); f=v.z(c)-v.z((0,-66,0))
                if f<6: continue
                f/=45; m=v.p(c)[0]; ux=np.array([1,0.]); 
                P=[(0,-12),(6*f,-4),(7*f,5),(0,9),(-6*f,5),(-3*f,-3),(-6*f,-11)]
                cv2.drawPath(blob([m+np.array(q)*p['hs'] for q in P]),paint(WH)); cv2.drawPath(circ(m+[0,3],2*f+.4,2.6),paint(hx('26343f')))
            q=[(math.cos(z)*46.5,-50,math.sin(z)*48.5) for z in np.linspace(0,2*math.pi,60)]; q=[w for w in q if v.z(w)-v.z((0,-50,0))>-2]
            if len(q)>4:
                q=sorted(q,key=lambda w:v.p(w)[0][0]); cv2.drawPath(poly(v.p(q),False),paint(WH,w=3.2)); 
        shape(cv,v.hull(np.r_[b,t]),hx('26343f'),1.1,sh=(12,5),deco=dc,rnd=4,rim=.22)
        if p['pitch']>4: cv.drawPath(rough(poly(v.p(t)),.4),paint(hx('3a4c58'))); cv.drawPath(rough(poly(v.p(t)),.4),paint(INK,w=2.4))
    else: kepka(cv,v)

def kepka(cv,v):
    a=np.linspace(0,2*math.pi,48,endpoint=False)
    dome=U(v.e((0,-54,-4),(51,34,52)),v.hull(np.c_[np.cos(a)*49,np.full(48,-46),np.sin(a)*51]))
    def dc(cv2):
        for z in(-.9,0,.9): cv2.drawPath(line(v.p([(math.sin(z)*50,-44,math.cos(z)*50),(math.sin(z)*36,-70,math.cos(z)*36),(0,-88,0)])),paint(INK,.55,w=2.2))
    br=np.array([(math.sin(z)*(47),-48,math.cos(z)*48) for z in np.linspace(-1.15,1.15,12)]+[(math.sin(z)*50*1.05,-36,math.cos(z)*48+30*math.cos(z*1.2)) for z in np.linspace(1.15,-1.15,12)])
    vis=v.z((0,0,1))
    if vis<.0: shape(cv,poly(v.p(br)),hx('7c3a2a'),.95)
    shape(cv,dome,hx('a4553a'),1.1,sh=(12,6),deco=dc); shape(cv,circ(v.p((0,-88,0))[0],5,4),hx('7c3a2a'),.8,rim=0)
    if vis>=.0: shape(cv,poly(v.p(br)),hx('7c3a2a'),1.,sh=(4,5))

# ===================== BOLA =====================
BO0=dict(x=0,y=912,neck=176,lean=0,by=0,yaw=0,pitch=0,roll=0,sx=1,sy=1,bi=0,bo=0,bb=4,lu=.06,ll=0,lt=0,gx=0,gy=0,ps=1,es=1,mo=0,mw=1,sm=0,tooth=1,
         rx=-46,ry=-84,lx=46,ly=-84,ra=95,la=85,rk='relax',lk='relax',coin=0,ph=None,step=30,hs=1.,hair=0,bend=1,blush=.4,lift=0,fr=0,fl=0,frx=0,flx=0,sweat=0)
def bola(cv,p):
    p={**BO0,**p}; x=p['x']; y=p['y']-p['lift']; by=math.radians(p['by']); c,s_=math.cos(by),math.sin(by)
    N=np.array([x+p['lean'],y-p['neck']]); hip=np.array([x+p['lean']*.12,y-86.])
    dr=1 if s_>=0 else -1
    def foot(s):
        fx=x+s*17*max(abs(c),.25)+p['flx' if s>0 else 'frx']; fy=y-10-p['fl' if s>0 else 'fr']; tl=0
        if p['ph'] is not None:
            q=(p['ph']+(0 if s>0 else .5))%1; 
            if q<.5: fx=x+s*5+dr*p['step']*(1-4*q)
            else: w=(q-.5)*2; fx=x+s*5+dr*p['step']*(-1+2*w); fy-=math.sin(w*math.pi)*17; tl=-26*math.sin(w*math.pi)*dr*-1
        return np.array([fx,fy]),tl
    def leg(s):
        f,tl=foot(s); h=hip+[s*13*max(abs(c),.3),6]; k,f2=ik(h,f-[0,8],39,40,-dr if abs(s_)>.25 else -s*.6)
        shape(cv,limb([h,k,f2],[11,8.5,7.5]),SK2,.9,sh=(4,2))
        if s>0: 
            cv.save(); cv.translate(*map(float,k)); cv.rotate(-24); shape(cv,poly([(-8,-4),(8,-4),(8,4),(-8,4)]),hx('f3dcae'),.55,shade=0,rnd=2); cv.restore()
        shape(cv,limb([f2+[0,-11],f2+[0,2]],[8.5,8.5]),WH,.8,sh=(4,2),shade=.2)
        d=s_*17; cv.save(); cv.translate(float(f[0]),float(f[1])); cv.rotate(tl)
        shape(cv,blob([(-12,-9),(0,-12),(12,-9),(14+max(d,0),2),(d*.6,9),(-14+min(d,0),2)]),hx('c8452f'),.95,sh=(4,3)); stroke(cv,[(-13+min(d,0),6),(d*.5,10),(13+max(d,0),6)],1.3,c=WH); cv.restore()
        return h,k
    S={s:N+[s*25*c-s_*3,18-p.get('sh',0)] for s in(-1,1)}
    def arm(s):
        H=np.array([x+p['rx' if s<0 else 'lx'],y+p['ry' if s<0 else 'ly']]); E,H2=ik(S[s],H,48,46,0,s); an=p['ra' if s<0 else 'la']; u=(H2-E)/max(np.linalg.norm(H2-E),1e-3)
        shape(cv,limb([S[s],E,H2],[10,8.5,7]),SK2,.9,sh=(4,3)); k='rk' if s<0 else 'lk'
        hand(cv,H2,an,p[k],flip=p.get('rf' if s<0 else 'lf',s),s=.66,col=SK2,w=.85)
        if p['coin']==s: 
            q=H2+np.array([math.cos(math.radians(an)),math.sin(math.radians(an))])*17+[0,-9]; shape(cv,circ(q,10,6.5),hx('f2bf3c'),.75,sh=(3,2),shade=.35); cv.drawPath(circ(q-[2,1.5],4,2),paint((255,246,200)))
        e=S[s]+(E-S[s])*.55; shape(cv,limb([S[s],e],[14,16]),hx('f0e2c4'),.95,sh=(4,4),deco=lambda v:v.drawPath(poly([S[s]+(e-S[s])*.7+[-20,2],S[s]+(e-S[s])*.7+[20,-2]],False),paint(hx('3c78a8'),w=7)))
    far=1 if by>.2 else(-1 if by<-.2 else 0)
    if far: arm(far)
    o=[far,-far] if far else [-1,1]
    for s in o: leg(s)
    # shorti
    pts=[]
    for s in(-1,1):
        f,_=foot(s); h=hip+[s*13*max(abs(c),.3),0]; k,_=ik(h,f-[0,8],39,40,-dr if abs(s_)>.25 else -s*.6); pts.append(limb([h+[0,-6],h+(k-h)*.75],[15.5,16.5]))
    shape(cv,U(*pts,circ(hip+[0,2],25,15)),hx('4a5a86'),1.,sh=(7,4),rnd=3)
    sp=cr([N+[0,8],(N+hip)/2+[-p['lean']*.12-s_*5+p.get('arc',0),0],hip+[0,4]],n=8); hw=np.interp(np.linspace(0,1,len(sp)),[0,.2,.6,1],[13,25,27,24])*(.84+.16*abs(c)); tp=limb(sp[::4],hw[::4])
    def dc(v):
        for i in range(2,len(sp),3): v.drawPath(line([sp[i]+[-40,-3],sp[i]+[0,5],sp[i]+[40,-3]]),paint(hx('3c78a8'),w=8))
    shape(cv,tp,hx('f0e2c4'),1.05,sh=(10,4),deco=dc)
    hc=N+np.array([math.sin(math.radians(p['roll']))*40+7*math.sin(math.radians(p['yaw'])),-44*p['sy']])
    shape(cv,limb([N+[0,14],hc+[0,20]],[10,10]),SK2,.9,sh=(5,4),shade=.42)
    raised=lambda s:p['ry' if s<0 else 'ly']<-p['neck']+20
    for s in(-1,1):
        if s!=far and not raised(s): arm(s)
    bolahead(cv,hc,p)
    for s in(-1,1):
        if s!=far and raised(s): arm(s)
HAIR=hx('4b2a26')
def bolahead(cv,hc,p):
    v=Vol(hc,p['yaw'],p['pitch'],p['roll'],p['hs']*1.02,p['sx'],p['sy']); L=p['hair']; F=v.z((0,0,1)); jd=p['mo']*9
    def ear(s):
        shape(cv,v.e((s*53,9,-6),(11,17,11)),SK2,.9,sh=(4,4)); stroke(cv,v.p([(s*58,1,-4),(s*61,8,-8),(s*57,16,-4)]),.65)
    es=[s for s in(-1,1) if v.z((s*53,9,-6))<16]
    for s in es: ear(s)
    H=U(v.e((0,-6,0),(52,46,48)),v.e((0,20+jd*.5,8),(42,30+jd*.6,36)),v.e((29,20,18),(20,18,20)),v.e((-29,20,18),(20,18,20)))
    shape(cv,H,SK2,1.1,sh=(13,6),rnd=9)
    base=U(v.e((0,-16,-6),(57,44,53)),v.e((0,6,-22),(50,36,38)))
    sp=[]
    for (a,b,l) in((0,-60,30),(-24,-55,27),(24,-56,24),(-43,-42,22),(44,-40,22),(8,-52,20)):
        for z in(-24,14):
            sp.append(limb(v.p([(a*.6,b*.65,z),(a*.95,b*.98,z*1.1),(a*1.25+L*10+6,b*1.02-l*.62,z*1.3-6)]),[17*p['hs'],11*p['hs'],1]))
    G=U(base,*sp)
    if F>-.45:
        G=D(G,v.e((0,20,34),(47,43,40)))
        fr=[limb(v.p([(a,-38,40),(a*1.1+3,-30,50),(a*1.15+9+L*4,-22+abs(a)*.2,51)]),[11*p['hs'],9*p['hs'],1]) for a in(-30,-14,3,19,33) if v.z((a,-24,46))>6]
        if fr: G=U(G,*fr)
    shape(cv,G,HAIR,1.05,sh=(10,6),rnd=0,shade=.4,rim=.22)
    for a in(-30,-8,16): stroke(cv,v.p([(a,-48,24),(a*1.1+4,-40,38),(a*1.1+7,-30,46)]),.6,c=(122,74,58))
    for s in(-1,1):
        if s not in es: ear(s)
    if F<=-.15: return
    for s in(-1,1):
        if v.z((s*31,22,36))>12:
            q=v.p((s*31,22,36))[0]; cv.drawPath(circ(q,12*p['hs']),paint((226,92,76),p['blush'],blur=5))
            for a,b in((-5,-2),(1,3),(6,-2)): cv.drawPath(circ(v.p((s*(29+a),17+b,40))[0],1.5*p['hs']),paint((170,96,66),.8))
    eyes(cv,v,18,-2,44,16,21,p,SK2,5.6,iris=hx('7a4a2a'))
    for s in(-1,1): brow(cv,v,s,8,31,-27,47,p['bi'],p['bo'],p['bb'],5.2,hx('6e3c30'),p.get('ba',0))
    # og'iz
    mw=17*p['mw']; my=33+jd*.2; sm=p['sm']; o=p['mo']*20
    top=[(-mw,my-sm*7,36),(-mw*.5,my+sm*1.5,42),(0,my+sm*3,44),(mw*.5,my+sm*1.5,42),(mw,my-sm*7,36)]
    if p.get('wob'): top=[(a,b+math.sin(a*.42+BOIL[0]*1.9)*1.9*p['wob'],z) for a,b,z in top]
    if o>1.2:
        q=blob(v.p(top+[(mw*.72,my+o*.75,40),(0,my+o+sm*2,42),(-mw*.72,my+o*.75,40)])); shape(cv,q,(104,32,44),.85,shade=0,rim=0)
        cv.save(); cv.clipPath(q,skia.ClipOp.kIntersect,True)
        if p['tooth']:
            for a,b in((-.8,-.1),(.22,.95)) if sm>0 else((-.8,.8),): cv.drawPath(blob(v.p([(mw*a,my-8,40),(mw*b,my-8,40),(mw*b,my+min(7,o*.5)+sm*2,42),(mw*a,my+min(7,o*.5)+sm*2,42)]),3),paint(WH))
        cv.drawPath(circ(v.p((0,my+o+3,42))[0],mw*.6*p['hs'],7*p['hs']),paint((214,96,96))); cv.restore()
    else: stroke(cv,v.p(top),1.1); 
    if abs(sm)>.5:
        for s in(-1,1):
            if v.z((s*mw,30,36))>8: stroke(cv,v.p([(s*(mw+2),my-sm*7-4,35),(s*(mw+4),my-sm*7,34),(s*(mw+2),my-sm*7+4,35)]),.7)
    shape(cv,v.e((0,14,52),(7,6.5,8)),hx('e8957a'),.9,sh=(3,3))
    if p.get('wob'): stroke(cv,v.p([(-4,my+13,38),(0,my+12+math.sin(BOIL[0]*1.7)*.8,40),(4,my+13,38)]),.4,a=.6)
    if p.get('nose'): shape(cv,U(v.e((0,-1,48),(6,11,10)),v.e((0,14,58),(13,13,16))),hx('d98468'),1.,sh=(5,5))
    if p.get('cap'): kepka(cv,v)
    if p['sweat']:
        q=v.p((-44,-20+p['sweat']*40,20))[0]; shape(cv,blob([q+[0,-9],q+[5,2],q+[0,7],q+[-5,2]]),hx('bfe4f0'),.6,shade=.1)
