"""QOLIP. Bu mazmunni yangi mavzu, yangi qahramon va yangi joyga TO'LIQ almashtir; tuzilish qolsin."""
import sys,os;sys.path.insert(0,os.environ.get('STICK') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'engine'))
from anim import *
import lips
# ---- qahramonlar
person('buvi','old',top='#6d4a8f',top2='#f2c14e',pattern='dots',dress=True,shoe='#3a2430',hair='bun',haircol='#d9d2c6',hat='none',glasses=True,cheeks=True)
person('nabira','kid',top='#e4573d',top2='#fff1d0',pattern='hstripes',sleeve='short',pants='#35577d',shoe='#f0b73d',hair='curly',haircol='#3a2118',hat='none',freckles=True)
# qo'l: la/ra(kim,dx,dy) yelkadan bilakkacha. Ko'tarilgan qo'l bosh ortida qolmasin: bola |dx|>=115, katta |dx|>=110, yoki fl/fr=2 (yuz oldida)
def l(w,*a):return la(w,*a)
def r(w,*a):return ra(w,*a)
A0=P(base2(),x=745,y=1560,s=1.05,al=l('buvi',-44,126),ar=r('buvi',44,126))
B0=P(base2(),x=300,y=1590,s=1.12,al=l('nabira',-46,84),ar=r('nabira',46,84))
def phone(ang):
    def g(s,hc,fa,mir,st):       # st 0: panja ostida, 1: ustida
        if st:return
        cv=s.cv;cv.save();cv.translate(*map(float,hc));cv.rotate(ang);cv.translate(0,-62);q=blob([(-30,-64),(30,-64),(36,0),(30,64),(-30,64),(-36,0)],.4);cv.drawPath(q,fillp('#23323f'));cv.drawPath(q,strokep(LW*.8));cv.drawPath(poly([(-22,-48),(22,-48),(22,44),(-22,44)]),fillp('#8fe0f0'));cv.restore()
    return g
def wave(p,t,f):v=p['al'];p['al']=(v[0]+[-14,0,14,0][t//2%4],v[1],v[2],v[3]+[-16,0,16,0][t//2%4])
CUTS=(0,40,78)
BUVI=Actor('buvi',[(0,P(A0,ar=r('buvi',118,-24),hR='grip',pr=phone(8),eyes='half',mouth='SMILE',turn=-.1,pitch=.2,gy=.5,gx=.6)),
 (18,P(A0,ar=r('buvi',118,-62),hR='grip',pr=phone(-6),eyes='wide',mouth='O',turn=.1,hy=-12,sq=1.04,bl=(1.2,0),br=(1.2,0),gx=.8)),
 (40,P(A0,ar=r('buvi',118,-62),hR='grip',pr=phone(-6),eyes='wide',mouth='O',gx=-.8,turn=-.2,bl=(1.2,0),br=(1.2,0))),
 (78,P(A0,ar=r('buvi',112,-100),hR='fist',al=l('buvi',-112,-100),hl='fist',eyes='happy',mouth='A',hy=-14,sq=1.05,bl=(1.2,0),br=(1.2,0)))],cuts=CUTS)
NAB=Actor('nabira',[(0,P(B0,al=l('nabira',-122,-40),hl='open',eyes='happy',mouth='GRIN',hr=-5,turn=.3,fx=wave)),
 (40,P(B0,eyes='dot',mouth='rest',turn=.3,gx=.7)),(48,P(B0,ar=r('nabira',124,-20),hR='point',eyes='wide',mouth='A',turn=.3,gx=.9,sq=1.04,hy=-8,bl=(1,0),br=(1,0),fr=2)),
 (78,P(B0,al=l('nabira',-118,-58),ar=r('nabira',118,-58),hl='open',hR='open',eyes='happy',mouth='A',hy=-10))],
 lips=[(48,'A'),(52,'O'),(56,'N'),(59,'A'),(65,'GRIN')],cuts=CUTS)          # ovoz bo'lsa: lips.table('audio/x.mp3',so'zlar,boshlanish)
# ---- joy: dunyo 1080x1920, yer ~1560
def draw_set(cv):
    R=lambda x,y,w,h:poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
    cv.drawPath(R(-600,-400,2300,1900),fillp('#ffffff',shader=lin((0,0),(0,1250),['#2f8fb0','#8fd0cf','#ffe3a8'],[0,.6,1])))
    for i,(x,y) in enumerate(((120,420),(760,300),(1080,560),(-200,620))):
        q=union(*[blob(ell(x+a,y+b,c,c*.7)) for a,b,c in((0,0,90),(80,-20,70),(-80,10,60),(30,-50,70))]);cv.drawPath(q,fillp('#fff8e6',.9))
    P_=[(-600,1120),(-200,1000),(150,1090),(520,960),(900,1080),(1300,980),(1700,1100),(1700,1400),(-600,1400)];cv.drawPath(curve(P_,True),fillp('#5f9e6b'));rough(cv,P_[:7],8,'#1c3324',1,True)
    cv.drawPath(R(-600,1290,2300,900),fillp('#ffffff',shader=lin((0,1290),(0,1920),['#e2b777','#a8713f'])));rough(cv,[(-600,1290),(1700,1290)],11,'#2a1a10',2)
    for i in range(14):x=-500+i*170;rough(cv,[(x,1290),(x-90,1920)],5,'#4a2c18',i,a=.5)
    for x in range(-560,1700,92):
        q=[(x,1290),(x,1080),(x+36,1040),(x+72,1080),(x+72,1290)];cv.drawPath(poly(q),fillp('#fff1d6'));rough(cv,q+[q[0]],8,'#2a1a10',x)
    rough(cv,[(-600,1150),(1700,1150)],22,'#e8d2a4',5)
def camera(f):
    if f<40:return 1,lc((540,1190,1.12),(540,1200,1.2),f/40)
    if f<78:return 2,lc((470,1310,1.42),(480,1305,1.5),(f-40)/38)
    return 3,shake(lc((540,1190,1.05),(540,1180,1.25),ease((f-78)/7)),f,[(78,14,.3)])
LIGHT=(('#2f8fb0',.10),('#ffb050',.20))
def scene(cv,f,s):BUVI.draw(cv,f,LIGHT);NAB.draw(cv,f,LIGHT)
T=[(48,72,"BUVI, QARANG!",120,0),(78,105,"URAAA!",170,1)]
F_=Film(108,{1:(540,1195,1.2,1.12),2:(475,1308,1.5,1.1),3:(540,1185,1.25,1.24)},camera,draw_set,scene,T,ty={3:300})
if __name__=='__main__':F_.main()
