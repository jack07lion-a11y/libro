"""Borono kirish multfilmi, storibord. python3 board.py [raqamlar] -> kadr/NN.jpg, varaq_1..3.jpg"""
from sets import *
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__));OUT=HERE+'/kadr';os.makedirs(OUT,exist_ok=True)
S=[]
def shot(t,note,cam=(960,540,1.)):
    def d(fn):S.append((t,note,cam,fn));return fn
    return d
def text(cv,t,x,y,sz,c='#fff3d0'):label(cv,t,sz,x,y,c,sz*.2)
@shot("Xayoliy dunyo","KENG: fazodan dunyo. Kamera Borono qit'asiga sekin yaqinlashadi.")
def p(cv):
    grad(cv,['#0b1030','#1c2458','#3b2a66']);stars(cv,260,1100);glow(cv,960,560,520,'#5ab4ff',.45);cx,cy,r=960,560,470;Gl=blob(ell(cx,cy,r,r,n=30))
    cv.drawPath(Gl,fillp('#ffffff',shader=lin2((600,200),(1300,980),['#59c0dc','#2b7fb4','#16336b'])));cv.save();cv.clipPath(Gl,True)
    g=np.random.default_rng(4)
    for i in range(70):x,y=g.uniform(480,1440),g.uniform(90,1030);rough(cv,[(x,y),(x+20,y-9),(x+40,y),(x+60,y-6)],5,'#a8e4f0',i,True,.55)
    B=[(560,420),(640,270),(790,230),(900,170),(1010,240),(1040,350),(980,440),(1010,560),(930,690),(800,770),(690,730),(660,620),(560,560)]
    cv.save();cv.translate(10,18);cv.drawPath(blob(B,.8),fillp('#123a66',.6));cv.restore();O(cv,blob(B,.8),'#ffffff',11,lin2((560,200),(1000,760),['#c6dc72','#7fb04e','#4b8446']))
    for x,y,s in((640,440,.24),(720,650,.26),(930,480,.24),(840,690,.22),(620,530,.2)):tree(cv,x,y,s,'#4f8f45',int(x))
    for x,y,k in((790,360,1),(850,330,1.25),(910,372,1)):O(cv,poly([(x-44*k,y+30),(x,y-54*k),(x+44*k,y+30)]),'#8f8a9c',8);cv.drawPath(poly([(x-15*k,y-26*k),(x,y-54*k),(x+15*k,y-26*k)]),fillp('#ffffff'))
    cv.save();cv.translate(810,560);cv.scale(.17,.17);adlan(cv,0,0,1);cv.restore()
    E=[(1200,250),(1290,190),(1440,240),(1460,560),(1430,800),(1330,820),(1240,740),(1260,600),(1190,500),(1230,390)];O(cv,blob(E,.8),'#ffffff',11,lin2((1200,200),(1400,800),['#d8b872','#a8844e','#6b5040']))
    for x,y in((1300,350),(1330,520),(1310,690)):O(cv,poly([(x-34,y+24),(x,y-40),(x+34,y+24)]),'#8a6a4a',7)
    O(cv,blob([(1010,880),(1090,850),(1170,880),(1140,950),(1040,950)],.8),'#8fb556',9)
    for x,y,s in((700,190,.7),(1150,640,.6),(1060,150,.5),(620,830,.7)):cloud(cv,x,y,s,'#ffffff','#bfdcec',.92)
    cv.drawPath(blob(ell(1330,760,560,560)),fillp('#0a1030',.32,120));cv.restore();cv.drawPath(Gl,strokep(14))
    text(cv,'BORONO',800,470,84);text(cv,'ADLAN',812,622,42,'#ffd66b');text(cv,'TETIS',1115,560,58,'#d6f4ff')
