"""BIZNING USLUB (katta bosh, oq yuz, yo'g'on kontur), lekin kuchliroq va detalliroq: sarkarda, tiz cho'kkan himoyachi, askarlar, jirkanchlar.
Egasi qarori: odam nisbatidagi realistik gavda (askar.py dagi man) KERAK EMAS; faqat askar.py dagi S, ln, JAV, seg kabi yordamchilar ishlatiladi."""
from askar import *
import cast2 as c2,cast as c1
from cast2 import Fig
from heroes import Jir,SK
# ---- hamma personajga: soya bo'lagi va yorug' chet
_ink=Fig.ink
def ink(s,path,fill,lw=LW):
    b=path.getBounds()
    if not fill or lw<LW*.75 or min(b.width(),b.height())<34:return _ink(s,path,fill,lw)
    s.cv.drawPath(path,fillp(fill));m=min(b.width(),b.height());d=min(17,m*.13);cv=s.cv;cv.save();cv.clipPath(path,True);l=getattr(s,'lx',1);wh=fill in(c1.SKIN,'#ffffff')
    for dx,dy,c,a in((d*l,-d*.55,'#4a3a78' if wh else '#1c0a2c',.20 if wh else .34),(-d*.6*l,d*.4,'#fff2cc',.42)):
        q=skia.Path(path);q.offset(dx,dy);r=skia.Op(path,q,skia.PathOp.kDifference_PathOp)
        if r is not None:cv.drawPath(r,fillp(c,a))
    cv.restore();cv.drawPath(path,strokep(lw))
