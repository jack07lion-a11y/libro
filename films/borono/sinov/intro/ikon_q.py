"""Ikonlar, 4-to'plam. O'yindagi jirkanchning o'z dizayni (heroes.Jir: yassi bosh, 3 sariq ko'z, qiya qosh, uchburchak tish, so'gal, suyak shox) yirik planda qo'lda chizilgan.
python3 ikon_q.py <papka> [1 2 3 4]"""
import sys,os
from ikon_b import *
from uslub import ch,mix,rotp
TERI,QON,SUYAK,KOZ,TEMIR,OLTIN,KOK='#a3c94a','#7c1626','#f6ecc8','#ffdc3a','#98a3b8','#f7b733','#2560b0'
def soy(c,k=.36):return mix(c,'#260c3a',k)
def yop(c,k=.45):return mix(c,'#fffbd0',k)
def cel(cv,p,c,w=22,d=(24,28),ich=None,rim=(9,10),k=.36,tun=None):   # yassi bo'yoq + qattiq soya + yorug' qirra + qalin kontur
    if w:cv.drawPath(p,P(INK,w=w*2))
    b=p.getBounds();cv.drawPath(p,P(sh=lin((b.left(),b.top()),(b.left()*.7+b.right()*.3,b.bottom()),[yop(c,.16),c,mix(c,'#260c3a',.10)])))
    cv.save();cv.clipPath(p,True)
    if ich:ich()
    cv.drawPath(tesk(siljit(p,-d[0],-d[1])),P(soy(c,k),.80));cv.drawPath(tesk(siljit(p,-d[0]*.42,-d[1]*.42)),P(soy(c,k+.18),.55))
    if tun:cv.drawPath(tesk(siljit(p,-8,-7)),P(tun,.95))
    cv.drawPath(tesk(siljit(p,*rim)),P(yop(c,.62),.95));cv.restore()
def ch_(cv,pts,w,c=INK,a=1.):cv.drawPath(B(pts,.5,False),P(c,a,w=w))
def ponasimon(cv,a,b,w0,w1,egil=0,c=INK):   # qalinligi o'zgaradigan siyoh chizig'i
    a,b=np.array(a,float),np.array(b,float);d=b-a;n=np.array([-d[1],d[0]])/np.hypot(*d);m=(a+b)/2+n*egil
    cv.drawPath(B([tuple(a+n*w0/2),tuple(m+n*(w0+w1)*.27),tuple(b+n*w1/2),tuple(b-n*w1/2),tuple(m-n*(w0+w1)*.27),tuple(a-n*w0/2)],.7),P(c))
def nurlar(cv,x,y,a,b,m,n=12,ph=.1):
    cv.drawRect(skia.Rect(0,0,N,N),P(b))
    for i in range(n):q=ph+i*2*math.pi/n;d=math.pi/n*.5;cv.drawPath(B([(x,y,1),(x+1500*math.cos(q-d),y+1500*math.sin(q-d),1),(x+1500*math.cos(q+d),y+1500*math.sin(q+d),1)],0),P(a))
    cv.drawCircle(x,y,620,P(sh=rad(x,y,620,[(m,1),(m,.92),(m,.35),(m,0)],[0,.5,.8,1])))
def sugal(cv,L,c=TERI):
    for x,y,r in L:
        p=EL(x,y,r,r*.86,-12);cv.drawPath(p,P(INK,w=9));cv.drawPath(p,P(yop(c,.30)));cv.save();cv.clipPath(p,True);cv.drawPath(tesk(siljit(p,-r*.3,-r*.34)),P(soy(c,.22),.8));cv.restore();cv.drawPath(EL(x-r*.32,y-r*.32,r*.22,r*.15,-30),P('#ffffff',.95))
