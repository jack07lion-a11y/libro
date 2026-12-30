"""2-versiya: ikki bo'g'imli qo'l, katta dumaloq panja, yoy bo'ylab harakat."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','top'))
from cast import *
import cast
CFG.update(
 oshpaz=dict(H=680,hw=156,hh=130,heady=486,shy=318,shw=118,U=112,F=104,aw=(88,80,68),R=57),
 bobo=dict(H=600,hw=132,hh=118,heady=430,shy=276,shw=88,U=98,F=92,aw=(76,72,64),R=51))
CFG['dada'].update(U=106,F=98,aw=(80,74,64),R=53);CFG['ogil'].update(U=72,F=68,aw=(52,50,48),R=44)
# yeng: (kalta?, asosiy rang, yo'l-yo'l ranglar, manjet)
SLEEVE=dict(oshpaz=(True,'#9c3140',(),'#c4525a'),bobo=(False,'#4d7046',('#e0b552','#8fb36a','#e0b552'),'#2f4a30'),dada=(False,CH,(CH2,CH3,CH2),CH4),ogil=(True,TS,(),TS2))
def base2():
    p=base();p.update(al=(-70,170,-1.,0.),ar=(70,170,1.,0.),hl='relax',hR='relax',bl=(0,0),br=(0,0),pl=None,pr=None,tl=0,tr=0,puffc=0.);return p
def lerp2(a,b,t):
    r=lerp(a,b,t)
    for n in('al','ar'):          # qo'l to'g'ri chiziqda emas, yelka atrofida YOY bo'ylab yuradi
        A,B=a[n],b[n];ra,rb=math.hypot(*A[:2]),math.hypot(*B[:2]);ta,tb=math.atan2(A[1],A[0]),math.atan2(B[1],B[0])
        ce=math.pi/2;ta=(ta-ce+math.pi)%(2*math.pi)-math.pi;tb=(tb-ce+math.pi)%(2*math.pi)-math.pi   # yelka ustidan emas, pastdan
        th=ta+(tb-ta)*t+ce;rr=ra+(rb-ra)*t;r[n]=(rr*math.cos(th),rr*math.sin(th),A[2]+(B[2]-A[2])*t,A[3]+(B[3]-A[3])*t)
    r['puffc']=a['puffc']+(b['puffc']-a['puffc'])*t
    return r
def limb2(C,w):
    T=np.gradient(C,axis=0);T/=np.maximum(np.hypot(T[:,0],T[:,1])[:,None],1e-6);N=np.c_[-T[:,1],T[:,0]];w=np.asarray(w)[:,None]/2
    p=poly(np.vstack([C+N*w,(C-N*w)[::-1]]));p=skia.Simplify(p) or p
    for i in range(0,len(C),2):p=union(p,blob(ell(*C[i],w[i,0]*1.004,w[i,0]*1.004,n=22)))
    return p
def paw(kind,R,ang,mir,c):
    """panja: kaft katta, barmoqlar kalta va yo'g'on; +x barmoq tomoni, -y bosh barmoq tomoni"""
    a=math.radians(ang);ex=np.array([math.cos(a),math.sin(a)]);ey=np.array([-ex[1],ex[0]])*mir
    L=lambda x,y:np.array(c)+ex*x*R+ey*y*R
    def fin(x0,y0,x1,y1,w0,w1=None):return capsule(L(x0,y0),L(x1,y1),w0*R,(w1 or w0)*R)
    O=lambda q:blob([L(*u) for u in q])
    palm=O([(-.95,-.62),(-.35,-.92),(.35,-.95),(.86,-.62),(1.0,0),(.88,.62),(.35,.96),(-.35,.92),(-.95,.62)]);cr=[]
    if kind=='open':
        B=union(palm,fin(.3,-.42,1.28,-.92,.66,.62),fin(.4,0,1.62,-.10,.68,.64),fin(.3,.42,1.36,.70,.66,.60),fin(-.25,-.4,.18,-1.48,.66,.58));cr=[[(-.38,.30),(-.02,.44),(.30,.30)]]
    elif kind=='relax':
        B=union(palm,O([(0,-.86),(.9,-.76),(1.42,-.36),(1.50,.10),(1.18,.56),(.4,.92),(-.2,.5)]),fin(-.2,-.5,.62,-1.16,.60,.54));cr=[[(1.36,-.10),(1.02,-.06),(.86,.02)],[(1.28,.30),(1.0,.32),(.86,.38)]]
    elif kind=='fist':
        B=union(palm,O(ell(.66,-.52,.44,.36)),O(ell(.80,-.02,.44,.36)),O(ell(.68,.48,.42,.36)),fin(-.3,-.62,.40,-.98,.56,.52))
        cr=[[(1.16,-.27),(.80,-.26),(.62,-.14)],[(1.16,.24),(.82,.25),(.64,.36)]]
    elif kind=='point':
        B=union(palm,fin(.3,-.46,2.02,-.56,.64,.56),O(ell(.72,.10,.40,.34)),O(ell(.60,.52,.40,.33)),fin(-.3,-.55,.12,-1.28,.58,.52));cr=[[(1.02,-.18),(.66,-.16),(.52,.0)],[(1.02,.32),(.70,.33),(.56,.44)]]
    elif kind=='pinch':       # chimdim: barmoq uchlari bitta nuqtada, jimjiloq ko'tarilgan
        B=union(palm,O([(-.1,-.88),(.70,-.90),(1.30,-.52),(1.52,-.16),(1.36,.04),(.7,.1),(0,0)]),fin(.0,.35,1.40,.02,.56,.42),fin(.25,.50,1.08,1.02,.50,.44));cr=[[(1.44,-.12),(1.06,-.10),(.72,-.24)],[(.74,.46),(.46,.36),(.36,.20)]]
    elif kind=='flat':        # kaft tepaga, taklif qilish
        B=union(palm,fin(.2,-.10,1.86,-.30,.60,.52),fin(.2,.22,1.90,.10,.60,.52),fin(.1,.50,1.70,.46,.56,.48),fin(-.35,-.45,.10,-1.24,.58,.52));cr=[[(1.96,-.12),(1.18,-.02)],[(1.86,.30),(1.16,.34)]]
    elif kind=='grip':        # buyumni qisib ushlash (buyum panja ostidan o'tadi)
        B=union(palm,O(ell(.62,-.50,.50,.35)),O(ell(.74,-.0,.52,.35)),O(ell(.62,.48,.48,.35)),fin(-.25,-.55,.50,-1.02,.56,.50))
        cr=[[(1.18,-.26),(.70,-.25),(.34,-.20)],[(1.18,.24),(.72,.25),(.36,.28)],[(.0,-.62),(.26,-.70),(.5,-.76)]]
    elif kind=='thumb':
        B=union(palm,O(ell(.70,-.36,.44,.34)),O(ell(.80,.10,.44,.34)),O(ell(.66,.54,.42,.33)),fin(-.15,-.4,.05,-1.62,.66,.60));cr=[[(1.16,-.13),(.76,-.12),(.52,-.06)],[(1.14,.32),(.76,.33),(.54,.38)]]
    return B,[[L(*q) for q in l] for l in cr]
class Fig(Draw):
    def joints(s,side):
        p=s.p;c=s.c;sg=-1 if side=='l' else 1;dx,dy,b,off=p['al' if side=='l' else 'ar']
        sh=s.D([[sg*c['shw'],-c['shy']]])[0];T=sh+np.array([dx,dy]);d=max(np.hypot(dx,dy),30);k=max(1,d/(c['U']+c['F'])*1.002);U,F=c['U']*k,c['F']*k
        d=max(d,abs(U-F)+2);A=math.acos(np.clip((U*U+d*d-F*F)/(2*U*d),-1,1));a=math.atan2(dy,dx)+b*A;E=sh+U*np.array([math.cos(a),math.sin(a)])
        v=T-E;fa=math.degrees(math.atan2(v[1],v[0]))+off;return sh,E,T,fa,k
    def handpos(s,side,x=.62,y=0):
        sh,E,T,fa,k=s.joints(side);a=math.radians(fa);R=s.c['R'];return T+R*x*np.array([math.cos(a),math.sin(a)]),fa
    def arm(s,side):
        p=s.p;c=s.c;sg=-1 if side=='l' else 1;sh,E,T,fa,k=s.joints(side);R=c['R'];w0,w1,w2=[w/k**.5 for w in c['aw']]
        # tirsak yumaloqlanadi
        A,B=sh+(E-sh)*.60,E+(T-E)*.40;t=np.linspace(0,1,9)[:,None];mid=(1-t)**2*A+2*t*(1-t)*E+t*t*B
        C=np.vstack([sh+(A-sh)*np.linspace(0,.9,4)[:,None],mid,B+(T-B)*np.linspace(.15,1,5)[:,None]]);n=len(C)
        w=np.r_[np.linspace(w0,w1,9),np.linspace(w1,w2,n-9)]
        a=math.radians(fa);hc=T+R*.62*np.array([math.cos(a),math.sin(a)])
        perp=np.array([-math.sin(a),math.cos(a)]);want=np.array([-sg*.65,-.76]);mir=-1 if np.dot(perp,want)>0 else 1
        if p['tl' if side=='l' else 'tr']:mir=-mir
        kind=p['hl' if side=='l' else 'hR'];hd,cr=paw(kind,R,fa,mir,hc);gh=p.get('smear_'+side)
        if gh is not None:hd=union(hd,capsule(sh+np.array(gh),hc,R*.8,R*1.75));cr=[]
        prop=p.get('pl' if side=='l' else 'pr')
        if prop:prop(s,hc,fa,mir,0)
        full=limb2(C,w)
        short,col1,strp,cuff=SLEEVE[s.who]
        if short:      # bilak va panja - bitta yaxlit shakl
            s.ink(union(full,hd),SKIN);m=8;sl=limb2(C[:m],w[:m]*1.16)
        else:
            s.ink(hd,SKIN);m=n-1;sl=limb2(C[:m],np.linspace(w0*1.1,w2*1.5,m))
        for l in cr:s.line(l,LW*.74)
        s.ink(sl,col1,0);s.cv.save();s.cv.clipPath(sl,True)
        e=C[m-1];tg=C[m-1]-C[m-3];tg=tg/(np.hypot(*tg) or 1);nn=np.array([-tg[1],tg[0]])
        if short:
            hw=w[m-1]*.58;q=e+tg*hw*.55;s.cv.drawPath(curve([q+nn*70-tg*9,q,q-nn*70-tg*9],False),strokep(20,cuff));s.line([q+nn*70-tg*20,q-tg*11,q-nn*70-tg*20],5.5)
        else:
            T_=np.gradient(C,axis=0);T_/=np.maximum(np.hypot(T_[:,0],T_[:,1])[:,None],1e-6);N_=np.c_[-T_[:,1],T_[:,0]]
            os_=np.sign(np.dot(N_[n//2],E-(sh+T)/2)) or 1;fo=np.hypot(*(T-sh))/(c['U']+c['F'])<.62
            for o,cc in(((.10*os_,1),(.34*os_,0)) if fo else ((-.30,0),(.02,1),(.33,2))):strp and s.line(C[1:m]+N_[1:m]*w0*o,8,strp[cc])
            q=e+tg*w2*.55;s.cv.drawPath(curve([q+nn*70-tg*8,q,q-nn*70-tg*8],False),strokep(20,cuff));s.line([q+nn*70-tg*20,q-tg*12,q-nn*70-tg*20],5.5)
        s.cv.restore()
        if not short and p['fl' if side=='l' else 'fr']!=2:s.patch(sl,sh,sg,w0*1.05)
        else:s.cv.drawPath(sl,strokep(LW))
        f=E-(sh+T)/2;fl=np.hypot(*f)
        if fl>26 and not short:f/=fl;u=(T-sh)/max(np.hypot(*(T-sh)),1);z=E-f*w1*.40;s.line([z-u*13-f*4,z+f*5,z+u*13-f*4],LW*.55)   # tirsak burmasi
        if prop:prop(s,hc,fa,mir,1)
    def body(s):
        if s.who in('dada','ogil'):return Draw.body(s)
        cv=s.cv;t=s.p['turn']*18
        if s.who=='oshpaz':
            B=blob(s.D(s.w([(-74,-392),(0,-400),(74,-392),(134,-346),(152,-250),(172,-150),(166,-60),(80,-40),(0,-38),(-80,-40),(-166,-60),(-172,-150),(-152,-250),(-134,-346)])),.95);s.ink(B,OSH1);cv.save();cv.clipPath(B,True)
            Q=blob(s.D([(-66+t,-352),(0+t,-340),(66+t,-352),(84+t,-262),(136+t,-214),(150,-30),(0,-10),(-150,-30),(-136+t,-214),(-84+t,-262)]),.7);s.ink(Q,'#f5ecd6',LW*.85)
            for x in(-60,60):s.line(s.D([(x+t,-352),(x*1.15+t,-410)]),17,'#0d0a09');s.line(s.D([(x+t,-352),(x*1.15+t,-410)]),8,'#f5ecd6')
            s.line(s.D([(-74+t,-318),(0+t,-306),(74+t,-318)]),6,'#c23f34');s.line(s.D([(-150,-92),(0,-76),(150,-92)]),6,'#c23f34')
            for i in range(-3,4):s.ink(blob(s.D(ell(i*40+t*.5,-62+abs(i)*-3,9,9))),'#c23f34' if i%2 else '#1f6a70',0)
            K=blob(s.D([(-58+t,-214),(0+t,-206),(58+t,-214),(54+t,-140),(0+t,-126),(-54+t,-140)]),.6);s.ink(K,'#ece0c2',LW*.62);s.line(s.D([(-46+t,-196),(0+t,-189),(46+t,-196)]),4)
            s.ink(blob(s.D([(70+t,-262),(92+t,-254),(86+t,-236),(68+t,-242)])),'#d9913f',0)
            cv.restore();cv.drawPath(B,strokep(LW))
        else:
            B=blob(s.D(s.w([(-56,-338),(0,-346),(56,-338),(98,-300),(112,-210),(126,-60),(60,-48),(0,-54),(-60,-48),(-126,-60),(-112,-210),(-98,-300)])),.95);s.ink(B,BOB1);cv.save();cv.clipPath(B,True)
            for x,c,w in((-96,BOB2,10),(-72,BOB3,7),(-50,BOB2,10),(50,BOB2,10),(72,BOB3,7),(96,BOB2,10)):s.line(s.D([(x*.85,-350),(x,-200),(x*1.12,-40)]),w,c)
            s.ink(blob(s.D([(-40+t,-360),(40+t,-360),(16+t,-200),(18+t,-40),(-18+t,-40),(-16+t,-200)]),.6),SHIRT,LW*.8)
            S=blob(s.D([(-140,-176),(0,-164),(140,-176),(142,-130),(0,-120),(-142,-130)]),.6);s.ink(S,'#2f5f9e',LW*.85);s.line(s.D([(-100,-150),(100,-148)]),5,'#e9d9a8');cv.restore();cv.drawPath(B,strokep(LW))
    def legs(s):
        if s.who in('dada','ogil'):return Draw.legs(s)
        if s.who=='bobo':
            for sg in(-1,1):
                b=np.array([sg*46+s.p['foot'][0],-24]);s.ink(limb(s.D([[sg*40,-90]])[0],b+[0,-20],b,74,62)[0],PANT);s.ink(blob(s.w([b+q for q in np.array([(-40,-14),(-28,-31),(0,-33),(28,-31),(40,-14),(46,10),(28,24),(-28,24),(-46,10)])])),BOOT)
    def head(s):
        if s.who in('dada','ogil'):return Draw.head(s)
        c=s.c;w,h=c['hw'],c['hh'];cv=s.cv;p=s.p;t=p['turn'];q=lambda a,j=1.:s.Hd(s.w(a,j));cx=t*44;pc=p['puffc'];osh=s.who=='oshpaz'
        for sg in(-1,1):
            ex=sg*(w-1)-t*16;s.ink(blob(q(ell(ex,16,21,27),.6)),SKIN);s.line(q([(ex+sg*4,5),(ex+sg*10,15),(ex+sg*3,23)],.3),LW*.5)
        jw=1.06+pc*.12 if osh else .98
        sh=[(-w*.52,-h*.94),(0,-h*1.02),(w*.52,-h*.94),(w*.90,-h*.52),(w*.99,h*.08),(w*jw,h*.52),(w*.62,h*.95),(0,h*1.05),(-w*.62,h*.95),(-w*jw,h*.52),(-w*.99,h*.08),(-w*.90,-h*.52)]
        s.ink(blob(q(sh)),SKIN)
        if osh:
            for sg in(-1,1):
                x=sg*w;s.ink(blob(q([(x*.95-t*5,-66),(x*.80,-68),(x*.81-t*6,-38),(x*.86,-8),(x*.96,-6),(x*1.0,-28),(x*1.0,-50)],.7),.8),HAIR,LW*.8)
                s.ink(blob(s.Hd(ell(cx*.9+sg*92,48+p['pitch']*12,23,15))),'#f3a08c',0)
            s.line(s.Hd([(-42+cx*.4,h*.90),(0+cx*.4,h*.97),(42+cx*.4,h*.90)]),LW*.6)
            s.eyes_(cx,4+p['pitch']*20,True,54)
            m=p['mouth'];s.mouth(m,cx*1.02,76+p['pitch']*14,1.12);y=44+p['pitch']*15+{'A':-5,'GASP':-9,'E':-3,'O':-3,'GRIT':-3,'GRIN':-3}.get(m,0);x=cx*1.12
            for sg in(-1,1):       # ingichka, uchi buralgan mo'ylov
                M=[(x+sg*2,y-3),(x+sg*20,y-13),(x+sg*48,y-4),(x+sg*72,y+3),(x+sg*90,y-9),(x+sg*92,y-26),(x+sg*80,y-28),(x+sg*78,y-16),(x+sg*66,y-10),(x+sg*70,y+8),(x+sg*44,y+15),(x+sg*16,y+9)]
                s.ink(blob(s.Hd(s.w([(a,b) for a,b in M],.4)),.85),HAIR,5)
            s.ink(blob(s.Hd(s.w([(x-22,y-28),(x-6,y-45),(x+15,y-41),(x+24,y-25),(x+4,y-12),(x-19,y-15)],.4))),SKIN,LW*.72)
            gy_=16 if m in('A','E','O','GASP','GRIN','GRIT') else 0;s.ink(blob(s.Hd(s.w([(cx-13,h*.80+gy_),(cx+13,h*.80+gy_),(cx+9,h*1.0+gy_*.7),(cx,h*1.09+gy_*.7),(cx-9,h*1.0+gy_*.7)],.4))),HAIR,LW*.6)
            top=[(-w*.80,-88),(-w*.82,-116),(-w*.66,-176),(-w*.36,-199),(0,-203),(w*.36,-199),(w*.66,-176),(w*.82,-116),(w*.80,-88),(w*.42,-78),(0,-74),(-w*.42,-78)];C=blob(q(top),.75);s.ink(C,'#1d5146');cv.save();cv.clipPath(C,True)
            for u in(-1.45,-.72,0,.72,1.45):
                X=(u+t*.42)*76;k=max(.35,1-abs(X)/300);y=-144+abs(X)*.05
                pp=[(X-13*k,y+20),(X-19*k,y+2),(X-8*k,y-20),(X+10*k,y-31),(X+21*k,y-24),(X+8*k,y-15),(X+13*k,y+4),(X+6*k,y+20)];s.ink(blob(q(pp,.3)),'#f7edd2',0);s.ink(blob(q(ell(X-3*k,y+5,5*k,7),.2)),'#c23f34',0)
            s.line(q([(-w*.86,-112),(-w*.42,-103),(0,-99),(w*.42,-103),(w*.86,-112)],.3),6,'#e2a93f');cv.restore();cv.drawPath(C,strokep(LW))
        else:
            s.eyes_(cx,-2+p['pitch']*20,True,44,'#ddd6ca')
            y=40+p['pitch']*15;x=cx
            Bd=[(-w*.93,-6),(-w*.70,20),(x*.5-44,y-6),(x,y-14),(x*.5+44,y-6),(w*.70,20),(w*.93,-6),(w*1.0,48),(w*.84,108),(w*.52,158),(w*.20,206),(0,222),(-w*.20,206),(-w*.52,158),(-w*.84,108),(-w*1.0,48)]
            s.ink(blob(q(Bd,1.2),.85),BEARD);s.mouth(p['mouth'],x*1.02,y+30,.98)
            up={'A':-5,'GASP':-10,'O':-3}.get(p['mouth'],0)
            M=[(x,y-6+up),(x-26,y-15+up),(x-58,y-2+up),(x-80,y+20+up),(x-56,y+22+up),(x-24,y+12+up),(x,y+5+up),(x+24,y+12+up),(x+56,y+22+up),(x+80,y+20+up),(x+58,y-2+up),(x+26,y-15+up)];s.ink(blob(q(M,.6),.85),'#efeae0',LW*.72)
            for a in([(-48,122),(-36,154)],[(-6,140),(0,180)],[(42,120),(34,150)]):s.line(s.Hd(a),LW*.5)
            s.ink(blob(s.Hd(s.w([(x-19,y-34),(x-4,y-49),(x+14,y-44),(x+21,y-28),(x+2,y-17),(x-17,y-21)],.4))),SKIN,LW*.72)
            for i,(yy,hh_,ww) in enumerate(((-150,44,.74),(-118,46,.98),(-80,42,1.10))):
                T=[(-w*ww,yy+6),(-w*ww*.72,yy-hh_*.72),(0,yy-hh_),(w*ww*.72,yy-hh_*.72),(w*ww,yy+6),(w*ww*.7,yy+hh_*.42),(0,yy+hh_*.55),(-w*ww*.7,yy+hh_*.42)];C=blob(q(T,.8));s.ink(C,'#f3ead4')
                cv.save();cv.clipPath(C,True);s.line(q([(-w*ww,yy+16),(-w*.2,yy+4-i*3),(w*ww,yy-16)],.3),9,'#3f7fae');cv.restore()
            s.line(q([(w*.62,-52),(w*.92,-78)],.4),LW*.55)
        if p['sweat']>0:
            for x,y,r in((-112,-44,1.1),(118,-22,.9)):y+=p['sweat']*46;s.ink(blob(s.Hd([(x,y-24*r),(x+10*r,y),(x,y+11*r),(x-10*r,y)]),.9),'#9fd8f4',LW*.5)
OSH1,OSH2='#9c3140','#c4525a'
BOB1,BOB2,BOB3,BOB4,BEARD='#4d7046','#e0b552','#8fb36a','#2f4a30','#d9d2c6'

def _arm(who,sg,dx,dy,off):
    """tirsak o'zi tabiiy tomonga (pastga va tashqariga) tushadi"""
    U,F=CFG[who]['U'],CFG[who]['F'];d=max(math.hypot(dx,dy),40);d2=min(d,U+F-1);A=math.acos(np.clip((U*U+d2*d2-F*F)/(2*U*d2),-1,1));a0=math.atan2(dy,dx)
    f=lambda b:U*math.sin(a0+b*A)+.8*sg*U*math.cos(a0+b*A)
    return (dx,dy,1. if f(1)>f(-1) else -1.,off)
def la(who,dx,dy,off=0.):return _arm(who,-1,dx,dy,off)
def ra(who,dx,dy,off=0.):return _arm(who,1,dx,dy,off)
