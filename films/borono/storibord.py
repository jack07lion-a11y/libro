"""BORONO treyleri: tartib, naqlchi matni, subtitr. python3 storibord.py board [n..] | video [n..]"""
import olam,zarba;from qon import *;from olam import olam as _
NQ,OT,PD,JP,BL="Naqlchi","Ota","Podshoh","Jirkanchlar shohi","Bola"
# (kadr nomi, kim gapiradi, matn ('|' = subtitr almashadi), sekund); '#' = bo'lim
T=[("#I. NAFAS",),("Ko'z",NQ,"Har bir o'qning ortida bir hikoya yotadi...",4.6),("Ip",None,"",2.),
("#II. DUNYO",),("Yosh dunyo",NQ,"Dunyo hali yosh, yo'llari izsiz edi.|Tetis ummoni bag'rida esa bir yurt gullardi: Borono.",8.6),
("Qorli cho'qqilar",NQ,"Bir chekkasida qor erimasdi...",2.8),("Oltin sahro",NQ,"...bir chekkasida quyosh botmasdi.",2.8),("Port o'lkasi",NQ,"Yetti o'lka. Ikki yuz ellik million jon.",3.8),
("Adolat saroyi",NQ,"Ular faqat bitta narsaga bosh egardi: adolatga.|Poytaxtini ham shunday atashdi: Adlan, adolat shahri.",7.8),
("#III. OSMONDAN KELGANLAR",),("Tushgan yulduz",NQ,"Ummonning narigi qirg'og'ida esa sodda bir xalq yashardi.|Ularning na davlati, na devori bor edi.",7.4),
("Tabassum so'nadi",NQ,"Va nogoh... osmon yorildi.",3.4),("Osmon yorildi",NQ,"Yulduzlar orasidan o'zga sayyoraliklar tushdi.|Beaql. Berahm. Ular o'zlarini ham Jirkanch deb atashardi.",8.4),
("Oyoq",None,"",2.4),("Chodir matosida",NQ,"Hech kimga rahm qilmadilar.",3.6),("Qizil suv",NQ,"Daryolar qizil oqdi.",4.),("Bo'sh chodirlar",NQ,"Va bir xalq yer yuzidan o'chdi. Nomi ham qolmadi.",5.),
("#IV. JIRKANCHLAR",),("Qabila qabilaga",NQ,"O'ldirishga hech kim qolmagach, bir-birini o'ldira boshladilar.",5.2),
("Oxirgi olim",NQ,"Olimlarini o'zlari so'ydilar. Yulduzlardan kelgan aql o'sha kecha o'chdi.",5.6),
("Tosh va tayoq",NQ,"Osmonni kezganlar tosh va tayoq bilan qoldi.",4.6),
("Uch ko'z",NQ,"Toki ular orasidan bittasi chiqmaguncha...",2.8),("Zug'um",NQ,"Kuchli. Ayyor. Uning ismi Zug'um edi.|Qabilalarni birin-ketin tiz cho'ktirib, bitta mushtga aylantirdi.",7.4),
("Yuz yil",NQ,"Yuz yil o'choqlar so'nmadi. Yuz yil ular ko'paydi.",6.),("Millionlar",JP,"Dengiz ortida... hali tirik yurt bor!",5.),
("Bolg'a",None,"",.75),("Yelkan",None,"",.75),("Tumshuq",None,"",.75),
("#V. BEXABAR YURT",),("Ota va o'g'il",NQ,"Borono esa bu haqda hech narsa bilmasdi.",5.),("Birinchi saboq",OT,"Nafasingni ushla, o'g'lim. Kut. Va... qo'yib yubor.",5.2),("O'q uchdi",None,"",.9),("Tetis ustida",None,"",4.2),
("Bola ko'rmayapti",None,"",5.2),("Olma",None,"",2.2),("#VI. BIRINCHI QON",),("Birinchi qon",BL,"Ota-a-a!",3.8),("Otaning ko'zi",None,"",3.2),
("#VII. LASHKAR",),("Mash'allar",NQ,"O'sha kecha yetti o'lkaning tog'larida olov yondi.",4.2),
("Yetti qo'l, bitta xarita",PD,"Har biringizning o'z yo'lingiz bor. Lekin yurtimiz bitta!",5.4),
("Sanoqsiz",NQ,"Dehqon o'rog'ini, temirchi bolg'asini qo'yib keldi. Va ular ham sanoqsiz edi.",6.8),
("Podshoh so'zi",PD,"Bugun ortimizda dengiz emas, onalarimiz turibdi!",4.2),
("#VIII. JANG",),("Ikki daryo",None,"",4.4),("O'q yomg'iri",PD,"Oting!",2.4),("Tegdi",None,"",2.4),("Qush ko'zi",None,"",5.2),("Otliqlar",None,"",3.),("Bosh",None,"",3.6),("Qo'l",None,"",3.4),
("#IX. NAFAS",),("Kamon tortiladi",OT,"Nafasingni ushla...",3.),("Yana o'sha ko'z",OT,"...va qo'yib yubor.",2.8),("O'q bizga",None,"",.7),("BORONO",NQ,"Borono. Vatan uchun.",5.)]
D={s['name']:s for s in SHOTS};S=[]
for r in T:
    if len(r)==1:pt=r[0][1:];continue
    n,who,t,sec=r;d=D[n];d.update(who=who,txt=t,sec=sec,part=pt);S.append(d)
