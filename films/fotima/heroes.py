"""Fotima filmi: yangi qahramonlar (dvigatel: skills/stick-2d-animatsiya/engine)."""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../skills/stick-2d-animatsiya/engine'))
from anim import *
TQ='#2fb7b0'   # feruza to'g'nog'ich: yosh va katta Fotimani bog'lovchi belgi
def brooch(s,x,y):
    for a in range(0,360,72):
        t=math.radians(a-90);s.ink(blob(s.D(ell(x+math.cos(t)*13,y+math.sin(t)*13,10,10))),TQ,4)
    s.ink(blob(s.D(ell(x,y,7,7))),'#f2c14e',3)
def mole(s):
    s.ink(blob(s.Hd(ell(s.p['turn']*44+54,50+s.p['pitch']*14,5,5))),'#5a3a2e',0)
class Prof(Person):
    def body(s):
        Person.body(s);brooch(s,-24,-s.c["shy"]+12)
    def head(s):
        Person.head(s);mole(s)
        s.line(s.Hd([(-20,-118),(14,-108),(70,-86),(104,-48)]),9,'#d8d2cc')   # oq tola
class Young(Person):
    def braids(s):
        w,h=s.c['hw'],s.c['hh']
        for sg in(-1,1):
            x=sg*w*1.02;pts=[(x,h*.2),(x+sg*14,h*.62),(x+sg*10,h*1.02),(x+sg*16,h*1.38)]
            for i,(a,b) in enumerate(pts):s.ink(blob(s.Hd(s.w(ell(a,b,30-i*3,34-i*2),.6))),s.L['haircol'],LW*.8)
            a,b=pts[-1];s.ink(blob(s.Hd(ell(a,b+30,15,10))),TQ,LW*.6);s.ink(blob(s.Hd(s.w([(a-10,b+36),(a+10,b+36),(a+4,b+68),(a-6,b+66)],.4))),s.L['haircol'],LW*.6)
    def body(s):
        Person.body(s);brooch(s,-24,-s.c["shy"]+8)
    def head(s):
        Person.head(s);s.braids();mole(s)
class Rektor(Person):
    def body(s):
        Person.body(s);t=s.p['turn']*17;top=-s.c['shy']-44
        s.ink(blob(s.D([(-13+t,top),(13+t,top),(9+t,top+24),(20+t,top+112),(t,top+140),(-20+t,top+112),(-9+t,top+24)]),.4),'#a8323a',LW*.6)
class Ahmad(Person):
    def body(s):
        Person.body(s);t=s.p['turn']*17;T=s.c['shy']
        for y in(T-36,T-84,T-132):s.ink(blob(s.D(ell(t,-y,7,7))),'#f2c14e',3)
def mk():
    person('prof','woman',top='#6b3a63',coat='#f6efe0',pants='#3a2c3e',shoe='#2a1a22',hair='bun',haircol='#3a2a26',glasses=True,lashes=True)
    person('fotima','woman',H=560,hw=134,heady=396,shy=250,shw=64,U=88,F=82,hip=96,leg=92,top='#e0a32e',top2='#fff1d0',pattern='dots',dress=True,shoe='#7c2f2a',hair='long',haircol='#2a1a14',lashes=True,cheeks=True)
    person('ahmad','man',top='#8a5a32',top2='#f0dfc0',belt=False,pants='#4a4440',shoe='#2a1a10',hair='short',haircol='#3b302b',hat='cap',hatcol='#4f5d4a',hatcol2='#3c4738',moust='thick',nose=1.15)
    person('rektor','tall',top='#26415f',coat='#f4efe2',pants='#22344a',shoe='#14100e',hair='side',haircol='#8d8680',moust='thin',glasses=True)
    person('bola','kid',H=400,heady=262,shy=140,leg=60,top='#59a9c9',top2='#fff1d0',pattern='hstripes',pants='#35577d',hair='spiky',haircol='#4a2a18',cheeks=True)
    person('yigit','tall',H=640,heady=488,shy=336,shw=80,U=112,F=104,leg=138,top='#3f8a5a',top2='#f2c14e',pants='#2f3a55',shoe='#e8e2d4',hair='curly',haircol='#1f1512',freckles=True)
    person('qiz','woman',H=590,heady=420,shy=270,top='#c4574d',top2='#f2c14e',pants='#35415f',hair='short',hat='scarf',hatcol='#2f6f86',hatcol2='#f4efe2',lashes=True,glasses=False)
    person('uyatchan','woman',H=560,heady=396,shy=250,shw=66,U=88,F=82,hip=96,leg=92,top='#7a86b8',top2='#f4efe2',pattern='check',hair='short',haircol='#4a2a20',lashes=True,freckles=True)
    person('xodim','fat',top='#6e6a72',coat='#f4efe2',pants='#38343c',hair='short',haircol='#55483f',hat='doppi',hatcol='#1f1d24',hatcol2='#f4efe2',moust='thin')
mk()
CLS=dict(prof=Prof,fotima=Young,rektor=Rektor,ahmad=Ahmad)
def A(cv,who,x,y,s=1.,al=(-60,150),ar=(60,150),seed=3,**k):
    """bitta poza: al/ar = bilak (yelkadan dx,dy)"""
    p=base2();p.update(x=x,y=y,s=s,al=la(who,*al),ar=ra(who,*ar));p.update(k)
    CLS.get(who,Person)(cv,who,p,seed).render()
