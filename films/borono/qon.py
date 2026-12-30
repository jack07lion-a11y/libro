"""Zarba va qon fizikasi. Zarrachalar: tezlik + og'irlik kuchi + yurak urishi bosimi; tomchilar qo'shilib suyuqlik bo'ladi, yerga tushsa yoyiladi, ko'lmak o'sadi.
Yaralar: tig' tanaga KIRADI (kirgan qismi ko'rinmaydi, narigi tomondan chiqadi), qo'l va bosh uzilsa kesim yuzasi va suyagi bor."""
from jang import *
import jang
HUM=('#b3121f','#4a040c');JIR=('#4f8f22','#142a08');G=2100.
def goo(cv,fn,c,sig=5.5):
    """tomchilarni suyuqlikdek birlashtiradi: xiralash + kesish; tashqarisida quyuq kontur"""
    for col_,gain,cut in((c[1],26,3.2),(c[0],26,11.5)):
        p=skia.Paint(ImageFilter=skia.ImageFilters.ColorFilter(skia.ColorFilters.Matrix([0,0,0,0,rgb(col_)[0],0,0,0,0,rgb(col_)[1],0,0,0,0,rgb(col_)[2],0,0,0,gain,-cut]),skia.ImageFilters.Blur(sig,sig)));cv.saveLayer(None,p);fn(cv);cv.restore()
def jet(p,ang,v,t0=0,dur=1.4,n=120,spread=9,r=13,hz=2.6,seed=1,decay=.7):return dict(p=p if callable(p) else (lambda b,q=p:q),ang=ang,v=v,t0=t0,dur=dur,n=n,spread=spread,r=r,hz=hz,seed=seed,decay=decay)
def blood(cv,t,jets,gy=1000,c=HUM,pools=(),drips=(),sig=5.5):
    """t: zarbadan keyingi vaqt; gy: yer sathi; pools: (x,rx,t0); drips: (x,y,uzunlik,kechikish,qalinlik)"""
    HL=[]
    def d(q):
        for x,R_,t0 in pools:
            u=t-t0
            if u>0:
                k=1-math.exp(-u*1.25);g=np.random.default_rng(int(x));m=14;q.drawPath(blob([(x+math.cos(i/m*6.283)*R_*k*g.uniform(.78,1.1),gy+22+math.sin(i/m*6.283)*R_*.17*k*g.uniform(.8,1.1)) for i in range(m)]),fillp('#000000'));HL.append((x-R_*.35*k,gy+14,R_*.2*k,R_*.02*k+1.5))
        for J in jets:
            g=np.random.default_rng(J['seed'])
            for i in range(N_:=int(J['n']*1.7)):
                b=(i+g.random())/N_;big=g.random();sp=g.normal(0,1);j2=g.uniform(-1,1);dep=g.uniform(-14,46);b=b**1.25*J['dur'];u=t-J['t0']-b
                if u<=0:continue
                P=np.array(J['p'](J['t0']+b),float);pr=(.42+.58*abs(math.sin(math.pi*J['hz']*b+.9)))*math.exp(-b*J['decay']);sm=big<.45;a=math.radians(J['ang'](J['t0']+b) if callable(J['ang']) else J['ang'])+math.radians(J['spread'])*sp*(1.9 if sm else .7);v=1.22*J['v']*pr*(1+.16*j2)*(1.12 if sm else 1);vx,vy=math.cos(a)*v,math.sin(a)*v;r=J['r']*(.34+.3*big if sm else .7+.55*(big-.45))*(.55+.45*pr)
                gg=gy+dep;D=vy*vy+2*G*(gg-P[1]);ul=(-vy+math.sqrt(D))/G if D>0 else 0
                if u<ul:
                    x,y=P[0]+vx*u,P[1]+vy*u+.5*G*u*u;wx,wy=vx,vy+G*u;L_=min(.026,u);q.drawPath(capsule((x,y),(x-wx*L_,y-wy*L_),r*2,r*1.0),fillp('#000000'))
                    if r>8 and i%5==0:HL.append((x-r*.3,y-r*.35,r*.34,r*.22))
                else:
                    k=min(1,(u-ul)*9);w=r*(1.1+1.9*k);q.drawPath(blob(ell(P[0]+vx*ul,gg,w,w*.30)),fillp('#000000'))
                    if u-ul<.14:          # yerga urilib sachrash
                        for s_ in(-1,1):e=(u-ul);q.drawPath(blob(ell(P[0]+vx*ul+s_*(w+e*260),gg-e*330+G*e*e,r*.3,r*.3)),fillp('#000000'))
        for x,y,L_,dl,w in drips:
            u=t-dl
            if u>0:k=1-math.exp(-u*1.5);q.drawPath(capsule((x,y),(x+math.sin(L_)*3,y+L_*k),w*.8,w*.62),fillp('#000000'));q.drawPath(blob(ell(x+math.sin(L_)*3,y+L_*k,w*.62,w*.82)),fillp('#000000'));HL.append((x-w*.16,y+L_*k-w*.1,w*.13,w*.26))
    goo(cv,d,c,sig)
    for x,y,a,b in HL:cv.drawPath(blob(ell(x,y,a,b)),fillp(mix(c[0],'#ffffff',.62),.8))
