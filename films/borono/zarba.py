"""BORONO treyleri: 3-qism kadrlar: zarbalar (qon.py fizikasi bilan)."""
from qon import *
def st(f):SHOTS[-1]['faza']=f
def warbg(cv):grad(cv,['#1c1018','#7a2a22','#ff8a3a','#ffc070'],0,760);[smoke(cv,x,520,1.6,'#1a0e14') for x in(150,1000,1750)];fighters(cv,740,.36,16,8,'#3a141c','#ffb060');fires(cv,((330,700,.6),(1580,690,.7)))
def soil(cv,c0='#7a4030',c1='#24101a'):ground(cv,800,c0,c1,5,True)
FL,FD=('#ff9a4a',1,.32),.06
# ---- 1. NAYZA TESHIB O'TADI
@shot(3.8,'VI. BUGUN',"Birinchi qon","YELKA BALANDLIGIDA: jirkanch nayzasi soqchining ko'kragidan kirib, orqasidan chiqadi. Zarbada vaqt bir zum qotadi.","Endi yopiq soya emas. Tig' kiradi, tana silkinadi, qon bosim bilan otiladi. Bola hammasini ko'radi.","Tig' tovushi, bo'g'iq nafas, keyin olov.",.45)
def f():
    th=1.1
    def bg(cv):grad(cv,['#140c1c','#5a1e24','#e8642a'],0,760);[smoke(cv,x,520,1.5,'#1a0e16') for x in(260,900,1650)];[house(cv,x,740,w,h,'#7a4a3a',i+3,None,.9) for i,(x,w,h) in enumerate(((170,260,300),(620,200,220),(1330,220,260),(1740,280,330)))];fires(cv,((140,480,1.),(640,560,.7),(1360,520,.8),(1760,450,1.1)));fighters(cv,790,.34,12,3,'#1a0a12','#ff8a3a')
    def fx(cv,t):
        u=slow(t,th);k=smooth((t-th+.16)/.16);y=720;hit=u>=0;r=1-math.exp(-max(u,0)*7);px=1180+r*46;tip=(800+k*0 if not hit else 0) or 0
        tipx=790+max(0,k)*(1560-790);jx=430+60*k;ent=px-84;ex=px+92
        def sc(c):
            spearline(c,(jx-330,y+16),(tipx,y),15,(tipx-ent+16) if hit else None)
            f=fig(c,'posbon',px,1000,1.02,al=L2(L2((-110,60),(-150,-110),r),(-96,150),smooth((u-.5)/.7)),ar=L2(L2((120,80),(150,-120),r),(110,150),smooth((u-.6)/.7)),hl='open',hR='open',mouth='A' if hit else 'O',eyes='squeeze' if 0<=u<.35 else 'tiny' if hit else 'wide',turn=-.5,gx=-1,lean=.05+.20*r-.10*smooth((u-.5)/.8),hr=10*r,hy=8*r,bl=(.8,-.7),br=(.8,-.7))
            draw(f)
            if hit:
                gash(c,ent+16,y,17,30,0);c.save();c.clipPath(half((ent+22,y),(-1,0)),True);spearline(c,(jx-330,y+16),(tipx,y),15);c.restore()
                for a,b,l in((ent+6,y-38,(-26,-20)),(ent+8,y+36,(-24,22)),(ent+34,y-34,(18,-22))):O(c,poly([(a,b),(a+l[0],b+l[1]),(a+l[0]*.2+14,b+l[1]*.5)]),NAVY,6)
            A(c,'jir2',jx,1000,1.14,al=(-10,92),ar=(196,78),hl='grip',hR='grip',fl=2,fr=2,mouth='GRIN',turn=.6,gx=1,lean=6+8*k)
        lit_(cv,sc,900,1000,1500,('#ff9a4a',1,.30),.06)
        if hit:
            my=1000-1.02*486;blood(cv,u,[jet((ex-6,y),-16,1020,0,1.6,150,8,15,2.4,1),jet((ent+4,y+4),196,430,.03,1.1,60,18,10,2.4,2),jet((px-40,my+34),205,300,.35,.35,22,16,8,3,3)],1000,HUM,[(px+20,250,.55),(ex+330,130,.8)],[(ent+14,y+24,150,.15,17),(ent+34,y+20,96,.3,13),(ex-12,y+18,170,.1,18),(tipx-30,y+12,60,.5,11),(tipx-90,y+12,90,.3,12)])
    def kid(cv):A(cv,'bola',1700,1150,1.15,al=(-10,40),ar=(10,40),hl='fist',hR='fist',fl=2,fr=2,mouth='O',eyes='tiny',turn=-.5,gx=-1,bl=(1,-1),br=(1,-1),light=('#ff9a4a',-1,.36),dark=.15)
    def fx2(cv,t):
        cv.save();cv.translate(960,1000);cv.scale(1.14,1.14);cv.translate(-1000,-990);fx(cv,t);cv.restore();e=smooth(t/3.8);cv.save();cv.translate(170-130*e,20);kid(cv);cv.restore();parts(cv,t,50,'#ff9a3a',4,1.,(2,8),120)
    return [Y(bg,(40,0,1.02),(-40,0,1.08),blur=6),Y(lambda c:soil(c,'#6a3428','#1e0e14'))],fx2,((th,22,6),)
