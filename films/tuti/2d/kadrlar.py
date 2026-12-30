"""Kadrlar ro'yxati: (bo'lim, joy, kamera, holat) + izoh."""
from zapas import *
SHOTS=[]
def S(act,title,note,cam_name,sec,set,cam,**k):
    SHOTS.append(dict(act=act,title=title,note=note,camn=cam_name,sec=sec,set=set,cam=cam,**k))
def P(**k): return k
M=P
C=(.6,0,.86); PP=(.6,0,1.05)
wide=((0,-4.6,1.7),(0,.2,1.15),34)
def head(d=.9,dx=0,dz=0,l=65): return ((.6+dx,-d,1.43+dz),(.6,0,1.39),l)
AT=(-.55,.15,0)

A1="1. QAFAS"
S(A1,"Qora ekran, bitta pat","Qorong'ida yashil pat asta aylanib tushadi. Nomi chiqadi: TO'TI.","Makro, qimirlamaydi",4,'black',((0,-1,.13),(0,0,.13),70),
  txl=1,txt=[("TO'TI",520,150,0),("Rumiy hikoyasi asosida",600,46,1)],feathers=[((0,0,0),1,(0,0,20))],extra=lambda: light('AREA',(.6,-.8,.8),12,(1,.85,.6),.5,(0,0,.1)))
S(A1,"Savdogar uyi","Tong. Derazadan oltin nur, gilam, o'rtada zarhal qafas.","Umumiy, sekin yaqinlashadi",5,'house',((0,-6.2,2.3),(0,.4,1.25),32),p=[P()])
S(A1,"Panjara soyasi","Qafas va uning orqasida panjarali deraza: ikki qavat panjara.","O'rta, pastroqdan",4,'house',((1.25,-2.0,1.05),(.35,.2,1.3),45),p=[P(rz=-20,head=(0,0,-20))])
S(A1,"Ko'zlar","To'ti derazadan tashqariga qaraydi. Ko'zida nur.","Juda yaqin",3,'house',head(.8,.12,0,80),p=[P(rz=25,look=(.6,.3))],dof=1.2)
S(A1,"Tashqarida qushlar","To'ti nigohi: panjara ortida osmon va uchayotgan qushlar.","To'ti ko'zi bilan (POV)",4,'house',((-.3,.3,1.55),(-1.45,3.0,1.95),40),cage=None,
  extra=lambda:[parrot((-1.75+i*.45,3.1,1.65+.28*(i%2)),60,.45,wing=1) for i in range(3)])
S(A1,"Qanot yozmoqchi","Qanotini yoyadi, sim tegib qoladi. Kichik zarba tovushi.","Yaqin, old tomondan",3,'house',((.6,-1.6,1.25),(.6,0,1.22),60),p=[P(wing=.75,eye=.6,brow=-1)])
S(A1,"Boshini egadi","Qanotini yig'adi, yumadi. Jimlik.","Yuqoridan (kichik, qamalgan)",4,'house',((.6,-1.2,2.5),(.6,0,1.05),55),p=[P(head=(22,0,0),eye=.35,brow=-1.4)])
S(A1,"Savdogar keladi","Qafasga qo'l uzatadi. To'ti darrov jonlanadi.","O'rta, ikkalasi yondan",4,'house',((.1,-3.0,1.55),(.1,0,1.3),45),
  m=[M(at=AT,rz=55,rh=(.18,-.25,1.2),mood=.7,head=(8,0,0))],p=[P(rz=-35)])
S(A1,"Mehr","Barmog'i bilan qafas simiga tegadi, to'ti boshini suykaydi.","Yaqin: barmoq va to'ti",4,'house',((.0,-1.35,1.45),(.45,0,1.28),75),
  m=[M(at=(-.2,.1,0),rz=60,rh=(.36,-.22,1.3),mood=1)],p=[P(rz=-55,head=(0,22,0),eye=.2)],dof=1.6)

A2="2. SAFAR OLDIDAN"
S(A2,"Safar tayyorgarligi","Hovlida yuklangan tuyalar. Savdogar Hindistonga yo'l oladi.","Umumiy",4,'court',((0,-8.5,2.4),(0,1,1.4),35),
  camels=[dict(loc=(-2.6,1.2,0),sc=.95),dict(loc=(2.5,1.8,0),rz=180,sc=.9)],m=[M(at=(.0,0,0),rz=0,mood=.5,rh=(.55,-.2,1.5))])