Fig.ink=ink
STL,STD,CR2='#b4c2d0','#73849a','#b3262e'
MAN=dict(hw=140,hh=122)
person('sarkarda','man',**MAN,H=720,heady=528,shy=366,shw=150,U=128,F=116,aw=(116,106,78),R=62,hip=112,leg=142,top='#93a4b6',sleeve='short',pants='#3b2a34',shoe='#4a2a1c',hair='short',haircol='#1c1110',brow='#1c1110',beard='short',nose=1.05,belt=None)
person('himoyachi','man',**MAN,H=560,heady=404,shy=250,shw=128,U=112,F=104,aw=(98,90,70),R=57,hip=122,leg=84,top='#6d8096',sleeve='short',pants='#2f3448',shoe='#3a241a',hair='short',haircol='#4a2a1c',moust='thick',brow='#3a2014',nose=1.)
person('nberuvchi','man',top='#c08a4a',top2='#fff0c8',belt=None,pants='#5a4636',shoe='#5a3218',sleeve='short',hair='curly',haircol='#3a2216',brow='#2a1814',nose=.8)
person('nberuvchi2','kid',H=560,heady=400,shy=254,leg=92,U=92,F=86,aw=(62,58,50),R=46,hip=88,shw=74,top='#8a9a4a',top2='#fff0c8',pants='#5a4636',shoe='#5a3218',sleeve='short',hair='spiky',haircol='#2a1814',brow='#2a1814',nose=.8)
for n,b,h,m in(('askar1','man','#4a2a1c','thick'),('askar2','man','#1f1512','none'),('askar3','fat','#2a1a14','none')):person(n,b,top='#7f90a4',sleeve='long',pants='#3b3440',shoe='#4a2a18',hair='short',haircol=h,moust=m,beard='goatee' if n=='askar3' else 'none',brow=h,nose=.95,cuff='#7a4a2a')
for n in('askar1','askar2','askar3'):c2.SLEEVE[n]=(False,NAVY,(),'#7a4a2a')
for n in('sarkarda','himoyachi'):c2.SLEEVE[n]=(True,'#ffffff',(),'#ffffff')      # yalang'och mushakli qo'l
def plate(s,P,c,lw=LW*.8,sm=.6):s.ink(blob(P,sm),c,max(lw,LW*.75))
class Bor2(Person):
    big=False;guard=False
    @property
    def cl(s):return getattr(s,'cloth',None) or(CR2 if s.who=='sarkarda' else NAVY)
    def legs(s):
        c=s.c;cv=s.cv;k=c['shw']/92
        if s.who=='sarkarda':      # yelkadan tushgan qizil chopon
            w=getattr(s,'wind',40);T=c['shy'];P=s.D([(-c['shw']*.8,-T-66),(40,-T-70),(20,-150),(-60,-46),(-130-w,-30),(-196-w,14),(-236-w*1.4,-50),(-290-w*1.6,-24),(-300-w*1.4,-150),(-230-w*.7,-T+40)])
            B=blob(P,.75);s.ink(B,'#8f1c28');cv.save();cv.clipPath(B,True);[s.line(s.D([(-70-i*26,-T-10),(-100-i*42-w*.4,-T+140),(-120-i*52-w,-20)]),7) for i in range(4)];s.line(P[3:9],22,GOLD);cv.restore();cv.drawPath(B,strokep(LW))
        if s.who=='himoyachi':     # tiz cho'kkan
            L=s.L
            def lg_(h,k_,f,w,col_):
                s.ink(uni(seg(h,k_,w,w*1.02,w*.8),seg(k_,f,w*.82,w*.8,w*.62)),col_)
            lg_((-44,-88),(-66,-36),(-196,-30),82,L['pants']);s.ink(blob([(-226,-58),(-190,-62),(-176,-20),(-186,6),(-232,6),(-240,-26)],.7),L['shoe']);plate(s,[(-104,-62),(-60,-76),(-28,-48),(-34,-4),(-84,4),(-110,-24)],STL)
            lg_((44,-88),(116,-104),(118,-30),82,L['pants']);s.ink(blob([(84,-50),(124,-56),(180,-26),(186,10),(84,10)],.6),L['shoe']);plate(s,[(86,-130),(130,-142),(158,-110),(150,-40),(96,-36)],STL);s.ink(blob(ell(122,-108,20,20)),GOLD,LW*.6);return
        Person.legs(s);f=s.p['foot'];lg=c['leg']
        for sg,dx,dy in((-1,f[0],f[1]),(1,f[2],f[3])):     # boldir zirhi
            w=min(84,c['hip']*.72);h=s.D([[sg*c['hip']*.38,-lg]])[0];ft=V_(sg*c['hip']*.42+dx,-24+dy);d=ft-h;n=V_(-d[1],d[0])/max(np.hypot(*d),1);a,b=h+d*.34,h+d*.80
            if s.who in('sarkarda','askar1','askar2','askar3'):
                plate(s,[a+n*w*.5,a-d*.05,a-n*w*.5,b-n*w*.46,b+d*.04,b+n*w*.46],STL if s.who=='sarkarda' else '#7a4a2a')
                if s.who=='sarkarda':s.ink(blob(ell(*(a+d*.05),19,18)),GOLD,LW*.6);s.line([a+d*.18,b],5)
            for q in(-.18,.02):s.line([ft+V_(-w*.42,q*60-4),ft+V_(w*.5,q*60-4)],5,'#d8a860' if q>0 else INK)
    def body(s):
        Person.body(s);c=s.c;S_=c['shw'];T=c['shy']+58;H_=c['hip'];b=c['leg']-34;t=s.p['turn']*17;m=lambda k:-(b+(T-b)*k);cv=s.cv;D=s.D;cl=s.cl;big=s.who in('sarkarda','himoyachi')
        if s.who.startswith('nber'):       # charm nimcha
            for sg in(-1,1):s.ink(blob(D([(sg*S_*.95,-T+10),(sg*S_*.30+t,-T+6),(sg*22+t,m(.45)),(sg*30+t,m(.02)),(sg*H_*.92,m(.02)),(sg*S_*1.05,m(.5))]),.6),'#7a4a2a')
            for k in(.62,.46,.30):s.line(D([(-20+t,m(k)),(20+t,m(k-.06))]),6,'#e8c890');s.line(D([(20+t,m(k)),(-20+t,m(k-.06))]),6,'#e8c890')
            for sg in(-1,1):s.line(D([(sg*S_*.72,m(.72)),(sg*S_*.78,m(.4)),(sg*H_*.7,m(.1))]),4,'#d8a868')
            q=D([(-H_*1.02,m(.20)),(0,m(.15)),(H_*1.02,m(.20))]);s.line(q,30);s.line(q,18,'#4a2a18');s.ink(blob(D(ell(t,m(.15),15,14))),GOLD,LW*.6);return
        # etak: charm tasmalar, uchi oltin
        n=7
        for i in range(n):
            x=(-1+2*i/(n-1))*H_*.92;y=-b-14;e=y+(78 if s.who=='sarkarda' else 34 if big else 60)+(i%2)*8;P=D([(x-17,y),(x+17,y),(x*1.08+19,e),(x*1.08-19,e)]);s.ink(poly(P),cl if i%2 else mix(cl,'#0a0610',.25),LW*.75);s.ink(blob(D(ell(x*1.07,e-13,6,6))),GOLD,3)
        # ko'krak
        if big:
            for P in([(-S_*.86,m(.80)),(-S_*.42+t,m(.58)),(t,m(.66)),(t,m(.92))],[(S_*.86,m(.80)),(S_*.46+t,m(.58)),(t,m(.66))],[(t,m(.66)),(t,m(.22))],[(-S_*.46+t,m(.46)),(t,m(.43)),(S_*.46+t,m(.46))],[(-S_*.40+t,m(.32)),(t,m(.29)),(S_*.40+t,m(.32))]):s.line(D(P),LW*.62)
            for sg in(-1,1):s.line(D([(sg*S_*.74,m(.74)),(sg*S_*.5+t,m(.64))]),5,'#e6eef6');[s.ink(blob(D(ell(sg*S_*.80,m(k),6,6))),GOLD,3) for k in(.62,.48,.34)]
            q=D([(-S_*.70,-T+6),(-S_*.36+t,-T+36),(S_*.36+t,-T+36),(S_*.70,-T+6)]);s.line(q,32);s.line(q,20,GOLD)
        else:
            cv.save();cv.clipPath(blob(D([(-S_*1.05,m(.9)),(0,-T+6),(S_*1.05,m(.9)),(H_*.94,m(.1)),(-H_*.94,m(.1))]),.8),True)
            for j,k in enumerate(np.arange(.16,.98,.115)):
                s.line(D([(-H_*1.1,m(k)),(0,m(k)+9),(H_*1.1,m(k))]),5)
                for x in np.arange(-H_*1.1,H_*1.1,28):s.line(D([(x+(j%2)*14,m(k)+4),(x+(j%2)*14,m(k)-18)]),3.5)
            cv.restore();q=D([(-S_*.62,-T+8),(t,-T+34),(S_*.62,-T+8)]);s.line(q,28);s.line(q,16,cl)
        x0,y0=D([[t,m(.74 if big else .66)]])[0];r=21 if big else 17
        for a in range(0,360,45):q=math.radians(a);s.line([(x0+math.cos(q)*r*1.3,y0+math.sin(q)*r*1.3),(x0+math.cos(q)*r*2,y0+math.sin(q)*r*2)],r*.62);s.line([(x0+math.cos(q)*r*1.3,y0+math.sin(q)*r*1.3),(x0+math.cos(q)*r*1.95,y0+math.sin(q)*r*1.95)],r*.36,GOLD)
        s.ink(blob(ell(x0,y0,r,r)),GOLD,6)
        q=D([(-H_*1.02,m(.13)),(0,m(.08)),(H_*1.02,m(.13))]);s.line(q,42);s.line(q,28,'#5a1a1c' if s.who=='sarkarda' else '#6b3f22');[s.ink(blob(D(ell(k*H_,m(.10),7,7))),GOLD,3) for k in(-.75,-.5,.5,.75)];s.ink(blob(D(ell(t,m(.08),25,23))),GOLD,LW*.7);s.ink(blob(D(ell(t,m(.08),11,10))),cl,4)
    def arm(s,side):
        Fig.arm(s,side);sh,E,T,fa,k=s.joints(side);w0,w1,w2=s.c['aw'];u=(E-sh)/max(np.hypot(*(E-sh)),1);n=V_(-u[1],u[0]);v=(T-E)/max(np.hypot(*(T-E)),1);m=V_(-v[1],v[0]);big=s.who in('sarkarda','himoyachi')
        if s.who.startswith('nber'):
            a,b=E+(T-E)*.5,T-v*8;plate(s,[a+m*w1*.52,a-m*w1*.52,b-m*w2*.58,b+m*w2*.58],'#7a4a2a',sm=.3);[s.line([a+(b-a)*q+m*w1*.48,a+(b-a)*q-m*w1*.48],5,'#e8c890') for q in(.3,.65)];return
        if big:     # mushak chiziqlari
            sg=1 if n[1]>0 else -1;s.line([sh+u*62+n*sg*w0*.10,sh+(E-sh)*.62+n*sg*w0*.30,E+n*sg*w0*.12-u*6],LW*.6);s.line([sh+u*70-n*sg*w0*.30,sh+(E-sh)*.7-n*sg*w0*.22],LW*.5);s.line([E+v*6-m*w1*.12,E+(T-E)*.34-m*w1*.20],LW*.5)
        a,b=E+(T-E)*(.34 if big else .5),T-v*6;c_=GOLD if s.who=='sarkarda' else STL if big else '#7a4a2a'
        plate(s,[a+m*w1*.58,a-v*8,a-m*w1*.58,b-m*w2*.60,b+v*5,b+m*w2*.60],c_,sm=.45)
        for q in(.22,.80):s.line([a+(b-a)*q+m*w1*.54,a+(b-a)*q-m*w1*.54],6,'#8a5a1a' if c_==GOLD else INK)
        if big:s.ink(blob(ell(*(a+(b-a)*.5),12,12)),CR2 if s.who=='sarkarda' else GOLD,5)
        pc=STL if big else '#8c9caf';W=w0*(.80 if big else .84)       # yelka zirhi: uch qavat tangacha
        for i in(2,1,0):o=sh+u*(i*w0*.27-w0*.10);plate(s,[o-n*W,o-n*W*.6-u*w0*.44,o+n*W*.6-u*w0*.44,o+n*W,o+n*W*.62+u*w0*.26,o-n*W*.62+u*w0*.26],pc,sm=.85);i==0 or s.line([o-n*W*.7+u*w0*.10,o+u*w0*.20,o+n*W*.7+u*w0*.10],5,GOLD)
        s.ink(blob(ell(*(sh-u*w0*.16),16,16)),GOLD,6)
    def head(s):
        c=s.c;w,h=c['hw'],c['hh'];q=lambda a,j=.5:s.Hd(s.w(a,j));t=s.p['turn'];cv=s.cv;who=s.who
        if who.startswith('nber'):
            Person.head(s);y=-h*.60;s.line(q([(-w*1.02,y+10),(0,y-8),(w*1.02,y+10)]),36);s.line(q([(-w*1.02,y+10),(0,y-8),(w*1.02,y+10)]),23,'#c4473a')
            for dy,k in((0,1),(22,.8)):s.ink(blob(q([(-w*.98,y+6),(-w*1.32,y+10+dy),(-w*1.62*k,y+44+dy*1.6),(-w*1.28,y+34+dy)],.6)),'#c4473a',LW*.7)
            [s.line(q([(k*w,y-6+abs(k)*14),(k*w+14,y+6+abs(k)*14)]),5,'#ffe0b0') for k in(-.6,-.2,.2,.6)];return
        # zanjirli to'r (bo'yin orqasi)
        P=blob(q([(-w*1.06,-h*.3),(0,-h*.5),(w*1.06,-h*.3),(w*1.12,h*.7),(w*.8,h*1.22),(-w*.8,h*1.22),(-w*1.16,h*.7)]),.7);s.ink(P,STD);cv.save();cv.clipPath(P,True);[s.line(q([(-w*1.2,h*y),(0,h*y+12),(w*1.2,h*y)]),4) for y in np.arange(0,1.3,.13)];cv.restore()
        if who=='sarkarda':          # yolli tuq
            P=blob(q([(-10,-h*1.62),(-w*.6,-h*2.12),(-w*1.4,-h*2.05),(-w*2.0,-h*1.4),(-w*2.16,-h*.3),(-w*1.86,h*.42),(-w*1.74,-h*.2),(-w*1.50,h*.16),(-w*1.36,-h*.5),(-w*1.06,-h*.4),(-w*.7,-h*1.1)]),.75);s.ink(P,'#c8242c');cv.save();cv.clipPath(P,True);[s.line(q([(-w*.2,-h*(1.7-.06*i)),(-w*(1.0+.1*i),-h*(1.75-.18*i)),(-w*(1.85-.05*i),-h*(.7-.2*i))]),5,'#7a0f1a') for i in range(4)];cv.restore();cv.drawPath(P,strokep(LW))
        Person.head(s)
        C=blob(q([(-w*1.07,-h*.36),(-w*1.04,-h*.9),(-w*.64,-h*1.38),(0,-h*1.56),(w*.64,-h*1.38),(w*1.04,-h*.9),(w*1.07,-h*.36),(w*.5,-h*.48),(0,-h*.52),(-w*.5,-h*.48)]),.75)
        if who!='sarkarda':s.ink(blob(q([(4,-h*1.86),(70,-h*2.16),(-60,-h*2.24),(-150,-h*2.0),(-84,-h*1.82),(-10,-h*1.7)]),.8),{'himoyachi':'#2a63a0'}.get(who,'#c4473a'),LW*.8)
        s.ink(poly(q([(-17,-h*1.44),(-7,-h*1.94),(7,-h*1.94),(17,-h*1.44)])),GOLD,LW*.8);s.ink(C,STL);cv.save();cv.clipPath(C,True)
        X=t*w*.30;[s.line(q([(X+k*w*.95,-h*.4),(X*.6+k*w*.62,-h*1.1),(0,-h*1.6)]),6) for k in(-.62,0,.62)];s.line(q([(-w*.72,-h*1.12),(-w*.90,-h*.76)]),15,'#eef5fb');s.line(q([(w*.2,-h*1.40),(w*.55,-h*1.22)]),9,'#eef5fb');cv.restore();cv.drawPath(C,strokep(LW))
        s.line(q([(-w*1.05,-h*.48),(0,-h*.62),(w*1.05,-h*.48)]),38);s.line(q([(-w*1.05,-h*.48),(0,-h*.62),(w*1.05,-h*.48)]),25,GOLD);[s.ink(blob(q(ell(k*w,-h*(.61-.12*abs(k)),6,6),.2)),'#8a5a1a',0) for k in(-.85,-.6,-.35,.35+t*.3,.62,.85)]
        for sg in(-1,1):         # yuz yon plastinkasi
            P=q([(sg*w*1.10,-h*.42),(sg*w*.80-t*10,-h*.40),(sg*w*.76-t*10,h*.10),(sg*w*.90,h*.62),(sg*w*1.12,h*.40),(sg*w*1.16,0)]);s.ink(blob(P,.5),STL);s.ink(blob(q(ell(sg*w*.97-t*4,-h*.06,8,8))),GOLD,4)
        if who=='sarkarda':
            for sg in(-1,1):s.ink(blob(q([(sg*w*.92,-h*.72),(sg*w*1.22,-h*1.12),(sg*w*1.62,-h*1.34),(sg*w*1.50,-h*1.02),(sg*w*1.56,-h*.86),(sg*w*1.30,-h*.72),(sg*w*1.30,-h*.58)]),.6),GOLD,LW*.8);s.line(q([(sg*w*1.02,-h*.76),(sg*w*1.40,-h*1.08)]),5)
            o=q([[X,-h*.86]])[0]
            for a in range(0,360,45):z=math.radians(a);e=V_(math.cos(z),math.sin(z));s.line([o+e*26,o+e*39],13);s.line([o+e*26,o+e*38],7,GOLD)
            s.ink(blob(ell(*o,20,20)),CR2,LW*.7);x=t*44+w*.335;s.line(s.Hd([(x+6,-34),(x-4,0),(x+4,44)]),6,'#c8685a')      # chandiq