st([.85,1.12,1.5,3.0])
# ---- 2. O'Q KO'ZDAN KIRADI
@shot(2.4,'VIII. JANG',"Tegdi","JUDA YIRIK, ZARBGA MOS: o'q ko'zga kiradi, uchi ensadan chiqadi. Bosh orqaga siltanadi.","Birinchi javob. Yuz yillik qarz.","TUQ. Vaqt qotadi. Keyin xirillash.",.5)
def f():
    th=.45
    def fx(cv,t):
        u=slow(t,th,.09,.55,1.0);hit=u>=0;r=1-math.exp(-max(u,0)*8);X,Y_=1010+r*50,1300;s=2.0;hr=4+15*r;ff=fig(cv,'jir',X,Y_,s,al=L2((-150,60),(-150,-70),r),ar=L2((150,60),(165,-60),r),hl='open',hR='open',mouth='A' if hit else 'GRIN',eyes='tiny' if hit else 'dot',turn=0,lean=.04+.16*r,hr=hr)
        e=W(ff,ff.Hd([(-.36*172,-.20*112)])[0]);d=np.array([math.cos(.20),math.sin(.20)]);tl=e-d*(520 if hit else 0);tp=e+d*470
        if not hit:o=-u/th;tp=e-d*(1500*o+20);tl=tp-d*990
        def arr(c,bl=False):
            h1,t_=tl,tp-d*138;arrowp(c,h1,t_,1.5)
            if bl:c.save();c.clipPath(half(e+d*300,d),True);c.drawPath(union(capsule(e,t_,46,46),poly([tp,t_-d*21+[-d[1]*54,d[0]*54],t_-d*21-[-d[1]*54,d[0]*54]])),fillp(JIR[0],.9));c.restore()
        def sc(c):
            if hit:arr(c,True)
            draw(ff,c)
            if hit:
                gash(c,*(e+d*4),62,50,12,JIR);[c.drawPath(curve([tuple(e+np.array(a)*58),tuple(e+np.array(a)*98+[6,4]),tuple(e+np.array(a)*132)],False),strokep(7,JIR[1])) for a in((-.3,-.95),(.7,-.7),(.5,.86))];c.save();c.clipPath(half(e+d*6,-d),True);arr(c);c.restore()
        lit_(cv,sc,X,Y_,1150,('#ffa04a',-1,.32),.04)
        if not hit:arr(cv)
        else:x=W(ff,ff.Hd([(172*1.02,30)])[0]);blood(cv,u,[jet(tuple(e),200,900,0,1.2,130,17,17,3,1),jet(tuple(x),14,1250,0,.9,130,11,19,3,2)],1500,JIR,(),[(e[0]-26,e[1]+38,260,.08,26),(e[0]+14,e[1]+44,170,.2,20),(e[0]+44,e[1]+30,90,.35,15)],7)
        flash(cv,.75-(t-th)*9 if t>=th else 0,'#fff0d0')
    def bg(cv):grad(cv,['#2a1018','#8a2a20','#ff8a3a'],0,1000);fighters(cv,960,.7,8,5,'#2a0e14','#ff9a4a')
    return [Y(bg,(0,0,1.),(20,0,1.05),blur=10)],fx,((th,34,6),)
st([.30,.56,.9,2.0])
# ---- 3. QO'L UZILADI
@shot(3.4,'VIII. JANG',"Qo'l","QO'LDA TUTILGAN KAMERA: qahramon qilichi jirkanchning ko'targan qo'lini kesadi. Qo'l gurzi bilan birga aylanib uchadi.","Go'zallik tugadi. Urush og'ir va qonli.","SHIQ. Gurzi yerga gursillab tushadi.",.40)
def f():
    th=.95
    def fx(cv,t):
        u=slow(t,th,.08,.6,.9);hit=u>=0;r=1-math.exp(-max(u,0)*6);k=smooth((t-th+.13)/.22);w=1-k
        pj=dict(ar=(150,40),hR='open',hl='grip',pl=rotp(CLUB,-24),fl=2,turn=-.4,gx=-1);j0=fig(cv,'jir',1330,1010,1.2,al=(-170,-150),mouth='GRIN',lean=-.10,**pj);bp0,pc,C,_=cutarm(j0,'l')
        def hero(c):
            c.save();A(c,'kamonchi',560+50*k,1020,1.2,al=(-130,70),ar=L2((90,-200),(196,70),k),hl='fist',hR='grip',fr=2,pr=rotp(SABER,-30+165*k),mouth='GRIT' if k<.9 else 'A',eyes='angry',bl=(-.4,.8),br=(-.4,.8),turn=.6,gx=1,lean=-6+18*k);c.restore()
        def sc(c):
            if not hit:draw(j0,c)
            else:
                f=fig(c,'jir',1330+36*r,1010,1.2,al=L2((-170,-150),(-160,-60+26*math.sin(u*15)),r),mouth='A',eyes='tiny',lean=-.10+.34*r,hr=14*r,**pj);b,_,C2,a2=cutarm(f,'l');b(c);sc.C=(C2,a2)
            hero(c)
        lit_(cv,sc,980,1010,1500,('#ffa04a',1,.30),.04)
        if 0<k<1 or (hit and t-th<.16):cv.drawPath(blob([(700,120),(960,150),(1160,330),(1230,620),(1130,860),(1150,600),(1060,380),(900,230)],.9),fillp('#fff4d8',.8*(1-max(0,(t-th)/.16)),3))
        if hit:
            C2,a2=sc.C;F=lambda b:fly((330,-1650),b,G,985,430,C[1]);X=lambda b:C+np.array(F(b)[:2]);blood(cv,u,[jet(tuple(C2),a2,980,0,2.0,190,8,16,2.3,1,.45),jet(lambda b:tuple(X(b)),lambda b:110+430*b,240,.0,1.1,80,26,10,3,2)],1000,JIR,[(1270,230,.6),(C[0]+560,130,1.75)],[(C2[0]+8,C2[1]+20,90,.1,15)]);o=F(u);lit_(cv,lambda c:pc(c,o[:2],o[2]),1100,1010,1500,('#ffa04a',1,.30),.04)
    return [Y(warbg,(0,0,1.02),(-30,0,1.06),blur=6),Y(soil)],lambda cv,t:(fx(cv,t),parts(cv,t,60,'#ffa04a',4,1.,(2,8),140)),((th,26,6),(2.45,9,8))