S(A2,"Qanday sovg'a?","Savdogar qafas oldida qo'l yozib so'raydi: senga nima olib kelay?","Yelka ortidan (savdogar)",4,'house',((-1.75,.62,1.9),(.42,-.1,1.32),46),
  m=[M(at=AT,rz=65,rh=(.05,-.35,1.25),lh=(-.3,-.35,1.2),mood=.7)],p=[P(rz=-70)])
S(A2,"To'ti o'ylaydi","Sovg'a so'ramaydi. Derazaga, keyin egasiga qaraydi.","Yaqin, yonboshdan",4,'house',head(1.0,-.35,.02,70),p=[P(rz=-50,head=(0,0,-30),eye=.75,look=(-.5,.4))],dof=1.4)
S(A2,"Bitta pat","Tumshug'i bilan o'z patini yulib, simdan tashqariga uzatadi: salomim shu.","Juda yaqin: tumshuq va pat",4,'house',((.2,-1.25,1.40),(.52,-.1,1.33),75),
  p=[P(rz=-30,head=(12,0,0),eye=.5,beak=.6)],beakhold=1,feathers=[((.50,-.27,1.14),.6,(0,-62,0))],dof=1.4)
S(A2,"Pat kaftda","Savdogar patni kaftiga oladi, hayron. To'ti qafasni va uzoqni ko'rsatadi.","Tik tepadan: kaft, pat",4,'house',((-.02,-.6,2.45),(.08,-.22,1.2),60),
  m=[M(at=(-.55,.2,0),rz=55,rh=(.1,-.25,1.2),mood=0,head=(20,0,0))],p=[P(rz=-60,wing=.4)],feathers=[((.03,-.29,1.25),.7,(0,70,30))],hold=1)
S(A2,"Xayrlashuv","Savdogar qo'l ko'tarib xayrlashadi. To'ti ortidan qarab qoladi.","To'ti ortidan, qafas ichidan",4,'house',((.95,1.65,1.6),(-.08,-.2,1.32),34),
  m=[M(at=(-.95,-.5,0),rz=-30,mood=.4,rh=(-.9,-.9,1.7))],p=[P(rz=-110)])

A3="3. YO'L"
S(A3,"Karvon","Cheksiz qumlar, uchta tuya. Quyosh tik.","Juda umumiy",5,'desert',((1,-15,3.6),(-.8,0,2.3),37),
  camels=[dict(loc=(-4,0,0)),dict(loc=(-.5,0,0),sc=.95),dict(loc=(3,0,0),sc=.9)],m=[M(at=(-6,0,0),rz=-90,mood=0)])
S(A3,"Belbog'dagi pat","Har qadamda pat silkinadi: omonat esida.","Yaqin, yurish bilan birga",3,'desert',((.55,-1.35,1.15),(0,0,1.03),70),
  m=[M(at=(0,0,0),rz=0,mood=0)],feathers=[((.13,-.245,.9),.75,(0,22,0))])
S(A3,"Quyosh botadi","Karvon qora soya bo'lib o'tadi. Kunlar almashadi.","Pastdan, soya shakllar",4,'desert:dusk',((0,-14,.9),(0,0,2.6),40),
  camels=[dict(loc=(-3,0,0)),dict(loc=(.5,0,0)),dict(loc=(4,0,0),sc=.9)])

A4="4. HINDISTON"
S(A4,"Yashil dunyo","Ulkan daraxtlar, gullar. Ranglar birdan portlaydi, qush ovozlari.","Umumiy, pastdan ko'tariladi",5,'india',((0,-9,1.4),(0,2,2.6),32),
  p=[P(at=(0,0,2.04),sc=.9),P(at=(1.1,.05,2.08),sc=.85,rz=30),P(at=(-1.3,.7,1.98),sc=.85,rz=-25)])
S(A4,"Erkin to'tilar","To'tilar uchib, quvlashadi. Qafas yo'q, chegara yo'q.","O'rta, uchish bilan birga",4,'india',((0,-4.2,3.0),(0,0,2.8),40),
  p=[P(at=(-1.1,-.3,2.6),rz=60,wing=1,sc=.9),P(at=(.2,0,3.1),rz=40,wing=.7,sc=.8),P(at=(1.2,.3,2.45),rz=70,wing=1,sc=.75)])
