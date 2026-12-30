"""BORONO treyleri, yakuniy montaj (~66 s). python3 film.py look | render [kadr..] ; ovoz: film_tovush.py. OUT=<papka>"""
import json
from storibord import *
# (kadr, kadr ichidagi boshlanish vaqti, davomiyligi)
C=[("Ko'z",1.4,2.6),("Ip",.1,1.2),("Yosh dunyo",1.2,3.0),("Qorli cho'qqilar",.4,1.),("Oltin sahro",.4,1.),("Adolat saroyi",1.,1.3),
("Tushgan yulduz",.3,2.1),("Osmon yorildi",.6,2.3),("Oyoq",.2,1.2),("Chodir matosida",1.2,1.3),("Qizil suv",.5,2.4),("Bo'sh chodirlar",.5,2.4),
("Qabila qabilaga",.9,2.5),("Zug'um",.6,3.9),("Yuz yil",.8,2.),("Uch ko'z",.4,1.7),("Millionlar",.9,2.3),("Bolg'a",0,.45),("Yelkan",0,.45),("Tumshuq",0,.55),
("Tetis ustida",.6,1.9),("Birinchi saboq",.7,2.9),("O'q uchdi",0,.5),("Bola ko'rmayapti",1.,1.7),("Birinchi qon",.6,2.5),("Otaning ko'zi",1.9,1.),
("Sanoqsiz",1.6,1.9),("Podshoh so'zi",.6,1.9),("O'q yomg'iri",.2,1.5),("Tegdi",.1,1.3),("Qush ko'zi",1.,1.3),("Otliqlar",.5,1.),("Bosh",.35,1.9),("Qo'l",.45,1.8),
("Kamon tortiladi",1.,1.3),("Yana o'sha ko'z",.6,1.4),("O'q bizga",0,.5),("BORONO",.5,3.7)]
for n,o,d in C:assert n in D,n
ST=np.r_[0,np.cumsum([round(c[2]*FPS) for c in C])]/FPS;Z={c[0]:ST[i] for i,c in enumerate(C)};DUR=ST[-1]
CX=[SHOTS.index(D[c[0]]) for c in C]
for n,o,d in C:D[n]['sec']=max(o+d+.05,min(D[n]['sec'],(o+d)*1.3))
SUBS=json.load(open(HERE+'/ovoz/subs.json')) if os.path.exists(HERE+'/ovoz/subs.json') else []
_o=json.load(open(HERE+'/ovoz/ogiz.json')) if os.path.exists(HERE+'/ovoz/ogiz.json') else []
def _m(n):
    o=next(c[1] for c in C if c[0]==n);return lambda t:_o[min(max(int((Z[n]+t-o)*FPS+.01),0),len(_o)-1)] if _o else 0
for n in("Podshoh so'zi",'Sanoqsiz','Birinchi saboq'):OGIZ[n]=_m(n)
def cap2(T_):
    for a,b,t in SUBS:
        if a<=T_<b:return t
    return ''
def fr(j,o,f):
    n,o0,d=C[j];return sub(o.frame(o0+f/FPS),cap2(ST[j]+f/FPS+.001))
def look(j):
    o=Shot(CX[j],640);N=round(C[j][2]*FPS);return np.hstack([cv2.resize(fr(j,o,f),(480,270),interpolation=cv2.INTER_AREA) for f in(1,N//2,N-1)])
def ren(j):
    o=Shot(CX[j],1920);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{o.w}x{o.h}','-r',str(FPS),'-i','-','-threads','1','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',f'{TMP}/f{j:02d}.mp4'],stdin=subprocess.PIPE)
    for f in range(round(C[j][2]*FPS)):p.stdin.write(fr(j,o,f).tobytes())
    p.stdin.close();assert p.wait()==0;print(j,flush=True)
if __name__=='__main__':
    I=[int(x) for x in sys.argv[2:]] or list(range(len(C)));cv2.setNumThreads(1);print('davomiyligi',DUR)
    with Pool(4) as p:
        if sys.argv[1]=='look':
            r=p.map(look,I,1)
            for k in range(0,len(r),20):
                q=r[k:k+20]+[np.zeros_like(r[0])]*(len(r[k:k+20])%2);cv2.imwrite(f'{TMP}/look{k//20}.jpg',np.vstack([np.hstack(q[i:i+2]) for i in range(0,len(q),2)])[...,::-1])
        else:p.map(ren,sorted(I,key=lambda i:-C[i][2]),1)
