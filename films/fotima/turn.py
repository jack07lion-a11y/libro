"""Burilish: yaw=0 old, +-45 yarim yon, +-90 yon, 180 orqa. Har kadr qaytadan chiziladi (2D).
Musbat yaw = yuz ekranning o'ngiga buriladi."""
from heroes import *
import cast2
S_=math.sin;C_=math.cos;rd=math.radians
# soch chizig'i: (yuzdan burchak, balandlik/h)
HL=dict(short=[(0,-.52),(25,-.62),(50,-.50),(72,-.44),(90,-.02),(125,.55),(180,.86)],
 side=[(-180,.86),(-120,.50),(-90,-.06),(-68,-.40),(-45,-.62),(-10,-.82),(20,-.74),(55,-.50),(75,-.44),(90,-.02),(125,.55),(180,.86)],
 spiky=[(0,-.55),(20,-.40),(35,-.62),(55,-.40),(75,-.48),(90,-.05),(125,.55),(180,.86)],
 curly=[(0,-.52),(25,-.44),(45,-.56),(72,-.38),(90,-.05),(125,.62),(180,.90)],
 long=[(0,-.84),(20,-.72),(40,-.58),(62,-.30),(80,.55),(95,.95),(180,1.1)],
 bun=[(0,-.82),(30,-.70),(55,-.50),(75,-.20),(95,.20),(125,.62),(180,.88)],
 capped=[(0,-.66),(50,-.56),(72,-.30),(90,-.02),(125,.52),(180,.84)])
