"""BORONO treyleri: tartib, naqlchi matni, subtitr. python3 storibord.py board [n..] | video [n..]"""
import jang,treyler;from jang import *
NQ,OT,PD,JP,BL="Naqlchi","Ota","Podshoh","Jirkanchlar shohi","Bola"
# (kadr nomi, kim gapiradi, matn, sekund)
T=[("Ko'z",NQ,"Har bir o'qning ortida bir hikoya yotadi...",4.6),("Ip",None,"",2.),
("Ota va o'g'il",NQ,"Qadim, qadim zamonlarda, Tetis ummonining bag'rida bir yurt bor edi. Uning nomi Borono edi.",8.2),
("Adolat saroyi",NQ,"Yetti o'lka, yetti hukmdor va bitta qonun: adolat. Shu bois poytaxtni Adlan deb atashardi.",7.6),
("Birinchi saboq",OT,"Nafasingni ushla, o'g'lim. Kut. Va... qo'yib yubor.",5.2),("O'q uchdi",None,"",.9),
("Tushgan yulduz",NQ,"Ummonning narigi chetida esa boshqa bir xalq yashardi. Bir kecha ular osmondan tushgan yulduzni ko'rishdi.",7.8),
("Tabassum so'nadi",NQ,"Ammo... u yulduz emas edi.",3.4),("Oyoq",None,"",2.4),
("Chodir matosida",NQ,"Kelganlar rahm nimaligini bilmasdi.",3.6),("Qizil suv",NQ,"Tong otganda, daryolar qizil oqardi.",4.2),
("Bo'sh chodirlar",NQ,"Va bu xalqning nomini aytadigan biror kishi qolmadi.",5.),
("Uch ko'z",NQ,"Yuz yil o'tdi.",2.6),("Millionlar",JP,"Dengiz ortida... hali tirik yurt bor!",5.),
("Bolg'a",None,"",.75),("Yelkan",None,"",.75),("Tumshuq",None,"",.75),
("Tetis ustida",NQ,"Va ular Tetisga qonrang yelkan yoydilar.",4.4),
("Bola ko'rmayapti",None,"",5.2),("Olma",None,"",2.2),("Birinchi qon",BL,"Ota-a-a!",3.6),
("Otaning ko'zi",None,"",3.2),("Mash'allar",NQ,"O'sha kecha yetti tog'da yetti olov yondi.",4.),
("Yetti qo'l, bitta xarita",PD,"Har biringizning o'z yo'lingiz bor. Lekin yurtimiz bitta!",5.4),
("Sanoqsiz",NQ,"Dehqon o'rog'ini, temirchi bolg'asini tashlab keldi. Va ular sanoqsiz edi.",6.8),
("Podshoh so'zi",PD,"Bugun ortimizda dengiz emas, onalarimiz turibdi!",4.2),("Ikki daryo",None,"",4.4),
("O'q yomg'iri",PD,"Oting!",2.4),("Otliqlar",None,"",3.2),("Tegdi",None,"",1.3),("To'qnashuv",None,"",3.4),
("Kamon tortiladi",OT,"Nafasingni ushla...",3.),("Yana o'sha ko'z",OT,"...va qo'yib yubor.",2.8),("O'q bizga",None,"",.7),
("BORONO",NQ,"Borono. Vatan uchun.",5.)]
D={s['name']:s for s in SHOTS};S=[]
for n,who,t,sec in T:
    d=D[n];d.update(who=who,txt=t,sec=sec);S.append(d)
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
def key(j):s=S[j];im=Shot(IX[j],1440).frame(s['key']*s['sec']);cv2.imwrite(f'{TMP}/k{j:02d}.png',sub(im,s['txt'])[...,::-1])
def seg(j):
    s=S[j];o=Shot(IX[j],1280);n=round(s['sec']*FPS);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{o.w}x{o.h}','-r',str(FPS),'-i','-','-threads','1','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',f'{TMP}/s{j:02d}.mp4'],stdin=subprocess.PIPE)
    for f in range(n):p.stdin.write(sub(o.frame(f/FPS),s['txt']).tobytes())
    p.stdin.close();assert p.wait()==0
def board():
    from PIL import Image,ImageDraw,ImageFont
    F=lambda z,b=1:ImageFont.truetype(SF if b else SF.replace('-Bold',''),z);w,h=1000,562;st=np.r_[0,np.cumsum([s['sec'] for s in S])];n=6;CB=h+212
    def wrap(d,t,f):
        o=[];l=''
        for x in t.split():
            if d.textlength(l+' '+x,font=f)>w:o.append(l);l=x
            else:l=(l+' '+x).strip()
        return o+[l]
    for a in range(0,len(S),n):
        I=range(a,min(a+n,len(S)));pg=Image.new('RGB',(w+60,len(I)*CB+30),'#0d0a12');d=ImageDraw.Draw(pg)
        for k,i in enumerate(I):
            s=S[i];y=30+k*CB;pg.paste(Image.open(f'{TMP}/k{i:02d}.png').resize((w,h),Image.LANCZOS),(30,y));y+=h+10;d.text((30,y),f"{i+1}. {s['name']}",font=F(27),fill='#ffd98a');r=f"{int(st[i])//60}:{st[i]%60:04.1f}  ({s['sec']:g} s)  {s['part']}";d.text((30+w-d.textlength(r,font=F(17,0)),y+9),r,font=F(17,0),fill='#a89ab0');y+=38
            for t,c in((f"{s['who']}: «{s['txt']}»" if s['txt'] else '','#ffffff'),(s['cam'],'#cfc4d8'),(s['his'],'#ffb48a'),(s['tov'],'#8ac8d8')):
                for l in (wrap(d,t,F(18,0)) if t else []):d.text((30,y),l,font=F(18,0),fill=c);y+=23
        pg.save(f'{HERE}/storibord_{a//n+1}.jpg',quality=88)
if __name__=='__main__':
    I=[int(x)-1 for x in sys.argv[2:]] or list(range(len(S)));cv2.setNumThreads(1)
    with Pool(4) as p:p.map(key if sys.argv[1]=='board' else seg,sorted(I,key=lambda i:-S[i]['sec']),1)
    if sys.argv[1]=='board' and len(I)==len(S):board()
    print('jami',sum(s['sec'] for s in S),'s',len(S),'kadr; matn',sum(len(s['txt']) for s in S),'belgi')