def koz(cv,x,y,r,gx,gy,qiya=0,qov=.35,qosh=None,c=TERI,tor=.17,qw=1.):   # o'yindagi ko'z: sariq, tik qorachiq, to'g'ri qovoq, qalin qiya qosh. qiya: +1 o'ng ko'z, -1 chap, 0 uchinchi
    p=B([(x+r*1.02*math.cos(q+.2)*(1+.03*math.sin(3*q)),y+r*.93*math.sin(q+.2)*(1+.03*math.cos(2*q))) for q in np.arange(0,2*math.pi,math.pi/4)],.82)
    cv.drawPath(siljit(p,r*.07,r*.10),P(soy(c,.45),.9,w=r*.34));cv.drawPath(p,P(INK,w=r*.25));cv.drawPath(p,P(KOZ));cv.save();cv.clipPath(p,True)
    cv.drawPath(tesk(siljit(p,-r*.16,-r*.18)),P('#f08a1c',.95));cv.drawPath(EL(x+gx*r,y+gy*r,r*.52,r*.62),P('#ffb01e'));cv.drawPath(EL(x+gx*r,y+gy*r,r*.40,r*.5),P('#ff8a14',.55))
    cv.drawPath(B([(x+gx*r,y+gy*r-r*.60,1),(x+gx*r+r*tor,y+gy*r),(x+gx*r,y+gy*r+r*.60,1),(x+gx*r-r*tor,y+gy*r)],.75),P(INK))
    if qiya or qov>0:
        s=qiya*.42;Y=y-r+2*r*qov;L=B([(x-r*1.5,y-r*2,1),(x+r*1.5,y-r*2,1),(x+r*1.5,Y-s*r*1.0,1),(x-r*1.5,Y+s*r*1.0,1)],0);cv.drawPath(siljit(L,0,r*.16),P('#8a3a10',.55));cv.drawPath(L,P(INK,w=r*.17));cv.drawPath(L,P(mix(c,'#260c3a',.12)));cv.drawPath(siljit(L,-r*.05,-r*.16),P(yop(c,.10)))
    cv.restore();cv.drawPath(EL(x+gx*r-r*.24,y+gy*r-r*.06,r*.14,r*.17,20),P('#ffffff'));cv.drawPath(EL(x+gx*r+r*.24,y+gy*r+r*.26,r*.07,r*.08),P('#ffffff',.9))
    if qosh:ponasimon(cv,qosh[0],qosh[1],r*.42*qw,r*.24*qw,qosh[2])
def tishl(cv,x,y,w,h,r=0,e=0):
    cv.save();cv.translate(x,y);cv.rotate(r);p=B([(-w/2,-6,1),(-w*.30,h*.5),(e,h,1),(w*.34,h*.45),(w/2,-6,1)],.35);cv.drawPath(p,P(INK,w=19));cv.drawPath(p,P(SUYAK));cv.save();cv.clipPath(p,True);cv.drawPath(tesk(siljit(p,-w*.24,-h*.06)),P('#c79a5c',.85));cv.drawPath(EL(-w*.20,h*.28,w*.07,abs(h)*.2,-6),P('#ffffff'));cv.restore();cv.restore()
def shoxq(cv,a,b,w,e=0):
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.hypot(*d);n=np.array([-d[1],d[0]])/L;m=a+d*.55+n*e
    p=B([tuple(a+n*w)+(1,),tuple(m+n*w*.62),tuple(b)+(1,),tuple(m-n*w*.42),tuple(a-n*w)+(1,)],.6)
    def ich():
        for k in(.12,.27,.41):c=a+d*k+n*e*k*1.5;ch_(cv,[tuple(c+n*w*(1-k)),tuple(c-d/L*13),tuple(c-n*w*(.35-k*.3))],8,'#a8854c')
    cel(cv,p,'#ecdcae',20,(n[0]*0+18,14),ich)