S(A4,"Savdogar kiradi","Charchagan savdogar boshini ko'taradi.","Juda pastdan, gullar orasidan",3,'india',((.2,-3.4,.25),(-.6,-.5,1.55),35),
  m=[M(at=(-.8,-.8,0),rz=20,mood=.3,head=(-20,0,0))])
S(A4,"Shoxdagi to'tilar","Bir nechta to'ti unga qiziqib qaraydi.","Savdogar ko'zi bilan, pastdan",3,'india',((-.6,-1.9,1.2),(.2,0,2.25),45),
  p=[P(at=(-.45,0,2.02),head=(20,0,12)),P(at=(.25,0,2.04),head=(22,0,-8),rz=-10),P(at=(.95,.05,2.08),head=(20,12,0))])
S(A4,"Pat va salom","U patni balandga ko'taradi va qafasni qo'li bilan chizib ko'rsatadi.","Yuqoridan, to'ti yelkasidan",4,'india',((.55,.75,2.75),(-.9,-.75,1.6),40),
  p=[P(at=(.15,0,2.03),rz=-50,sc=.85)],m=[M(at=(-.9,-.85,0),rz=30,rh=(-.45,-.8,2.05),mood=-.3,head=(-18,0,0))],feathers=[((-.45,-.8,2.09),.9,(0,10,0))])
S(A4,"Keksa to'ti eshitadi","Bitta to'ti qotib qoladi. Patga uzoq qaraydi.","Juda yaqin",4,'india',((.0,-1.0,2.38),(0,0,2.34),80),
  p=[P(at=(0,0,2.03),sc=.85,look=(-.6,-.5),eye=.9,brow=-1)],dof=1.0)
S(A4,"Titroq","Butun tanasi titraydi, patlari hurpayadi. Kuylash to'xtaydi.","Yaqin, kamera qiyshayadi",3,'india',((.1,-1.5,2.35),(0,0,2.28),70),roll=9,
  p=[P(at=(0,0,2.03),sc=.85,puff=1.25,eye=.25,wing=.35,beak=.8)],dof=1.4)
S(A4,"Qulash","Shoxdan orqaga yiqiladi. Vaqt sekinlashadi, ovoz o'chadi.","Yondan, sekin harakat",3,'india',((-.3,-3.0,1.7),(.05,-.1,1.55),50),
  p=[P(at=(.1,-.1,1.35),lie=.7,eye=.05,wing=.6,sc=.85),P(at=(.9,.05,2.08),head=(25,0,0),brow=-1)],
  feathers=[((-.05,-.2,1.9),.5,(30,60,0)),((.3,-.1,2.1),.4,(0,-70,0))])
S(A4,"Yerda","Qimirlamaydi. Yonida o'zi olib kelgan pat.","Tik tepadan (Fugu taxtasidek)",4,'india',((0,-.5,1.9),(0,-.3,0),60),
  p=[P(at=(.1,-.3,.02),lie=1,eye=.02,sc=.9,beak=.5,dull=True)],feathers=[((-.2,-.45,.19),.8,(90,-60,0))])
S(A4,"Aybdorlik","Savdogar tiz cho'kadi, yuzida afsus: men o'ldirdim.","Yaqin, yuz",4,'india',((-.35,-2.3,1.12),(-.55,-.6,.98),62),
  m=[M(at=(-.6,-.6,0),rz=10,sit=1,mood=-1,head=(18,0,0),mouth=.5,rh=(-.42,-.98,.42),lh=(-.72,-1.0,.42))],dof=1.6)
S(A4,"Sukunat","Daraxtdagi to'tilar jim qarab turadi. Savdogar kichkina, yolg'iz.","Juda balanddan",4,'india',((1.5,-4,6.5),(0,-.3,.6),35),
  p=[P(at=(.3,-.5,.02),lie=1,eye=0,dull=True),P(at=(0,0,2.04),head=(30,0,0)),P(at=(1.1,.05,2.08),head=(30,0,20))],m=[M(at=(-.6,-.4,0),rz=55,sit=1,mood=-1,head=(25,0,0))])

A5="5. QAYTISH"
S(A5,"Og'ir yo'l","Karvon qaytadi. Osmon xira, savdogar boshi egik.","Umumiy, teskari yo'nalish",4,'desert:dusk',((-1,-13,3.2),(0,0,1.7),40),
  camels=[dict(loc=(2.5,0,0),rz=180),dict(loc=(5.5,0,0),rz=180,sc=.9)],m=[M(at=(0,0,0),rz=90,mood=-1,head=(25,0,0))])
