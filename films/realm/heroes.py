from world import *
person('nigora','woman',top='#e0673c',apron='#6b4636',sleeve='short',pants='#3b4a6b',shoe='#4a2a26',hair='bun',haircol='#5b2338',lashes=True,cheeks=True)
person('mirzo','old',top='#2f6470',coat='#f3e6c8',belt='#c88a2e',pants='#4a3a4e',hair='side',haircol='#e4ddd0',beard='long',beardcol='#e4ddd0',moust='thick',glasses=True,brow='#e4ddd0')
person('bek','kid',top='#f2b233',top2='#fff3d6',pattern='hstripes',pants='#3f7fae',shoe='#c8453a',hair='spiky',haircol='#7a4420',freckles=True)
person('malika','tall',top='#f1edf8',top2='#a99ad6',dress=True,cuff='#8f7cc8',shoe='#6c5aa8',hair='long',haircol='#a79bd0',lashes=True,H=930,hw=116,hh=132,heady=770,shy=600,shw=72,U=158,F=150,aw=(54,48,42),R=47,hip=124,leg=70)
G={'f':0,'crack':False,'messy':False}
class Hero(Person):
    def legs(s):
        cv=s.cv
        if s.who=='bek':          # orqasida varrak
            u=math.sin(G['f']*.3)*5;K=lambda x,y:(x+u*.4+95,y-400);T=[K(0,-250),K(170,-30),K(0,210),K(-170,-30)]
            s.line([K(0,200),(150+u,-150),(190-u*2,-90),(225+u*3,-20)],8)
            for x,y in((160,-140),(192,-86)):s.ink(poly([(x-22,y-14),(x+22,y+14),(x+22,y-14),(x-22,y+14)]),'#ffcf4a',6)
            s.ink(poly(T),'#d9412f');s.ink(poly([T[0],T[1],K(0,-30)]),'#2fa39a',LW*.7);s.ink(poly([T[2],T[3],K(0,-30)]),'#ffcf4a',LW*.7);cv.drawPath(poly(T),strokep(LW))
        if s.who=='malika':       # shaffof plash
            u=math.sin(G['f']*.16)*12;s.ink(blob([(-60,-640),(-190,-420),(-230+u,-120),(-250+u,6),(-120,-10),(0,-24),(120,-10),(250+u,6),(230+u,-120),(190,-420),(60,-640)]),'#6c5aa8')
        super().legs()
    def body(s):
        super().body()
        if s.who=='malika':
            t=s.p['turn']*17
            s.line(s.D([(t,-520),(t*1.2,-330),(t,-80)]),7,'#a99ad6')
            for y in(-500,-410,-320,-230):s.ink(blob(s.D([(t,y-20),(t+13,y),(t,y+20),(t-13,y)]),.3),'#8f7cc8',5)
            s.ink(blob(s.D([(-150,-660),(-96,-560),(0,-520),(96,-560),(150,-660),(84,-620),(0,-590),(-84,-620)]),.6),'#8f7cc8')
        if s.who=='mirzo':        # tishli g'ildirak nishon
            c=s.D([[-52,-196]])[0];s.ink(union(blob(ell(*c,17,17)),*[blob(ell(c[0]+math.cos(a)*19,c[1]+math.sin(a)*19,6,6)) for a in np.arange(0,6.28,.785)]),'#ffcf4a',6);s.ink(blob(ell(*c,6,6)),'#2f6470',4)
    def head(s):
        L_=s.L;w,h=s.c['hw'],s.c['hh'];t=s.p['turn'];q=lambda a,j=.6:s.Hd(s.w(a,j))
        if s.who=='nigora':       # ikki o'rim soch
            for sg in(-1,1):
                for i in range(4):x=sg*(w*.98+i*7);y=20+i*46;s.ink(blob(q(ell(x-t*18,y,27-i*2,29))),L_['haircol'])
                s.ink(blob(q(ell(sg*(w*.98+28)-t*18,196,15,20))),'#ffcf4a')
        super().head()
        if s.who=='nigora':
            y=-h*.80;s.line(q([(-w*.98,y+16),(0,y-6),(w*.98,y+16)]),22);s.line(q([(-w*.98,y+16),(0,y-6),(w*.98,y+16)]),11,'#6b4636')
            for sg in(-1,1):x=sg*40+t*24;s.ink(blob(q(ell(x,y,37,32))),'#d9973a');s.ink(blob(q(ell(x,y,23,19))),'#8fe6ea',LW*.6);s.line(q([(x-12,y+2),(x-2,y-10)],.2),5,'#ffffff')
            s.ink(blob(q([(34,26),(52,20),(60,34),(44,42)])),'#8a7a86',0)
        if s.who=='malika':       # shisha toj
            for k,H_ in((-.62,70),(-.32,120),(0,180),(.32,120),(.62,70)):
                if G['messy'] and k in(-.32,.62):H_*=.45
                x=k*w+t*8;b=-h*1.02+abs(k)*42;s.ink(poly(q([(x-21,b+14),(x-15,b-H_*.6),(x+(12 if G['messy'] else 0),b-H_),(x+15,b-H_*.6),(x+21,b+14)],.4)),'#bfe9f5');s.line(q([(x-5,b-6),(x-3,b-H_*.55)],.2),5,'#ffffff')
            s.ink(blob(q([(-w*.86,-h*.70),(0,-h*1.0),(w*.86,-h*.70),(w*.82,-h*.58),(0,-h*.86),(-w*.82,-h*.58)],.4),.8),'#8f7cc8')
            if G['messy']:
                for a,b,c_,d in((-w*.9,-h*.6,-w*1.5,-h*.9),(w*.9,-h*.4,w*1.55,-h*.5),(-w*1.0,h*.3,-w*1.6,h*.2),(w,h*.6,w*1.5,h*.8)):s.line(q([(a,b),((a+c_)/2,(b+d)/2-20),(c_,d)]),17);s.line(q([(a,b),((a+c_)/2,(b+d)/2-20),(c_,d)]),7,L_['haircol'])