@shot("Adlan: adolat shahri","KENG: tong. Qushlar uchadi, darvoza ochiladi, odamlar dalaga chiqadi.")
def p(cv):
    grad(cv,['#4f9fd0','#a8d4d8','#ffe2a0','#ffc27a'],0,760);glow(cv,960,380,420,'#fff0b0',.8);cv.drawPath(blob(ell(960,350,96,96,n=20)),fillp('#fff8da'))
    for x,y,s in((260,170,1.1),(1640,140,1.3),(1250,90,.6),(620,110,.7)):cloud(cv,x,y,s,'#fffaf0','#f3c79a')
    hills(cv,520,60,'#a9b4d0','#8a96b8',5,6,150);hills(cv,610,34,'#a8c47e','#7aa65c',9,7);adlan(cv,960,690,.98);hills(cv,790,14,'#93bb58','#5f9447',12,9)
    Rv=blob([(900,770),(1010,770),(1040,850),(1180,940),(1500,1120),(700,1120),(820,940),(890,850)],.7);O(cv,Rv,'#ffffff',10,lin2((0,770),(0,1080),['#f3d9a0','#c99a5c']))
    for i in range(4):
        for a in(-1,1):rough(cv,[(960+a*(230+i*110),800),(960+a*(420+i*230),1090)],10,'#c9a23a',i*2+a+4,a=.8)
    grass(cv,810,1070,'#3f7238',60,4)
    for x,y,s in((120,960,1.25),(400,860,.7),(1560,870,.75),(1810,980,1.35)):tree(cv,x,y,s,'#6aa04a',int(x))
    for x,y,s in((520,300,1),(600,250,.8),(1330,280,1),(1420,330,.7),(700,330,.6)):bird(cv,x,y,s)
    A(cv,'dehqon',760,1000,.30,ar=(120,-60),hR='open',mouth='SMILE',eyes='happy');A(cv,'ona',1080,980,.30,mouth='SMILE',eyes='happy');A(cv,'bola',1160,1000,.32,al=(-90,-60),ar=(90,-60),hl='open',hR='open',mouth='A',eyes='happy')
def street(cv):
    grad(cv,['#6ab4d8','#cfe4cc','#ffe0a0'],0,700);cloud(cv,420,130,1.0,'#fffaf0','#f3c79a');cloud(cv,1500,110,.8,'#fffaf0','#f3c79a')
    for a in((110,260,430,'#f0d8ae','#2c9a98'),(1810,280,450,'#e8c79a','#c8553d'),(400,200,300,'#f7e8c6','#c8553d'),(1530,220,320,'#f3e0b8','#2c9a98'),(690,170,240,'#ecd0a0',None),(1240,170,250,'#ecd0a0',GOLD)):house(cv,a[0],700,a[1],a[2],a[3],a[0],a[4],.15)
    adlan(cv,960,690,.36);ground(cv,700,'#e6c287','#a87a48',7)
def stall(cv,x,y,s=1.):
    cv.save();cv.translate(x,y);cv.scale(s,s)
    for a in(-250,250):stick(cv,(a,0),(a,-520),20,'#7a4a24')
    O(cv,R(-280,-190,560,190),'#ffffff',11,lin2((0,-190),(0,0),['#c08a4a','#7a4a24']));[rough(cv,[(k,-180),(k,-6)],6,INK2,k+400) for k in(-140,0,140)]
    for i in range(6):O(cv,poly([(-300+i*100,-590),(-200+i*100,-590),(-200+i*100,-480),(-250+i*100,-446),(-300+i*100,-480)]),['#c4473a','#fbf0d6'][i%2],10)
    for i in range(3):
        c=['#e2702f','#c4333a','#8fb23a'][i];bx=-186+i*186;O(cv,poly([(bx-80,-250),(bx+80,-250),(bx+66,-186),(bx-66,-186)]),'#a8702f',9)
        for a,b in((-48,-262),(0,-266),(48,-262),(-24,-298),(26,-298),(0,-330)):O(cv,blob(ell(bx+a,b,27,26)),c,8);cv.drawPath(blob(ell(bx+a-8,b-9,7,5)),fillp('#ffffff',.7))
    cv.restore()
@shot("Tinch hayot","O'RTA: bozor. Dehqon bolaga olma beradi, ona kuladi, bobo duo qiladi.")
def p(cv):
    street(cv);stall(cv,330,930,.95);A(cv,'dehqon',740,965,.80,ar=(190,-20),hR='flat',fr=2,al=(-70,140),mouth='GRIN',eyes='happy',turn=.5)
    O(cv,blob(ell(1012,672,31,30)),'#c4333a',9);rough(cv,[(1012,646),(1020,628)],8,INK2,1);A(cv,'bola',1185,1000,.86,al=(-90,-90),hl='open',ar=(80,-120),hR='open',mouth='A',eyes='wide',turn=-.4,gx=-.8,gy=-.2,bl=(.9,0),br=(.9,0));A(cv,'ona',1450,965,.84,al=(-20,70),hl='flat',fl=2,ar=(60,140),mouth='SMILE',eyes='happy',turn=-.4,hr=-5)
    A(cv,'bobo2',1740,985,.86,al=(-110,30),hl='open',ar=(50,120),mouth='SMILE',eyes='happy',turn=-.4,hr=-4)
