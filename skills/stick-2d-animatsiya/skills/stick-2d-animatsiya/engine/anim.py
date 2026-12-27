"""Animatsiya: poza jadvali -> kadr, kamera, fon, matn, nur, kadr yozish. Film fayli faqat MAZMUN bo'ladi."""
import sys,os,cv2,glob,subprocess
from people import *
HERE=os.path.dirname(os.path.abspath(__file__))
def P(b,**k):r=dict(b);r.update(k);return r
STEP=[(0,.40),(1,.84),(2,1.10),(4,1.045),(6,.975),(9,1.)];SQS=[(0,.05),(1,.02),(2,-.045),(4,-.015),(6,.012),(9,0)];WR=[(0,-26),(1,-30),(2,12),(4,8),(6,-3),(9,0)]
def sv(T,t):
    v,k=T[0][1],0
    for i,(a,b) in enumerate(T):
        if t>=a:v,k=b,i
    return v,k
def lip(tab,f):
    m=None
    for a,b in tab:
        if a<=f:m=b
    return m
class Actor:
    """who; keys=[(kadr,poza),...]; lips=[(kadr,labshakli|None),...]; cuts=kamera kesilgan kadrlar (u yerda poza darhol o'tadi).
    Pozada fx=lambda p,t,f: ... bo'lsa takroriy harakat (siltash, aralashtirish, titrash) qo'shiladi; t - poza boshidan kadr."""
    def __init__(s,who,keys,lips=(),cuts=(0,),cls=None):s.who,s.keys,s.lips,s.cuts=who,sorted(keys,key=lambda k:k[0]),lips,set(cuts);s.cls=cls or Person
    def pose(s,f):
        K=s.keys;i=max([j for j,k in enumerate(K) if k[0]<=f] or [0]);fk,B=K[i];cut=i==0 or fk in s.cuts;A=K[i-1][1] if i else B;t=f-fk;g,k=sv(STEP,t);p=lerp2(A,B,1. if cut else g);sd=fk*17+k*3
        if cut and t<9 and i:p['sq']+=[.03,.02,-.02,-.01,0,.006,0,0,0][max(t,0)]
        if not cut:
            gl=sv(STEP,t-1)[0] if t>=1 else .12
            for n in('hr','hx','hy'):p[n]=A[n]+(B[n]-A[n])*gl
            p['sq']+=sv(SQS,t)[0]
            for sd_,n in(('l','al'),('r','ar')):
                a0,a1=math.atan2(A[n][1],A[n][0]),math.atan2(B[n][1],B[n][0]);dd=math.atan2(math.sin(a1-a0),math.cos(a1-a0));am=min(1,abs(dd)/1.1);v=p[n];p[n]=(v[0],v[1],B[n][2] if t>=1 else A[n][2],v[3]+np.sign(dd)*sv(WR,t)[0]*am);pk,hk=('pl','hl') if sd_=='l' else ('pr','hR')
                if t==1 and not B.get(pk) and math.hypot(A[n][0]-B[n][0],A[n][1]-B[n][1])>150*CFG[s.who]['U']/106:p['smear_'+sd_]=lerp2(A,B,.45)[n][:2]
                if t==0:p[hk]=A[hk];p[pk]=A.get(pk)
            if t==0:p['mouth'],p['eyes']=A['mouth'],A['eyes']
        if t>11:      # jim turganda ham nafas oladi
            q=(t-11)//4;p['sq']+=.007*math.sin(q*.9);p['hy']+=1.5*math.sin(q*.9-.7);p['hr']+=.7*math.sin(q*.7);sd+=100+q
            for n,s_ in(('al',1),('ar',-1)):v=p[n];p[n]=(v[0]+2.2*math.sin(q*.8+s_),v[1]+2.5*math.sin(q*.9+s_),v[2],v[3]+2.5*math.sin(q*.8))
        if i+1<len(K) and 0<K[i+1][0]-f<=3 and K[i+1][0] not in s.cuts and K[i+1][0]-fk>7:   # teskari tayyorlanish
            Z=lerp2(p,K[i+1][1],-.13)
            for n in NUM:p[n]=Z[n]
            p['sq']-=.035;sd+=500
        if B.get('fx') and t>1:B['fx'](p,t,f);sd+=f//2
        if B['eyes']=='dot' and (f+9)%67<3 and t>4:p['eyes']='shut'
        m=lip(s.lips,f)
        if m:p['mouth']=m;p['hy']-={'A':4,'O':2,'E':1,'GASP':4}.get(m,0)
        return p,sd
    def draw(s,cv,f,light=None,mid=None):
        """light=(tepa rang,kuch),(past rang,kuch): sahna nuri; mid: bosh va oldingi qo'l orasidagi narsa"""
        p,sd=s.pose(f);y=p['y'];go=lambda:s.cls(cv,s.who,p,sd).render(mid)
        lit(cv,go,light[0],light[1],y-CFG[s.who]['H']*1.05*p['s'],y) if light else go();return p
