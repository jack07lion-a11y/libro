"""Storibord: python3 board.py [raqamlar]  -> board/NN.png va board/varaq_N.jpg"""
import sys,os,cv2,numpy as np
from sets import *
from PIL import Image,ImageDraw,ImageFont
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'board');os.makedirs(OUT,exist_ok=True)
VIG=vignette()
S=[]
def shot(sec,cam,text,note):
    def d(fn):S.append((sec,cam,text,note,fn));return fn
    return d
def students(cv,mood='smile',y=1900,xs=(150,520,900),s=1.0):
    W_=('yigit','qiz','uyatchan')
    for i,(w,x) in enumerate(zip(W_,xs)):
        k=dict(smile=dict(mouth='SMILE',eyes='dot'),tear=dict(mouth='SAD',eyes='shut',bl=(.6,-.8),br=(.6,-.8)),wow=dict(mouth='O',eyes='wide',bl=(1,0),br=(1,0)))[mood]
        A(cv,w,x,y+(i%2)*40,s,seed=i+7,al=(-50,140),ar=(50,140),gx=.5-i*.4,gy=-.5,**k)
def tear(cv,x,y,r=14):
    q=blob([(x,y-r*2),(x+r,y),(x,y+r),(x-r,y)],.9);cv.drawPath(q,fillp('#9fd8f4'));cv.drawPath(q,strokep(6))
def money(cv,x,y,rot=0):
    cv.save();cv.translate(x,y);cv.rotate(rot);box(cv,-60,-34,120,68,'#9cc28a',7,1);cv.drawPath(blob(ell(0,0,18,18)),strokep(6));cv.restore()
def clock(cv,x,y,r,h,m):
    cv.drawPath(blob(ell(x,y,r,r,n=20)),fillp('#fbf6ea'));cv.drawPath(blob(ell(x,y,r,r,n=20)),strokep(12))
    for a,l,w in((h*30,r*.45,13),(m*6,r*.72,9)):t=math.radians(a-90);rough(cv,[(x,y),(x+math.cos(t)*l,y+math.sin(t)*l)],w,INK2,int(a))
def kids_hi(cv,x,y):  # ko'krakdan yuqori planda tanish
    pass
def bundle(cv,x,y):
    cv.save();cv.translate(x,y);cv.rotate(-14)
    q=blob([(-150,-40),(-60,-90),(90,-70),(190,0),(100,80),(-70,90),(-160,30)],.8);cv.drawPath(q,fillp('#d9913f'));cv.drawPath(q,strokep(12))
    for d in(-30,40,110):rough(cv,[(d,-72),(d-20,78)],14,'#a8462a',d)
    cv.restore();cv.save();cv.translate(x-130,y-50);cv.rotate(-28)
    A(cv,'bola',0,205,.8,eyes='shut',mouth='SAD',sweat=1,al=(0,30),ar=(0,30)) if False else None
    h=blob(ell(0,0,92,84));cv.drawPath(h,fillp('#ffffff'));cv.drawPath(h,strokep(11))
    hr=blob([(-92,-10),(-80,-78),(-20,-108),(50,-98),(94,-30),(60,-52),(30,-38),(0,-62),(-30,-36),(-60,-54)],.6);cv.drawPath(hr,fillp('#4a2a18'));cv.drawPath(hr,strokep(10))
    for sx in(-34,34):rough(cv,[(sx-17,4),(sx,15),(sx+17,4)],10,'#0d0a09',sx,True)
    rough(cv,[(-18,50),(0,40),(18,50)],9,'#0d0a09',3,True)
    for sx in(-55,55):cv.drawPath(blob(ell(sx,34,17,11)),fillp('#f3a08c'))
    cv.restore()
def clasp(cv,x,y):
    for pts,c in(([(-110,-8),(-20,-40),(30,-22),(44,14),(10,44),(-60,40),(-112,26)],0),([(110,-20),(30,-30),(-30,-2),(-26,30),(20,46),(80,30),(114,16)],1)):
        q=blob([(x+a,y+b) for a,b in pts],.8);cv.drawPath(q,fillp('#ffffff'));cv.drawPath(q,strokep(11))
    for i in range(3):rough(cv,[(x-26+i*22,y+18),(x-18+i*22,y+40)],8,'#0d0a09',i)