@shot("Adolat bilan hukm","O'RTA: hukmdor ikki dehqonni yarashtiradi. Saroy eshigi hammaga ochiq.",(960,560,1.04))
def p(cv):
    grad(cv,['#e8c48a','#c08a54','#7a4a2c'],0,900)
    for x in(230,620,1300,1690):
        O(cv,R(x-46,120,92,700),'#ffffff',11,lin2((x-46,0),(x+46,0),['#fbeccb','#e0bd8a','#a87a52']));[O(cv,R(x-68,y,136,42),GOLD,9) for y in(100,790)]
    for a,b in((276,574),(1346,1644)):
        q=poly([(a+20,800),(a+20,360),((a+b)/2,220),(b-20,360),(b-20,800)]);cv.drawPath(q,fillp('#ffffff',shader=lin2((0,220),(0,800),['#6ab4d8','#ffe2a0'])));cv.save();cv.clipPath(q,True);cloud(cv,(a+b)/2,430,.5,'#ffffff','#f3c79a');hills(cv,690,22,'#a8c47e','#5f9447',a,6);cv.restore();cv.drawPath(q,strokep(12))
    O(cv,poly([(700,96),(1220,96),(1220,600),(960,700),(700,600)]),'#ffffff',12,lin2((0,96),(0,700),['#2f66a0','#1c3a68']))
    for a in range(0,360,30):r=math.radians(a);cv.drawPath(poly([(960+math.cos(r-.11)*96,300+math.sin(r-.11)*96),(960+math.cos(r)*160,300+math.sin(r)*160),(960+math.cos(r+.11)*96,300+math.sin(r+.11)*96)]),fillp(GOLD))
    O(cv,blob(ell(960,300,76,76,n=20)),GOLD,10);ground(cv,830,'#a8683c','#5a2f1c',9,False)
    O(cv,poly([(720,850),(1200,850),(1420,1100),(500,1100)]),'#a8323a',11);rough(cv,[(752,866),(1168,866),(1360,1090)],9,GOLD,3);rough(cv,[(752,866),(560,1090)],9,GOLD,4)
    A(cv,'podsho',960,930,1.0,al=(-190,-10),hl='flat',ar=(190,-10),hR='flat',mouth='SMILE',eyes='happy');A(cv,'dehqon',480,1010,.95,al=(-50,140),ar=(120,60),hR='open',fr=2,mouth='SMILE',turn=.7,gx=.8,gy=-.3,bl=(.5,-.5),br=(.5,-.5));A(cv,'bobo2',1450,1010,1.0,al=(10,60),hl='flat',fl=2,ar=(50,130),mouth='SMILE',eyes='shut',turn=-.7,hr=6)
@shot("Osmondan balo","PASTDAN: narigi qit'a, tun. Qabila osmonga qotib qoladi, yuzida olov shu'lasi.")
def p(cv):
    grad(cv,['#0a0f2c','#2a2358','#7a3a5a','#d8683e'],0,860);stars(cv,170,480);hills(cv,740,70,'#3a2a48','#1f1830',7,8,160,True)
    for x,y,s,r in((330,190,.34,24),(620,110,.22,24),(1560,150,.42,20),(1780,370,.26,22),(150,430,.2,26)):ufo(cv,x,y,s,r,1)
    glow(cv,1030,400,430,'#ff9a4a',.6);ufo(cv,1010,430,.92,22,1.15);ground(cv,850,'#4a3340','#1c1424',8)
    for x in(150,1770):
        O(cv,poly([(x-150,880),(x,560),(x+150,880)]),'#ffffff',12,lin2((x+150,0),(x-150,0),['#c98a52','#7a4a34','#3f2630']) );O(cv,poly([(x-34,880),(x,740),(x+34,880)]),'#2a1826',9);[rough(cv,[(x+k*8,566),(x+k*30,510)],10,INK2,x+k) for k in(-1,1)]
    L_=('#ff9a4a',1,.42);A(cv,'qabila',560,1050,.86,al=(-60,140),ar=(120,-120),hR='open',mouth='GASP',eyes='wide',turn=.5,gx=.6,gy=-.9,pitch=-.6,bl=(1,-.6),br=(1,-.6),light=L_,dark=.18)
    A(cv,'bola',800,1060,.0001) if 0 else None;A(cv,'qiz2',360,1060,.84,al=(20,20),ar=(-10,20),hl='flat',hR='flat',fl=2,fr=2,mouth='O',eyes='wide',turn=.4,gx=.7,gy=-.9,pitch=-.6,bl=(.9,-1),br=(.9,-1),light=L_,dark=.18)
    A(cv,'qabila',1480,1060,.8,al=(-130,-90),hl='point',ar=(60,130),mouth='A',eyes='wide',turn=-.5,gx=-.7,gy=-.9,pitch=-.6,bl=(1,-.4),br=(1,-.4),light=('#ff9a4a',-1,.42),dark=.18)