def lit(cv,fn,top,bot,y0,y1):
    cv.saveLayer(None,None);fn();cv.drawPaint(fillp('#ffffff',1,0,skia.BlendMode.kSrcATop,lin((0,y0),(0,y1),[top,('#ffffff',0.),bot],[0,.45,1])));cv.restore()
def ease(t):t=min(max(t,0),1);return 1-(1-t)**3
def lc(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))
def shake(c,f,hits):
    """hits=[(kadr,kuch,so'nish)]"""
    for f0,a,dec in hits:
        if 0<=f-f0<18:q=f-f0;k=a*math.exp(-dec*q);c=(c[0]+math.sin(q*2.9)*k*.7/c[2],c[1]+math.cos(q*3.3)*k/c[2],c[2])
    return c
_tf={}
def label(cv,t,sz,x,y,c='#ffffff',ol=0,font=None):
    F=font or os.path.join(HERE,'fonts','bangers-latin-400-normal.ttf');fo=skia.Font(_tf.setdefault(F,skia.Typeface.MakeFromFile(F)),sz);b=skia.TextBlob.MakeFromString(t.replace("'",'’'),fo);x-=fo.measureText(t)/2
    if ol:cv.drawTextBlob(b,x+ol*.12,y+ol*.3,strokep(ol*1.05,INK));cv.drawTextBlob(b,x,y,strokep(ol,INK))
    cv.drawTextBlob(b,x,y,fillp(c))
def caption(cv,f,T,y=270,font=None):
    """T=[(boshi,oxiri,matn,o'lcham,titrasin)]; tepada, sakrab chiqadi. Shrift lotincha; kirill/arab/xitoy uchun font= ber"""
    for a,b,t,sz,sh in T:
        if a<=f<b:
            k={0:.5,1:1.14,2:1.07}.get(f-a,1.);cv.save();cv.translate(W/2+(math.sin(f*2.6)*6 if sh else 0),y+(math.cos(f*3.1)*6 if sh else 0));cv.scale(k,k);cv.rotate(-1.5);Ls=t.split('\n')
            for i,x in enumerate(Ls):label(cv,x,sz,0,(i-(len(Ls)-1)/2)*sz*1.04+sz*.35,'#ffffff',sz*.21,font)
            cv.restore()