def bird(cv,x,y,s):
    for sg in(-1,1):
        w=blob([(x,y),(x+sg*50*s,y-70*s),(x+sg*130*s,y-84*s),(x+sg*96*s,y-46*s),(x+sg*110*s,y-30*s),(x+sg*56*s,y-6*s),(x+sg*10*s,y+22*s)],.6);cv.drawPath(w,fillp('#ffffff'));cv.drawPath(w,strokep(9))
    q=blob(ell(x,y+6*s,26*s,36*s));cv.drawPath(q,fillp('#ffffff'));cv.drawPath(q,strokep(9));cv.drawPath(blob(ell(x+8*s,y-8*s,5*s,5*s)),fillp('#0d0a09'))
# ===== 1-BOB: auditoriya (hozir)
@shot(4,(540,1100,.9),"","KENG: kuzgi auditoriya, chinor barglari. Kamera sekin kiradi, talabalar shivirlashadi.")
def p(cv):
    hall(cv);A(cv,'prof',850,1420,.85,al=(-60,140),ar=(90,90),mouth='SMILE',turn=-.4,gx=-.8);students(cv,y=1860,s=.82,xs=(160,470,790));desk(cv,230,1640,460);desk(cv,830,1660,460)
@shot(5,(540,1050,1.55),"PROFESSOR: Assalomu alaykum! Men ustozingiz Fotimaman.","O'RTA: qo'li ko'ksida, ta'zim. Feruza to'g'nog'ich aniq ko'rinadi.")
def p(cv):
    hall(cv);A(cv,'prof',540,1420,1.05,al=(-60,140),ar=(-10,70),hR='flat',fr=2,eyes='happy',mouth='A',hr=6)
@shot(8,(540,1060,1.4),"PROFESSOR: O'qishga puli yetmay qiynalayotganlar bo'lsa, menga ayting. Yordam beraman.","SEKIN YAQINLASHISH: ochiq kaft talabalarga cho'ziladi.")
def p(cv):
    hall(cv);A(cv,'prof',540,1430,1.1,al=(-150,60),hl='flat',ar=(30,80),hR='open',fr=2,mouth='O',eyes='dot',gx=-.3,bl=(.7,-.3),br=(.7,-.3))
@shot(4,(380,1130,1.7),"YIGIT: Ustoz, hammamiz so'rasak ham berasizmi?","TEZ KESIM: hazilkash yigit qo'l ko'taradi, qosh uchiradi.")
def p(cv):
    hall(cv,False);A(cv,'qiz',760,1560,.9,al=(-50,140),ar=(40,70),mouth='GRIN',eyes='happy',fr=2,turn=-.5);A(cv,'yigit',380,1520,1.05,al=(-60,150),ar=(150,-150),hR='open',mouth='GRIN',eyes='sly',br=(1.3,0),hr=-8,turn=.3)
@shot(5,(540,940,2.0),"PROFESSOR: Hammangiz so'rasangiz ham, qo'limdan kelganicha beraveraman.","YIRIK: iliq kulgi, ko'zoynak ustidan qaraydi.")
def p(cv):
    hall(cv);A(cv,'prof',540,1400,1.15,al=(-60,150),ar=(60,150),eyes='happy',mouth='E',hr=-5)
@shot(5,(560,1120,1.6),"QIZ: Nega bunday qilasiz, ustoz? Sir bo'lmasa, aytib bering.","O'RTA: ro'molli qiz o'rnidan turadi, boshqalar unga qaraydi.")
def p(cv):
    hall(cv,False);A(cv,'yigit',180,1620,.85,turn=.8,gx=1,mouth='O');A(cv,'qiz',570,1520,1.08,al=(-20,60),ar=(20,60),hl='relax',fl=2,fr=2,mouth='O',bl=(.8,-.5),br=(.8,-.5),gx=.7);A(cv,'uyatchan',940,1640,.85,turn=-.8,gx=-1)
    desk(cv,570,1620,520);book(cv,480,1620)
@shot(5,(540,880,2.5),"(jimlik)","ENG YIRIK: kulgi so'nadi. Ko'zlar deraza tomonga, barmog'i to'g'nog'ichga tegadi.")
def p(cv):
    hall(cv,False);A(cv,'prof',540,1360,1.2,al=(-5,105),hl='pinch',fl=2,ar=(60,150),eyes='half',mouth='SMILE',gx=.9,gy=-.2,turn=.35,bl=(.3,-.6),br=(.3,-.6))