def quloq(cv,sg,x,y,k=1.,r=0):   # yirtiq quloq
    cv.save();cv.translate(x,y);cv.rotate(r);cv.scale(sg*k,k);p=B([(-30,-40),(120,-128),(236,-150,1),(196,-74,1),(244,-52,1),(186,-6),(196,40,1),(90,74),(-30,80)],.45)
    cel(cv,p,TERI,22,(20,24),lambda:cv.drawPath(B([(10,-10),(110,-74),(184,-104,1),(140,-30),(60,40)],.5),P('#7a4a58',.75)));cv.restore()
def panja(cv,L,w=66,c=TERI,cl=(26,40)):   # barmoqlar: har biri [nuqtalar], uchida kichik suyak tirnoq
    for pts in L:cv.drawPath(B(pts,.6,False),P(INK,w=w+42))
    for pts in L:
        q=B(pts,.6,False);cv.drawPath(q,P(INK,w=w+42));a,b=np.array(pts[-2],float),np.array(pts[-1],float);d=(b-a)/np.hypot(*(b-a));n=np.array([-d[1],d[0]])
        t=b+d*w*.30;k=B([tuple(t+n*cl[0])+(1,),tuple(t+d*cl[1]*.7+n*cl[0]*.7),tuple(t+d*cl[1]*1.7)+(1,),tuple(t+d*cl[1]*.7-n*cl[0]*.6),tuple(t-n*cl[0])+(1,)],.4);cv.drawPath(k,P(INK,w=24))
        cv.drawPath(q,P(soy(c),w=w));cv.save();cv.translate(-w*.09,-w*.10);cv.drawPath(q,P(c,w=w*.80));cv.translate(-w*.17,-w*.19);cv.drawPath(q,P(yop(c,.55),w=w*.15));cv.restore()
        cv.drawPath(k,P(SUYAK));cv.save();cv.clipPath(k,True);cv.drawPath(tesk(siljit(k,-9,-6)),P('#c79a5c',.9));cv.restore()
        for u in(.42,.58):
            m=np.array(pts[-2],float)*(1-u)+np.array(pts[-1],float)*u;ch_(cv,[tuple(m+n*w*.26),tuple(m+d*7),tuple(m-n*w*.20)],7,INK,.85)
def quy(cv,x,y,r,w=12):   # o'yindagi oltin quyosh
    for a in range(0,360,45):q=math.radians(a);u=np.array([math.cos(q),math.sin(q)]);o=np.array([x,y]);ch_(cv,[tuple(o+u*r*1.38),tuple(o+u*r*2.05)],r*.40+2*w)
    for a in range(0,360,45):q=math.radians(a);u=np.array([math.cos(q),math.sin(q)]);o=np.array([x,y]);ch_(cv,[tuple(o+u*r*1.38),tuple(o+u*r*2.05)],r*.40,OLTIN);o=o-r*.06;ch_(cv,[tuple(o+u*r*1.40),tuple(o+u*r*1.98)],r*.10,'#fff0b0')
    cel(cv,EL(x,y,r),OLTIN,w,(r*.2,r*.22),rim=(r*.09,r*.10))
def qalqon_(cv,W,H,kes=None):   # baland qalqon, markazi 0,0
    q=B([(-W,-H*.86,1),(-W*.5,-H*.95),(0,-H),(W*.5,-H*.95),(W,-H*.86,1),(W*1.06,H*.2),(W*.8,H*.66),(0,H,1),(-W*.8,H*.66),(-W*1.06,H*.2)],.55);p=skia.Op(q,kes,skia.kDifference_PathOp) if kes else q
    def ich():
        s=skia.Path(q);m=skia.Matrix();m.setScale(.80,.835);s.transform(m);cv.drawPath(s,P(INK,w=22));cv.drawPath(s,P(sh=lin((-W,-H),(W*.5,H),['#3f7cc8',KOK,'#1a3468'])));cv.save();cv.clipPath(s,True);cv.drawPath(tesk(siljit(s,18,20)),P('#122450',.85));cv.save();cv.rotate(22);cv.drawRect(skia.Rect(-W*.2,-H*2,W*.12,H*2),P('#ffffff',.17));cv.drawRect(skia.Rect(W*.2,-H*2,W*.28,H*2),P('#ffffff',.17));cv.restore();cv.restore()
        for a,b in((-.9,-.72),(.9,-.72),(.94,0),(-.94,0),(.72,.62),(-.72,.62),(0,.90),(0,-.92)):cv.drawPath(EL(a*W,b*H,W*.045),P(INK,w=8));cv.drawPath(EL(a*W,b*H,W*.045),P('#fff0b0'))
        quy(cv,0,H*.02,W*.27)
    cel(cv,p,OLTIN,24,(18,20),ich,rim=(10,11));return p