def sword(ang,broken=False):
    def g(s,hc,fa,mir,st):
        if st:return
        cv=s.cv;cv.save();cv.translate(*map(float,hc));cv.rotate(ang)
        P=[(-19,-30),(-24,-150),(-12,-166),(-2,-140),(12,-172),(24,-150),(19,-30)] if broken else [(-19,-30),(-27,-240),(0,-350),(27,-240),(19,-30)]
        if not broken:glow(cv,0,-200,110,'#ff9a3a',.6)
        p=poly(P);cv.drawPath(p,fillp('#ffffff',shader=lin((0,-350),(0,-30),['#eaffff','#7fe3ec','#ffb347','#ff6a2e'])));cv.drawPath(p,strokep(LW*.85));cv.drawPath(curve([(-9,-50),(-12,-140)],False),strokep(7,'#ffffff'));p=blob([(-50,-34),(0,-44),(50,-34),(50,-18),(0,-22),(-50,-18)],.6);cv.drawPath(p,fillp('#d9973a'));cv.drawPath(p,strokep(LW*.7));cv.drawPath(poly([(-11,-20),(11,-20),(11,50),(-11,50)]),fillp('#4a2a26'));cv.restore()
    return g
def clock():
    def g(s,hc,fa,mir,st):
        if st:return
        cv=s.cv;f=G['f'];cv.save();cv.translate(float(hc[0]),float(hc[1])-92);O(cv,blob(ell(0,-88,18,18)),'#d9973a',8);O(cv,blob(ell(0,0,84,84,n=20)),'#e0a238',LW);O(cv,blob(ell(0,0,64,64,n=20)),'#fff8e6',7)
        for a in range(12):t=a*math.pi/6;cv.drawPath(poly([(math.cos(t)*50,math.sin(t)*50),(math.cos(t)*58,math.sin(t)*58)],False),strokep(6))
        a=math.radians((min(f,492)//5)*30-90);cv.drawPath(poly([(0,0),(math.cos(a)*42,math.sin(a)*42)],False),strokep(8));cv.drawPath(poly([(0,0),(math.cos(a*.3)*26,math.sin(a*.3)*26)],False),strokep(10))
        if f>=492:cv.drawPath(poly([(-60,-24),(-20,-6),(-28,16),(14,8),(8,36),(62,26)],False),strokep(7))
        cv.restore()
    return g