S(A5,"To'ti kutadi","Uyda to'ti eshik tovushini eshitib sakraydi: javob keldi!","Yaqin, quvnoq",3,'house',head(1.25,.1,0,60),p=[P(wing=.6,beak=.7,rz=12)])
S(A5,"Sovg'alar","Savdogar boshqalarga sovg'a beradi, lekin qafasga qaramaydi.","Umumiy, qafas old planda",4,'house',((1.9,-1.9,1.55),(-.5,.2,1.2),35),
  m=[M(at=(-1.5,.2,0),rz=-70,mood=-.6,head=(14,0,0),rh=(-2.0,0,1.15))],p=[P(rz=-70)],dof=2.0)
S(A5,"Kutayotgan nigoh","To'ti boshini qiyshaytirib so'raydi: meniki-chi?","To'g'ri kameraga",4,'house',head(1.05,0,0,75),p=[P(head=(0,20,0),look=(0,.2))],dof=1.4)
S(A5,"Aytolmaydi","Savdogar bosh chayqaydi, ko'zini olib qochadi.","Simlar orasidan, yuzga",3,'house',((.95,-.62,1.68),(-.5,.15,1.58),55),
  m=[M(at=AT,rz=40,mood=-.8,head=(10,0,-35),eye=.5)],p=[],dof=2.0)
S(A5,"Qayta so'raydi","To'ti simni tumshug'i bilan uradi: ayt!","Yondan, ikkalasi",3,'house',((.05,-2.5,1.5),(.0,0,1.35),50),
  m=[M(at=AT,rz=60,mood=-.6,head=(5,0,-10))],p=[P(rz=-75,wing=.5,beak=.8,brow=-1.2)])
S(A5,"Voqea qo'l bilan","Daraxt, to'ti, qulash: savdogar barmog'ini yiqilgandek tushiradi.","Devordagi katta soya",5,'house:night',((-.3,-3.4,1.5),(-.2,.6,1.45),38),
  m=[M(at=(-.55,.25,0),rz=45,mood=-1,rh=(.05,-.1,1.75),lh=(-.2,-.35,1.0),mouth=.6)],p=[P(rz=-60)])
S(A5,"Eshitadi","To'tining ko'zi asta kattalashadi. Ichida o'sha daraxt aks etadi.","Juda yaqin: faqat ko'z",4,'house:night',((.45,-.55,1.37),(.56,-.05,1.34),95),
  p=[P(look=(-.3,0),brow=-.5,refl=True)],dof=.9)

A6="6. \"O'LIM\""
S(A6,"Titroq qaytadi","Xuddi Hindistondagi o'sha titroq, endi qafas ichida.","Qiyshiq kadr, o'sha rakurs",3,'house:cold',((.7,-1.5,1.33),(.6,0,1.26),70),roll=9,
  p=[P(puff=1.25,eye=.25,wing=.35,beak=.8)])
S(A6,"Yiqiladi","Tayoqdan orqaga qulaydi. Barcha tovush uziladi.","Yaqin, sekin",3,'house:cold',((.6,-1.6,1.15),(.6,0,1.1),60),p=[P(at=(.66,0,.99),lie=.75,eye=.05,wing=.55)],
  feathers=[((.45,-.1,1.4),.4,(20,50,0))])
S(A6,"Qafas tubida","Oyoqlari qotgan. 4 soniya to'liq jimlik.","Tik tepadan, panjara orqali",4,'house:cold',((.6,-.55,2.35),(.6,-.02,.9),65),
  p=[P(at=(.7,0,.88),lie=1,eye=.0,beak=.5,dull=True)])
S(A6,"Faryod","Savdogar qafasni quchoqlaydi, sallasi qiyshayadi.","Pastdan, yuz va qafas",4,'house:cold',((1.1,-2.2,.75),(.15,.1,1.35),45),
  m=[M(at=(-.15,.3,0),rz=50,mood=-1,mouth=1,eye=.15,head=(-18,0,0),lh=(.35,.2,1.3),rh=(.55,-.3,1.3),tear=True)],p=[P(at=(.7,0,.88),lie=1,eye=0,dull=True)])
S(A6,"Ko'z yoshi","Bir tomchi yosh. Ichida o'zi bilgan haqiqat: men sababchiman.","Juda yaqin: ko'z",3,'house:cold',((-.2,-.75,1.7),(-.48,.1,1.66),110),
  m=[M(at=AT,rz=30,mood=-1,eye=.62,tear=2)],dof=1.2)