@shot("Qo'nish","KENG: chang ichida ona kema. Eshik tushadi, yashil nurda ko'zlar yonadi.")
def p(cv):
    grad(cv,['#241a38','#6b3548','#e07a42','#ffc06a'],0,820);glow(cv,960,700,560,'#ffb060',.55);hills(cv,640,80,'#5a3a50','#3a2438',17,8,140,True)
    ufo(cv,250,520,.5,-4,legs=True);ufo(cv,1660,500,.56,5,legs=True);ufo(cv,1380,420,.24);ufo(cv,560,390,.2);ufo(cv,1000,470,1.5,0,legs=True)
    ground(cv,800,'#5a3a40','#241722',21)
    q=poly([(880,560),(1120,560),(1290,1010),(710,1010)]);cv.drawPath(q,fillp('#ffffff',.92,0,None,lin2((0,560),(0,1010),['#e8ffb0','#7fe05a','#3a6a3a'])));cv.drawPath(q,strokep(12));glow(cv,1000,640,330,'#9dff6a',.6)
    for x,s,f in((640,.66,'jir'),(1360,.64,'jir2')):A(cv,f,x,985,s,dark=.45,mouth='GRIN',al=(-90,110),ar=(90,110))
    A(cv,'jbosh',1000,960,.62,al=(-150,90),ar=(150,90),dark=.3,mouth='GRIN')
    for x,y,s in((140,900,1.3),(480,960,1.1),(1480,960,1.2),(1800,890,1.4)):cloud(cv,x,y,s,'#c98a6a','#7a4a4a',.55)
@shot("Jirkanchlar","YIRIK: yuzi birinchi marta ko'rinadi. So'lak tomadi, uchinchi ko'z ochiladi.")
def p(cv):
    grad(cv,['#1c1428','#5a2838','#a8452f'],0,1000);glow(cv,960,460,560,'#ff7a3a',.4);hills(cv,700,70,'#33203a','#1a1020',27,8,150,True);spire(cv,220,760,150,360,3);spire(cv,1720,760,160,400,4);ground(cv,860,'#33222e','#140d18',22)
    A(cv,'jir2',420,1130,1.05,al=(-90,130),ar=(130,-40),hR='open',mouth='A',turn=.4,gx=.8,light=('#ff7a3a',1,.25));A(cv,'jir',1510,1130,1.12,al=(-90,60),ar=(60,150),pl=rotp(CLUB,18),hl='grip',mouth='GRIN',turn=-.4,gx=-.8,light=('#ff7a3a',-1,.25))
    A(cv,'jbosh',965,1290,1.42,al=(-170,110),ar=(170,110),hl='open',hR='open',mouth='A',gx=0,gy=.1)
@shot("Zulm","O'RTA: qabila tosh tashiydi. Osmon qora, uzoqda yangi qasr o'sadi.")
def p(cv):
    grad(cv,['#0e0a16','#33202e','#7a3a2e'],0,760)
    for x,y,s in((180,90,2.1),(640,50,2.4),(1200,70,2.6),(1720,110,2.2)):cloud(cv,x,y,s,'#2a1f30','#140d1a')
    hills(cv,560,60,'#3a2636','#251826',31,7,150,True);spire(cv,1420,640,250,470,8);spire(cv,1180,640,150,300,9);spire(cv,1660,640,170,340,10)
    for x in range(1060,1800,52):cv.drawPath(blob(ell(x,650,9,15)),fillp('#120c18'))
    ground(cv,700,'#4a3236','#1c1218',32)
    def stone(x,y,s,sd):rockp(cv,[(x-110*s,y),(x-120*s,y-90*s),(x-50*s,y-150*s),(x+50*s,y-140*s),(x+115*s,y-80*s),(x+100*s,y)],'#a49cae','#5a5266',sd)
    rope=lambda a,b:(cv.drawPath(curve([a,((a[0]+b[0])/2,(a[1]+b[1])/2+26),b],False),strokep(20)),cv.drawPath(curve([a,((a[0]+b[0])/2,(a[1]+b[1])/2+26),b],False),strokep(10,'#c9a86a')))
    stone(230,985,1.35,1);rope((370,900),(620,850));A(cv,'qabila',640,1000,.92,al=(-40,60),ar=(20,60),hl='grip',hR='grip',fl=2,fr=2,mouth='SAD',eyes='half',turn=.6,lean=.3,hr=8,sweat=1,bl=(.5,-1),br=(.5,-1),foot=(-40,0,40,0))
    rope((680,850),(930,860));A(cv,'qiz2',960,1010,.98,al=(-40,50),ar=(10,50),hl='grip',hR='grip',fl=2,fr=2,mouth='SAD',eyes='shut',turn=.6,lean=.25,hr=10,sweat=1,bl=(.6,-1),br=(.6,-1))
    A(cv,'jir',1500,1040,1.12,al=(-150,-150),hl='grip',ar=(150,60),hR='point',mouth='A',turn=-.6,gx=-1,gy=.2)
    q=[(1225,560),(1130,400),(960,330),(800,390),(850,470),(930,440)];cv.drawPath(curve(q,False),strokep(24));cv.drawPath(curve(q,False),strokep(11,'#7a4a34'))