def _wrap(a):return (a+180)%360-180
class Turn:
    """Person bilan birga meros: yaw poza parametri"""
    @property
    def Y(s):return rd(s.p.get('yaw',0.))
    def px(s,az,r):return r*S_(rd(az)+s.Y)
    def dp(s,az):return C_(rd(az)+s.Y)
    def joints(s,side):
        sh,E,T,fa,k=Fig.joints(s,side);p=s.p;sg=-1 if side=='l' else 1
        d=np.array([sg*s.c['shw']*(abs(C_(s.Y))-1),0.]);d[0]+=S_(s.Y)*sg*6
        sq=.3+.7*abs(C_(s.Y))
        def f(P):                      # tanadan tashqariga chiqqan qismi yon ko'rinishda yaqinlashadi
            v=P-sh
            return sh+d+np.array([v[0]*sq if v[0]*sg>0 else v[0],v[1]])
        return sh+d,f(E),f(T),fa,k
    def render(s,mid=None):
        sy=S_(s.Y)
        if abs(sy)>.35:
            far='fr' if sy>0 else 'fl';near='fl' if sy>0 else 'fr'
            if s.p[far]==1:s.p=dict(s.p);s.p[far]=0
        Draw.render(s,mid)
    def legs(s):
        c,L=s.c,s.L;f=s.p['foot'];lg=c['leg'];cy,sy=C_(s.Y),S_(s.Y);w=min(84,c['hip']*.72);q=w/84
        order=sorted((-1,1),key=lambda g:s.dp(g*90))
        for sg in order:
            dx,dy=(f[0],f[1]) if sg<0 else (f[2],f[3])
            hip=s.D([[sg*c['hip']*.38*abs(cy)+sy*sg*4,-lg]])[0];ft=np.array([sg*c['hip']*.42*abs(cy)-sy*sg*10+dx,-24+dy])
            P,_=limb(hip,(hip+ft)/2+[sg*3*cy,0],ft,w,w*.82);s.ink(P,SKIN if L['dress'] else L['pants'])
            toe=sy*26*q
            s.ink(blob(s.w([ft+[sg*6*abs(cy)+toe,0]+np.array([u*(1+.28*abs(sy))+(sy*8 if u*sy>0 else 0),v])*q for u,v in[(-40,-14),(-28,-31),(0,-33),(28,-31),(40,-14),(46,10),(28,24),(-28,24),(-46,10)]])),L['shoe'])
    def body(s):
        c,L,cv=s.c,s.L,s.cv;cy,sy=C_(s.Y),S_(s.Y);k=.66+.34*abs(cy)
        S,Hp,T,B0=c['shw']*k,c['hip']*k,c['shy']+58,c['leg']-34;b=30 if L['dress'] else B0;hp=Hp*(1.18 if L['dress'] else 1.)
        m=lambda u:-(b+(T-b)*u)
        B=blob(s.D(s.w([(-S*.66,-T+8),(0,-T),(S*.66,-T+8),(S*1.12,m(.86)),(max(S*1.1,Hp*.86),m(.52)),(hp,m(.18)),(hp*.98,m(.03)),(hp*.5,m(-.02)),(0,m(0)),(-hp*.5,m(-.02)),(-hp*.98,m(.03)),(-hp,m(.18)),(-max(S*1.1,Hp*.86),m(.52)),(-S*1.12,m(.86))])),.95)
        s.ink(B,L['top']);cv.save();cv.clipPath(B,True);pt=L['pattern'];Z=hp*1.2;t=sy*26
        if pt in('stripes','check'):
            for x in np.arange(-Z,Z+1,Z/3.5):s.line(s.D([(x*.8+t,-T-20),(x*.95+t,m(.5)),(x*1.08+t,m(-.1))]),10,L['top2'])
        if pt in('hstripes','check'):
            for y in np.linspace(.9,.06,5):s.line(s.D([(-Z,m(y)-4),(t,m(y)+8),(Z,m(y)-4)]),14 if pt!='check' else 8,L['top2'])
        if pt=='dots':
            for i in range(-4,5):
                for j in range(6):s.ink(blob(s.D(ell(i*Z/3+(j%2)*Z/6+sy*70,m(.05+j*.17),9,9))),L['top2'],0)
        front=cy>-.2;ctr=S*.86*sy
        if front:
            v=max(.25,cy)
            if L['coat']:
                s.ink(blob(s.D([(ctr-S*.5*v,-T-20),(ctr+S*.5*v,-T-20),(ctr+S*.24*v,m(.62)),(ctr+S*.2*v,m(-.1)),(ctr-S*.2*v,m(-.1)),(ctr-S*.24*v,m(.62))]),.5),L['coat'],LW*.8)
            elif not L['apron']:s.line(s.D([(ctr-S*.36*v,-T+2),(ctr,-T+20),(ctr+S*.36*v,-T+2)]),LW*.7)
        else:s.line(s.D([(-S*.3+ctr*.3,-T+2),(ctr*.3,-T+14),(S*.3+ctr*.3,-T+2)]),LW*.7);s.line(s.D([(ctr*.3,-T+22),(ctr*.3,m(.05))]),LW*.45)
        if L['belt']:s.ink(blob(s.D([(-Z,m(.40)),(0,m(.36)),(Z,m(.40)),(Z,m(.25)),(0,m(.21)),(-Z,m(.25))]),.6),L['belt'],LW*.85)
        cv.restore();cv.drawPath(B,strokep(LW));s.extra(S,T,m)
    def extra(s,S,T,m):pass
    def hair_region(s,q,style,w,h,lift=0.,grow=1.06):
        """bosh ustidan soch chizig'igacha"""
        tab=HL[style];az=[a for a,_ in tab];ys=[b for _,b in tab];Yd=s.p.get('yaw',0.)
        def line(x):
            vis=math.degrees(math.asin(max(-1,min(1,x/(w*grow)))));rel=_wrap(vis-Yd)
            a=rel if az[0]<0 else abs(rel)
            return np.interp(a,az,ys)*h
        top=[(-w*grow,-h*.2),(-w*grow,-h*.62),(-w*.76,-h*1.05),(-w*.28,-h*1.21),(w*.28,-h*1.21),(w*.76,-h*1.05),(w*grow,-h*.62),(w*grow,-h*.2)]
        xs=np.linspace(w*grow,-w*grow,19);bot=[(x,min(line(x),h*1.12)+lift) for x in xs]
        return blob(q(top+bot),.45)
    def head(s):
        c,L,cv,p=s.c,s.L,s.cv,s.p;w,h=c['hw'],c['hh'];q=lambda a,j=1.:s.Hd(s.w(a,j));py=p['pitch'];HC=L['haircol'];hat=L['hat'];hr=L['hair'];Y=s.Y;cy,sy=C_(Y),S_(Y);Yd=p.get('yaw',0.)
        w=w*(1-.04*abs(sy))
        if hr=='bun' and cy>-.3:s.ink(blob(q(ell(-sy*w*.8,-h*1.28,46,40))),HC)
        s.behind(q,w,h)
        if hr=='long' and cy>-.2:
            e=h*1.45;o=-sy*w*.45;n=1-.35*abs(sy)
            s.ink(blob(q([(o-w*.9*n,-h*.8),(o,-h*1.18),(o+w*.9*n,-h*.8),(o+w*1.18*n,0),(o+w*1.14*n,e*.8),(o+w*.7*n,e),(o,e*.86),(o-w*.7*n,e),(o-w*1.14*n,e*.8),(o-w*1.18*n,0)])),HC)
        ears=[sg for sg in(-1,1) if hr!='long' and hat!='scarf']
        def ear(sg):
            x=s.px(sg*94,w*1.0)
            s.ink(blob(q(ell(x,15,20-6*abs(cy)*0,26),.6)),SKIN);s.line(q([(x+sg*4*cy,5),(x+sg*9*cy,14),(x+sg*3*cy,22)],.3),LW*.5)
        for sg in ears:
            if s.dp(sg*94)<.3:ear(sg)
        face=[(-w*.54,-h*.93),(0,-h*1.02),(w*.54,-h*.93),(w*.92,-h*.5),(w,h*.1),(w*.92,h*.6),(w*.5,h*.96),(0,h*1.03),(-w*.5,h*.96),(-w*.92,h*.6),(-w,h*.1),(-w*.92,-h*.5)]
        if abs(sy)>.3 and cy>-.5:   # yon ko'rinish: iyak oldinga, ensa orqaga
            d=1 if sy>0 else -1;a=abs(sy)
            face=[(x+(d*w*.07*a if x*d>0 and y>h*.4 else 0)-(d*w*.06*a if x*d<0 and y>h*.4 else 0),y) for x,y in face]
        F=blob(q(face));s.ink(F,SKIN)
        for sg in ears:
            if s.dp(sg*94)>=.3:ear(sg)
        see=lambda az:s.dp(az)>.06
        fx=lambda az,r=.86:s.px(az,w*r)
        if L['cheeks']:
            for sg in(-1,1):
                if see(sg*46):s.ink(blob(s.Hd(ell(fx(sg*46,.84),46+py*12,21*max(.3,s.dp(sg*46)),14))),'#f3a08c',0)
        if L['freckles']:
            for sg in(-1,1):
                if see(sg*38):
                    for da,b in((-4,30),(6,39),(12,28)):s.ink(blob(s.Hd(ell(fx(sg*38+da,.9),b+py*12,3.2,3.2))),'#d79a78',0)
        ey=4+py*20
        for i,sg in enumerate((-1,1)):
            az=sg*23
            if see(az):s.eye1(i,sg,fx(az),ey,max(.38,min(1,s.dp(az)/C_(rd(23)))))
        if s.dp(0)>-.08:
            m=p['mouth'];ms=max(.42,s.dp(0));mx=fx(0,.84 if abs(sy)>.6 else .9);my=(74 if L['moust']!='none' else 62)+py*14
            s.mouth1(m,mx,my,ms)
            if L['moust']!='none':
                M=[(0,-8),(-22,-17),(-52,-8),(-78,13),(-92,8),(-84,27),(-56,30),(-24,15),(0,10)] if L['moust']=='thick' else [(0,-4),(-20,-13),(-48,-4),(-72,3),(-90,-9),(-92,-22),(-80,-24),(-72,-10),(-70,8),(-44,15),(-16,9),(0,6)]
                M=M+[(-a,b) for a,b in M[-2:0:-1]];up=-6 if m in('A','GASP','E','O','GRIN') else 0
                s.ink(blob(s.Hd(s.w([(mx+a*w/150*ms,44+py*15+up+b) for a,b in M],.6)),.85),HC,5)
        if L['glasses']:
            for sg in(-1,1):
                if see(sg*23):
                    k=max(.34,s.dp(sg*23));E_=ell(fx(sg*23),ey,43*k,41,n=14);s.line(q(list(E_)+[E_[0]],.4),LW*.62)
                    if abs(sy)>.5 and sg*sy<0:s.line(q([(fx(sg*23)-np.sign(sy)*40*k,ey-6),(s.px(sg*94,w),10)],.4),LW*.55)
            if see(0) and abs(sy)<.8:s.line(s.Hd([(fx(0)-9*cy,ey-4),(fx(0),ey-10),(fx(0)+9*cy,ey-4)]),LW*.62)
        # soch
        if hr!='none':
            style='capped' if hat in('cap','doppi') else hr
            if hat!='scarf':
                R=s.hair_region(q,style,w,h)
                if style=='spiky':
                    R=union(R,*[blob(q([(k*w-26,-h*1.02),(k*w-10-sy*40,-h*1.55+abs(k)*30),(k*w+26,-h*1.02)]),.5) for k in(-.5,-.12,.26,.6)])
                if style=='curly':
                    R=union(R,*[blob(q(ell(math.cos(a)*w*.98,-h*.42+math.sin(a)*h*.86,38,36))) for a in np.linspace(math.pi*.98,math.pi*2.02,9)])
                s.ink(R,HC)
        if s.dp(0)>-.08:
            mx=s.px(0,w*(1.0 if abs(sy)>.75 else .9));n=L['nose']
            if L['moust']!='none':s.ink(blob(s.Hd(s.w([(mx+a*n,y_) for a,y_ in[(-19,20+py*15),(-5,6+py*15),(14,10+py*15),(21,25+py*15),(3,35+py*15),(-17,32+py*15)]],.4))),SKIN,LW*.7)
            elif abs(sy)>.75:
                d=1 if sy>0 else -1;s.ink(blob(s.Hd(s.w([(mx-d*16,16+py*12),(mx+d*6,18+py*12),(mx+d*19*n,30+py*12),(mx+d*4,40+py*12),(mx-d*16,38+py*12)],.3))),SKIN,0);s.line(s.Hd([(mx-d*4,17+py*12),(mx+d*14*n,24+py*12),(mx+d*18*n,31+py*12),(mx+d*5,40+py*12),(mx-d*8,39+py*12)]),LW*.8)
            else:s.line(s.Hd([(mx-6*n+sy*6,27+py*14),(mx+3*n+sy*12,33+py*14),(mx+10*n+sy*4,25+py*14)]),LW*.64)
        s.hat(q,w,h)
        if p['sweat']>0:
            for x,y,r in((-w*.76,-44,1.1),(w*.80,-22,.9)):y+=p['sweat']*46;s.ink(blob(s.Hd([(x,y-24*r),(x+10*r,y),(x,y+11*r),(x-10*r,y)]),.9),'#9fd8f4',LW*.5)
        s.front(q,w,h)
    def behind(s,q,w,h):pass
    def front(s,q,w,h):pass
    def hat(s,q,w,h):
        L,cv=s.L,s.cv;hat=L['hat'];A_,Bc=L['hatcol'],L['hatcol2'];sy,cy=S_(s.Y),C_(s.Y)
        def dome(k,y1,y2):return [(-w*k,y1),(-w*k*1.01,y1-30),(-w*k*.80,y2+24),(-w*k*.44,y2),(0,y2-5),(w*k*.44,y2),(w*k*.80,y2+24),(w*k*1.01,y1-30),(w*k,y1),(w*.42,y1+10),(0,y1+14),(-w*.42,y1+10)]
        if hat=='doppi':
            C=blob(q(dome(.9,-h*.64,-h*1.54)),.75);s.ink(C,A_);cv.save();cv.clipPath(C,True)
            for az in range(-180,180,45):
                if s.dp(az)>.15:
                    X=s.px(az,w*.82);k=s.dp(az);s.ink(blob(q([(X,-h*1.30),(X+17*k,-h*1.12),(X,-h*.94),(X-17*k,-h*1.12)],.3)),Bc,0)
            s.line(q([(-w*.9,-h*.82),(0,-h*.72),(w*.9,-h*.82)],.3),6,Bc);cv.restore();cv.drawPath(C,strokep(LW))
        elif hat=='cap':
            C=blob(q(dome(1.04,-h*.54,-h*1.42)),.85)
            vx=sy*w*.95;hw_=w*(.62*abs(cy)+.36)
            vis=blob(q([(vx-hw_,-h*.60),(vx+hw_*.6,-h*.62),(vx+hw_+sy*26,-h*.42),(vx+sy*14,-h*.32),(vx-hw_+sy*8,-h*.42)]),.8)
            if cy<-.2:s.ink(vis,Bc)
            s.ink(C,A_);s.line(q([(-w*.98,-h*.62),(0,-h*.54),(w*.98,-h*.62)],.3),6,Bc)
            if cy>=-.2:s.ink(vis,Bc)
            s.ink(blob(q(ell(sy*10,-h*1.42,11,8))),Bc,LW*.6)
        elif hat=='scarf':
            O=blob(q([(0,-h*1.24),(w*.75,-h*1.0),(w*1.14,-h*.2),(w*1.08,h*.7),(w*.5,h*1.22),(0,h*1.30),(-w*.5,h*1.22),(-w*1.08,h*.7),(-w*1.14,-h*.2),(-w*.75,-h*1.0)]))
            if cy>-.25:
                pts=[]
                for az,y in((0,-.72),(42,-.52),(70,.1),(48,.72),(0,.98),(-48,.72),(-70,.1),(-42,-.52)):
                    a=max(-90,min(90,az+s.p.get('yaw',0.)));pts.append((w*1.0*S_(rd(a)),y*h))
                O=skia.Op(O,blob(q(pts),.5),skia.kDifference_PathOp)
            s.ink(O,A_)
            for az in range(-180,180,40):
                if s.dp(az)>.2:s.ink(blob(q(ell(s.px(az,w*.8),-h*1.0,9*s.dp(az),9),.2)),Bc,0)
    def eye1(s,i,sg,x,ey,k):
        p=s.p;e=p['eyes'];e=e[i] if isinstance(e,tuple) else e;q=lambda a:s.Hd(s.w(a,.45));X=x+p['gx']*7*k;Y=ey+p['gy']*7
        if e=='dot':s.ink(blob(q(ell(X,Y,14.5*k,18))),INK,0)
        elif e in('wide','tiny'):
            s.ink(blob(q(ell(x,ey-3,33*k,38))),SKIN,LW*.72);r=12 if e=='wide' else 6.5;s.ink(blob(q(ell(x+p['gx']*15*k,ey-3+p['gy']*18,r*k,r*1.18))),INK,0)
        elif e=='happy':s.line(q([(x-21*k,ey+8),(x-9*k,ey-9),(x+9*k,ey-9),(x+21*k,ey+8)]),LW)
        elif e=='shut':s.line(q([(x-21*k,ey-3),(x-8*k,ey+8),(x+8*k,ey+8),(x+21*k,ey-3)]),LW)
        elif e=='squeeze':s.line(q([(x+sg*19*k,ey-15),(x-sg*14*k,ey),(x+sg*19*k,ey+13)]),LW)
        else:
            s.cv.save();a=dict(half=0,angry=.5,sly=.12)[e]*sg;cut=dict(half=-5,angry=-9,sly=-3)[e]
            s.cv.clipPath(poly(s.Hd([(x-60,ey+cut+60*a),(x+60,ey+cut-60*a),(x+60,ey+80),(x-60,ey+80)])),True);s.ink(blob(q(ell(X,Y,16*k,19))),INK,0);s.cv.restore()
            s.line(q([(x-22*k,ey+cut+22*a),(x,ey+cut-1),(x+22*k,ey+cut-22*a)]),LW*.72)
        rs,ti=p['bl' if sg<0 else 'br'];thick=s.L['moust']!='none';by=(-46 if e in('wide','tiny') else -36)-rs*(16 if thick else 8)+ey+(2 if thick else 5);tt=-ti*14*sg
        if thick:s.ink(blob(q([(x-29*k,by-tt+3),(x-8*k,by-11-tt*.3),(x+12*k,by-11+tt*.35),(x+30*k,by+tt+3),(x+14*k,by+5+tt*.45),(x-10*k,by+5-tt*.4)]),.9),HAIR,4)
        else:s.line(q([(x-19*k,by-tt),(x,by-7),(x+19*k,by+tt)]),LW*.86)
        if s.L['lashes'] and e!='squeeze':
            r=(33 if e in('wide','tiny') else 17)*k
            for d in(0,10):s.line(s.Hd([(x+sg*(r-3),ey-12+d),(x+sg*(r+13*k),ey-22+d*1.2)]),LW*.55)
    def mouth1(s,m,x,y,ms):
        # og'iz shakli yon tomonda torayadi: vaqtincha Hd ni siqamiz
        old=s.Hd
        s.Hd=lambda pts:old((np.atleast_2d(np.asarray(pts,float))-[x,0])*[ms,1]+[x,0])
        s.mouth(m,x,y,1.02);s.Hd=old