class Jir2(Jir):
    """jirkanch: uslub o'sha, detal ko'p: suyak marjon, chandiq, yamoq, tirnoq"""
    def body(s):
        Jir.body(s);T=s.c['shy'];S_=s.c['shw'];t=s.p['turn']*17;D=s.D;k=SK[s.who]
        q=D([(-S_*.8,-T-20),(t,-T+36),(S_*.8,-T-20)]);s.line(q,8,'#3a2418')
        for i in range(-3,4):s.ink(poly(D([(t*.8+i*S_*.23-9,-T+22-abs(i)*13),(t*.8+i*S_*.23+9,-T+22-abs(i)*13),(t*.8+i*S_*.23+2,-T+56-abs(i)*13)])),'#efe4c0',5)
        s.ink(blob(D([(-S_*.7,-T+66),(-S_*.2,-T+60),(-S_*.16,-T+104),(-S_*.66,-T+108)]),.4),mix('#6a5a3a',k,.3),6);[s.line(D([(-S_*.7+x,-T+58),(-S_*.7+x+4,-T+72)]),4,'#e8d8a0') for x in(6,24,42)]
        s.line(D([(S_*.3,-T+58),(S_*.7,-T+96)]),6);[s.line(D([(S_*(.38+.12*j),-T+58+j*13),(S_*(.30+.12*j)+4,-T+76+j*13)]),4) for j in range(3)]
        for i in range(6):x=(-1+2*i/5)*s.c['hip']*.95;s.ink(poly(D([(x-20,-T+136),(x+20,-T+136),(x*1.05+12,-T+186+(i*37%3)*12),(x*1.05-6,-T+170+(i*53%3)*14)])),mix('#4a3428',k,.12+.1*(i%2)),LW*.75)
    def arm(s,side):
        Fig.arm(s,side);sh,E,T,fa,k=s.joints(side);w0,w1,w2=s.c['aw'];v=(T-E)/max(np.hypot(*(T-E)),1);m=V_(-v[1],v[0]);d=mix(SK[s.who],'#1d1a20',.4)
        for q,r in((.2,8),(.34,5)):s.ink(blob(ell(*(E+(T-E)*q+m*w1*(.14 if r>6 else -.16)),r,r)),d,0)
        a=T-v*22;s.line([a+m*w2*.52,a-m*w2*.52],24);s.line([a+m*w2*.48,a-m*w2*.48],14,'#75798a');s.ink(poly([a-m*w2*.5-v*9,a-m*w2*.5+v*9,a-m*w2*1.0]),'#b9bdc9',6)
        if s.p['hl' if side=='l' else 'hR']=='open':
            f=math.radians(fa);ex=V_(math.cos(f),math.sin(f));ey=V_(-ex[1],ex[0]);h=T+ex*s.c['R']*.62;R_=s.c['R']
            for x,y in((1.75,-.12),(1.45,.78)):p=h+ex*x*R_+ey*y*R_;s.ink(poly([p+ey*9,p-ey*9,p+ex*30]),'#efe4c0',5)