def parcha(cv,L,c=OLTIN):
    for x,y,s,r in L:cv.save();cv.translate(x,y);cv.rotate(r);k=B([(-s,-s*.6,1),(s*.7,-s,1),(s,s*.7,1),(-s*.4,s,1)],0);cv.drawPath(k,P(INK,w=20));cv.drawPath(k,P(c));cv.drawPath(B([(-s,-s*.6,1),(s*.7,-s,1),(-s*.4,s*.1,1)],0),P(yop(c,.6)));cv.restore()
def bosh_(cv,w,h,op,cx,ichida=None,og_x=0):    # boshning o'zi (markaz 0,0); op: og'iz ochilishi. qaytaradi: og'iz yo'li
    e=op-h*.45
    F=B([(-w*.42,-h),(0,-h*.92),(w*.46,-h*1.02),(w*.86,-h*.7),(w*.98,-h*.1),(w*1.10,h*.42),(w*.92,h*.88+e*.8),(w*.34,h*1.10+e),(-w*.34,h*1.10+e),(-w*.92,h*.88+e*.8),(-w*1.10,h*.42),(-w*.98,-h*.1),(-w*.84,-h*.7)],.95)
    def ich():
        cv.drawPath(B([(-w*1.3,h*.62+e*.55),(-w*.4,h*1.02+e*.95),(w*.4,h*1.0+e*.95),(w*1.3,h*.5+e*.5),(w*1.3,h*2+e),(-w*1.3,h*2+e)],.6),P(soy(TERI,.3),.7))
        cv.drawPath(EL(-w*.30,-h*.86,w*.34,h*.055,-3),P('#ffffff',.5));cv.drawPath(EL(w*.10,-h*.84,w*.035,h*.035),P('#ffffff',.5))
        sugal(cv,[(-w*.78,-h*.40,30),(-w*.62,-h*.66,17),(w*.80,-h*.20,26),(w*.66,-h*.74,32),(w*.96,h*.22,17),(-w*.95,h*.12,20),(w*.40,-h*.86,15)])
    cel(cv,F,TERI,26,(34,36),ich,rim=(13,14))
    y=h*.40;W=w*.86;m=cx*.6+og_x;M=B([(m-W,y-h*.16,1),(m-W*.5,y+h*.03),(m,y+h*.07),(m+W*.5,y+h*.02),(m+W,y-h*.18,1),(m+W*.84,y+op*.72),(m+W*.3,y+op*1.05),(m-W*.3,y+op*1.05),(m-W*.84,y+op*.74)],.6)
    cv.drawPath(M,P(INK,w=44));cv.drawPath(M,P(QON));cv.save();cv.clipPath(M,True);cv.drawPath(EL(m,y+op*.50,W*.60,op*.40),P('#3a0814'))
    t=B([(m-W*.60,y+op*1.2),(m-W*.52,y+op*.78),(m-W*.14,y+op*.64),(m,y+op*.72),(m+W*.16,y+op*.63),(m+W*.54,y+op*.80),(m+W*.6,y+op*1.2)],.6);cel(cv,t,'#d0566e',14,(14,20),lambda:ch_(cv,[(m,y+op*.74),(m+6,y+op*1.1)],10,'#8a2c46'));cv.drawPath(EL(m-W*.32,y+op*.76,W*.09,op*.025,-10),P('#ffffff',.85))
    cv.drawPath(tesk(siljit(M,0,h*.16)),P('#2a0610',.55));cv.restore()
    return M,m,y,W
