"""Yangi personaj yasash: person('nom', ...) -> Person(cv,'nom',poza,seed).render()
Har film uchun YANGI ko'rinish ber. Hech biri yetmasa Person'dan meros olib head()/body() ni qayta yoz."""
from cast2 import *
PRE=dict(  # gavda turlari
 man  =dict(H=640,hw=140,hh=124,heady=462,shy=306,shw=92, U=106,F=98, aw=(78,72,62),R=52,hip=112,leg=108),
 fat  =dict(H=660,hw=156,hh=130,heady=476,shy=316,shw=118,U=112,F=104,aw=(88,80,68),R=57,hip=168,leg=84),
 tall =dict(H=720,hw=124,hh=130,heady=560,shy=402,shw=78, U=128,F=120,aw=(62,56,50),R=50,hip=82,leg=170),
 woman=dict(H=620,hw=134,hh=122,heady=448,shy=294,shw=74, U=98, F=92, aw=(60,54,48),R=46,hip=112,leg=104),
 old  =dict(H=590,hw=132,hh=118,heady=424,shy=272,shw=86, U=96, F=90, aw=(74,68,58),R=50,hip=112,leg=78),
 kid  =dict(H=470,hw=138,hh=122,heady=322,shy=184,shw=56, U=72, F=68, aw=(52,50,46),R=42,hip=72,leg=74))
LOOK={}
def person(name,build='man',**k):
    """top/top2: kiyim ranglari; pattern: none|stripes|hstripes|dots|check; sleeve: long|short; coat: ochiq to'n/kostyum (ichki rang);
    belt, apron, dress(True): rang yoki False; pants, shoe; hair: none|short|spiky|curly|long|bun|side; haircol; hat: none|doppi|cap|beanie|turban|scarf|crown; hatcol, hatcol2;
    moust: none|thin|thick; beard: none|goatee|short|long; beardcol; glasses, lashes, cheeks, freckles: bool; brow: rang; nose: o'lcham"""
    d=dict(top='#3f7fae',top2='#e9c25a',pattern='none',sleeve='long',cuff=None,coat=None,belt=None,apron=None,dress=False,pants='#33303c',shoe='#1c1a20',hair='short',haircol='#2a1d18',hat='none',hatcol='#a8323a',hatcol2='#f4efe2',
      moust='none',beard='none',beardcol=None,glasses=False,lashes=False,cheeks=False,freckles=False,brow=None,nose=1.);d.update({a:b for a,b in k.items() if a not in PRE['man']})
    CFG[name]={**PRE[build],**{a:b for a,b in k.items() if a in PRE['man']},'hand':44,'body':name};LOOK[name]=d
    t=d['top'];SLEEVE[name]=(d['sleeve']=='short',t,(d['top2'],)*3 if d['pattern']=='stripes' else (),d['cuff'] or (d['top2'] if d['pattern']!='none' else mix(t,'#000000',.28)))