@shot("O'zaro urush","TEZ KESIM: ular bir-birini ham ayamaydi. Kema yonadi, ilm kul bo'ladi.")
def p(cv):
    grad(cv,['#2a1026','#8a2a2a','#f0702e','#ffc05a'],0,900);glow(cv,960,520,560,'#ffb040',.6);smoke(cv,700,330,1.3);smoke(cv,1240,300,1.5);hills(cv,720,40,'#4a2030','#2a1420',41,8,150,True)
    ufo(cv,960,600,1.45,-13,broken=True)
    for x,y,s in((640,560,.9),(860,440,1.2),(1130,430,1.0),(1330,470,.75)):flame(cv,x,y,s,int(x))
    ground(cv,850,'#5a2a2a','#1f0f18',42)
    A(cv,'jir2',520,1050,1.12,al=(-90,60),ar=(170,-150),pr=rotp(SABER,28),hR='grip',mouth='A',turn=.7,gx=1,lean=.25,light=('#ff9a3a',1,.3),foot=(-60,0,50,0));A(cv,'jir',1390,1050,1.16,al=(-160,-130),pl=rotp(CLUB,-24),hl='grip',ar=(110,40),hR='fist',mouth='A',turn=-.7,gx=-1,lean=-.25,light=('#ff9a3a',-1,.3),foot=(-50,0,60,0))
    for a in range(0,360,30):r=math.radians(a+8);rough(cv,[(957+math.cos(r)*56,330+math.sin(r)*56),(957+math.cos(r)*(120+a%60),330+math.sin(r)*(120+a%60))],13,'#ffef9a',a)
@shot("Yuz yildan keyin","KENG: millionlab jirkanch. Podshohi qoyadan dengizni ko'rsatadi.")
def p(cv):
    grad(cv,['#0c0814','#3a1a30','#9a3a2e','#e8783a'],0,640)
    for x,y,s in((250,70,2.4),(900,40,2.6),(1600,80,2.4)):cloud(cv,x,y,s,'#2a1c2e','#120a18')
    for x,w,h in((130,150,300),(330,120,220),(560,190,430),(820,130,260),(1080,170,360),(1330,130,250)):spire(cv,x,560,w,h,x)
    cv.drawPath(R(-100,545,2200,700),fillp('#ffffff',shader=lin2((0,545),(0,1080),['#3a2030','#140c16'])));g=np.random.default_rng(6)
    for row in range(11):
        y=566+row**1.55*15;r=9+row*4.4;x=-20+(row%2)*r
        while x<1960:
            u,v=x+g.uniform(-.2,.2)*r,y+g.uniform(-.3,.3)*r;c=mix(['#5a6a3a','#6b4a48','#4a5a34'][g.integers(3)],'#1a1020',max(.15,.72-row*.055))
            if g.random()<.22:cv.drawPath(poly([(u+r,v+r),(u+r*1.2,v-r*3.2)],False),strokep(max(3,r*.2)));cv.drawPath(poly([(u+r*1.2,v-r*4),(u+r*1.5,v-r*3),(u+r*.9,v-r*3)]),fillp('#8d91a3'))
            h=blob([(u-r,v+r*1.4),(u-r*1.02,v),(u-r*1.5,v-r*.7),(u-r*.8,v-r*.6),(u-r*.3,v-r*.95),(u,v-r*1.5),(u+r*.3,v-r*.95),(u+r*.8,v-r*.6),(u+r*1.5,v-r*.7),(u+r*1.02,v),(u+r,v+r*1.4)],.5);cv.drawPath(h,fillp(c));cv.drawPath(h,strokep(max(2.5,r*.15)))
            for a,b in((-.38,-.1),(.38,-.1),(0,-.48)):cv.drawPath(blob(ell(u+a*r,v+b*r,r*.19,r*.17)),fillp('#ffd93a'))
            x+=r*2.35
    rockp(cv,[(1230,1200),(1290,930),(1380,800),(1520,770),(1760,780),(1900,740),(2100,800),(2100,1200)],'#6b5566','#241826',3,13)
    A(cv,'jbosh',1610,850,.92,al=(-230,-110),hl='point',ar=(120,90),hR='grip',pr=rotp(SPEAR,8),mouth='A',turn=-.5,gx=-1,light=('#ff8a3a',-1,.25))