def yuqori(cv,m,y,W,h,L):
    for k,l,ww in L:tishl(cv,m+k*W,y+h*(.05-.20*max(0,abs(k)-.45)),ww,l,-k*7)
def pastki(cv,m,y,W,op,L):
    for k,l,ww in L:tishl(cv,m+k*W,y+op*(1.05-.30*abs(k)**2.2),ww,-l,k*10,e=6)
def burun(cv,x,y,s):
    for sg,r in((-1,24),(1,-20)):cv.save();cv.translate(x+sg*s,y);cv.rotate(r);cv.drawPath(EL(0,0,s*.26,s*.62),P(INK));cv.restore();cv.drawPath(EL(x+sg*s-6,y-s*.85,s*.34,s*.12,r),P(yop(TERI,.5)))
def solak(cv,x,y,l,w=13):
    p=B([(x-w*.8,y),(x+w*.8,y),(x+w*.55,y+l*.55),(x+w*1.35,y+l*.86),(x,y+l+w),(x-w*1.35,y+l*.86),(x-w*.55,y+l*.55)],.75);cv.drawPath(p,P(INK,w=14));cv.drawPath(p,P('#b8f27a'));cv.drawPath(EL(x-w*.4,y+l*.86,w*.28,w*.5),P('#ffffff'))
def yelka(cv,sg,x,y,k=1.):   # kiyim yelkasi: temir plastinka va tikan
    cv.save();cv.translate(x,y);cv.scale(sg*k,k);cel(cv,B([(-160,20),(-60,-90),(90,-110),(260,-40),(330,200),(-160,240)],.5),'#6a4048',24)
    cel(cv,B([(60,-120,1),(96,-262,1),(150,-116,1)],0),'#c4c9d4',18,(14,8));cel(cv,B([(-40,-70),(60,-136),(190,-120),(268,-30),(240,40),(120,-10),(0,6)],.6),TEMIR,20,(14,18))
    for a,b in((30,-70),(200,-50)):cel(cv,EL(a,b,15),'#c9743a',9,(4,5),rim=(3,3))
    cv.restore()
def oxir(cv,c,a=.55):
    a*=.6;cv.drawRect(skia.Rect(0,0,N,N),P(sh=rad(500,470,790,[(c,0),(c,0),(c,a)],[0,.66,1])))
# ==================================================== 1: qalqonni g'ajiyotgan jirkanch
def q1(cv):
    nurlar(cv,470,360,'#3a78e0','#5a3fd0','#a8ecff',11,.2)
    yelka(cv,-1,130,900,1.05)
    cv.save();cv.translate(455,395);cv.rotate(-9);w,h=405,262
    quloq(cv,1,w*.90,-20,1.02,4);quloq(cv,-1,-w*.88,10,.9,-6)
    shoxq(cv,(-190,-225),(-262,-400),56,-26);shoxq(cv,(20,-225),(52,-452),60,18);shoxq(cv,(226,-222),(352,-392),58,30)
    op=330;M,m,y,W=bosh_(cv,w,h,op,60);pastki(cv,m,y,W,op,[(-.66,92,74),(-.30,70,62),(.05,86,70)])
    koz(cv,-128,-62,98,.16,.10,-1,.24,((-266,-176),(-14,-92),-8));koz(cv,190,-72,112,.10,.12,1,.22,((350,-196),(66,-98),8));koz(cv,38,-176,50,.10,.12,0,0)
    burun(cv,46,42,30)
    yuqori(cv,m,y,W,h,[(-.84,64,60),(-.60,112,76),(-.36,62,58),(-.13,90,70)])
    cv.restore()
    cv.save();cv.translate(724,742);cv.rotate(15)
    T=B([(-400,-420,1),(20,-420,1),(-2,-232,1),(-46,-262,1),(-60,-190,1),(-112,-206,1),(-112,-130,1),(-168,-128,1),(-150,-62,1),(-206,-40,1),(-178,14,1),(-400,40,1)],0)
    qalqon_(cv,222,300,T);[ch_(cv,q,11) for q in([(-112,-130),(-60,-92),(-66,-40)],[(-46,-262),(-10,-190),(30,-176)])];cv.restore()
    cv.save();cv.translate(455,395);cv.rotate(-9);yuqori(cv,m,y,W,h,[(.12,74,62),(.36,104,76)]);cv.restore()
    parcha(cv,[(560,560,20,20),(486,610,14,60),(612,498,12,10),(516,690,17,130)]);solak(cv,236,742,120,16)
    panja(cv,[[(1120,640),(1010,560),(905,590),(862,650)],[(1130,760),(1040,672),(935,694),(890,752)],[(1130,860),(1054,784),(962,802),(918,854)]],66)
    panja(cv,[[(330,1130),(400,960),(500,888),(584,892)],[(430,1150),(486,1020),(580,960),(660,968)],[(540,1160),(590,1070),(668,1030),(734,1040)]],64)
    oxir(cv,'#1a0a50')