for n in('sarkarda','himoyachi','nberuvchi','nberuvchi2','askar1','askar2','askar3'):CLS[n]=Bor2
for n in('jir','jir2','jbosh','jir3','jolim'):CLS[n]=Jir2
CS=['jir','jir3','jir2','jir']
PZ=dict(chop=dict(al=(-110,20),ar=(120,-190),lean=6,foot=(-30,0,30,0)),sanch=dict(al=(-60,90),ar=(180,-6),lean=12,foot=(-54,0,46,0)),yugur=dict(al=(-140,20),ar=(190,-70),lean=15,foot=(-76,-40,60,0)),
 yur=dict(al=(-120,60),ar=(180,-50),lean=5,foot=(-20,0,56,-26)),tur=dict(al=(-80,130),ar=(150,20),lean=0,foot=(-14,0,16,0)),yiqil=dict(al=(-160,-120),ar=(150,-150),lean=-22,foot=(-20,0,80,-46)))
def ch(cv,x,y,s,who,po,w=None,a=0,flip=1,k=.95,sh=None,cloth=None,tr=(1,1),light=None,yell=True,shw_=True,wind=40,**kw):
    if shw_:shadow(cv,x,y+4,125*s*tr[0])
    p={**PZ[po]} if isinstance(po,str) else dict(po);p.update(kw);cv.save();cv.translate(x,y);cv.scale(flip*tr[0],tr[1])
    q=base2();d=dict(turn=.58,gx=1,gy=.05,eyes='tiny' if po=='yiqil' else 'angry',mouth='A' if yell else 'GRIT',hl='open' if not w else 'fist',hR='grip' if w else 'open',fr=2);d.update(p);al,ar=d.pop('al'),d.pop('ar');q.update(d)
    q.update(x=0,y=0,s=s,al=la(who,*al),ar=ra(who,*ar),lean=q['lean']/50)
    if w:q['pr']=rotp(w,a,True,k)
    f=CLS[who](cv,who,q,3);f.lx=1 if flip>0 else -1;f.cloth=cloth;f.wind=wind
    (graded(cv,lambda c:f.render(),0,0,CFG[who]['H']*s,(light[0],light[1]*flip,light[2]),0) if light else f.render())
    if sh:cv.save();cv.translate(140*s,-190*s);cv.scale(s,s);(round_(cv,0,0,104,cloth or NAVY) if sh=='dumaloq' else qalqon(cv,0,-10,230,370,cloth or NAVY));cv.restore()
    cv.restore();return f