class Person(Fig):
    @property
    def L(s):return LOOK[s.who]
    def legs(s):
        c,L=s.c,s.L;f=s.p['foot'];lg=c['leg']
        for sg,dx,dy in((-1,f[0],f[1]),(1,f[2],f[3])):
            w=min(84,c['hip']*.72);hip=s.D([[sg*c['hip']*.38,-lg]])[0];ft=np.array([sg*c['hip']*.42+dx,-24+dy]);P,_=limb(hip,(hip+ft)/2+[sg*3,0],ft,w,w*.82);s.ink(P,SKIN if L['dress'] else L['pants'])
            q=w/84;s.ink(blob(s.w([ft+[sg*6,0]+np.array(u)*q for u in[(-40,-14),(-28,-31),(0,-33),(28,-31),(40,-14),(46,10),(28,24),(-28,24),(-46,10)]])),L['shoe'])
    def body(s):
        c,L,cv=s.c,s.L,s.cv;S,Hp,T,B0=c['shw'],c['hip'],c['shy']+58,c['leg']-34;t=s.p['turn']*17;b=30 if L['dress'] else B0;hp=Hp*(1.18 if L['dress'] else 1.)
        m=lambda k:-(b+(T-b)*k)
        B=blob(s.D(s.w([(-S*.66,-T+8),(0,-T),(S*.66,-T+8),(S*1.12,m(.86)),(max(S*1.1,Hp*.86),m(.52)),(hp,m(.18)),(hp*.98,m(.03)),(hp*.5,m(-.02)),(0,m(0)),(-hp*.5,m(-.02)),(-hp*.98,m(.03)),(-hp,m(.18)),(-max(S*1.1,Hp*.86),m(.52)),(-S*1.12,m(.86))])),.95)
        s.ink(B,L['top']);cv.save();cv.clipPath(B,True);pt=L['pattern'];Z=hp*1.2
        if pt in('stripes','check'):
            for x in np.arange(-Z,Z+1,Z/3.5):s.line(s.D([(x*.8+t*.4,-T-20),(x*.95+t*.4,m(.5)),(x*1.08,m(-.1))]),10,L['top2'])
        if pt in('hstripes','check'):
            for y in np.linspace(.9,.06,5):s.line(s.D([(-Z,m(y)-4),(0,m(y)+8),(Z,m(y)-4)]),14 if pt!='check' else 8,L['top2'])
        if pt=='dots':
            for i in range(-3,4):
                for j in range(6):s.ink(blob(s.D(ell(i*Z/3+(j%2)*Z/6+t*.4,m(.05+j*.17),9,9))),L['top2'],0)
        if L['coat']:
            s.ink(blob(s.D([(-S*.5+t,-T-20),(S*.5+t,-T-20),(S*.24+t,m(.62)),(S*.2+t,m(-.1)),(-S*.2+t,m(-.1)),(-S*.24+t,m(.62))]),.5),L['coat'],LW*.8)
        elif not L['apron']:s.line(s.D([(-S*.36+t,-T+2),(t,-T+20),(S*.36+t,-T+2)]),LW*.7)
        if L['apron']:
            s.ink(blob(s.D([(-S*.56+t,m(.82)),(S*.56+t,m(.82)),(S*.68+t,m(.55)),(hp*.86+t,m(.42)),(hp*.9,m(.04)),(-hp*.9,m(.04)),(-hp*.86+t,m(.42)),(-S*.68+t,m(.55))]),.6),L['apron'],LW*.85)
            for x in(-1,1):s.line(s.D([(x*S*.5+t,m(.82)),(x*S*.58+t,-T-10)]),17);s.line(s.D([(x*S*.5+t,m(.82)),(x*S*.58+t,-T-10)]),8,L['apron'])
        if L['belt']:s.ink(blob(s.D([(-Z,m(.40)),(0,m(.36)),(Z,m(.40)),(Z,m(.25)),(0,m(.21)),(-Z,m(.25))]),.6),L['belt'],LW*.85)
        cv.restore();cv.drawPath(B,strokep(LW))
    def head(s):
        c,L,cv,p=s.c,s.L,s.cv,s.p;w,h=c['hw'],c['hh'];t=p['turn'];q=lambda a,j=1.:s.Hd(s.w(a,j));cx=t*44;py=p['pitch'];pc=p.get('puffc',0);HC=L['haircol'];hat=L['hat'];hr=L['hair']
        if hr in('long','bun'):
            if hr=='bun':s.ink(blob(q(ell(t*-20,-h*1.32,46,40))),HC)
            e=h*(1.55 if hr=='long' else .5);s.ink(blob(q([(-w*.9,-h*.8),(0,-h*1.2),(w*.9,-h*.8),(w*1.2,0),(w*1.16,e*.8),(w*.7,e),(0,e*.86),(-w*.7,e),(-w*1.16,e*.8),(-w*1.2,0)])),HC)
        for sg in(-1,1):
            ex=sg*(w-1)-t*16
            if hr!='long' and hat!='scarf':s.ink(blob(q(ell(ex,15,20,26),.6)),SKIN);s.line(q([(ex+sg*4,5),(ex+sg*9,14),(ex+sg*3,22)],.3),LW*.5)
        jw=.92+pc*.16
        s.ink(blob(q([(-w*.54,-h*.93),(0,-h*1.02),(w*.54,-h*.93),(w*.92,-h*.5),(w,h*.1),(w*jw,h*.6),(w*.5,h*.96),(0,h*1.03),(-w*.5,h*.96),(-w*jw,h*.6),(-w,h*.1),(-w*.92,-h*.5)])),SKIN)
        if L['cheeks']:
            for sg in(-1,1):s.ink(blob(s.Hd(ell(cx*.9+sg*w*.60,46+py*12,21,14))),'#f3a08c',0)
        if L['freckles']:
            for a,b in((-86,30),(-74,39),(-90,44),(86,30),(74,39),(90,44)):s.ink(blob(s.Hd(ell(cx+a,b+py*12,3.2,3.2))),'#d79a78',0)
        ey=4+py*20;thick=L['moust']!='none' or L['beard']!='none' or L['brow'] is not None;s.eyes_(cx,ey,thick,w*.335,L['brow'])
        if L['lashes']:
            for i,sg in enumerate((-1,1)):
                k=p['eyes'];k=k[i] if isinstance(k,tuple) else k;r=33 if k in('wide','tiny') else 17;x=cx+sg*w*.335
                if k not in('squeeze',):
                    for d in(0,10):s.line(s.Hd([(x+sg*(r-3),ey-12+d),(x+sg*(r+13),ey-22+d*1.2)]),LW*.55)
        if L['glasses']:
            for sg in(-1,1):s.line(q([(x_,y_) for x_,y_ in list(ell(cx+sg*w*.335,ey,43,41,n=14))+[ell(cx+sg*w*.335,ey,43,41,n=14)[0]]],.4),LW*.62)
            s.line(s.Hd([(cx-9,ey-4),(cx,ey-10),(cx+9,ey-4)]),LW*.62)
        m=p['mouth'];up={'A':-5,'GASP':-9,'E':-3,'O':-3,'GRIT':-3,'GRIN':-3}.get(m,0);bc=L['beardcol'] or HC;y=44+py*15;x=cx*1.08;opn=m in('A','E','O','GASP','GRIN','GRIT')
        if L['beard'] in('short','long'):
            e=h*(1.22 if L['beard']=='short' else 1.85);s.ink(blob(q([(-w*.95,-4),(-w*.7,24),(x*.5-44,y-4),(x,y-12),(x*.5+44,y-4),(w*.7,24),(w*.95,-4),(w*1.0,50),(w*.78,h*.95),(w*.3,e*.96),(0,e),(-w*.3,e*.96),(-w*.78,h*.95),(-w*1.0,50)],1.2),.85),bc)
        s.mouth(m,cx*1.02+p['mo']*10,(74 if L['moust']!='none' or L['beard']!='none' else 62)+py*14,1.05)
        if L['beard']=='goatee':g=16 if opn else 0;s.ink(blob(s.Hd(s.w([(cx-14,h*.80+g),(cx+14,h*.80+g),(cx+10,h+g*.7),(cx,h*1.1+g*.7),(cx-10,h+g*.7)],.4))),bc,LW*.6)
        if L['moust']!='none':
            M=[(0,-8),(-22,-17),(-52,-8),(-78,13),(-92,8),(-84,27),(-56,30),(-24,15),(0,10)] if L['moust']=='thick' else [(0,-4),(-20,-13),(-48,-4),(-72,3),(-90,-9),(-92,-26),(-80,-28),(-78,-16),(-66,-10),(-70,8),(-44,15),(-16,9),(0,6)]
            M=M+[(-a,b) for a,b in M[-2:0:-1]];s.ink(blob(s.Hd(s.w([(x+a*w/145,y+up+b) for a,b in M],.6)),.85),bc,5)
        n=L['nose']
        if thick:s.ink(blob(s.Hd(s.w([(x+a*n,y-25+b*n) for a,b in[(-19,1),(-5,-13),(14,-9),(21,6),(3,16),(-17,13)]],.4))),SKIN,LW*.7)
        else:s.line(s.Hd([(cx-6*n+tu_(t),27),(cx+3*n+tu_(t),33),(cx+10*n+tu_(t),25)]),LW*.64)
        # soch va bosh kiyim
        if hr!='none' and hat not in('turban','scarf'):
            for sg in(-1,1):s.ink(blob(q([(sg*w*.97-t*5,-60),(sg*w*.80,-66),(sg*w*.82-t*6,-28),(sg*w*.88,2),(sg*w*.97,2),(sg*w*1.02,-30)],.7),.8),HC,LW*.8)
            if hat=='none':
                F=dict(short=[(.80,-.50),(.45,-.62),(0,-.52),(-.45,-.62),(-.80,-.50)],side=[(.84,-.40),(.5,-.72),(.1,-.80),(-.40,-.62),(-.84,-.24)],spiky=[(.8,-.48),(.56,-.42),(.38,-.62),(.12,-.40),(-.10,-.62),(-.36,-.40),(-.56,-.60),(-.82,-.38)],curly=[(.8,-.40),(.5,-.56),(.2,-.44),(-.1,-.58),(-.4,-.44),(-.8,-.40)],long=[(.86,-.05),(.6,-.62),(.05,-.84),(-.6,-.60),(-.86,-.05)],bun=[(.88,-.2),(.6,-.68),(.05,-.82),(-.6,-.68),(-.88,-.2)])[hr]
                top=[(-1.05,-.25),(-1.04,-.62),(-.74,-1.04),(-.26,-1.22),(.26,-1.22),(.74,-1.04),(1.04,-.62),(1.05,-.25)]
                R=blob(q([(a*w,b*h) for a,b in top]+[(a*w+t*16*(1-abs(a)),b*h) for a,b in F]),.65)
                if hr=='spiky':R=union(R,*[blob(q([(k*w-26,-h*1.02),(k*w-10+p['hr']*-.4,-h*1.55+abs(k)*30),(k*w+26,-h*1.02)]),.5) for k in(-.5,-.12,.26,.6)])
                if hr=='curly':R=union(R,*[blob(q(ell(math.cos(a)*w*.98,-h*.42+math.sin(a)*h*.86,38,36))) for a in np.linspace(math.pi*.98,math.pi*2.02,9)])
                s.ink(R,HC)
        A,Bc=L['hatcol'],L['hatcol2']
        def dome(k,y1,y2):return [(-w*k,y1),(-w*k*1.01,y1-30),(-w*k*.80,y2+24),(-w*k*.44,y2),(0,y2-5),(w*k*.44,y2),(w*k*.80,y2+24),(w*k*1.01,y1-30),(w*k,y1),(w*.42,y1+10),(0,y1+14),(-w*.42,y1+10)]
        if hat=='doppi':
            C=blob(q(dome(.86,-h*.64,-h*1.54)),.75);s.ink(C,A);cv.save();cv.clipPath(C,True)
            for u in(-1.3,-.65,0,.65,1.3):X=(u+t*.42)*w*.55;s.ink(blob(q([(X,-h*1.30),(X+17,-h*1.12),(X,-h*.94),(X-17,-h*1.12)],.3)),Bc,0);s.ink(blob(q(ell(X,-h*1.12,5,6),.2)),A,0)
            s.line(q([(-w*.9,-h*.82),(0,-h*.72),(w*.9,-h*.82)],.3),6,Bc);cv.restore();cv.drawPath(C,strokep(LW))
        elif hat=='beanie':
            s.ink(blob(q(ell(t*10,-h*1.62,28,26))),Bc);C=blob(q(dome(1.03,-h*.5,-h*1.5)),.85);s.ink(C,A);s.ink(blob(q([(-w*1.08,-h*.76),(0,-h*.66),(w*1.08,-h*.76),(w*1.09,-h*.44),(0,-h*.34),(-w*1.09,-h*.44)]),.7),Bc)
        elif hat=='cap':
            C=blob(q(dome(1.02,-h*.52,-h*1.42)),.85);s.ink(C,A);k=t if abs(t)>.15 else .35;s.ink(blob(q([(-w*.35+k*60,-h*.60),(w*.55+k*60,-h*.60),(w*.95+k*90,-h*.44),(w*.4+k*70,-h*.30),(-w*.45+k*50,-h*.36)]),.8),Bc);s.ink(blob(q(ell(t*10,-h*1.42,11,8))),Bc,LW*.6)
        elif hat=='turban':
            for yy,hh_,ww in((-h*1.28,44,.74),(-h*1.0,46,.98),(-h*.68,42,1.10)):s.ink(blob(q([(-w*ww,yy+6),(-w*ww*.72,yy-hh_*.72),(0,yy-hh_),(w*ww*.72,yy-hh_*.72),(w*ww,yy+6),(w*ww*.7,yy+hh_*.42),(0,yy+hh_*.55),(-w*ww*.7,yy+hh_*.42)]),.8),A)
        elif hat=='scarf':
            O=blob(q([(0,-h*1.24),(w*.75,-h*1.0),(w*1.14,-h*.2),(w*1.08,h*.7),(w*.5,h*1.22),(0,h*1.30),(-w*.5,h*1.22),(-w*1.08,h*.7),(-w*1.14,-h*.2),(-w*.75,-h*1.0)]));I=blob(q([(0+cx*.3,-h*.72),(w*.62+cx*.3,-h*.52),(w*.86,h*.1),(w*.66,h*.72),(0,h*.98),(-w*.66,h*.72),(-w*.86,h*.1),(-w*.62+cx*.3,-h*.52)],.5));s.ink(skia.Op(O,I,skia.kDifference_PathOp),A)
            for a in(-.7,-.25,.25,.7):s.ink(blob(q(ell(a*w,-h*.98+abs(a)*30,9,9),.2)),Bc,0)
        elif hat=='crown':
            s.ink(poly(q([(-w*.72,-h*.72),(-w*.82,-h*1.5),(-w*.4,-h*1.16),(0,-h*1.66),(w*.4,-h*1.16),(w*.82,-h*1.5),(w*.72,-h*.72)],.4)),A)
            for a in(-.4,0,.4):s.ink(blob(q(ell(a*w,-h*.92,11,11),.2)),Bc,LW*.5)
        if p['sweat']>0:
            for x,y,r in((-w*.76,-44,1.1),(w*.80,-22,.9)):y+=p['sweat']*46;s.ink(blob(s.Hd([(x,y-24*r),(x+10*r,y),(x,y+11*r),(x-10*r,y)]),.9),'#9fd8f4',LW*.5)
def tu_(t):return t*5