# ==================================================== 2: nayza uchi ko'zining oldida to'xtagan lahza
def nayza_(cv,L=900):   # uchi 0,0 da, dastasi -x tomonga; oldinga kattalashadi
    s=B([(-L,-14,1),(-250,-27,1),(-250,27,1),(-L,14,1)],0);cel(cv,s,'#a8743a',20,(0,16),rim=(0,8))
    for x in range(-560,-300,44):cel(cv,B([(x-13,-33),(x+13,-33),(x+13,33),(x-13,33)],.4),'#7a3f1e',9,(0,10),rim=(0,5))
    cel(cv,B([(-262,-20,1),(-330,-84),(-440,-122,1),(-400,-70),(-452,-46,1),(-380,-10),(-448,34,1),(-376,50),(-420,104,1),(-320,74),(-262,20,1)],.5),'#d8302c',18,(8,18))
    cel(cv,B([(-284,-40),(-232,-44),(-222,0),(-232,44),(-284,40)],.5),OLTIN,18,(6,14))
    t=B([(0,0,1),(-120,-62),(-196,-92,1),(-240,-34,1),(-240,34,1),(-196,92,1),(-120,62)],.4)
    def ich():cv.drawPath(B([(0,0,1),(-240,0,1),(-240,100,1),(-196,92,1),(-120,62)],.3),P('#7f8ea6'));ch_(cv,[(-232,0),(-22,0)],8);ch_(cv,[(-180,-58),(-70,-26)],12,'#ffffff')
    cel(cv,t,'#dfe8f2',22,(0,0),ich,rim=(6,12))
