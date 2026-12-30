"""Borono: qahramonlar va buyumlar (dvigatel: skills/stick-2d-animatsiya/engine)."""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../skills/stick-2d-animatsiya/engine'))
from anim import *
import cast,cast2,people
INK2='#1a1020'
R=lambda x,y,w,h:poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
def O(cv,p,c,w=9,sh=None):cv.drawPath(p,fillp(c,shader=sh));cv.drawPath(p,strokep(w)) if w else None
def glow(cv,x,y,r,c,a):cv.drawPath(blob(ell(x,y,r*2,r*2,n=24)),fillp('#ffffff',a,0,skia.BlendMode.kScreen,rad((x,y),r*2,[(*rgb(c),1.),(*rgb(c),.35),(*rgb(c),0.)],[0,.35,1])))
def rgb(c):return tuple(int(c[i:i+2],16)/255 for i in(1,3,5))
_col=col
def lin2(a,b,cs,pos=None):return skia.GradientShader.MakeLinear([skia.Point(*a),skia.Point(*b)],[_col(c).toColor() for c in cs],pos)
def rad(c,r,cs,pos=None):return skia.GradientShader.MakeRadial(skia.Point(*c),r,[skia.Color4f(*x).toColor() for x in cs],pos)
NAVY,GOLD='#24507f','#e2a93f'
# ---- Boron xalqi: ko'k, oq, oltin; ko'krakda quyosh belgisi
person('kamonchi','man',top=NAVY,top2=GOLD,belt='#6b3f22',pants='#4a3a34',shoe='#5a3218',hair='curly',haircol='#2a1814',brow='#2a1814',nose=.9)
person('posbon','tall',H=680,heady=520,shy=362,leg=140,top=NAVY,top2=GOLD,belt='#6b3f22',pants='#3b3440',shoe='#4a2a18',hair='short',haircol='#4a2a1c',moust='thick')
person('posbon2','tall',H=650,heady=490,shy=334,leg=124,top=NAVY,top2=GOLD,belt='#6b3f22',pants='#3b3440',shoe='#4a2a18',hair='short',haircol='#1f1512',freckles=True,brow='#1f1512',nose=.8)
person('podsho','man',top='#f1e6cb',coat=NAVY,belt=GOLD,pants='#4a3a34',shoe='#6b3f22',hair='side',haircol='#cfc6b8',beard='short',beardcol='#d9d2c6',moust='thick',hat='crown',hatcol=GOLD,hatcol2='#2fa39a',brow='#cfc6b8')
person('ona','woman',top='#c4574d',top2='#ffe2a0',pattern='dots',dress=True,shoe='#7c2f2a',hat='scarf',hatcol='#2f8f8a',hatcol2='#f4efe2',lashes=True,cheeks=True)
person('bola','kid',top='#f2b233',top2='#fff3d6',pattern='hstripes',pants='#3f7fae',shoe='#7a3a24',hair='spiky',haircol='#5a2f1a',freckles=True,cheeks=True)
person('bobo2','old',top='#5d8a52',coat='#f3e6c8',belt='#b8752e',pants='#5a4636',hair='side',haircol='#e4ddd0',beard='long',beardcol='#e4ddd0',moust='thick',hat='turban',hatcol='#f3ead4',brow='#d9d2c6')
person('dehqon','fat',top='#b9803f',top2='#f3e0b0',pattern='stripes',belt='#7c2f2a',pants='#4a4a3a',hair='short',haircol='#2a1a14',beard='goatee',moust='thin',hat='beanie',hatcol='#a8452f',hatcol2='#e2a93f')
# ---- narigi qit'a qabilasi: teri va suyak munchoq
person('qabila','man',top='#a8763f',top2='#e9d3a0',pattern='none',sleeve='short',pants='#7a5230',shoe='#5a3a20',hair='long',haircol='#1f1512',brow='#1f1512',nose=1.)
person('qiz2','woman',H=540,heady=378,shy=234,leg=84,top='#b8864a',top2='#f1dfb0',sleeve='short',dress=True,shoe='#5a3a20',hair='long',haircol='#1f1512',lashes=True,freckles=True)
# ---- jirkanchlar
J=dict(hw=172,hh=112,shw=126,U=128,F=124,aw=(92,78,66),R=60,hip=130,leg=92,H=560,heady=352,shy=262)
person('jir','fat',**J,top='#5a3b3f',top2='#7a4a44',sleeve='short',pants='#3a2a30',shoe='#66703e',hair='none')
person('jir2','fat',**{**J,'hw':150,'hh':122,'H':620,'heady':410,'shy':306,'leg':120,'hip':104,'shw':104},top='#46404f',sleeve='short',pants='#2f2830',shoe='#66703e',hair='none')
person('jbosh','fat',**{**J,'H':700,'heady':470,'shy':360,'shw':158,'hip':160,'leg':120,'hw':184,'hh':126,'U':150,'F':140,'aw':(110,92,76),'R':70},top='#4a2330',sleeve='short',pants='#2b1e2a',shoe='#5a5f3a',hair='none')
person('jir3','fat',**J,top='#2f4a63',top2='#466a80',sleeve='short',pants='#2a2a3a',shoe='#5a5470',hair='none')
person('jolim','fat',**{**J,'hw':150,'hh':126,'H':640,'heady':420,'shy':300,'leg':120,'hip':92,'shw':80,'aw':(66,58,52),'R':50},top='#dfe6ea',top2='#9fd0c8',sleeve='long',pants='#3a4658',shoe='#4a5668',hair='none')
SK=dict(jir3='#8f84ab',jolim='#a9c48a',jir='#9bb356',jir2='#c08a7c',jbosh='#7f9a4c')
class Boron(Person):
    def body(s):
        Person.body(s);t=s.p['turn']*17
        if s.who in('kamonchi','posbon','posbon2'):      # quyosh nishoni
            c=s.D([[t,-s.c['shy']+44]])[0]
            for a in range(0,360,45):r=math.radians(a);s.line([(c[0]+math.cos(r)*20,c[1]+math.sin(r)*20),(c[0]+math.cos(r)*31,c[1]+math.sin(r)*31)],6,GOLD)
            s.ink(blob(ell(*c,15,15)),GOLD,5)
        if s.who=='kamonchi':                  # o'qdon tasmasi
            S=s.c['shw'];T=s.c['shy']
            a=s.D([(-S*.72,-T-42),(S*1.0,-T+120)]);s.line(a,24);s.line(a,13,'#8a5426')
    def legs(s):
        if s.who=='kamonchi':                  # orqada o'qdon
            b=s.D([(-40,-250),(-150,-500)]);u=(b[1]-b[0])/np.hypot(*(b[1]-b[0]));n=np.array([-u[1],u[0]])
            for k in(-26,0,26):
                e=b[1]+u*70+n*k*1.5;s.line([b[1]+n*k,e],9,'#6b4320')
                s.ink(poly([e-u*8+n*13,e+u*34+n*15,e+u*22,e+u*34-n*15,e-u*8-n*13]),['#c4473a','#f4efe2','#c4473a'][(k+26)//26],6)
            s.ink(blob([b[0]+n*36,b[1]+n*44,b[1]-n*44,b[0]-n*36],.35),'#8a5426')
        Person.legs(s)
    def head(s):
        Person.head(s);w,h=s.c['hw'],s.c['hh'];q=lambda a,j=.6:s.Hd(s.w(a,j));t=s.p['turn']
        if s.who=='kamonchi':
            y=-h*.60;P=[(-w*1.02,y+10),(0,y-8),(w*1.02,y+10)]
            for dy,k in((0,1),(22,.8)):s.ink(blob(q([(-w*.98,y+6),(-w*1.32,y+10+dy),(-w*1.62*k,y+44+dy*1.6),(-w*1.28,y+34+dy)],.6)),'#c4473a',LW*.7)
            s.line(q(P),36);s.line(q(P),23,'#c4473a');s.ink(blob(q(ell(t*34,y-8,14,14),.2)),GOLD,6)
        if s.who in('posbon','posbon2'):
            C=blob(q([(-w*1.06,-h*.42),(-w*1.03,-h*.9),(-w*.62,-h*1.36),(0,-h*1.52),(w*.62,-h*1.36),(w*1.03,-h*.9),(w*1.06,-h*.42),(w*.5,-h*.52),(0,-h*.55),(-w*.5,-h*.52)]),.75)
            s.ink(poly(q([(-15,-h*1.42),(-6,-h*1.95),(6,-h*1.95),(15,-h*1.42)])),GOLD);s.ink(blob(q([(4,-h*1.9),(70,-h*2.2),(130,-h*2.0),(84,-h*1.86),(20,-h*1.72)]),.8),'#c4473a')
            s.ink(C,'#aebccb');s.cv.save();s.cv.clipPath(C,True);s.line(q([(-w*.6,-h*1.2),(-w*.86,-h*.8)]),15,'#e8f0f6');s.cv.restore()
            s.line(q([(-w*1.02,-h*.52),(0,-h*.64),(w*1.02,-h*.52)]),30);s.line(q([(-w*1.02,-h*.52),(0,-h*.64),(w*1.02,-h*.52)]),17,GOLD)
class Tribe(Person):
    def body(s):
        Person.body(s);t=s.p['turn']*17;T=s.c['shy']
        for i in range(-3,4):s.ink(blob(s.D(ell(t+i*17,-T+22-abs(i)*8,8,11))),'#f4ead0',5)
HS={}      # yangi jirkanchlarning shoxlari (oyin_yangi.py)
class Jir(Person):
    """Jirkanch: keng qurbaqa og'iz, uch ko'z, so'gal; ustida eski kemaning zanglagan bo'laklari."""
    def render(s,mid=None):
        old=cast.SKIN
        for m in(cast,cast2,people):m.SKIN=SK[s.who]
        try:Person.render(s,mid)
        finally:
            for m in(cast,cast2,people):m.SKIN=old
    def body(s):
        Person.body(s);T=s.c['shy'];S=s.c['shw'];t=s.p['turn']*17
        for sg in(-1,1):      # kema bo'lagidan yelka zirhi
            if s.who=='jolim' or(s.who=='jir2' and sg>0):continue
            P=s.D(s.w([(sg*S*.5,-T-44),(sg*S*1.05,-T-56),(sg*S*1.5,-T-14),(sg*S*1.42,-T+26),(sg*S*.6,-T+4)],1.5));s.ink(blob(P,.45),'#75798a')
            for a,b in((.8,-34),(1.2,-22)):s.ink(blob(s.D(ell(sg*S*a,-T+b,7,7))),'#c9743a',4)
            s.ink(poly(s.D([(sg*S*1.0,-T-48),(sg*S*1.32,-T-118),(sg*S*1.36,-T-30)])),'#b9bdc9',LW*.8)
        b=s.D([(-S*1.0,-T+118),(0,-T+132),(S*1.0,-T+118)]);s.line(b,34);s.line(b,20,'#7a5a3a')
        c=s.D([[t,-T+130]])[0];s.ink(blob(ell(*c,26,26)),'#75798a');s.ink(blob(ell(*c,11,11)),'#8dff7a',5)
    def head(s):
        p=s.p;w,h=s.c['hw'],s.c['hh'];sk=SK[s.who];dk=mix(sk,'#1d1a20',.35);t=p['turn'];cx=t*46;py=p['pitch']*14;q=lambda a,j=1.:s.Hd(s.w(a,j));cv=s.cv
        for sg in(-1,1):      # yirtiq quloq
            s.ink(blob(q([(sg*w*.86,-20),(sg*w*1.36,-h*.62),(sg*w*1.62,-h*.52),(sg*w*1.42,-h*.24),(sg*w*1.52,0),(sg*w*1.24,h*.06),(sg*w*.9,h*.3)]),.5),sk);s.line(q([(sg*w*1.02,-4),(sg*w*1.36,-h*.36)]),LW*.55,dk)
        hs=dict(jir=[(-.5,60),(.05,88),(.55,54)],jir2=[(-.62,120),(.62,96)],jbosh=[(-.72,150),(.72,150)],jir3=[(-.4,70),(.4,70)],jolim=[]).get(s.who,HS.get(s.who,[]))
        for k,H_ in hs:
            x=k*w;s.ink(blob(q([(x-26,-h*.84),(x-12+k*40,-h*.9-H_*.6),(x+k*92,-h*.9-H_),(x+20+k*46,-h*.9-H_*.4),(x+28,-h*.84)]),.6),'#e6d9b4')
        F=blob(q([(-w*.42,-h*1.0),(0,-h*.94),(w*.46,-h*1.02),(w*.86,-h*.7),(w*.98,-h*.1),(w*1.1,h*.42),(w*.82,h*.88),(w*.3,h*1.06),(-w*.3,h*1.06),(-w*.84,h*.88),(-w*1.1,h*.42),(-w*.98,-h*.1),(-w*.84,-h*.7)]));s.ink(F,sk)
        cv.save();cv.clipPath(F,True);cv.drawPath(blob(q([(-w*1.2,h*.5),(0,h*.98),(w*1.2,h*.5),(w*1.2,h*1.3),(-w*1.2,h*1.3)])),fillp(dk,.55))
        for a,b,r in((-.74,-.35,13),(-.6,-.55,8),(.74,.0,11),(.55,-.72,14),(.84,.2,7),(-.86,.12,9)):s.ink(blob(q(ell(a*w+cx*.4,b*h,r,r*.85),.3)),mix(sk,'#ffffff',.22),4)
        cv.restore();cv.drawPath(F,strokep(LW))
        shut=p['eyes'] in('shut','happy')
        for i,(ex,ey,r) in enumerate(((-.36,-.20,34),(.36,-.22,31),(.02,-.60,20))):       # uch ko'z
            x=cx+ex*w;y=ey*h+py
            if shut:s.line(q([(x-r*.8,y),(x,y+r*.4),(x+r*.8,y)]),LW);continue
            E=blob(q(ell(x,y,r,r*.9)));s.ink(E,'#ffd93a',LW*.8);cv.save();cv.clipPath(E,True)
            s.ink(blob(s.Hd(ell(x+p['gx']*r*.36,y+p['gy']*r*.36,r*.22,r*.6))),INK,0)
            if i<2:
                sg=-1 if i==0 else 1;s.ink(poly(s.Hd([(x-r*1.4,y-r*1.5),(x+r*1.4,y-r*1.5),(x+r*1.4,y-r*(.72 if sg>0 else .02)),(x-r*1.4,y-r*(.02 if sg>0 else .72))])),sk,0)
            cv.restore();cv.drawPath(E,strokep(LW*.8))
            if i<2:sg=-1 if i==0 else 1;s.line(q([(x+sg*r*1.35,y-r*1.15),(x-sg*r*.9,y-r*.12)]),LW*1.25)
        for sg in(-1,1):s.line(q([(cx+sg*9,h*.02+py),(cx+sg*17,h*.10+py)]),LW*.75)
        m=p['mouth'];op={'A':54,'GASP':70,'GRIN':34,'O':44,'E':26}.get(m,10);y=h*.36+py;W_=w*.80
        M=blob(q([(cx*.6-W_,y-14),(cx*.6-W_*.5,y+4),(cx*.6,y+8),(cx*.6+W_*.5,y+4),(cx*.6+W_,y-14),(cx*.6+W_*.72,y+op*.8),(cx*.6,y+op*1.15+6),(cx*.6-W_*.72,y+op*.8)]),.8)
        s.ink(M,'#4a1420');cv.save();cv.clipPath(M,True)
        if op>30:s.ink(blob(s.Hd(ell(cx*.6+20,y+op*1.1,w*.34,op*.45))),'#b0566a',LW*.5)
        cv.restore();cv.drawPath(M,strokep(LW))
        for k,L_,up in((-.72,30,0),(-.42,18,0),(-.1,24,0),(.24,15,0),(.6,34,0),(-.56,30,1),(.02,18,1),(.42,28,1)):    # qiyshiq tishlar
            x=cx*.6+k*W_;yy=y+(8 if not up else op*(1.05-.35*abs(k)));d=1 if not up else -1
            s.ink(poly(q([(x-12,yy-d*6),(x+12,yy-d*6),(x+3,yy+d*L_)],.6)),'#f1e6bd',LW*.55)
        x=cx*.6+W_*.72;yy=y+op*.7;s.ink(blob(s.Hd([(x-9,yy),(x+9,yy),(x+7,yy+34),(x+10,yy+56),(x,yy+66),(x-10,yy+56),(x-6,yy+34)]),.8),'#b8f27a',LW*.5)   # so'lak
        if s.who=='jbosh':    # kema parragidan toj
            y=-h*.86;s.ink(poly(q([(-w*.7,y+26),(-w*.78,y-60),(-w*.4,y-22),(-w*.22,y-104),(0,y-34),(w*.22,y-104),(w*.4,y-22),(w*.78,y-60),(w*.7,y+26),(0,y+6)],.6)),'#8a8fa3');s.ink(blob(q(ell(0,y-8,17,17))),'#8dff7a',LW*.6)
CLS=dict(kamonchi=Boron,posbon=Boron,posbon2=Boron,qabila=Tribe,qiz2=Tribe,jir=Jir,jir2=Jir,jbosh=Jir,jir3=Jir,jolim=Jir)
def A(cv,who,x,y,s=1.,al=(-60,150),ar=(60,150),seed=3,light=None,dark=0,**k):
    p=base2();p.update(x=x,y=y,s=s,al=la(who,*al),ar=ra(who,*ar));p.update(k);f=CLS.get(who,Person)(cv,who,p,seed)
    if light or dark:
        cv.saveLayer(None,None);f.render();H_=CFG[who]['H']*s
        d=1-dark;L_=light or ('#ffffff',1,0);k=L_[2]*1.9;lo=[d*(1-.42*k),d*(1-.50*k),d*(1-.30*k)];hi=[min(1,d+k*.5)*(1-(1-c)*min(1,k)) for c in rgb(L_[0])]
        cv.drawPaint(fillp('#ffffff',1,0,skia.BlendMode.kModulate,skia.GradientShader.MakeLinear([skia.Point(x+L_[1]*H_*.32,y),skia.Point(x-L_[1]*H_*.32,y)],[skia.Color4f(*hi,1).toColor(),skia.Color4f(*lo,1).toColor()])))
        cv.restore()
    else:f.render()
    return f
# ---- buyumlar: prop(s,hc,fa,mir,st)
def rotp(draw,ang,front=False):
    def g(s,hc,fa,mir,st):
        if st!=int(front):return
        cv=s.cv;cv.save();cv.translate(*map(float,hc));cv.rotate(ang);k=s.p['s'];cv.scale(k,k);draw(cv);cv.restore()
    return g
def stick(cv,a,b,w,c):cv.drawPath(poly([a,b],False),strokep(w+LW*1.6));cv.drawPath(poly([a,b],False),strokep(w,c))
def _spear(cv):
    stick(cv,(0,300),(0,-420),13,'#8a5426');O(cv,poly([(0,-560),(38,-450),(0,-408),(-38,-450)]),'#c9d6e0',LW*.9);cv.drawPath(poly([(0,-540),(0,-420)],False),strokep(5));O(cv,blob([(-18,-404),(18,-404),(26,-350),(0,-330),(-26,-350)],.6),'#c4473a',LW*.7)
def _club(cv):
    O(cv,blob([(-17,70),(17,70),(26,-120),(60,-250),(40,-350),(-34,-354),(-60,-250),(-26,-120)],.8),'#7a5232',LW)
    for x,y,a in((-52,-230,-1),(54,-280,1),(-46,-310,-1),(50,-200,1)):O(cv,poly([(x,y-15),(x+a*52,y-8),(x,y+15)]),'#b9bdc9',LW*.7)
    stick(cv,(-34,-150),(34,-160),10,'#c9743a')
def _hammer(cv):stick(cv,(0,90),(0,-170),17,'#7a5232');O(cv,poly([(-84,-240),(84,-240),(84,-150),(-84,-150)]),'#75798a',LW)
def _torch(cv):stick(cv,(0,110),(0,-110),20,'#7a4a24');O(cv,poly([(-34,-104),(34,-104),(26,-150),(-26,-150)]),'#5a3a2a',LW*.8);flame(cv,0,-140,.62)
def _saber(cv):
    O(cv,blob([(-13,-20),(-16,-160),(8,-300),(66,-400),(44,-270),(28,-150),(18,-20)],.7),'#c0c9d4',LW*.9);O(cv,blob([(-50,-26),(50,-26),(50,-6),(-50,-6)],.5),'#c9743a',LW*.7);stick(cv,(0,0),(0,56),16,'#4a2a26')
SPEAR,CLUB,HAMMER,TORCH,SABER=_spear,_club,_hammer,_torch,_saber
def flame(cv,x,y,s,seed=0):
    glow(cv,x,y-90*s,210*s,'#ff9a3a',.55);g=np.random.default_rng(seed)
    for k,c in((1,'#e2492a'),(.68,'#ff9a30'),(.36,'#ffe37c')):
        j=g.uniform(-14,14,3)*s;P=[(x-64*s*k,y),(x-84*s*k,y-80*s*k),(x-52*s*k,y-150*s*k),(x-40*s*k+j[0],y-120*s*k),(x-6*s*k+j[1],y-270*s*k),(x+34*s*k,y-140*s*k),(x+62*s*k+j[2],y-190*s*k),(x+86*s*k,y-80*s*k),(x+62*s*k,y),(x,y+16*s*k)]
        p=blob(P,.8);cv.drawPath(p,fillp(c)); 
        if k==1:cv.drawPath(p,strokep(9*max(s,.6)))
