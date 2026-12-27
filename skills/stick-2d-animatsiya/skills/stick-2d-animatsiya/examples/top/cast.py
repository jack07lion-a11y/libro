"""Personajlar: Dada, O'g'il, To'p, Vaza."""
from toon import *
SKIN='#ffffff';LW=11.5
def base():
    return dict(x=0,y=0,s=1.,lean=0.,sq=1.,hx=0.,hy=0.,hr=0.,hs=1.,turn=0.,pitch=0.,gx=0.,gy=0.,
      al=(-52,118,-16,95),ar=(52,118,16,85),bl=(0,0),br=(0,0),mo=0.,
      hl='mitt',hR='mitt',eyes='dot',mouth='rest',fl=1,fr=1,foot=(0,0,0,0),sweat=0,ball=0)
NUM=['x','y','s','lean','sq','hx','hy','hr','hs','turn','pitch','gx','gy','al','ar','bl','br','mo','foot','sweat']
def lerp(a,b,t):
    r=dict(b)
    for k in NUM:
        r[k]=tuple(p+(q-p)*t for p,q in zip(a[k],b[k])) if isinstance(b[k],tuple) else a[k]+(b[k]-a[k])*t
    return r
CFG=dict(
 dada=dict(H=640,hw=142,hh=124,heady=462,shy=306,shw=92,aw=(76,64),hand=44,body='dada'),
 ogil=dict(H=470,hw=138,hh=122,heady=318,shy=180,shw=54,aw=(50,46),hand=35,body='ogil'))