def section(cv,x,y,w,h,rot,c=HUM,w0=9):
    """kesim yuzasi: teri halqasi, et, suyak"""
    cv.save();cv.translate(x,y);cv.rotate(rot);O(cv,blob(ell(0,0,w,h)),mix(c[0],'#ffffff',.18),w0);cv.drawPath(blob(ell(0,0,w*.82,h*.8)),fillp(mix(c[0],c[1],.35)));[cv.drawPath(blob(ell(w*a,h*b,w*.12,h*.14)),fillp(c[1])) for a,b in((-.5,.1),(.48,-.2),(.1,.55),(-.2,-.55))];O(cv,blob(ell(0,0,w*.32,h*.36)),'#f6ecd4',w0*.6);cv.drawPath(blob(ell(0,0,w*.13,h*.16)),fillp('#c88a7a'));cv.restore()
def gash(cv,x,y,L_,w,rot,c=HUM):
    """yara: ochilgan lab, ichi qorong'i"""
    cv.save();cv.translate(x,y);cv.rotate(rot);O(cv,blob([(-L_,0),(-L_*.4,-w),(L_*.3,-w*.9),(L_,0),(L_*.4,w*.95),(-L_*.4,w)],.9),mix(c[0],'#ffffff',.22),8);cv.drawPath(blob([(-L_*.8,0),(-L_*.3,-w*.62),(L_*.3,-w*.55),(L_*.8,0),(L_*.3,w*.6),(-L_*.3,w*.6)],.9),fillp(c[1]));cv.restore()
def half(c,d,back=True,L_=3000):
    c,d=np.array(c,float),np.array(d,float);d/=np.hypot(*d);n=np.array([-d[1],d[0]]);s=1 if back else -1;return poly([c+n*L_,c+n*L_+d*L_*s,c-n*L_+d*L_*s,c-n*L_])
no=lambda *a,**k:None
def fig(cv,who,x,y,s=1.,al=(-60,150),ar=(60,150),lean=0,**k):
    p=base2();p.update(x=x,y=y,s=s,al=la(who,*al),ar=ra(who,*ar),lean=lean);p.update(k);return CLS.get(who,Person)(cv,who,p,3)
def W(f,q):p=f.p;return np.array([p['x'],p['y']])+np.array(q,float)*p['s']
def draw(f,cv=None):
    f.cv=cv or f.cv;old=cast.SKIN;f.render();return f
