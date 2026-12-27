# Skrinshotlardagi ruscha yozuvlar o'rniga o'zbekcha
from PIL import Image,ImageDraw,ImageFont
import numpy as np
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def patch(im,b,txt='',sz=12,col='#fff',al='c',f=FB,flat=None):
    a=np.array(im).astype(float);x0,y0,x1,y1=map(int,b)
    if flat: a[y0:y1,x0:x1]=flat
    else:
        t=a[y0-2:y0,x0:x1].mean((0,1));u=a[y1:y1+2,x0:x1].mean((0,1));k=np.linspace(0,1,y1-y0)[:,None,None];a[y0:y1,x0:x1]=t*(1-k)+u*k
    im=Image.fromarray(a.astype(np.uint8));d=ImageDraw.Draw(im);F=ImageFont.truetype(f,int(sz))
    if txt:
        w=d.textlength(txt,font=F)
        if w>x1-x0 and al=='c':F=ImageFont.truetype(f,max(8,int(sz*(x1-x0)/w)));w=d.textlength(txt,font=F)
        d.text(((x0+x1-w)/2 if al=='c' else x0,(y0+y1)/2),txt,font=F,fill=col,anchor='lm')
    return im
i=Image.open('img/pass.jpg').convert('RGB');k=1.6;P=lambda b:[q*k for q in b]
for b,t,s in [((440,52,702,72),'MAVSUM TUGASHIGA OZ QOLDI',18),((470,77,690,91),'Premium mukofotlar',15),((452,162,694,178),'Mavsumiy paketni oching!',15),((790,53,888,90),'YUTUQ BANKI',24),
 ((290,244,334,258),'SKAUT',15),((362,244,404,258),'SHIFOKOR',14),((590,244,630,258),'SHIFOKOR',14),((644,244,717,258),'KUCHAYTIRISH',14),((727,240,770,260),'',8),
 ((172,261,226,271),'TANLANG',10),((322,261,374,271),'TANLANG',10),((470,261,524,271),'TANLANG',10),((618,261,672,271),'TANLANG',10),((187,276,240,292),'YOPIQ',16),((337,276,390,292),'YOPIQ',16),((485,276,538,292),'YOPIQ',16),((634,276,686,292),'YOPIQ',16),
 ((128,370,270,384),'QALPOQ',16),((290,370,405,384),'ORZU OCHKOSI',16),((470,370,522,384),'SKAUT',16),((590,370,702,384),'TEXNIKA USTOZI',16),((806,278,868,294),'HOZIR',20),((778,352,894,373),'',8)]: i=patch(i,P(b),t,s*1.05)
i=patch(i,P((505,125,645,154)),'OCHISH',26,flat=(106,196,52));i=patch(i,P((101,60,122,300)),flat=(43,86,190));i=patch(i,P((99,312,123,412)),flat=(150,163,205))
i.crop([int(q) for q in P((98,8,903,418))]).save('img/pass_uz.jpg',quality=93)
g=Image.open('img/insta.png').convert('RGB');k=1170/460;o=1020;bg=(11,15,20)
for b,t,s,c,al,f in [((1165,197,1262,217),'post',38,'#fff','l',FR),((1273,197,1375,217),'obunachi',36,'#fff','l',FR),((1274,175,1360,196),'205 ming',44,'#fff','l',FB),((1384,197,1464,217),'obuna',36,'#fff','l',FR),((1038,248,1100,268),'Bloger',38,'#8a8f98','l',FR),((1038,312,1195,331),'',30,'#fff','l',FB),((1254,335,1330,354),'va yana 1',36,'#fff','l',FB),((1158,376,1229,392),'',30,'#fff','l',FR)]:
    g=patch(g,[(b[0]-o)*k,b[1]*k,(b[2]-o)*k,b[3]*k],t,s,c,al,f,flat=bg)
g=patch(g,[(1060-o)*k,420*k,(1205-o)*k,442*k],"Obuna bo‘lish",40,flat=(74,93,249));g=patch(g,[(1262-o)*k,420*k,(1390-o)*k,442*k],"Xabar",40,flat=(37,41,46))
a=g.resize((760,int(g.height*760/g.width)));a.save('img/insta_uz.jpg',quality=92)
W=Image.new('RGB',(1900,1000));p=Image.open('img/pass_uz.jpg');W.paste(p.resize((1280,int(p.height*1280/p.width))),(0,0));W.paste(a.resize((460,int(a.height*460/a.width))),(1300,0));W.save('/tmp/claude-0/s/774404959683/scratchpad/v.png')