IX=[SHOTS.index(d) for d in S];HERE=os.path.dirname(os.path.abspath(__file__));TMP=os.environ.get('OUT','/tmp/borono');os.makedirs(TMP,exist_ok=True)
SF='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def sub(im,t):
    """kinematografik subtitr: pastda, soyali, ko'pi bilan 2 qator"""
    if not t:return im
    h,w=im.shape[:2];a=np.dstack([im,np.full((h,w),255,np.uint8)]).copy();sf=skia.Surface(a);cv=sf.getCanvas();k=w/1920;cv.scale(k,k);f=skia.Font(skia.Typeface.MakeFromFile(SF),40);W_=t.replace("'",'’').split();full=' '.join(W_);L=[full]
    if f.measureText(full)>1180:
        i=min(range(1,len(W_)),key=lambda i:abs(f.measureText(' '.join(W_[:i]))-f.measureText(' '.join(W_[i:]))));L=[' '.join(W_[:i]),' '.join(W_[i:])]
    cv.drawPath(R(0,800,1920,280),fillp('#ffffff',shader=skia.GradientShader.MakeLinear([skia.Point(0,800),skia.Point(0,1080)],[0x00000000,0xB0000000])))
    for j,l in enumerate(L):x=960-f.measureText(l)/2;y=1012-(len(L)-1-j)*54;cv.drawString(l,x,y+3,f,fillp('#000000',.9,5));cv.drawString(l,x,y,f,fillp('#fdf6e6'))
    del cv,sf;return a[...,:3]
def cap(s,t):
    P=s['txt'].split('|');L_=np.cumsum([len(p) for p in P]);return P[min(int(np.searchsorted(L_,t/s['sec']*L_[-1])),len(P)-1)]
def key(j):
    s=S[j];o=Shot(IX[j],1440);t=s.get('kt',s['key']*s['sec']);cv2.imwrite(f'{TMP}/k{j:02d}.png',sub(o.frame(t),cap(s,t))[...,::-1])
    for i,t in enumerate(s.get('faza',())):cv2.imwrite(f'{TMP}/k{j:02d}_{i}.png',cv2.resize(o.frame(t),(720,405),interpolation=cv2.INTER_AREA)[...,::-1])
def seg(j):
    s=S[j];o=Shot(IX[j],1280);n=round(s['sec']*FPS);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{o.w}x{o.h}','-r',str(FPS),'-i','-','-threads','1','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',f'{TMP}/s{j:02d}.mp4'],stdin=subprocess.PIPE)
    for f in range(n):p.stdin.write(sub(o.frame(f/FPS),cap(s,f/FPS)).tobytes())
    p.stdin.close();assert p.wait()==0
def board():
    from PIL import Image,ImageDraw,ImageFont
    F=lambda z,b=1:ImageFont.truetype(SF if b else SF.replace('-Bold',''),z);w,h=1000,562;st=np.r_[0,np.cumsum([s['sec'] for s in S])];n=8;rd=lambda f,sz:Image.open(f'{TMP}/{f}.png').resize(sz,Image.LANCZOS)
    def wrap(d,t,f):
        o=[];l=''
        for x in t.split():
            if d.textlength(l+' '+x,font=f)>w:o.append(l);l=x
            else:l=(l+' '+x).strip()
        return o+[l]
    for a in range(0,len(S),n):
        pg=Image.new('RGB',(w+60,9000),'#0d0a12');d=ImageDraw.Draw(pg);y=30
        for i in range(a,min(a+n,len(S))):
            s=S[i];pg.paste(rd(f'k{i:02d}',(w,h)),(30,y));y+=h+6
            if s.get('faza'):
                for j,t in enumerate(s['faza']):pg.paste(rd(f'k{i:02d}_{j}',(247,139)),(30+j*251,y));d.text((36+j*251,y+116),('1. zarbadan oldin','2. tig\' kiradi','3. qon otiladi','4. oqadi, yig\'iladi')[j],font=F(14),fill='#ffffff',stroke_width=2,stroke_fill='#000000')
                y+=145
            y+=4;d.text((30,y),f"{i+1}. {s['name']}",font=F(27),fill='#ffd98a');r=f"{int(st[i])//60}:{st[i]%60:04.1f}  ({s['sec']:g} s)  {s['part']}";d.text((30+w-d.textlength(r,font=F(17,0)),y+9),r,font=F(17,0),fill='#a89ab0');y+=38
            for t,c in((f"{s['who']}: «{s['txt'].replace('|',' ')}»" if s['txt'] else '','#ffffff'),(s['cam'],'#cfc4d8'),(s['his'],'#ffb48a'),(s['tov'],'#8ac8d8')):
                for l in (wrap(d,t,F(18,0)) if t else []):d.text((30,y),l,font=F(18,0),fill=c);y+=23
            y+=34
        pg.crop((0,0,w+60,y)).save(f'{HERE}/storibord_{a//n+1}.jpg',quality=86)
if __name__=='__main__':
    I=[int(x)-1 for x in sys.argv[2:]] or list(range(len(S)));cv2.setNumThreads(1)
    with Pool(4) as p:p.map(key if sys.argv[1]=='board' else seg,sorted(I,key=lambda i:-S[i]['sec']),1)
    if sys.argv[1]=='board' and len(I)==len(S):board()
    print('jami',sum(s['sec'] for s in S),'s',len(S),'kadr; matn',sum(len(s['txt']) for s in S),'belgi')