def lit_(cv,fn,x,y,H_,light=('#ff9a4a',1,.34),dark=.06):graded(cv,lambda c:fn(c),x,y,H_,light,dark)
def cutarm(f,side,at=.35):
    """qo'lni bilakdan kesadi: (tana chizuvchi, uzilgan bo'lak chizuvchi, kesim nuqtasi, yo'nalish)"""
    sh,E,T,fa,k=f.joints(side);C=E+(T-E)*at;d=(T-E)/np.hypot(*(T-E));orig=type(f).arm;w=f.c['aw'][1]/2*1.1;c=JIR if f.who[0]=='j' else HUM;rot=math.degrees(math.atan2(d[1],d[0]))+90
    def bodyp(cv):
        def arm(sd):
            if sd!=side:return orig(f,sd)
            pr=f.p['pl' if side=='l' else 'pr'];f.p['pl' if side=='l' else 'pr']=None;f.cv.save();f.cv.clipPath(half(C,-d),True);orig(f,sd);f.cv.restore();f.p['pl' if side=='l' else 'pr']=pr;section(f.cv,*C,w,w*.42,rot,c)
        f.arm=arm;f.cv=cv;f.render();del f.arm
    def piece(cv,off,ang):
        """off: dunyoda siljish, ang: aylanish"""
        X=W(f,C);cv.save();cv.translate(X[0]+off[0],X[1]+off[1]);cv.rotate(ang);cv.scale(f.p['s'],f.p['s']);cv.translate(-C[0],-C[1]);f.cv=cv;cv.save();cv.clipPath(half(C,d),True);old=[m.SKIN for m in(cast,cast2,people)]
        if f.who in SK:
            for m in(cast,cast2,people):m.SKIN=SK[f.who]
        orig(f,side)
        for m,o in zip((cast,cast2,people),old):m.SKIN=o
        cv.restore();section(cv,*C,w,w*.42,rot,c);cv.restore()
    return bodyp,piece,W(f,C),math.degrees(math.atan2(d[1],d[0]))
def cuthead(f):
    c=JIR if f.who[0]=='j' else HUM;N=f.D([[0,-f.c['shy']-14]])[0];Hc,_=f.headM();w=f.c['hw']*.40
    def bodyp(cv):f.head=lambda:section(f.cv,*N,w,w*.40,f.p['lean']*20,c);f.cv=cv;f.render();del f.head
    def piece(cv,off,ang):
        X=W(f,Hc);cv.save();cv.translate(X[0]+off[0],X[1]+off[1]);cv.rotate(ang);cv.scale(f.p['s'],f.p['s']);cv.translate(-Hc[0],-Hc[1]);section(cv,Hc[0],Hc[1]+f.c['hh']*1.0,w,w*.5,0,c);f.cv=cv;old=[m.SKIN for m in(cast,cast2,people)]
        for m in(cast,cast2,people):m.SKIN=SK.get(f.who,m.SKIN)
        type(f).head(f)
        for m,o in zip((cast,cast2,people),old):m.SKIN=o
        cv.restore()
    return bodyp,piece,W(f,N),W(f,Hc)
def fly(v,u,g=G,floor=None,w=0,y0=0):
    """uzilgan bo'lak parvozi, yerga tushib bir sakraydi: (dx,dy,burchak)"""
    vx,vy=v
    if floor is None:return vx*u,vy*u+.5*g*u*u,w*u
    h=floor-y0;ul=(-vy+math.sqrt(vy*vy+2*g*h))/g
    if u<ul:return vx*u,vy*u+.5*g*u*u,w*u
    e=u-ul;vb=-.26*(vy+g*ul);tb=2*abs(vb)/g;k=min(e,tb);return vx*ul+vx*.35*(1-math.exp(-e*4))*.4,h+(vb*k+.5*g*k*k if e<tb else 0),w*ul+w*.22*(1-math.exp(-e*4))
def slow(t,th,stop=.07,rate=.62,L_=1.0):
    """zarba lahzasi: bir zum qotadi, keyin sekinlashadi"""
    if t<th:return t-th
    t-=th
    if t<stop:return .012
    t-=stop;return .012+t*rate if t<L_ else .012+L_*rate+(t-L_)
def spearline(cv,a,b,w=15,bl=None,c=HUM):
    """a: dasta, b: uchi; bl: qonga belangan uzunlik"""
    a,b=np.array(a,float),np.array(b,float);d=(b-a)/np.hypot(*(b-a));n=np.array([-d[1],d[0]]);s=b-d*140;stick(cv,tuple(a),tuple(s),w,'#8a5426');T_=poly([b,s+d*36+n*40,s-d*6,s+d*36-n*40]);O(cv,T_,'#c9d6e0',12);cv.drawPath(poly([b-d*20,s],False),strokep(5))
    if bl:cv.save();cv.clipPath(union(T_,capsule(a,s,w*1.4,w*1.4)),True);cv.drawPath(half(b-d*bl,d),fillp(c[0],.92));cv.restore();cv.drawPath(T_,strokep(12))
L2=lambda a,b,k:tuple(x+(y-x)*k for x,y in zip(a,b))