@shot("Kemasozlik","O'RTA: qora kemalar yasaladi. Bolg'a, olov, arqon.")
def p(cv):
    grad(cv,['#1a1430','#6a3048','#d8683e'],0,640);cloud(cv,300,100,2.0,'#33233a','#1a1224');cloud(cv,1500,80,2.2,'#33233a','#1a1224');sea(cv,560,'#6a3f5a','#241a38','#d88a6a',7,40);ship(cv,1640,610,.5);ship(cv,1300,585,.3)
    cv.drawPath(blob([(-300,760),(300,700),(900,740),(1500,720),(2300,790),(2300,1500),(-300,1500)],.6),fillp('#ffffff',shader=lin2((0,700),(0,1080),['#6b4640','#24161e'])));rough(cv,[(-300,755),(300,700),(900,738),(1500,720),(2300,785)],12,INK2,3,True)
    for i in range(8):x=470+i*130;rough(cv,[(x,800),(x-26-i*2,600),(x-6,430),(x+20,350)],34,INK2,i,True);rough(cv,[(x,800),(x-26-i*2,600),(x-6,430),(x+20,350)],20,'#9a6a3e',i,True)
    H=blob([(330,560),(400,760),(560,870),(1240,870),(1440,780),(1590,560),(1620,440),(1500,560),(1330,640),(560,650),(420,600)],.6);O(cv,H,'#ffffff',14,lin2((0,560),(0,870),['#a8703e','#6a3f28','#3a2018']))
    for k in range(4):cv.drawPath(curve([(400+k*18,650+k*58),(700,700+k*48),(1200,704+k*46),(1500-k*40,630+k*52)],False),strokep(7))
    for x in(560,860,1180):stick(cv,(x-70,1000),(x+20,850),26,'#7a4a24');stick(cv,(x+90,1000),(x+10,850),26,'#7a4a24')
    flame(cv,120,990,.95,3);A(cv,'jir',430,1060,.92,al=(-60,130),ar=(130,-140),pr=rotp(HAMMER,24),hR='grip',mouth='GRIN',turn=.6,gx=.8,light=('#ff9a3a',-1,.35));A(cv,'jir2',1130,1065,.98,al=(-140,-110),pl=rotp(HAMMER,-28),hl='grip',ar=(80,90),mouth='A',turn=-.6,gx=-.8);A(cv,'jbosh',1690,1075,.92,al=(-200,-60),hl='point',ar=(90,120),mouth='A',turn=-.6,gx=-1)
@shot("Tetis ustida","KENG: qora flot, bo'ron. Oldinda uzoqda Borononing nuri.")
def p(cv):
    grad(cv,['#10142c','#33305c','#8a4a68','#f0a060'],0,560);glow(cv,1700,520,460,'#ffe0a0',.85)
    for x,y,s in((160,90,2.4),(620,60,2.2),(1040,120,1.7)):cloud(cv,x,y,s,'#262440','#100e20')
    P=[(520,150),(480,260),(540,270),(490,400)];rough(cv,P,26,'#c8b8ff',3,a=.5);rough(cv,P,11,'#fffbe0',4)
    hills_=blob([(1500,540),(1600,500),(1720,480),(1860,490),(2100,470),(2100,560),(1500,560)],.7);cv.drawPath(hills_,fillp('#8fae7a'));cv.drawPath(hills_,strokep(6));adlan(cv,1760,488,.075,1)
    sea(cv,540,'#5a5a90','#121838','#b8b0e0',11,110,1.5)
    for x,y,s in((120,590,.2),(300,575,.17),(470,592,.2),(660,578,.17),(850,590,.2),(1030,576,.15),(1210,588,.17)):ship(cv,x,y,s,det=False)
    for x,y,s in((250,690,.38),(720,680,.36),(1190,690,.38)):ship(cv,x,y,s)
    def wave(y,c0,c1,sd,am):
        Q=[(x,y+am*math.sin(x*.0062+sd)+am*.4*math.sin(x*.017+sd*2)) for x in range(-100,2101,60)];q=curve(Q+[(2100,1300),(-100,1300)],True,.8);cv.drawPath(q,fillp('#ffffff',shader=lin2((0,y-am),(0,y+260),[c0,c1])));rough(cv,Q,10,INK2,sd,True);rough(cv,[(a,b+20) for a,b in Q],7,'#c8d0f0',sd+1,True,.75)
    wave(790,'#4a5490','#1c2450',2,22);ship(cv,1420,860,.72);ship(cv,620,900,1.08);wave(950,'#3a4a88','#0e1430',5,30)
    A(cv,'jbosh',0,0,.0001) if 0 else None