class Draw:
    def __init__(s,cv,who,p,seed):
        s.cv,s.p,s.c,s.seed=cv,p,CFG[who],seed;s.who=who;s.k=0
    # --- deformatsiya
    def D(s,pts):
        P=np.atleast_2d(np.asarray(pts,float)).copy();p=s.p;t=np.clip(-P[:,1]/s.c['H'],-.2,1.3)
        wide=1+(1-p['sq'])*.75
        x=P[:,0]*wide+p['lean']*np.sign(t)*np.abs(t)**1.35*150;y=P[:,1]*p['sq']+abs(p['lean'])*t*8
        return np.c_[x,y]
    def headM(s):
        p=s.p;c=s.D([[p['hx']*.4,-s.c['heady']]])[0];c=c+[p['hx']*.6,p['hy']]
        r=math.radians(p['hr']+p['lean']*13);sx=1+(1-p['hs'])*.7;sy=p['hs']
        return c,np.array([[math.cos(r)*sx,-math.sin(r)*sy],[math.sin(r)*sx,math.cos(r)*sy]])
    def Hd(s,pts):
        c,M=s.headM();return np.atleast_2d(np.asarray(pts,float))@M.T+c
    def w(s,pts,a=1.1):
        s.k+=1;return wob(pts,s.seed*131+s.k,a)
    def ink(s,path,fill,lw=LW):
        if fill:s.cv.drawPath(path,fillp(fill))
        if lw:s.cv.drawPath(path,strokep(lw))
    def line(s,pts,lw=LW*.8,c=INK):s.cv.drawPath(curve(pts,False,1.),strokep(lw,c))
    # --- qo'l
    def hand(s,kind,c,ang,mir):
        R=s.c['hand'];a=math.radians(ang);ex=np.array([math.cos(a),math.sin(a)]);ey=np.array([-ex[1],ex[0]])*mir
        L=lambda x,y:np.array(c)+ex*x*R+ey*y*R
        f=.74*R;cre=[]
        B=blob(s.w([L(*q) for q in[(-.75,0),(-.55,-.8),(.15,-1.02),(.85,-.72),(1.05,0),(.8,.78),(.1,1.0),(-.55,.8)]]))
        def fin(a0,ln,x0=.2,y0=0,w=1.,tip=.92):
            t=math.radians(a0);q=(x0+ln*math.cos(t),y0+ln*math.sin(t));return capsule(L(x0,y0),L(*q),f*w,f*w*tip)
        if kind=='point':
            B=union(B,fin(-4,2.35,.2,-.52,.98),fin(-68,1.15,-.15,-.3,.9));cre=[[(.95,-.12),(.5,-.05),(.42,.12)],[(1.0,.3),(.58,.32),(.5,.48)]]
        elif kind=='open':
            B=union(B,fin(-34,1.9,.2,-.35),fin(-4,2.1,.25,-.02),fin(27,1.85,.2,.35),fin(-98,1.42,-.1,-.2,.95));cre=[[(-.1,.35),(.25,.5),(.55,.42)]]
        elif kind=='fist':
            cre=[[(1.0,-.38),(.52,-.36),(.4,-.2)],[(1.08,.02),(.58,.04),(.46,.2)],[(.92,.42),(.52,.42),(.42,.56)]]
            B=union(B,fin(-55,.95,-.1,-.4,.85))
        elif kind=='mitt':
            B=union(B,fin(-62,1.12,-.05,-.3,.85));cre=[[(1.02,.12),(.7,.14),(.55,.1)]]
        elif kind=='flat':
            B=union(B,fin(0,1.65,.2,-.3,1.),fin(3,1.75,.2,.12,1.),fin(8,1.5,.2,.5,.9),fin(-80,1.15,-.2,-.3,.9));cre=[[(1.9,-.08),(1.2,-.1)],[(1.85,.34),(1.2,.32)]]
        return B,[[L(*q) for q in l] for l in cre]
    def arm(s,side):
        p=s.p;c=s.c;sg=-1 if side=='l' else 1;dx,dy,bend,ang=p['al' if side=='l' else 'ar']
        sh=s.D([[sg*c['shw'],-c['shy']]])[0];hp=sh+np.array([dx,dy]);d=hp-sh;L=np.hypot(*d) or 1
        n=np.array([-d[1],d[0]])/L;el=(sh+hp)/2+n*bend*2;w0,w1=c['aw']
        # cho'zilsa ingichkalashadi (hajm saqlanadi)
        st=max(.62,min(1.12,(150/max(L,60))**.35)) if s.who=='dada' else max(.65,min(1.1,(95/max(L,40))**.3))
        kind=p['hl' if side=='l' else 'hR'];mir=-1 if side=='l' else 1
        if kind!='flat' and kind!='point' and ((side=='l' and -20<=ang<=130) or (side=='r' and 50<=ang<=200)):mir=-mir   # bosh barmoq ichkariga
        hd,cre=s.hand(kind,hp,ang,mir);A,C=limb(sh,el,hp,w0*st,w1*st)
        gh=p.get('smear_'+side)
        if gh is not None:   # smir: oldingi joydan hozirgisiga cho'zilgan qo'l
            hd=union(hd,capsule(sh+np.array(gh),hp,c['hand']*1.1,c['hand']*1.9))
        if s.who=='dada':
            s.ink(hd,SKIN)
            for l in cre:s.line(l,LW*.72)
            k=10;t0=C[:k+1];sl,_=limb(C[0],2*C[5]-(C[0]+C[k])/2,C[k],w0*st*1.18,w1*st*1.42)
            s.ink(sl,CH,0);s.cv.save();s.cv.clipPath(sl,True)
            tg=C[k]-C[k-2];tg/=np.hypot(*tg) or 1;nn=np.array([-tg[1],tg[0]]);e=C[k]+tg*w1*st*.5
            for o,cc in((-.42,CH2),(.0,CH3),(.42,CH2)):
                q=[C[i]+np.array([-(C[min(i+1,13)]-C[max(i-1,0)])[1],(C[min(i+1,13)]-C[max(i-1,0)])[0]])/max(np.hypot(*(C[min(i+1,13)]-C[max(i-1,0)])),1)*w0*o for i in range(0,k+2,2)]
                s.line(q+[e],7,cc)
            s.cv.drawPath(curve([e+nn*60-tg*13,e-tg*9,e-nn*60-tg*13],False,1),strokep(15,CH4))
            s.line([e+nn*60-tg*26,e-tg*22,e-nn*60-tg*26],5)
            s.cv.restore();s.patch(sl,sh,sg,w0*st*1.18)
        else:
            s.ink(union(A,hd),SKIN)
            for l in cre:s.line(l,LW*.68)
            k=5;sl,_=limb(C[0],C[2],C[k],w0*st*1.35,w1*st*1.62);s.ink(sl,TS,0);s.cv.save();s.cv.clipPath(sl,True)
            m=C[3];tg=C[4]-C[2];tg/=np.hypot(*tg) or 1;nn=np.array([-tg[1],tg[0]])
            s.line([m+nn*50,m+tg*3,m-nn*50],13,TS2);s.cv.restore();s.patch(sl,sh,sg,w0*st*1.35)
    def patch(s,sl,sh,sg,w):   # yelkada kontur ochiq: yeng tanaga qo'shilib ketadi
        s.cv.save();s.cv.clipPath(blob(ell(sh[0]-sg*w*.42,sh[1]+w*.02,w*.50,w*.44)),skia.ClipOp.kDifference,True)
        s.cv.drawPath(sl,strokep(LW));s.cv.restore()
    # --- yuz
    def face(s):
        p=s.p;tu=p['turn'];cx=tu*44;ey=(6 if s.who=='dada' else 9)+p['pitch']*20;dad=s.who=='dada';s.eyes_(cx,ey,dad)
        s.rest_(cx,tu,dad)
    def eyes_(s,cx,ey,dad,sp=None,brow=None,blw=1.):
        p=s.p;tu=p['turn'];sp=sp or (47 if dad else 45)
        for i,sg in enumerate((-1,1)):
            x=cx+sg*sp*(1-.16*max(0,sg*tu));k=p['eyes'];k=k[i] if isinstance(k,tuple) else k
            X=x+p['gx']*7;Y=ey+p['gy']*7;q=lambda a:s.Hd(s.w(a,.45))
            if k=='dot':s.ink(blob(q(ell(X,Y,14.5,18))),INK,0)
            elif k in('wide','tiny'):
                s.ink(blob(q(ell(x,ey-3,33,38))),SKIN,LW*.72);r=12 if k=='wide' else 6.5
                s.ink(blob(q(ell(x+p['gx']*15,ey-3+p['gy']*18,r,r*1.18))),INK,0)
            elif k=='happy':s.line(q([(x-21,ey+8),(x-9,ey-9),(x+9,ey-9),(x+21,ey+8)]),LW)
            elif k=='shut':s.line(q([(x-21,ey-3),(x-8,ey+8),(x+8,ey+8),(x+21,ey-3)]),LW)
            elif k=='squeeze':s.line(q([(x-sg*-19,ey-15),(x-sg*14,ey),(x-sg*-19,ey+13)]),LW)
            elif k in('half','angry','sly'):
                s.cv.save();a=dict(half=0,angry=.5,sly=.12)[k]*sg;cut=dict(half=-5,angry=-9,sly=-3)[k]
                lid=[(x-60,ey+cut+60*a),(x+60,ey+cut-60*a),(x+60,ey+80),(x-60,ey+80)]
                s.cv.clipPath(poly(s.Hd(lid)),True);s.ink(blob(q(ell(X,Y,16,19))),INK,0);s.cv.restore()
                s.line(q([(x-22,ey+cut+22*a),(x,ey+cut-1),(x+22,ey+cut-22*a)]),LW*.72)
            rs,ti=p['bl' if sg<0 else 'br'];by=(-46 if k in('wide','tiny') else -36)-rs*(16 if dad else 5)+ey+(2 if dad else 5);tt=-ti*14*sg
            if dad:
                top=[(x-29,by+tt*-1+3),(x-8,by-11-tt*.3),(x+12,by-11+tt*.35),(x+30,by+tt+3)];bot=[(x+14,by+5+tt*.45),(x-10,by+5-tt*.4)]
                s.ink(blob(q(top+bot),.9),brow or HAIR,4 if not brow else LW*.62)
            else:s.line(q([(x-19,by-tt),(x,by-7),(x+19,by+tt)]),LW*.86)
    def rest_(s,cx,tu,dad):
        p=s.p
        s.mouth(p['mouth'],cx*1.02+p['mo']*10,74+p['pitch']*14 if dad else 58+p['pitch']*15,1.05 if dad else 1.)
        if dad:
            up={'A':-5,'GASP':-8,'E':-4,'O':-3,'GRIT':-3}.get(p['mouth'],0);y=44+p['pitch']*15+up;x=cx*1.12
            m=[(0,-8),(-22,-17),(-52,-8),(-78,13),(-92,8),(-84,27),(-56,30),(-24,15),(0,10),(24,15),(56,30),(84,27),(92,8),(78,13),(52,-8),(22,-17)]
            s.ink(blob(s.Hd(s.w([(x+a*(1-.12*abs(tu)),y+b) for a,b in m],.7)),.85),HAIR,5)
            s.line(s.Hd([(x-50,y+9),(x-34,y+4)]),3.5,'#5a4a42');s.line(s.Hd([(x+34,y+4),(x+50,y+9)]),3.5,'#5a4a42')
            s.ink(blob(s.Hd(s.w([(x-17,y-24),(x-4,y-37),(x+13,y-33),(x+19,y-19),(x+2,y-10),(x-16,y-13)],.4))),SKIN,LW*.7)
        else:
            for a,b in((-86,26),(-74,35),(-90,40),(86,26),(74,35),(90,40)):
                if abs(cx+a)<118:s.ink(blob(s.Hd(ell(cx+a,b+9+p['pitch']*12,3.2,3.2))),'#d79a78',0)
            s.line(s.Hd([(cx-5+tu*4,27),(cx+3+tu*6,31),(cx+9+tu*4,25)]),LW*.62)
        if p['sweat']>0:
            for x,y,r in((-108,-50,1.),(112,-28,.8)):
                y+=p['sweat']*46;s.ink(blob(s.Hd([(x,y-24*r),(x+10*r,y),(x,y+11*r),(x-10*r,y)]),.9),'#9fd8f4',LW*.5)
    def mouth(s,k,x,y,m):
        q=lambda a,j=.5:s.Hd(s.w([(x+u*m,y+v*m) for u,v in a],j));lw=LW*.82
        shapes=dict(A=[(-38,-13),(0,-19),(38,-13),(32,20),(0,42),(-32,20)],E=[(-47,-14),(0,-17),(47,-14),(40,11),(0,20),(-40,11)],
          O=ell(0,4,22,26),U=ell(0,2,13,15),N=[(-31,-9),(0,-11),(31,-9),(24,8),(0,14),(-24,8)],GASP=ell(0,14,30,42),
          GRIN=[(-50,-14),(0,-8),(50,-14),(38,18),(0,34),(-38,18)],GRIT=[(-48,-13),(0,-10),(48,-15),(46,15),(2,12),(-46,17)])
        if k in shapes:
            P=blob(q(shapes[k]),1. if k!='GRIT' else .55);s.cv.drawPath(P,fillp('#1d0d0d'));s.cv.save();s.cv.clipPath(P,True)
            if k in('A','E','N','GRIN'):
                if k in('A','GRIN'):s.ink(blob(s.Hd([(x-26*m,y+30*m),(x-6*m,y+13*m),(x+22*m,y+17*m),(x+30*m,y+50*m),(x-26*m,y+50*m)])),'#c4574d',0)
                h=dict(A=-5,E=-2,N=-3,GRIN=5)[k];s.cv.drawPath(poly(s.Hd([(x-70*m,y-40*m),(x+70*m,y-40*m),(x+70*m,y+(h-1)*m),(x,y+(h+3)*m),(x-70*m,y+(h-1)*m)])),fillp(SKIN))
                s.line(s.Hd([(x-60*m,y+(h-1)*m),(x,y+(h+3)*m),(x+60*m,y+(h-1)*m)]),4.5)
                if s.who=='ogil' and k in('A','GRIN','E'):  # tushgan tish
                    s.cv.drawPath(poly(s.Hd([(x+3,y-40),(x+19,y-40),(x+18,y+h+4),(x+4,y+h+5)])),fillp('#1d0d0d'))
                if k=='E':s.cv.drawPath(poly(s.Hd([(x-70,y+9*m),(x+70,y+9*m),(x+70,y+60),(x-70,y+60)])),fillp(SKIN))
            if k=='GRIT':
                s.cv.drawPath(P,fillp(SKIN));s.line(s.Hd([(x-52,y+2),(x,y),(x+52,y+1)]),4.5)
                for u in(-27,-9,9,27):s.line(s.Hd([(x+u*m,y-18),(x+u*m+1,y+20)]),4)
            s.cv.restore();s.cv.drawPath(P,strokep(lw))
        elif k=='M':s.line(q([(-26,1),(-8,-2),(9,-2),(26,1)]),LW)
        elif k=='rest':s.line(q([(-20,2),(0,-1),(20,3)]),LW)
        elif k=='SMILE':
            s.line(q([(-42,-8),(-20,9),(20,9),(42,-8)]),LW);s.line(q([(36,-14),(47,-4)]),LW*.7)
        elif k=='SAD':s.line(q([(-30,8),(-12,-5),(12,-5),(30,8)]),LW)
        elif k=='WAVE':s.line(q([(-34,3),(-20,-6),(-7,4),(7,-5),(20,4),(34,-4)]),LW*.9)
        elif k=='SMIRK':s.line(q([(-26,5),(0,6),(24,-3),(34,-13)]),LW)
    # --- butun personaj
    def render(s,mid=None):
        cv,p=s.cv,s.p;cv.save();cv.translate(p['x'],p['y']);cv.scale(p['s'],p['s'])
        cv.drawPath(blob(ell(p['lean']*20,2,150 if s.who=='dada' else 105,17)),fillp('#0a0503',.42,9))
        s.legs()
        if not p['fl']:s.arm('l')
        if not p['fr']:s.arm('r')
        s.body()
        if p['fl']==1:s.arm('l')
        if p['fr']==1:s.arm('r')
        s.head()
        if mid:mid()
        if p['fl']==2:s.arm('l')
        if p['fr']==2:s.arm('r')
        cv.restore()
    def legs(s):
        f=s.p['foot'];dad=s.who=='dada'
        for sg,dx,dy in((-1,f[0],f[1]),(1,f[2],f[3])):
            hip=s.D([[sg*(40 if dad else 30),-108 if dad else -72]])[0];ft=np.array([sg*(46 if dad else 34)+dx,-24+dy]);w=(84,70) if dad else (64,54)
            L,_=limb(hip,(hip+ft)/2+[sg*3,0],ft,*w)
            if dad:
                s.ink(L,PANT);b=ft+[sg*6,0];s.ink(blob(s.w([b+q for q in np.array([(-40,-14),(-28,-31),(0,-33),(28,-31),(40,-14),(46,10),(28,24),(-28,24),(-46,10)])])),BOOT)
            else:
                s.ink(L,SKIN);S,_=limb(hip,(hip+ft)/2,hip+(ft-hip)*.36,72,74);s.ink(S,SHO)
                b=ft+[sg*7,4];s.ink(blob(s.w([b+q for q in np.array([(-30,-10),(0,-20),(30,-10),(36,8),(20,19),(-20,19),(-36,8)])])),SKIN)
                for t in(-7,7):s.line([b+[t+sg*6,17],b+[t+sg*6,9]],LW*.5)
    def body(s):
        cv=s.cv
        if s.who=='dada':
            B=blob(s.D(s.w([(-60,-364),(0,-374),(60,-364),(103,-326),(113,-220),(121,-110),(126,-66),(66,-54),(0,-60),(-66,-54),(-126,-66),(-121,-110),(-113,-220),(-103,-326)])),.95)
            s.ink(B,CH);cv.save();cv.clipPath(B,True)
            for x,c,w in((-100,CH2,9),(-79,CH3,6),(-58,CH2,9),(58,CH2,9),(79,CH3,6),(100,CH2,9)):
                s.line(s.D([(x*.86,-380),(x*.98,-250),(x*1.06,-130),(x*1.12,-40)]),w,c)
            t=s.p['turn']*16
            V=blob(s.D([(-50+t,-400),(50+t,-400),(34+t,-300),(10+t,-196),(20+t,-40),(-20+t,-40),(-10+t,-196),(-34+t,-300)]),.5);s.ink(V,SHIRT,LW*.8)
            s.line(s.D([(-46+t,-398),(-32+t,-300),(-8+t,-200)]),13,CH4);s.line(s.D([(46+t,-398),(32+t,-300),(8+t,-200)]),13,CH4)
            s.line(s.D([(-58+t,-398),(-42+t,-300),(-15+t,-196)]),LW*.5);s.line(s.D([(58+t,-398),(42+t,-300),(15+t,-196)]),LW*.5)
            S=blob(s.D(s.w([(-140,-196),(0,-184),(140,-196),(142,-148),(0,-138),(-142,-148)])),.6);s.ink(S,SASH,LW*.85)
            s.line(s.D([(-100,-168),(-40,-160),(6,-161)]),4.5,'#e9b64c');s.line(s.D([(52,-162),(100,-168)]),4.5,'#e9b64c')
            cv.restore();cv.drawPath(B,strokep(LW))
            k=np.array([[34+t,-165]]);K=blob(s.D(k+np.array([(-10,8),(8,2),(26,44),(30,78),(8,82),(-6,50)])));s.ink(K,SASH,LW*.75)
            s.ink(blob(s.D(k+ell(0,2,19,17))),SASH,LW*.75)
            s.line(s.D([(-92,-120),(-86,-92)]),LW*.6);s.line(s.D([(96,-118),(88,-96)]),LW*.6)
        else:
            Sx=blob(s.D(s.w([(-64,-104),(64,-104),(70,-66),(0,-56),(-70,-66)])),.7);s.ink(Sx,SHO)
            B=blob(s.D(s.w([(-44,-222),(0,-228),(44,-222),(68,-196),(68,-140),(74,-92),(0,-84),(-74,-92),(-68,-140),(-68,-196)])),.95)
            s.ink(B,TS);cv.save();cv.clipPath(B,True)
            for y in(-186,-148,-110):s.line(s.D([(-90,y-3),(0,y+7),(90,y-3)]),15,TS2)
            cv.restore();cv.drawPath(B,strokep(LW));s.line(s.D([(-46,-124),(-34,-118)]),LW*.55);s.line(s.D([(40,-118),(52,-126)]),LW*.55)
    def head(s):
        c=s.c;w,h=c['hw'],c['hh'];cv=s.cv;t=s.p['turn'];q=lambda a,j=1.:s.Hd(s.w(a,j))
        for sg in(-1,1):
            ex=sg*(w-2)-t*16
            if s.who=='ogil' or 1:
                s.ink(blob(q(ell(ex,14,19,25),.6)),SKIN);s.line(q([(ex+sg*4,4),(ex+sg*9,13),(ex+sg*3,20)],.3),LW*.5)
        sh=[(-w*.55,-h*.92),(0,-h*1.02),(w*.55,-h*.92),(w*.93,-h*.5),(w*1.0,h*.12),(w*.86,h*.66),(w*.42,h*.96),(0,h*1.02),(-w*.42,h*.96),(-w*.86,h*.66),(-w*1.0,h*.12),(-w*.93,-h*.5)]
        F=blob(q(sh));s.ink(F,SKIN)
        if s.who=='dada':
            for sg in(-1,1):  # chakka soch
                x=sg*w;s.ink(blob(q([(x*.97-t*5,-64),(x*.80,-66),(x*.80-t*6,-30),(x*.84,2),(x*.93,8),(x*1.0,-10),(x*1.02,-40)],.7),.8),HAIR,LW*.8)
            s.face()
            top=[(-w*.95,-80),(-w*.96,-110),(-w*.78,-172),(-w*.42,-197),(0,-201),(w*.42,-197),(w*.78,-172),(w*.96,-110),(w*.95,-80),(w*.5,-69),(0,-65),(-w*.5,-69)]
            C=blob(q(top),.75);s.ink(C,CAP);cv.save();cv.clipPath(C,True)
            for u in(-1.45,-.72,0,.72,1.45):   # qalampir gul
                x=(u+t*.42)*82;s_=max(.35,1-abs(x)/330);y=-140+abs(x)*.05
                pp=[(x-13*s_,y+20),(x-19*s_,y+2),(x-8*s_,y-20),(x+10*s_,y-31),(x+21*s_,y-24),(x+8*s_,y-15),(x+13*s_,y+4),(x+6*s_,y+20)]
                s.ink(blob(q(pp,.3)),'#f4efe2',0);s.ink(blob(q(ell(x-3*s_,y+5,5*s_,7),.2)),CAP,0)
            s.line(q([(-w*1.02,-104),(-w*.5,-95),(0,-91),(w*.5,-95),(w*1.02,-104)],.3),5,'#f4efe2')
            for i in range(-6,7):
                x=i*24+t*16
                if abs(x)<w*.96:s.line(s.Hd([(x-7,-77-abs(x)*.06),(x,-87-abs(x)*.06),(x+7,-77-abs(x)*.06)]),4,'#f4efe2')
            cv.restore();cv.drawPath(C,strokep(LW));s.line(q([(t*24-4,-198),(t*34,-180),(t*38,-168)],.4),LW*.5)
        else:
            hr=[(-w*1.03,-6),(-w*1.06,-62),(-w*.78,-122),(-w*.3,-146),(10,-150),(w*.42,-142),(w*.84,-112),(w*1.06,-58),(w*1.03,-6),(w*.92,-28),(w*.80,-58),(w*.56+t*14,-52),(w*.38+t*18,-74),(w*.12+t*20,-50),(-w*.1+t*20,-76),(-w*.36+t*18,-50),(-w*.56+t*14,-72),(-w*.82,-46),(-w*.93,-26)]
            s.face();R=blob(q(hr),.62)
            tf=s.p['hr']*.5;R=union(R,blob(q([(-26,-140),(-34-tf,-176),(-8-tf,-196),(-4,-166),(20-tf,-190),(42-tf,-182),(26,-160),(34,-138)]),.8));s.ink(R,HAIR)
            for a in([(-70,-118),(-92,-92),(-98,-70)],[(-22,-134),(-34,-112),(-34,-92)],[(56,-128),(70,-108),(72,-88)]):s.line(q(a,.4),LW*.5,'#5c463a')