S(A6,"Eshik ochiladi","Endi qafasning keragi yo'q: qulfni ochadi. Chiq etgan tovush.","Makro: qulf va qo'l",4,'house:cold',((.78,-1.75,1.32),(.44,-.3,1.10),72),
  m=[M(at=(-.2,-.05,0),rz=55,mood=-1,rh=(.56,-.44,1.10))],cage=dict(door=.35),p=[P(at=(.7,0,.88),lie=1,eye=0,dull=True)],dof=1.8)
S(A6,"Kaftda","Jonsiz qushni ehtiyot bilan olib chiqadi.","O'rta, sokin",4,'house:cold',((.1,-2.5,1.6),(.05,-.1,1.38),50),
  m=[M(at=(-.45,.1,0),rz=45,mood=-1,head=(22,0,0),rh=(.05,-.32,1.2),lh=(-.12,-.38,1.18))],cage=dict(door=1),p=[P(at=(.02,-.38,1.2),lie=1,eye=0,dull=True,sc=.75)])
S(A6,"Deraza tokchasi","Qushni ochiq deraza tokchasiga qo'yib, yuz o'giradi.","Ichkaridan, nurga qarshi",4,'house:cold',((.3,-2.6,1.45),(-1.1,1.9,1.15),45),
  cage=dict(door=1),m=[M(at=(-.45,.9,0),rz=30,mood=-1,head=(25,0,20))],p=[P(at=(-1.35,2.05,.76),lie=1,eye=0,dull=True,sc=.85)],
  extra=lambda: box((-1.35,2.1,.73),(1.7,.35,.05),mat('wd','5a3318',.5)))

A7="7. UYG'ONISH"
S(A7,"Bitta ko'z","Jimlikda to'tining bir ko'zi ochiladi. Ranglar issiqlasha boshlaydi.","Juda yaqin, profil",3,'house',((-1.62,1.0,1.12),(-1.52,2.05,.9),62),cage=dict(door=1),
  p=[P(at=(-1.35,2.05,.76),lie=1,eye=.55,sc=.85,look=(.5,0))],extra=lambda: box((-1.35,2.1,.73),(1.7,.35,.05),mat('wd','5a3318',.5)),dof=1.0)
S(A7,"Qanot!","Bir siltanishda havoga ko'tariladi. Musiqa portlaydi.","Pastdan, tez",2,'house',((-.3,-.6,.7),(-.95,1.4,1.75),32),cage=dict(door=1),
  p=[P(at=(-1.0,1.2,1.6),rz=20,wing=1,sc=1.0,tilt=-18,beak=.6)],feathers=[((-.8,1.1,1.15),.5,(30,60,0))])
S(A7,"Savdogar qaytib qaraydi","Og'zi ochiq qoladi.","Yuz, keskin yaqinlashish",3,'house',((-.1,-1.7,1.65),(-.45,.2,1.66),70),
  cage=dict(door=1),m=[M(at=AT,rz=10,mood=.2,mouth=1,eye=1,head=(-10,0,0))],dof=1.6)
S(A7,"Eng baland shox","Xona ichida aylanib, deraza tepasidagi to'singa qo'nadi.","Savdogar ko'zi bilan, pastdan",4,'house',((-.4,-1.6,.9),(-.7,1.4,2.45),35),cage=dict(door=1),
  p=[P(at=(-.6,1.3,2.35),head=(25,0,0),sc=.9,rz=-10)],extra=lambda: tube([(-2.6,1.3,2.33),(1.4,1.3,2.33)],.055,mat('wd','5a3318',.5)))
S(A7,"Sir ochiladi","To'ti pastga qaraydi: do'stim o'lmadi, menga yo'l ko'rsatdi.","Yaqin, to'ti tepada",4,'house',((-.45,.1,2.35),(-.6,1.3,2.62),70),cage=None,
  p=[P(at=(-.6,1.3,2.35),sc=.9,rz=8,head=(18,8,0),beak=.5,eye=.8)],extra=lambda: tube([(-2.6,1.3,2.33),(1.4,1.3,2.33)],.055,mat('wd','5a3318',.5)))
S(A7,"Xotira","Hindistondagi to'ti yiqilgan joyida sekin ko'zini ochib, qisib qo'yadi.","Xotira: yerdan, yumshoq",3,'india',((.0,-1.45,.45),(.02,-.3,.14),70),
  p=[P(at=(.1,-.3,.02),lie=1,eye=.6,sc=.9)],dof=.9,ev=.6)