@shot("Ogohlik","O'RTA: qirg'oq posboni flotni ko'radi. Mash'al yonadi, signal Adlanga ketadi.")
def p(cv):
    grad(cv,['#28406e','#9a6a86','#ff9a6a','#ffdc92'],0,600);cloud(cv,1450,120,1.3,'#ffd8b8','#c88a8a');cloud(cv,300,150,1.0,'#ffd8b8','#c88a8a');sea(cv,590,'#5a86a8','#1f3a66','#ffd8a8',13,80)
    for i in range(9):ship(cv,70+i*104,604+(i%3)*22,.15+.03*(i%3),det=False,sail='#5a1a2c')
    rockp(cv,[(900,1200),(960,960),(1080,870),(1300,840),(1700,830),(2100,840),(2100,1200)],'#b09a7e','#5a4a48',4,13);[rough(cv,[(x+d*5,y),(x+d*13,y-30)],5,'#5f8f45',x+d) for x,y in((1130,890),(1390,900),(1460,960),(1880,930),(1330,1040),(1740,1000)) for d in(-1,0,1)]
    cv.save();cv.clipPath(R(1050,0,1000,1100),True);cv.restore()
    O(cv,poly([(1520,860),(1550,420),(1810,420),(1840,860)]),'#ffffff',12,lin2((1520,0),(1840,0),['#fff0cc','#e0bd8a','#9a7a5e']));[O(cv,R(1530+i*62,366,44,60),'#f0d8ae',9) for i in range(5)]
    for i in range(5):
        for j in range(3):rough(cv,[(1570+j*84+(i%2)*30,490+i*76),(1620+j*84+(i%2)*30,490+i*76)],6,'#9a7a4a',i*5+j)
    flame(cv,1680,380,1.15,2)
    A(cv,'posbon',1200,1010,1.05,al=(-170,-40),hl='point',ar=(120,20),hR='grip',pr=rotp(SPEAR,5),mouth='GASP',eyes='wide',turn=-.55,gx=-1,bl=(1,-.3),br=(1,-.3),light=('#ffb060',1,.3))
    for x,y,s in((760,330,1.1),(690,280,.8),(860,270,.7)):bird(cv,x,y,s)
@shot("Adlan qalqoni","PASTDAN: hukmdor oldinga chiqadi. Askarlar saf tortadi, bayroqlar hilpiraydi.")
def p(cv):
    grad(cv,['#2f4a80','#c06a62','#ffb266'],0,760);glow(cv,960,430,460,'#ffe0a0',.6);adlan(cv,960,760,.95,.9)
    for i,x in enumerate((120,430,1490,1800)):
        stick(cv,(x,900),(x,200),13,'#8a5426');q=blob([(x,210),(x+110,186),(x+210,226),(x+190,300),(x+206,376),(x+110,350),(x,380)],.6);O(cv,q,NAVY,11);O(cv,blob(ell(x+98,284,32,32)),GOLD,8)
    ground(cv,800,'#c99a64','#6a4630',52)
    for i,x in enumerate((170,400,630,1290,1520,1750)):A(cv,('posbon','posbon2')[i%2],x,930,.62,al=(-50,130),ar=(66,60),hR='grip',pr=rotp(SPEAR,0),mouth='M',eyes='angry',seed=i+2,bl=(-.4,.7),br=(-.4,.7))
    A(cv,'podsho',960,1050,1.12,al=(-60,140),ar=(150,-190),hR='fist',mouth='A',eyes='angry',bl=(-.3,.7),br=(-.3,.7));
    def shield(x,y,s):O(cv,blob(ell(x,y,110*s,122*s,n=20)),NAVY,12);O(cv,blob(ell(x,y,78*s,88*s,n=20)),'#f3e0b8',9);O(cv,blob(ell(x,y,34*s,38*s)),GOLD,9)
    for x,w in((330,'posbon'),(1590,'posbon2')):A(cv,w,x,1110,1.0,al=(-20,60),ar=(100,50) if x<900 else (100,50),hR='grip',pr=rotp(SPEAR,0),mouth='GRIT',eyes='angry',turn=.4 if x<900 else -.4,bl=(-.4,.8),br=(-.4,.8));shield(x-60,930,1.05)