st([.84,1.0,1.35,3.1])
# ---- 4. BOSH UZILADI
@shot(3.6,'VIII. JANG',"Bosh","OT YONIDAN O'TADI: qahramon chopib o'tib, jirkanch boshini oladi. Tana bir zum turadi, keyin quladi.","Kuch shu. Lekin qahramon ortiga qaramaydi.","Tuyoq, SHIQ, sukut, tananing gursillashi.",.39)
def f():
    th=.9
    def fx(cv,t):
        u=slow(t,th,.08,.62,.9);hit=u>=0;T_=max(u,-9);jx=1130;hx=jx-330+T_*1900;ph=int(t*8)%2
        def rider(c):
            horse(c,hx,930-(12 if ph else 0),.86,'#7a4226',ph,lambda q:A(q,'kamonchi',-20,-200,.98,al=(-60,60),ar=(210,-8),hR='grip',fr=2,pr=rotp(SABER,88),mouth='GRIT',eyes='angry',bl=(-.4,.8),br=(-.4,.8),turn=.6,gx=1,lean=9))
        fall=smooth((u-.95)/.42)**1.6;f0=fig(cv,'jir2',jx,950,1.12,al=(-150,-60) if not hit else L2((-150,-60),(-120,110),smooth(u/.8)),ar=(140,-90) if not hit else L2((140,-90),(110,120),smooth(u/.8)),hl='open',hR='grip',pr=rotp(SABER,30) if u<.5 else None,mouth='A' if hit else 'GRIN',eyes='tiny' if hit else 'dot',turn=-.4,gx=-1,lean=.03);bd,pc,N,Hc=cuthead(f0);far=hx<jx-40
        lit_(cv,rider,hx,930,900,FL,.04)
        def sc(c):
            c.save();c.translate(jx,950);c.rotate(-84*fall);c.translate(-jx,-950);bd(c) if hit else draw(f0,c);c.restore()
        lit_(cv,sc,jx,950,900,FL,.06)
        if t>th-.05 and t<th+.14:cv.drawPath(blob([(760,640),(1000,600),(1300,600),(1560,660),(1300,634),(1000,634)],.9),fillp('#fff4d8',.85,2))
        if hit:
            F=lambda b:fly((300,-1180),b,G,930,430,Hc[1]);X=lambda b:Hc+np.array(F(b)[:2]);a_=math.radians(-84*fall);v=N-np.array([jx,950]);N2=np.array([jx,950])+np.array([v[0]*math.cos(a_)-v[1]*math.sin(a_),v[0]*math.sin(a_)+v[1]*math.cos(a_)])
            blood(cv,u,[jet(tuple(N),-92,1150,0,1.0,190,7,17,3.,1,.5),jet(lambda b:tuple(X(b)),lambda b:90+430*b,240,.02,.9,80,24,10,3,2)]+([jet(tuple(N2),186,420,1.32,.9,60,12,14,2,5)] if fall>.98 else []),950,JIR,[(jx-20,190,.5),(jx-420,230,1.45)],[(N[0]-34,N[1]+8,130,.06,16),(N[0]+30,N[1]+8,170,.14,17)] if fall<.02 else []);o=F(u);lit_(cv,lambda c:pc(c,o[:2],o[2]),Hc[0]+o[0],950,900,FL,.05)
    return [Y(warbg,(0,0,1.02),(-30,0,1.06),blur=6),Y(soil)],lambda cv,t:(fx(cv,t),parts(cv,t,60,'#ffa04a',4,1.,(2,8),140)),((th,20,6),(2.7,12,8))
st([.72,.98,1.35,3.3])