def JV(a,k=1.15,dx=0):return lambda c:(c.rotate(a),c.translate(dx,0),c.scale(k,k),JAV(c))
HERO=dict(al=(-128,-196),ar=(214,-60),lean=-6,foot=(-60,0,56,0),hl='grip',hR='open',pl=rotp(JV(-9,1.62,215),0,False,1.))
if __name__=='__main__':
    sf=skia.Surface(2400,1500);cv=sf.getCanvas();cv.clear(skia.Color(205,150,110))
    ch(cv,420,740,.88,'sarkarda',HERO,yell=False)
    ch(cv,1000,740,.8,'himoyachi',dict(al=(-90,100),ar=(170,60),lean=3),PIKE,74,sh='baland',k=.8,yell=False)
    ch(cv,1420,740,.72,'nberuvchi',dict(al=(-60,90),ar=(200,-60),lean=8,foot=(-20,0,24,0)),JV(-70),0,k=1.);ch(cv,1740,740,.72,'nberuvchi2','tur',JV(-80),0,k=1.);ch(cv,2100,740,.72,'askar1','chop',SABER,34,sh='dumaloq',k=.95)
    for i,(w,po,wp,a,tr) in enumerate((('jir','chop',AXE,20,(1,1)),('jir3','yugur',CLEAVER,40,(.9,.9)),('jir2','sanch',SPEAR,74,(.82,1.2)),('jir','yur',CLUB,24,(1.3,.95)),('jbosh','yur',HAMMER,26,(1.1,1.1)))):ch(cv,250+i*470,1430,.8,w,po,wp,a,-1,tr=tr)
    sf.makeImageSnapshot().save('/tmp/claude-0/s/537907735283/scratchpad/oy/x.png',skia.kPNG)