@shot("Vatan uchun!","YIRIK: kamonchi nafasini ushlaydi, ip taranglashadi. O'q uchadi: O'YIN BOSHLANADI.",(960,540,1.))
def p(cv):
    grad(cv,['#24305e','#a84a56','#ff9a52','#ffe09a'],0,900);glow(cv,1240,560,560,'#fff0b0',.75);sea(cv,720,'#a86a6a','#33305c','#ffe0b0',15,60)
    for x,y,s in((1330,745,.24),(1520,738,.2),(1700,750,.27),(1850,740,.2)):ship(cv,x,y,s,det=False,sail='#5a1a2c',flip=-1)
    rockp(cv,[(-200,1300),(-200,930),(200,900),(700,920),(1000,1010),(1100,1300)],'#8a6a62','#33242e',6,13)
    A(cv,'posbon',150,990,.7,ar=(66,60),hR='grip',pr=rotp(SPEAR,0),eyes='angry',mouth='M',turn=.5,gx=1,light=('#ffb060',1,.3));A(cv,'posbon2',390,960,.62,ar=(66,60),hR='grip',pr=rotp(SPEAR,0),eyes='angry',mouth='M',turn=.5,gx=1,light=('#ffb060',1,.3))
    X,Y,s=640,1250,1.42;tipx=X+92*s+215*s;hy=Y-306*s-20*s
    def bow(cv_):pass
    a=la('kamonchi',150,-14);kw=dict(turn=.62,gx=1,eyes='angry',mouth='GRIT',bl=(-.3,.8),br=(-.3,.8),hR='grip',fr=2,hl='fist',fl=2,light=('#ffd08a',1,.28))
    q=base2();q.update(x=X,y=Y,s=s,al=la('kamonchi',128,-12),ar=ra('kamonchi',210,-22));q.update({k:v for k,v in kw.items() if k!='light'});f=Boron(cv,'kamonchi',q,3)
    w2=lambda q_:np.array([X,Y])+np.array(q_)*s;h1=w2(f.handpos('l')[0]);h2=w2(f.handpos('r')[0]);Bw=[(-150,-430),(-96,-330),(10,-190),(24,-60),(10,0),(24,60),(10,190),(-96,330),(-150,430)];Q=[(h2[0]+a_,h2[1]+b) for a_,b in Bw]
    f.render()
    for e in(Q[0],Q[-1]):cv.drawPath(poly([e,h1],False),strokep(13));cv.drawPath(poly([e,h1],False),strokep(5,'#fff6dc'))
    cv.drawPath(curve(Q,False),strokep(44));cv.drawPath(curve(Q,False),strokep(25,'#9a5a2a'))
    for i in(2,6):cv.drawPath(curve(Q[i-1:i+2],False),strokep(9,'#d9964a'))
    d=np.array(h2)-h1;d/=np.hypot(*d);n=np.array([-d[1],d[0]]);t_=np.array(h2)+d*190;stick(cv,tuple(h1-d*10),tuple(t_),13,'#c99a5a');O(cv,poly([t_+d*92,t_-d*14+n*36,t_+d*8,t_-d*14-n*36]),'#e0eaf2',11)
    for k in(-1,1):O(cv,poly([h1+d*4,h1+d*34+n*k*36,h1+d*112+n*k*34,h1+d*92]),'#c4473a',9)
    for side in('l','r'):       # panjalar kamon ustida
        c=h1 if side=='l' else h2;hd,cr=cast2.paw('grip',CFG['kamonchi']['R']*s,-4 if side=='r' else 176 if 0 else -4,1,c);O(cv,hd,'#ffffff',LW);[cv.drawPath(curve(l,False),strokep(LW*.7)) for l in cr]
    text(cv,'BORONO',1610,250,150,'#ffe08a')
def vig():
    y,x=np.mgrid[0:VH,0:VW].astype(np.float32);d=np.hypot((x-VW/2)/(VW*.62),(y-VH*.48)/(VH*.72));return np.clip(1-np.clip(d-.55,0,1)**1.4*.8,.3,1)[...,None]
V=vig()
def render(i):
    t,n,cam,fn=S[i];sf=skia.Surface(VW,VH);cv=sf.getCanvas();cv.clear(col('#1a0f18'));cv.translate(VW/2,VH/2);cv.scale(cam[2],cam[2]);cv.translate(-cam[0],-cam[1]);fn(cv)
    im=np.clip(paper(sf,.014,.03)*V,0,255).astype(np.uint8);cv2.imwrite(f'{OUT}/{i+1:02d}.jpg',im[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,92])
def sheets():
    FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';b=ImageFont.truetype(FB,30);r=ImageFont.truetype(FB.replace('-Bold',''),21);w,h=960,540
    for n in range(0,len(S),5):
        I=list(range(n,min(n+5,len(S))));pg=Image.new('RGB',(w+48,len(I)*(h+110)+30),'#f4efe6');d=ImageDraw.Draw(pg)
        for k,i in enumerate(I):
            y=24+k*(h+110);pg.paste(Image.open(f'{OUT}/{i+1:02d}.jpg').resize((w,h),Image.LANCZOS),(24,y));d.text((24,y+h+8),f'{i+1}. {S[i][0]}',font=b,fill='#7c2f2a');d.text((24,y+h+48),S[i][1],font=r,fill='#333333')
            if d.textlength(S[i][1],font=r)>w:print('uzun',i+1)
        pg.save(f'{HERE}/varaq_{n//5+1}.jpg',quality=90)
if __name__=='__main__':
    from multiprocessing import Pool
    I=[int(a)-1 for a in sys.argv[1:]] or range(len(S))
    with Pool(4) as po:po.map(render,I,1)
    if len(os.listdir(OUT))>=len(S):sheets()