def q2(cv):
    cv.drawRect(skia.Rect(0,0,N,N),P(TERI))
    cv.drawPath(B([(-40,700),(200,860),(520,930),(840,860),(1080,640),(1080,1080),(-40,1080)],.6),P(soy(TERI,.3),.75));cv.drawPath(B([(-40,-40),(1080,-40),(1080,120),(700,60),(300,90),(-40,250)],.6),P(yop(TERI,.35),.9))
    sugal(cv,[(96,330,44),(150,470,24),(930,840,50),(800,950,28),(980,650,22),(330,950,34)])
    koz(cv,132,128,84,.36,.42,0,.0)
    # katta ko'z
    koz(cv,612,508,338,-.30,.12,0,0,None,TERI,.085)
    cv.save();e=EL(612,508,336,306);cv.clipPath(e,True)
    for pts in([(930,420),(850,440),(800,424)],[(940,520),(870,520),(824,548),(792,540)],[(900,650),(836,622),(800,634)],[(700,800),(690,744),(712,706)],[(836,300),(790,336),(772,378)]):ch_(cv,pts,9,'#d8321c',.9)
    cv.restore()
    # qovoq hayratdan ko'tarilgan, qosh
    L=B([(222,392,1),(330,250),(470,176),(640,150),(810,190),(930,290),(1000,430,1),(1010,300),(940,170),(800,70),(630,34),(450,64),(300,160),(214,300)],.5);cel(cv,L,TERI,20,(0,20),rim=(0,16))
    q=B([(300,214),(420,96),(600,20),(800,-30),(1010,-70,1),(1060,60,1),(860,72),(660,104),(480,160),(350,262)],.5);cv.drawPath(q,P(INK));ch_(cv,[(420,140),(600,66),(800,24)],14,'#4a3a4e',.9)
    ch_(cv,[(352,808),(560,896),(780,872)],20);ch_(cv,[(430,884),(570,940),(710,934)],13,INK,.7)
    for a,b,c_ in((-70,250,16),(74,300,16),(-150,150,11),(146,190,11)):
        cv.save();cv.translate(466,600);cv.rotate(-38);ch_(cv,[(-b-330,a),(-b,a)],c_,'#ffffff',.95);cv.restore()
    cv.save();cv.translate(486,584);cv.rotate(-38);cv.scale(.86,.86);nayza_(cv,1000);cv.restore()
    for x,y,r in((932,210,30),(970,300,20)):p=B([(x,y-r*1.7,1),(x+r,y+r*.2),(x,y+r),(x-r,y+r*.2)],.6);cv.drawPath(p,P(INK,w=20));cv.drawPath(p,P('#bfeaff'));cv.drawPath(EL(x-r*.35,y+r*.1,r*.18,r*.34),P('#ffffff'))
    oxir(cv,'#16300c',.5)
# ==================================================== 3: qalqon ustidan mo'ralayotgan jirkanch
def q3(cv):
    nurlar(cv,512,330,'#ff9a2e','#f0682a','#fff0a8',12,.13)
    cv.save();cv.translate(512,412);cv.rotate(-4);w,h=372,270
    quloq(cv,1,w*.88,-10,1.0,2);quloq(cv,-1,-w*.88,-10,1.0,-2)
    shoxq(cv,(-176,-225),(-252,-384),54,-24);shoxq(cv,(14,-222),(26,-420),58,10);shoxq(cv,(198,-225),(290,-380),54,24)
    F=B([(-w*.42,-h),(0,-h*.92),(w*.46,-h*1.02),(w*.86,-h*.7),(w*.98,-h*.1),(w*1.10,h*.42),(w*1.1,h*1.2),(-w*1.1,h*1.2),(-w*1.10,h*.42),(-w*.98,-h*.1),(-w*.84,-h*.7)],.95)
    def ich():cv.drawPath(EL(-w*.30,-h*.85,w*.34,h*.055,-3),P('#ffffff',.5));cv.drawPath(EL(w*.10,-h*.83,w*.035,h*.035),P('#ffffff',.5));sugal(cv,[(-w*.80,-h*.44,26),(-w*.64,-h*.68,15),(w*.84,-h*.20,22),(w*.68,-h*.72,28),(-w*.92,h*.06,18)])
    cel(cv,F,TERI,26,(32,34),ich,rim=(13,14))
    koz(cv,-132,-28,104,.12,.20,-1,.26,((-268,-168),(-22,-62),-8));koz(cv,146,-32,104,-.10,.20,1,.26,((284,-172),(38,-66),8));koz(cv,6,-160,50,0,.24,0,0)
    burun(cv,6,84,28);cv.restore()
    # qalqon pastdan
    cv.save();cv.translate(512,1052);cv.rotate(3)
    q=B([(-470,-396,1),(-240,-446),(0,-466),(240,-446),(470,-396,1),(520,200),(0,520),(-520,200)],.55)
    def iq():
        s=B([(-372,-306,1),(-190,-346),(0,-360),(190,-346),(372,-306,1),(420,200),(0,420),(-420,200)],.55);cv.drawPath(s,P(INK,w=26));cv.drawPath(s,P(sh=lin((-300,-400),(200,200),['#4488d8',KOK,'#1a3468'])));cv.save();cv.clipPath(s,True);cv.drawPath(tesk(siljit(s,22,24)),P('#122450',.85));cv.save();cv.rotate(22);cv.drawRect(skia.Rect(-250,-800,-130,800),P('#ffffff',.17));cv.drawRect(skia.Rect(-100,-800,-66,800),P('#ffffff',.17));cv.restore();cv.restore()
        for x,y in((-425,-352),(425,-352),(-444,-150),(444,-150),(-150,-408),(150,-408)):cv.drawPath(EL(x,y,17),P(INK,w=12));cv.drawPath(EL(x,y,17),P('#fff0b0'))
        quy(cv,0,-150,92,15)
        for g in([(-306,-300),(-318,-250),(-290,-214),(-304,-150)],[(-200,-300),(-190,-250),(-212,-214)],[(296,-300),(310,-240),(284,-204),(298,-150)]):ch_(cv,g,17);ch_(cv,[(a+11,b+3) for a,b in g],5,'#fff0b0',.8)
    cel(cv,q,OLTIN,28,(0,0),iq,rim=(0,20));cv.restore()
    panja(cv,[[(20,640),(70,560),(104,600),(104,690)],[(150,640),(186,548),(214,592),(212,694)],[(262,650),(298,556),(322,598),(318,684)]],74,cl=(28,40))
    panja(cv,[[(762,650),(726,556),(702,598),(708,684)],[(874,640),(838,548),(810,592),(814,694)],[(1004,640),(954,560),(920,600),(922,690)]],74,cl=(28,40))
    oxir(cv,'#7a1408',.5)