CH,CH2,CH3,CH4='#1f6a70','#e2a93f','#a8323a','#7c1f2b'
SHIRT,SASH,PANT,BOOT='#f6efe0','#c23f34','#33303c','#1c1a20'
CAP,HAIR='#23202a','#2a1d18'
TS,TS2,SHO='#f0b73d','#d9482f','#4a7fc6'

def ball(cv,x,y,r,rot,sq=1.,ang=90,trail=None,seed=0):
    """rezina to'p: sq<1 - ang yo'nalishida ezilgan, >1 - cho'zilgan. hajm saqlanadi"""
    a=math.radians(ang);A=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]);M=A@np.diag([sq,1/math.sqrt(sq)])@A.T
    ro=math.radians(rot);Ro=np.array([[math.cos(ro),-math.sin(ro)],[math.sin(ro),math.cos(ro)]])
    f=lambda P:np.asarray(P,float)@Ro.T@M.T+[x,y]
    if trail is not None:   # smir
        cv.drawPath(capsule(trail,(x,y),r*.7,r*1.8),fillp('#d8402f'));cv.drawPath(capsule(trail,(x,y),r*.7,r*1.8),strokep(LW*.8))
        d=np.array([x,y])-trail;n=np.array([-d[1],d[0]])/(np.hypot(*d) or 1);
        cv.drawPath(curve([trail+d*.12,trail+d*.7]),strokep(r*.42,'#fbf4e4'))
    C=blob(wob(f(ell(0,0,r,r,n=16)),seed,.6));cv.drawPath(C,fillp('#d8402f'));cv.save();cv.clipPath(C,True)
    cv.drawPath(blob(f([(-r*1.3,.0),(0,r*.22),(r*1.3,0),(r*1.3,r*1.4),(-r*1.3,r*1.4)]),.6),fillp('#3569b4'))
    cv.drawPath(curve(f([(-r*1.2,-.02*r),(0,r*.2),(r*1.2,-.02*r)]),False,1),strokep(r*.36,'#fbf4e4'))
    cv.drawPath(curve(f([(-r*1.2,-.2*r),(0,r*.02),(r*1.2,-.2*r)]),False,1),strokep(5));cv.drawPath(curve(f([(-r*1.2,.17*r),(0,r*.39),(r*1.2,.17*r)]),False,1),strokep(5))
    cv.restore();cv.drawPath(C,strokep(LW));cv.save();cv.translate(x,y);cv.drawPath(curve([(-r*.55,-r*.34),(-r*.36,-r*.56),(-r*.12,-r*.66)],False,1),strokep(8,'#ffffff',.9));cv.restore()