def paper(sf,g1=.018,g2=.04):
    """fon ustiga bo'yoq donasi"""
    im=to_np(sf).astype(np.float32);h,w=im.shape[:2];n=np.random.default_rng(1);g=cv2.GaussianBlur(n.normal(0,1,(h//2,w//2)).astype(np.float32),(0,0),2.2);g=cv2.resize(g/g.std(),(w,h));b=cv2.resize(cv2.GaussianBlur(n.normal(0,1,(h//16+1,w//16+1)).astype(np.float32),(0,0),3),(w,h));b/=b.std();return np.clip(im*(1+g1*g+g2*b)[...,None],0,255).astype(np.uint8)
def vignette():
    y,x=np.mgrid[0:H,0:W].astype(np.float32);d=np.hypot((x-W/2)/(W*.78),(y-H*.47)/(H*.62));v=1-np.clip(d-.55,0,1)**1.3*1.05
    return np.clip(v,.18,1)[...,None]
class Film:
    """draw_set(cv): butun joyni dunyo koordinatasida chizadi (1080x1920 dunyo). plates={kadr:(x,y,z,zaxira)}: shu kameraga fon bir marta chiziladi.
    camera(f)->(kadr,(x,y,z)); scene(cv,f,s): personaj va buyumlar; T: matnlar; ty={kadr:y}"""
    def __init__(s,N,plates,camera,draw_set,scene,T=(),ty=None,font=None,bgcol='#10202c'):s.N,s.PL,s.camera,s.set,s.scene,s.T,s.ty,s.font,s.bc=N,plates,camera,draw_set,scene,T,ty or {},font,bgcol;s.out=os.environ.get('OUT','/tmp/stick_out');os.makedirs(s.out,exist_ok=True);s.pl={};s.vig=vignette()
    def plate(s,k):
        if k not in s.pl:
            fn=f'{s.out}/plate{k}.png'
            if not os.path.exists(fn):
                x,y,z,pad=s.PL[k];sf=skia.Surface(int(W*pad),int(H*pad));cv=sf.getCanvas();cv.clear(col(s.bc));cv.translate(int(W*pad)/2,int(H*pad)/2);cv.scale(z,z);cv.translate(-x,-y);s.set(cv);cv2.imwrite(fn,paper(sf)[...,::-1])
            s.pl[k]=cv2.imread(fn)[...,::-1]
        return s.pl[k]
    def frame(s,f):
        k,c=s.camera(f);im=s.plate(k);x,y,z=s.PL[k][:3];h,w=im.shape[:2];r=c[2]/z;M=np.array([[r,0,W/2-r*(w/2+(c[0]-x)*z)],[0,r,H/2-r*(h/2+(c[1]-y)*z)]])
        im=(cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if r<.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*s.vig).astype(np.uint8);a=np.dstack([im,np.full((H,W),255,np.uint8)]).copy();sf=skia.Surface(a);cv=sf.getCanvas();cv.save();cam_apply(cv,c);s.scene(cv,f,k);cv.restore();caption(cv,f,s.T,s.ty.get(k,270),s.font);return a[...,:3]
    def main(s):
        """film.py all | sheet [qadam] | k n (n bo'lakdan k-si) | one 12 40 ..."""
        a=sys.argv[1:] or ['all'];wr=lambda f:cv2.imwrite(f'{s.out}/{f:04d}.png',s.frame(f)[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1])
        if a[0]=='plates':[s.plate(k) for k in s.PL];return
        if a[0]=='one':[wr(int(f)) for f in a[1:]];return
        if a[0]=='sheet':       # nazorat varag'i: hamma kadr bitta rasmda
            st=int(a[1]) if len(a)>1 else 8;F=list(range(0,s.N,st));im=[]
            for f in F:q=cv2.resize(s.frame(f)[...,::-1],(225,400),interpolation=cv2.INTER_AREA);cv2.putText(q,str(f),(5,392),0,.55,(0,255,255),2);im.append(q)
            im+=[np.zeros_like(im[0])]*(-len(im)%8);cv2.imwrite(f'{s.out}/sheet.png',np.vstack([np.hstack(im[i:i+8]) for i in range(0,len(im),8)]));print(f'{s.out}/sheet.png');return
        if a[0]=='all':
            for g in glob.glob(f'{s.out}/*.png'):os.remove(g)
            s.main_plates();n=min(os.cpu_count() or 2,8);ps=[subprocess.Popen([sys.executable,sys.argv[0],str(k),str(n)]) for k in range(n)];assert not any([p.wait() for p in ps]);print('kadrlar:',len(glob.glob(f'{s.out}/[0-9]*.png')));return
        k,n=int(a[0]),int(a[1]);[wr(f) for f in range(k,s.N,n)]
    def main_plates(s):[s.plate(k) for k in s.PL]
def cover(film,f_or_scene,cam,lines,out='cover.png',rays='#ffd98a',ray_c=None,font=None):
    """9:16 muqova. Muhim narsa y 240-1680 ichida (Instagram panjarasi 3:4). lines=[(matn,o'lcham,y,rang)]; f_or_scene(cv) sahnani chizadi"""
    S=2;x,y,z=cam;sf=skia.Surface(W,H);cv=sf.getCanvas();cv.clear(col(film.bc));cv.translate(W/2,H/2);cv.scale(z,z);cv.translate(-x,-y);film.set(cv);im=(paper(sf)*film.vig).astype(np.uint8);im=cv2.resize(im,(W*S,H*S),interpolation=cv2.INTER_CUBIC)
    a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy();sf=skia.Surface(a);cv=sf.getCanvas();cv.scale(S,S);cv.save();cam_apply(cv,cam);cx,cy=ray_c or (x,y)
    for i in range(18):t=math.radians(i*20+4);q=lambda r,d:(cx+math.cos(t+d)*r,cy+math.sin(t+d)*r);cv.drawPath(poly([q(200,-.05),q(200,.05),q(1700,.085),q(1700,-.085)]),fillp(rays,.16))
    f_or_scene(cv);cv.restore()
    for t,sz,yy,c in lines:cv.save();cv.translate(W/2,yy);cv.rotate(-3);label(cv,t,sz,0,0,c,sz*.18,font);cv.restore()
    cv2.imwrite(out,cv2.resize(a[...,2::-1],(W,H),interpolation=cv2.INTER_AREA))