# ==================================================== 4: ulkan panja sarkardaning dubulg'asini changallagan
def q4(cv):
    nurlar(cv,512,520,'#8a4fd0','#5e2fa4','#ffd0f0',12,.1)
    cv.save();cv.translate(512,560);cv.rotate(5);cv.translate(-512,-560)
    ch(cv,470,1800,2.22,'sarkarda',dict(al=(-150,40),ar=(160,60),lean=0,mouth='GRIT',turn=.35,gx=.2,gy=-.6),yell=False,shw_=False);cv.restore()
    # kaft va barmoqlar tepadan
    panja(cv,[[(330,20),(168,84),(112,230),(168,362)],[(700,20),(862,92),(908,236),(846,368)]],112,cl=(42,60))
    panja(cv,[[(430,20),(366,110),(330,262),(372,392)],[(600,20),(664,116),(690,262),(640,396)]],118,cl=(44,62))
    k=B([(190,-80,1),(214,30),(330,112),(430,120),(515,150),(610,118),(710,104),(826,20),(850,-80,1)],.5);cv.drawPath(k,P(TERI));cv.save();cv.clipPath(k,True);cv.drawPath(tesk(siljit(k,-6,-26)),P(soy(TERI,.4),.75));cv.restore()
    for q in([(214,20),(330,110),(400,96)],[(436,92),(515,150),(596,92)],[(640,96),(716,102),(826,16)]):ch_(cv,q,22)
    sugal(cv,[(330,36,20),(620,40,26),(728,34,15)])
    for x,y,r in((92,600,28),(128,690,18)):p=B([(x,y-r*1.7,1),(x+r,y+r*.2),(x,y+r),(x-r,y+r*.2)],.5);cv.drawPath(p,P(INK,w=20));cv.drawPath(p,P('#bfeaff'));cv.drawPath(EL(x-r*.35,y+r*.1,r*.18,r*.34),P('#ffffff'))
    oxir(cv,'#1a0640',.6)
if __name__=='__main__':
    for n in(sys.argv[2:] or list('1234')):
        sf=skia.Surface(N,N);globals()['q'+n](sf.getCanvas());sf.makeImageSnapshot().save(f'{sys.argv[1]}/q{n}.png',skia.kPNG)