BLU,BLU2,CRM='#2458a8','#3fa0b8','#f7f1e2'
def vase(cv,x,y,th=0,s=1.,piv=0,seed=0,sq=1.):
    """Rishton vazasi; piv=-1/+1: qaysi qirrasida turib tebranadi"""
    r=math.radians(th);R=np.array([[math.cos(r),-math.sin(r)],[math.sin(r),math.cos(r)]]);pv=np.array([piv*46,0])
    f=lambda P:((np.asarray(P,float)*[1/math.sqrt(sq),sq]-pv)@R.T+pv)*s+[x,y]
    hf=[(0,-262),(40,-262),(47,-252),(33,-240),(27,-215),(34,-190),(78,-150),(92,-104),(80,-52),(50,-14),(48,0)];P=hf+[(-a,b) for a,b in hf[::-1]]
    V=blob(wob(f(P),seed,.6),.8);cv.drawPath(V,fillp(CRM));cv.save();cv.clipPath(V,True)
    L=lambda pts,w,c:cv.drawPath(curve(f(pts),False,1),strokep(w*s,c))
    L([(-60,-250),(0,-245),(60,-250)],18,BLU);L([(-60,-212),(0,-207),(60,-212)],9,BLU2);L([(-90,-172),(0,-160),(90,-172)],8,BLU)
    L([(-110,-52),(0,-38),(110,-52)],8,BLU);L([(-90,-16),(0,-6),(90,-16)],20,BLU)
    for a in range(0,360,45):
        t=math.radians(a);c=(0+math.cos(t)*25,-104+math.sin(t)*25);cv.drawPath(blob(f(ell(*c,16,9,a))),fillp(BLU if a%90 else BLU2))
    cv.drawPath(blob(f(ell(0,-104,11,11))),fillp('#e2a93f'))
    for sx in(-1,1):
        L([(sx*66,-140),(sx*60,-104),(sx*68,-70)],7,BLU2);cv.drawPath(blob(f(ell(sx*80,-104,8,13))),fillp(BLU))
    cv.drawPath(blob(f([(48,-160),(110,-150),(110,0),(40,0),(66,-60),(72,-110)])),fillp('#5b6aa0',.22))
    cv.restore();cv.drawPath(V,strokep(LW*s));cv.drawPath(curve(f([(-58,-134),(-64,-108),(-58,-86)]),False,1),strokep(8*s,'#ffffff',.95))
def shard(cv,x,y,rot,k,s=1.,seed=0):
    S=[[(-46,10),(-30,-24),(8,-34),(48,-6),(20,16)],[(-30,14),(-16,-26),(26,-12),(30,14)],[(-22,8),(4,-22),(24,10)],[(-52,8),(-46,-30),(-10,-16),(4,-36),(40,-28),(54,8),(0,16)]][k%4]
    r=math.radians(rot);R=np.array([[math.cos(r),-math.sin(r)],[math.sin(r),math.cos(r)]]);f=lambda P:np.asarray(P,float)@R.T*s+[x,y]
    P=poly(f(S));cv.drawPath(blob(ell(x,y+16*s,46*s,7)),fillp('#0a0503',.4,5));cv.drawPath(P,fillp(CRM));cv.save();cv.clipPath(P,True)
    cv.drawPath(curve(f([(-60,-6),(0,0),(60,-8)]),False,1),strokep(13*s,BLU if k%2 else BLU2));cv.restore();cv.drawPath(P,strokep(LW*.85))