S(A7,"Ovozing qafasing","To'ti sayraydi, keyin tumshug'ini yopadi va qafasni ko'rsatadi: jim bo'lgan qutuladi.","Qafas old planda, to'ti ortda",4,'house',((1.05,-1.55,1.0),(.1,.5,1.7),35),
  cage=dict(door=1),p=[P(at=(-.6,1.3,2.35),sc=.9,rz=20,wing=.35,head=(20,0,15))],extra=lambda: tube([(-2.6,1.3,2.33),(1.4,1.3,2.33)],.055,mat('wd','5a3318',.5)),dof=2.2)
S(A7,"Xayr","Savdogar qo'lini ko'ksiga qo'yib ta'zim qiladi. Endi u ham tushundi.","O'rta, yondan",4,'house',((-3.0,-1.6,1.3),(-.5,.55,1.75),38),
  m=[M(at=(-.55,.1,0),rz=170,mood=.4,lean=12,head=(-25,0,0),eye=.6,rh=(-.55,.32,1.3))],p=[P(at=(-.6,1.3,2.35),sc=.9,rz=0,head=(30,0,0))],
  cage=dict(door=1),extra=lambda: tube([(-2.6,1.3,2.33),(1.4,1.3,2.33)],.055,mat('wd','5a3318',.5)))

A8="8. OZODLIK"
S(A8,"Derazadan chiqish","Ravoqdan oq nurga uchib chiqadi.","Orqasidan, nur oqartiradi",3,'sky',((0,-3.2,1.2),(0,1,1.45),40),
  p=[P(at=(0,0,1.1),rz=180,wing=1,sc=1.0,tilt=10)],extra=lambda: wall_with_arch(.7,-5,5,4.5,0,-.3,1.9,2.6,mat('wall','7a5038',.9)))
S(A8,"Osmon","Birinchi marta chegarasiz ko'k. Panjara soyasi yo'q.","Juda keng, kamera aylanadi",5,'sky',((-.8,-5,.7),(0,1,1.5),30),
  p=[P(at=(0,0,1.25),rz=-35,wing=1,sc=1.0,beak=.6,tilt=-8)])
S(A8,"Shamol","Ko'zini yumib, shamolga o'zini tashlaydi.","Yaqin, birga uchadi",4,'sky',((.25,-1.7,1.55),(0,0,1.4),55),
  p=[P(at=(0,0,1.1),wing=1,eye=.0,sc=1.0,head=(-8,0,0))])
S(A8,"Sharqqa","Quyosh botayotgan tomonga, do'stlari yoniga.","Umumiy, uzoqlashadi",5,'sky:sunset',((0,-9,1),(0,0,1.8),45),
  p=[P(at=(.3,0,1.6),rz=150,wing=1,sc=.8),P(at=(2.1,8,2.6),rz=150,wing=.7,sc=.8),P(at=(2.9,8.5,2.3),rz=150,wing=1,sc=.8)])
S(A8,"Bo'sh qafas","Ochiq eshik, qimirlayotgan tayoq. Ichida bitta pat.","Birinchi qafas rakursi",5,'house',((1.25,-2.0,1.05),(.35,.2,1.3),45),cage=dict(door=1),
  feathers=[((.55,-.05,.89),.8,(0,90,25))])
S(A8,"Savdogar va eshik","Eshikni yopmaydi. Patni olib, ochiq derazaga qarab o'tiradi. Qorong'ilashadi.","Orqadan, umumiy",6,'house',((.3,-4.6,2.0),(-.5,.8,1.05),38),
  cage=dict(door=1),m=[M(at=(-.7,.2,0),rz=165,sit=1,mood=.5,head=(-8,0,0))],ev=-.1)
S(A8,"So'nggi kadr","Qora ekranda pat yuqoriga ko'tariladi. Yozuv: Jaloliddin Rumiy, \"Masnaviy\".","Makro",5,'black',((0,-1,.13),(0,0,.16),70),
  txl=1,txt=[("Jaloliddin Rumiy",520,78,0),("\"Masnaviy\"",596,56,1)],feathers=[((.06,0,.05),1,(0,-25,0))],extra=lambda: light('AREA',(.6,-.8,.8),12,(1,.85,.6),.5,(0,0,.1)))