@shot(5,(540,1000,1.7),"PROFESSOR: O'ttiz yil avval... shu dargohda bir qiz o'qirdi.","MATCH CUT: to'g'nog'ich katta bo'lib ekranni to'ldiradi va yosh qizning to'g'nog'ichiga aylanadi.")
def p(cv):
    stop(cv,False);A(cv,'fotima',540,1500,1.3,al=(-30,70),ar=(30,70),hl='grip',hR='grip',fl=2,fr=2,mouth='SMILE',eyes='dot',gy=-.4)
    for dx in(-44,0,44):book(cv,540+dx*.3,1262+dx*.7,['#2f6f86','#a8323a','#4d7046'][dx//44+1])
# ===== 2-BOB: o'tmish
@shot(6,(540,1150,1.35),"XODIM: Bir hafta ichida to'lamasangiz, o'qishdan haydalasiz.","PASTDAN RAKURS: xodim tepadan, qiz kichkina. Soat ovozi.")
def p(cv):
    office(cv);A(cv,'xodim',740,1500,1.15,al=(-130,10),hl='point',ar=(50,150),mouth='E',eyes='angry',bl=(-.3,.8),br=(-.3,.8),turn=-.5,gx=-1,gy=.6)
    A(cv,'fotima',270,1640,.82,al=(-20,60),ar=(20,60),fl=2,fr=2,mouth='SAD',eyes='dot',gy=-.8,gx=.7,turn=.5,bl=(.6,-1),br=(.6,-1))
@shot(5,(540,1100,.95),"","KENG: kuzgi bekat, shom. Qiz yolg'iz, barglar uchadi. Uzun soya.")
def p(cv):
    stop(cv);A(cv,'fotima',480,1330,.8,al=(-10,90),ar=(10,90),eyes='half',mouth='SAD',gy=.9,hr=10,hy=20,fl=2,fr=2)
@shot(5,(540,1150,1.25),"AHMAD: Qizim, seni kim xafa qildi?","Eski feruza mashina to'xtaydi, ota oynadan engashadi.")
def p(cv):
    stop(cv)
    car(cv,780,1560,(lambda c:A(c,'ahmad',-150,-90,.72,al=(-90,60),ar=(40,100),turn=-.8,gx=-1,mouth='O',bl=(.8,-.8),br=(.8,-.8)),None),.9,False)
    A(cv,'fotima',230,1620,.9,al=(-10,90),ar=(10,90),eyes='half',mouth='SAD',turn=.5,gx=.8,fl=2,fr=2)
@shot(8,(540,950,1.9),"FOTIMA: Hech kim, dada. Bir hafta ichida to'lamasam, haydashar ekan... Sizni qiynab qo'yganimdan xafaman.","YIRIK: ko'zda yosh, pastga qaraydi, barmoqlarini o'ynaydi.")
def p(cv):
    stop(cv);A(cv,'fotima',540,1360,1.2,al=(-5,50),ar=(5,50),hl='pinch',hR='pinch',fl=2,fr=2,eyes='half',mouth='SAD',gy=.8,hr=8,bl=(.5,-1),br=(.5,-1))
    tear(cv,462,918)
@shot(7,(540,1070,1.7),"AHMAD: Qizim tushmagur, shunga ham xafa bo'lasanmi? Kechasi uxlamasam ham topaman!","Ota cho'kkalab, ko'ksiga uradi, iyagini ko'taradi. Qiz asta kuladi.")
def p(cv):
    stop(cv);A(cv,'fotima',300,1500,1.0,eyes='happy',mouth='SMILE',turn=.7,al=(-30,100),ar=(30,100))
    A(cv,'ahmad',720,1520,1.02,al=(-175,60),hl='pinch',ar=(-30,50),hR='fist',fr=2,eyes='happy',mouth='A',turn=-.6,bl=(.9,0),br=(.9,0),hr=-6)
@shot(6,(540,1050,.95),"(motor, shahar)","KO'PRIK KADR: ertasi kech. Mashina ko'chada, chiroqlar o'tadi. Vaqt o'tayotgani seziladi.")
def p(cv):
    night(cv);lamp(cv,150);lamp(cv,830);car(cv,520,1640,(lambda c:A(c,'ahmad',-150,-90,.72,eyes='half',mouth='M',gx=.9,al=(-40,90),ar=(80,80)),None),.85)
@shot(5,(540,1120,1.7),"(uf...)","Mashina ichi: charchoq, esnaydi, pul sanaydi. Boshida o'yi: qizining kulgani.")
def p(cv):
    night(cv,False);seat(cv,540);A(cv,'ahmad',540,1660,1.15,al=(-70,70),ar=(70,70),hl='grip',hR='pinch',fl=2,fr=2,eyes='half',mouth='O',bl=(.2,-.6),br=(.2,-.6),hr=8,gy=.7)
    money(cv,455,1420,-15);money(cv,620,1420,12);frame_win(cv)
    thought(cv,670,660,165,140,(630,900),lambda c:A(c,'fotima',670,930,.58,eyes='happy',mouth='GRIN'))
@shot(5,(540,1150,1.05),"","OYNA ORTIDAN: fara nurida yo'l chetida bezovta odam qo'l siltaydi.")
def p(cv):
    night(cv);lamp(cv,900);A(cv,'rektor',480,1560,.95,al=(-160,-120),ar=(150,-160),hl='open',hR='open',mouth='A',eyes='wide',bl=(1,-.8),br=(1,-.8),sweat=1)
    cv.drawPath(poly([(1300,1500),(520,1050),(440,1620),(1300,1900)]),fillp('#ffe7a0',.14,30,skia.BlendMode.kScreen));frame_win(cv)
@shot(7,(540,1100,1.45),"AHMAD: Birodar, nima xizmat?  REKTOR: Mashinam buzildi. Bolam kasal! Uyimga yetkazing, iltimos!","IKKI KISHI: ter, qo'llar iltijoda.")
def p(cv):
    night(cv);lamp(cv,120);car(cv,1000,1560,(lambda c:A(c,'ahmad',-150,-90,.72,turn=-.9,gx=-1,mouth='O',bl=(.8,0),br=(.8,0)),None),.85,False)
    A(cv,'rektor',300,1600,1.0,al=(-10,60),ar=(70,40),hl='open',hR='open',fl=2,fr=2,mouth='A',turn=.6,gx=1,bl=(.8,-1),br=(.8,-1),sweat=.6,lean=.25)
@shot(8,(540,1150,1.15),"REKTOR: Bir oz kutib turing!  ...  Tezroq shifoxonaga!","Uy oldi: ota bolasini ko'rpaga o'rab yugurib chiqadi. Kamera titraydi.")
def p(cv):
    night(cv,False,True)
    A(cv,'rektor',540,1620,1.0,al=(40,100),ar=(-40,100),hl='grip',hR='grip',fl=2,fr=2,mouth='A',eyes='wide',bl=(1,-.8),br=(1,-.8),lean=-.3,foot=(-50,-30,40,0),sweat=.5,
      )
    bundle(cv,520,1400)
    for x in(440,640):q=blob(ell(x,1420,48,42));cv.drawPath(q,fillp('#ffffff'));cv.drawPath(q,strokep(11))
@shot(5,(540,1150,1.0),"AHMAD: Bajonidil!","Shifoxona: eshikka yugurish. Mashina kutib qoladi.")
def p(cv):
    night(cv,False,False,True);A(cv,'rektor',540,1330,.7,al=(-30,80),ar=(30,80),fl=2,fr=2,lean=.3,foot=(-60,-40,50,0),turn=.2)
    car(cv,260,1720,(lambda c:A(c,'ahmad',-150,-90,.72,turn=.8,gx=1,gy=-.5,mouth='SAD',bl=(.5,-1),br=(.5,-1)),None),.7,False)
@shot(8,(540,1100,1.35),"REKTOR: Aka, katta rahmat! Bolamning hayotini qutqarishga yordam berdingiz.","Soat strelkalari aylanadi, keyin rektor xursand chiqadi, ikki qo'llab Ahmadning qo'lini ushlaydi.")
def p(cv):
    night(cv,False,False,True);clock(cv,540,620,110,11,40)
    A(cv,'ahmad',760,1560,.95,al=(-150,100),ar=(30,110),hl='grip',eyes='happy',mouth='SMILE',turn=-.6)
    A(cv,'rektor',370,1580,1.0,al=(110,120),ar=(170,90),hl='grip',hR='grip',fl=2,fr=2,eyes='happy',mouth='A',turn=.6,hr=8)
def ride(cv,a,r,day=False):
    night(cv,False);lamp(cv,60,1250);lamp(cv,900,1200);seat(cv,310);seat(cv,790)
    A(cv,'ahmad',320,1630,1.02,**a);A(cv,'rektor',790,1680,.96,**r);cabin(cv);frame_win(cv)
@shot(6,(540,1000,1.05),"REKTOR: Bu kimning surati? Qizingiz bo'lsa kerak-a?","OLD OYNADAN: oynada osilgan surat chayqaladi. Kalit buyum.")
def p(cv):
    ride(cv,dict(al=(-30,90),ar=(60,90),hl='grip',hR='grip',eyes='happy',mouth='SMILE',turn=.3,gx=.6),dict(al=(-130,-30),hl='point',ar=(30,120),mouth='O',turn=-.4,gx=-.6,gy=-.8,bl=(.8,0),br=(.8,0)))
    rough(cv,[(540,260),(548,500)],7,INK2,1);photo(cv,550,640,.72,6)
@shot(6,(540,760,1.9),"AHMAD: Ha, bittayu bitta qizim. Tibbiyot oliygohida o'qiydi.","SURAT YIRIK, orqasida otaning faxrli ko'zlari.")
def p(cv):
    night(cv,False);A(cv,'ahmad',390,1420,1.25,eyes='happy',mouth='E',turn=.5,gx=.8);rough(cv,[(710,200),(700,560)],8,INK2,1);photo(cv,700,760,1.05,-7)
@shot(10,(540,900,1.15),"AHMAD: Kecha xafa o'tiribdi: to'lamasa, haydashar ekan. «Bu sohaga qiziqib kirganman, xalqimga yaxshilik qilaman», deydi.","O'Y BULUTI: oq xalatdagi Fotima bemor bolani davolaydi (orzu).")
def p(cv):
    ride(cv,dict(al=(-30,90),ar=(70,60),hl='grip',hR='open',eyes='half',mouth='A',gy=-.3,bl=(.4,-.8),br=(.4,-.8)),dict(eyes='dot',mouth='rest',turn=-.6,gx=-1,al=(-30,120),ar=(30,120)))
    def dr(c):
        grad(c,['#cfeee6','#8fc9c0'],200,720);A(c,'fotima',440,760,.75,eyes='happy',mouth='SMILE',al=(-40,110),ar=(90,50),turn=.4)
        A(c,'bola',660,770,.6,eyes='happy',mouth='GRIN',turn=-.5)
        box(c,398,560,84,190,'#ffffff',8,3)
    thought(cv,540,520,330,230,(380,880),dr)
@shot(8,(330,1050,1.7),"AHMAD: «O'ylanma, ko'proq ishlab bo'lsa ham topaman», deb va'da berdim.  REKTOR: Qizingizning ismi nima?","Ahmad rulni mahkam qisadi.")
def p(cv):
    ride(cv,dict(al=(-20,80),ar=(30,80),hl='fist',hR='fist',fl=2,fr=2,eyes='dot',mouth='E',bl=(-.2,.5),br=(-.2,.5)),dict(mouth='O',turn=-.7,gx=-1,al=(-30,120),ar=(30,120),bl=(.6,0),br=(.6,0)))
@shot(4,(540,1000,1.5),"AHMAD: Fotima.","PAUZA: surat fokusda. Rektor uni uzoq eslab qoladi.")
def p(cv):
    night(cv,False);A(cv,'rektor',300,1600,1.15,eyes='half',mouth='SMILE',turn=.7,gx=1,gy=-.3);rough(cv,[(770,300),(760,720)],8,INK2,1);photo(cv,760,930,1.0,5)
@shot(9,(540,1150,1.2),"REKTOR: Necha pul bo'ldi?  AHMAD: Pul olmayman. Har kuni oxirgi yo'lovchidan olmayman. Allohga va'da berganman, bu mening ehsonim.","Rektor pul uzatadi, Ahmad kaftini ko'ksiga qo'yib, pulni ohista qaytaradi.")
def p(cv):
    night(cv,False,True);car(cv,1040,1520,(),.8,False)
    A(cv,'rektor',310,1600,1.0,ar=(170,20),hR='pinch',al=(-40,130),mouth='O',turn=.6,gx=1,bl=(.9,-.3),br=(.9,-.3))
    A(cv,'ahmad',760,1600,1.02,al=(-130,30),hl='flat',ar=(-60,50),hR='open',fr=2,eyes='happy',mouth='SMILE',turn=-.6,hr=-6);money(cv,535,1335,-10)
@shot(7,(540,1050,1.7),"REKTOR: Unda men bilan do'st bo'ling.  AHMAD: Bajonidil!","YIRIK qo'l siqish, ikkovi kuladi. Kamera tepaga, oyga ko'tariladi.")
def p(cv):
    night(cv,False,True)
    A(cv,'rektor',300,1550,1.05,ar=(128,168),hR='grip',eyes='happy',mouth='GRIN',turn=.6);A(cv,'ahmad',740,1550,1.08,al=(-122,88),hl='grip',eyes='happy',mouth='A',turn=-.6)
    clasp(cv,512,1312)
# ===== 3-BOB: rektorat
@shot(9,(540,1100,1.25),"XODIM: Fotima kim?  FOTIMA: Menman...  XODIM: Otangiz Ahmadmi? Kirakashlik qiladimi?  FOTIMA: Ha... ha...","Qo'l-oyog'i titraydi, daftar tushib ketadi.")
def p(cv):
    hall(cv);A(cv,'xodim',800,1480,1.0,al=(-90,60),hl='grip',ar=(40,140),mouth='O',turn=-.6,gx=-1,br=(.6,0),bl=(.6,0))
    A(cv,'fotima',330,1600,1.0,al=(-110,30),ar=(70,50),hl='open',hR='open',fr=2,eyes='tiny',mouth='WAVE',sweat=1,bl=(1,-1),br=(1,-1),lean=-.2)
    book(cv,560,1650);book(cv,500,1740,'#a8323a')
@shot(7,(540,950,1.8),"XODIM: Qo'rqmang, qizim. Sizni rektor so'rayapti.","Qizning o'yi: eshik taqillab yopiladi, o'zi tashqarida qoladi.")
def p(cv):
    hall(cv,False);A(cv,'fotima',480,1420,1.15,al=(-30,40),ar=(30,40),hl='fist',hR='fist',fl=2,fr=2,eyes='tiny',mouth='SAD',bl=(.8,-1),br=(.8,-1),sweat=.5)
    def fear(c):
        grad(c,['#4a4f6a','#23263a'],200,800);box(c,690,430,130,320,'#5a3018',10,2);A(c,'fotima',610,740,.45,eyes='shut',mouth='SAD',hr=14,al=(-20,100),ar=(20,100))
    thought(cv,720,640,220,170,(600,900),fear)
@shot(5,(540,1100,1.0),"(qadamlar, yurak urishi)","UZUN KORIDOR: orqadan kuzatib boramiz. Eshik oldida rektor kutib turibdi.")
def p(cv):
    corridor(cv);A(cv,'rektor',660,1340,.72,al=(-20,110),ar=(20,110),eyes='happy',mouth='SMILE',turn=-.3);A(cv,'fotima',300,1800,1.05,al=(-20,90),ar=(20,90),fl=2,fr=2,turn=.8,gx=1,gy=-.5,mouth='SAD')
@shot(6,(540,1000,1.6),"REKTOR: Kel, qizim.","Rektor nigohida: qizning yuzi suratga aynan mos tushadi (surat ustma-ust ko'rinib, yo'qoladi). Eshik ochiladi.")
def p(cv):
    corridor(cv,True);A(cv,'rektor',720,1560,1.05,al=(-160,40),hl='flat',ar=(40,120),eyes='happy',mouth='A',turn=-.6,hr=-5)
    A(cv,'fotima',330,1600,.95,al=(-20,80),ar=(20,80),fl=2,fr=2,turn=.6,gx=1,gy=-.6,eyes='dot',mouth='M',bl=(.5,-1),br=(.5,-1));thought(cv,760,590,150,160,(740,800),lambda c:photo(c,760,590,.75))
@shot(11,(540,1100,1.4),"REKTOR: Ismingiz Fotima, otangiz Ahmad, shundaymi? Kecha otangiz menga shunday yaxshilik qildiki, umrim oxirigacha unutolmayman.","Kabinet: rektor stol ortidan turib, yoniga o'tadi. Qiz boshini egib qimirlatadi.")
def p(cv):
    office(cv);A(cv,'rektor',720,1530,1.05,al=(-120,40),ar=(10,60),hl='open',hR='flat',fr=2,eyes='half',mouth='O',turn=-.5,gx=-.8,bl=(.3,-.6),br=(.3,-.6))
    A(cv,'fotima',300,1600,.95,al=(-20,80),ar=(20,80),fl=2,fr=2,hr=14,hy=22,eyes='shut',mouth='M',turn=.3);desk(cv,830,1640,520)
@shot(11,(540,950,1.9),"REKTOR: O'qishni bitirguningizcha to'lovni men to'layman. Bu sir bo'lsin. Qarz emas, Alloh uchun.","YIRIK: rektor barmog'ini labiga qo'yadi (sir).")
def p(cv):
    office(cv);A(cv,'rektor',540,1460,1.1,al=(100,10),hl='point',fl=2,ar=(50,140),eyes=('happy','dot'),mouth='SMILE',hr=-6)
@shot(8,(540,1100,1.45),"REKTOR: Otangizga rahmat aytib qo'ying. Shunday otangiz borligidan faxrlanib yuring.  FOTIMA: Rahmat! Men ham albatta qaytaraman!","Qizning ko'zlari porlaydi, qo'lini ko'ksiga qo'yadi.")
def p(cv):
    office(cv);A(cv,'rektor',780,1540,1.0,al=(-60,120),ar=(30,130),eyes='happy',mouth='SMILE',turn=-.6)
    A(cv,'fotima',340,1560,1.05,al=(30,50),hl='flat',fl=2,ar=(130,-40),hR='open',eyes='happy',mouth='GRIN',turn=.5,gx=1,gy=-.4,bl=(1,0),br=(1,0))
@shot(5,(540,1000,.95),"(kulgi, qush ovozi)","QANOT HISSI: Fotima sakrab yuguradi, barglar va oq qush osmonga ko'tariladi.")
def p(cv):
    stop(cv,False);A(cv,'fotima',520,1330,.95,al=(-190,-60),ar=(190,-60),hl='open',hR='open',eyes='happy',mouth='A',foot=(-40,-40,50,-70),hr=-8,lean=.2)
    bird(cv,260,520,1.3);bird(cv,800,380,.9);bird(cv,650,650,.6)
@shot(12,(540,1150,1.3),"AHMAD: Ey Robbim... Sen uchun qilgan kichik yaxshilikni shu dunyoda undan kattasi bilan qaytarding. Oxiratdagisi qanday bo'lar ekan!","Uy, kechki choy. Avval qizi hayajon bilan qo'l harakati ila aytib beradi. Ota yosh to'la ko'z bilan duo qiladi.")
def p(cv):
    home(cv);A(cv,'fotima',250,1560,.85,al=(-30,100),ar=(90,60),hR='open',eyes='happy',mouth='SMILE',turn=.7)
    A(cv,'ahmad',690,1560,1.05,al=(30,55),ar=(-30,55),hl='flat',hR='flat',fl=2,fr=2,eyes='shut',mouth='A',bl=(.8,-1),br=(.8,-1),hr=-7,hy=-10);tear(cv,625,1102);tear(cv,772,1110);table(cv,540,1640)
# ===== 4-BOB: hozir
@shot(5,(540,1150,1.35),"YIGIT: Ustoz... bu voqeani qayerdan eshitgansiz?","QAYTISH: talabalar ko'zida yosh. Hazilkash yigit ham yuzini artadi.")
def p(cv):
    hall(cv,False);A(cv,'qiz',790,1580,.92,al=(-20,50),ar=(40,140),fl=2,eyes='shut',mouth='SAD',bl=(.6,-.8),br=(.6,-.8));A(cv,'yigit',350,1560,1.02,al=(-60,150),ar=(30,-30),hR='fist',fr=2,eyes=('dot','shut'),mouth='WAVE',bl=(.6,-1),br=(.6,-1));tear(cv,290,1035)
@shot(6,(540,960,1.9),"PROFESSOR: O'sha Fotima — menman.","ENG KUCHLI KADR: qo'lida o'sha surat (sarg'aygan), to'g'nog'ich va xol bir xil.")
def p(cv):
    hall(cv);A(cv,'prof',600,1400,1.15,al=(-90,80),hl='grip',ar=(60,150),eyes='half',mouth='SMILE',bl=(.4,-.5),br=(.4,-.5))
    photo(cv,345,1150,.62,-8,True)
@shot(14,(540,1080,1.3),"PROFESSOR: O'qib bitirdim, izlandim, professor bo'ldim. O'sha kuni so'z berganman: qiynalgan talabalarga yordam beraman. Ehtiyoji borlar, menga uchrasin.","Deraza nuri orqasidan. Qisqa lahzalar: diplom, oq xalat, shu auditoriya.")
def p(cv):
    hall(cv,False);A(cv,'prof',540,1460,1.08,al=(-130,50),ar=(130,50),hl='flat',hR='flat',mouth='A',eyes='dot',bl=(.5,-.3),br=(.5,-.3))
@shot(9,(540,900,2.3),"PROFESSOR: «Ehsonning mukofoti faqat ehsondir». (Rahmon surasi, 60)","YIRIK, jimlik va musiqa. Oyatni o'zi sokin aytadi.")
def p(cv):
    hall(cv,False);A(cv,'prof',540,1360,1.2,eyes='shut',mouth='O',hr=4,al=(-60,150),ar=(60,150))
@shot(10,(540,1100,1.35),"(so'zsiz)","FINAL (mening qo'shimcham): auditoriya bo'shaydi. Uyatchan talaba qiz sekin keladi. Professor to'g'nog'ichini tutib kuladi va unga stul suradi. Yaxshilik davom etadi.")
def p(cv):
    hall(cv);A(cv,'prof',700,1520,1.02,al=(-170,50),hl='open',ar=(30,130),eyes='happy',mouth='SMILE',turn=-.6,hr=-6)
    A(cv,'uyatchan',300,1600,.98,al=(-5,60),ar=(5,60),hl='pinch',hR='pinch',fl=2,fr=2,eyes='half',mouth='SMILE',turn=.5,gx=1,gy=-.6,bl=(.6,-1),br=(.6,-1))

def render(i):
    sec,cam,text,note,fn=S[i];sf=skia.Surface(W,H);cv=sf.getCanvas();cv.clear(col('#1a0f08'));cv.save();cam_apply(cv,cam);fn(cv);cv.restore()
    im=(paper(sf,.012,.028)*(VIG*.6+.4)).astype(np.uint8);cv2.imwrite(f'{OUT}/{i+1:02d}.png',im[...,::-1])
def wrap(d,t,f,w):
    out=[];line=''
    for word in t.split():
        x=(line+' '+word).strip()
        if d.textlength(x,font=f)>w and line:out.append(line);line=word
        else:line=x
    return out+[line]
def sheets():
    FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';FR=FB.replace('-Bold','')
    b=ImageFont.truetype(FB,19);r=ImageFont.truetype(FR,17);h=ImageFont.truetype(FB,24)
    pw,ph,th=405,720,330;start=[0]
    for s in S:start.append(start[-1]+s[0])
    for n in range(0,len(S),6):
        page=Image.new('RGB',(3*(pw+24)+24,2*(ph+th)+24),'#f4efe6');d=ImageDraw.Draw(page)
        for k,i in enumerate(range(n,min(n+6,len(S)))):
            x=24+(k%3)*(pw+24);y=24+(k//3)*(ph+th)
            page.paste(Image.open(f'{OUT}/{i+1:02d}.png').resize((pw,ph),Image.LANCZOS),(x,y))
            t=start[i];d.text((x,y+ph+6),f'{i+1}-kadr   {t//60}:{t%60:02d}   ({S[i][0]} s)',font=h,fill='#7c2f2a');yy=y+ph+40
            for l in wrap(d,S[i][2],b,pw):d.text((x,yy),l,font=b,fill='#111111');yy+=23
            yy+=4
            for l in wrap(d,S[i][3],r,pw):d.text((x,yy),l,font=r,fill='#555555');yy+=21
            if yy>y+ph+th:print('matn sigmadi',i+1,yy-y-ph-th)
        page.save(f'{OUT}/varaq_{n//6+1}.jpg',quality=88)
    print('kadr',len(S),'sekund',start[-1],'gap belgisi',sum(len(s[2].split(':',1)[-1]) for s in S))
if __name__=='__main__':
    for i in ([int(a)-1 for a in sys.argv[1:]] or range(len(S))):render(i)
    sheets()