class TPerson(Turn,Person):pass
class TProf(TPerson):
    def extra(s,S,T,m):
        if s.dp(-22)>.15:brooch(s,s.px(-22,S*.8),-s.c['shy']+12)
    def front(s,q,w,h):
        if s.dp(52)>.1:s.ink(blob(s.Hd(ell(s.px(36,w*.9),50+s.p['pitch']*14,5,5))),'#5a3a2e',0)
        if C_(s.Y)>.2:s.line(s.Hd([(s.px(-6,w),-118),(s.px(14,w),-108),(s.px(42,w),-84)]),9,'#d8d2cc')
        if C_(s.Y)<=-.3 and s.L['hair']=='bun':s.ink(blob(q(ell(-S_(s.Y)*w*.7,-h*.9,50,44))),s.L['haircol'])
class TYoung(TPerson):
    def braid(s,q,sg,w,h):
        x=s.px(sg*92,w*1.02);o=np.sign(x) or sg
        pts=[(x,h*.2),(x+o*14,h*.62),(x+o*10,h*1.02),(x+o*16,h*1.38)]
        for i,(a,b) in enumerate(pts):s.ink(blob(q(ell(a,b,30-i*3,34-i*2),.6)),s.L['haircol'],LW*.8)
        a,b=pts[-1];s.ink(blob(s.Hd(ell(a,b+30,15,10))),TQ,LW*.6);s.ink(blob(q([(a-10,b+36),(a+10,b+36),(a+4,b+68),(a-6,b+66)],.4)),s.L['haircol'],LW*.6)
    def behind(s,q,w,h):
        for sg in(-1,1):
            if s.dp(sg*92)<-.05:s.braid(q,sg,w,h)
    def front(s,q,w,h):
        for sg in(-1,1):
            if s.dp(sg*92)>=-.05:s.braid(q,sg,w,h)
        if s.dp(52)>.1:s.ink(blob(s.Hd(ell(s.px(36,w*.9),50+s.p['pitch']*14,5,5))),'#5a3a2e',0)
    def extra(s,S,T,m):
        if s.dp(-22)>.15:brooch(s,s.px(-22,S*.8),-s.c['shy']+8)
class TRektor(TPerson):
    def extra(s,S,T,m):
        if C_(s.Y)>-.1:
            t=S*.86*S_(s.Y);v=max(.3,C_(s.Y));top=-s.c['shy']-44
            s.ink(blob(s.D([(t-13*v,top),(t+13*v,top),(t+9*v,top+24),(t+20*v,top+112),(t,top+140),(t-20*v,top+112),(t-9*v,top+24)]),.4),'#a8323a',LW*.6)
class TAhmad(TPerson):
    def extra(s,S,T,m):
        if s.dp(0)>.25:
            t=S*.86*S_(s.Y)
            for y in(36,84,132):s.ink(blob(s.D(ell(t,-s.c['shy']+y,7*s.dp(0),7))),'#f2c14e',3)
CLS.clear()
CLS.update({w:TPerson for w in('yigit','qiz','uyatchan','xodim','bola')})
CLS.update(prof=TProf,fotima=TYoung,rektor=TRektor,ahmad=TAhmad)
