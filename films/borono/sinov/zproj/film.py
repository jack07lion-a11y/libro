"""python3 film.py look out.jpg t1 t2 ... | render out.mp4   (2340x1080, 60 kadr)"""
import sys,re,math,subprocess,numpy as np,cv2,skia
from vaqt import *
W,H,FPS=2340,1080,60;CX,CY=W/2,H/2
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def ss(a,b,t):x=cl((t-a)/(b-a));return x*x*(3-2*x)
def out(a,b,t,k=4):return 1-(1-cl((t-a)/(b-a)))**k
def spring(t,f=2.6,d=7.5):return 0. if t<=0 else 1-math.exp(-d*t)*math.cos(2*math.pi*f*t)
s=open('../intro/web/z.svg').read();cut=s.index('stroke="#FFF1E0"')
def par(q):
    r=[]
    for d,w in re.findall(r'<path d="([^"]*)" stroke-width="([\d.]+)"',q):
        P=np.array([float(v) for v in re.findall(r'-?\d+\.?\d*',d)]).reshape(-1,2)-512
        if 'Z' in d:P=np.vstack([P,P[:1]])
        r.append((P,float(w),'Z' in d))
    return r
QORA=par(s[:cut]);KREM=par(s[cut:])
SEG=[((259,352),(752,321)),((700,318),(318,706)),((268,700),(772,674))];SEG=[tuple(np.array(p,float)-512 for p in q) for q in SEG]
def ez(u):return u*u*(3-2*u)*.65+u*.35
def uch(i,t):a,b=CH[i];return ez(cl((t-a)/(b-a)))
# har shtrix qaysi chiziqda va qachon yonadi
PLG=[p for p,w,z in KREM if z];PZ=PLG[0]
def tegish(c):
    b=None
    for i,(A,B) in enumerate(SEG):
        d=B-A;L=np.hypot(*d);u=(c-A)@d/L/L;v=abs((c-A)@np.array([-d[1],d[0]])/L)+max(0,-u,u-1)*L
        if b is None or v<b[0]:b=(v,i,cl(u))
    return b[1],b[2]
def vaqti(i,u):
    a,b=CH[i];lo,hi=0.,1.
    for _ in range(20):
        m=(lo+hi)/2
        if ez(m)<u:lo=m
        else:hi=m
    return a+(b-a)*lo
SH=[]
for P,w,z in KREM:
    if z:
        Q=[]
        for a,b in zip(P[:-1],P[1:]):
            n=max(2,int(np.hypot(*(b-a))/14));Q+=[a+(b-a)*k/n for k in range(n)]
        Q.append(P[0])
        for a,b in zip(Q[:-1],Q[1:]):i,u=tegish((a+b)/2);SH.append((np.array([a,b]),w,vaqti(i,u),.02))
    else:
        i,u=tegish(P.mean(0));L=np.hypot(*np.diff(P,axis=0).T).sum();SH.append((P,w,vaqti(i,u)+.012,.05+L/5000))
def yol(P,p=1.):
    k=skia.Path();n=len(P)-1;m=cl(p)*n;j=int(m);k.moveTo(*P[0])
    for q in P[1:j+1]:k.lineTo(*q)
    if j<n:k.lineTo(*(P[j]+(P[j+1]-P[j])*(m-j)))
    return k
TAYYOR=[yol(P) for P,*_ in SH]
def rang(r,g,b,a=1.):return skia.Color4f(cl(r),cl(g),cl(b),cl(a))
def issiq(h):  # 1 oq-sariq, 0 to'q qizil
    return (1.,.15+.60*h**.95,.03+.56*h**2.2)
F=skia.Typeface.MakeFromFile('Outfit.ttf')
def shrift(w,px):
    c=skia.FontArguments.VariationPosition.Coordinates([skia.FontArguments.VariationPosition.Coordinate(int.from_bytes(b'wght','big'),w)])
    a=skia.FontArguments();a.setVariationDesignPosition(skia.FontArguments.VariationPosition(c));f=skia.Font(F.makeClone(a),px);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);return f
F1=shrift(560,196);F2=shrift(400,54)
NOM='Z Projects'
def joyla(f,t,sp=0.):
    x=0;r=[]
    for c,w in zip(t,f.getWidths(f.textToGlyphs(t))):r.append((c,x,w));x+=w+sp
    return r,x-sp
G1,W1=joyla(F1,NOM,-2.)
R0,R1=300.,196.;ORA=62.                 # tanga radiusi: markazda, yozuv yonida
LX=(W-(2*R1+ORA+W1))/2+R1;TX=LX+R1+ORA  # yakuniy joylar
# ---- uchqunlar oldindan
rng=np.random.default_rng(11);ZK=R0/500*1.0
def dunyo(p,k=ZK):return np.array([CX,CY])+np.asarray(p)*k
UQ=[]
for i,(A,B) in enumerate(SEG):
    d=(B-A)/np.hypot(*(B-A))
    for _ in range(95):
        u=rng.random();t0=vaqti(i,u);a=rng.normal(0,.75);v=-d*rng.uniform(60,420);c,q=math.cos(a),math.sin(a)
        UQ.append((t0,dunyo(A+(B-A)*u)+rng.normal(0,14,2),np.array([v[0]*c-v[1]*q,v[0]*q+v[1]*c]),rng.uniform(.25,.85),rng.uniform(1.4,3.6),620.))
for _ in range(330):
    a=rng.uniform(0,2*math.pi);v=np.array([math.cos(a),math.sin(a)]);sp=rng.gamma(2.2,430)
    UQ.append((ZARBA+rng.uniform(0,.03),np.array([CX,CY])+v*R0*rng.uniform(.75,1.02),v*sp,rng.uniform(.35,1.5),rng.uniform(1.4,4.6),430.))
CH2=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(4,20),rng.uniform(0,6.28),rng.uniform(.8,2.2),rng.uniform(.25,1)) for _ in range(60)]  # suzuvchi cho'g'
def chiz(t):
    sB=skia.Surface(W,H);sE=skia.Surface(W,H);b=sB.getCanvas();e=sE.getCanvas();b.clear(0);e.clear(0xFF000000)
    h=t-ZARBA
    sil=0 if h<0 else math.exp(-h*9)*13
    ox,oy=sil*math.sin(h*71),sil*math.cos(h*57+.6)
    kam=1+.022*ss(0,ZARBA,t)+.028*cl((t-ZARBA)/(OXIR-ZARBA))
    if h>0:kam+=.045*math.exp(-h*8)
    kam*=1+.72*(1-out(ZARBA-.05,ZARBA+.42,t,4))+.06*ss(CH[2][1],ZARBA-.05,t)*(h<-.05)   # avval yaqin, zarbada orqaga otiladi
    for c in(b,e):c.translate(CX+ox,CY+oy);c.scale(kam,kam);c.translate(-CX,-CY)
    m=ss(YOZUV-.12,YOZUV+.52,t);m=m*m*(3-2*m)*.5+m*.5
    x=CX+(LX-CX)*m;R=R0+(R1-R0)*m
    nafas=1-.055*ss(CH[2][1]+.02,ZARBA-.02,t) if h<0 else 1+.075*math.exp(-h*7)*math.cos(h*17)
    k=R/500*nafas
    # tanga
    if h>0:
        q=.35+.65*spring(h,2.4,10) if h<.6 else 1.
        for c in(b,):
            c.save();c.translate(x,CY);c.scale(k*q,k*q)
            p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(-392,-452),(388,448)],[0xFFF8A850,0xFFD04A28]));c.drawCircle(0,0,500,p)
            cp=skia.Path();cp.addCircle(0,0,500);c.save();c.clipPath(cp,True)
            c.drawCircle(0,0,500,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((-60,-90),640,[0x00000000,0x00000000,0x66300805],[0,.62,1])))
            hp2=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9,Shader=skia.GradientShader.MakeLinear([(-300,-420),(260,380)],[0xAAFFE6C0,0x00FFE6C0]));c.drawCircle(0,0,494,hp2)
            hp=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,Color=0xE610131A)
            for P,w,_ in QORA:
                d=np.hypot(*P.mean(0))/500;u=out(.03+.2*(1-d),.3+.24*(1-d),h,3)
                if u>0:hp.setStrokeWidth(w);c.drawPath(yol(P,u),hp)
            # yaltirash
            y=ss(AI+.05,AI+.85,t)
            if 0<y<1:
                c.rotate(24);xx=-900+1800*y;c.drawRect(skia.Rect.MakeXYWH(xx-150,-900,300,1800),skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([(xx-150,0),(xx+150,0)],[0x00FFE9CC,0x55FFE9CC,0x00FFE9CC])))
            c.restore();c.restore()
        g=math.exp(-h*7)
        if g>.01:
            e.drawCircle(x,CY,R*q,skia.Paint(AntiAlias=True,Color4f=rang(1*g,.42*g,.13*g)))
        for dl,wd,a in((0,26,.9),(.07,9,.5)):
            z=h-dl
            if 0<z<.75:
                r=R0*.9+1150*(1-math.exp(-z*3.4));a*=(1-z/.75)**2.2;e.drawCircle(CX,CY,r,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd*(1-z*.9)+1,Color4f=rang(a,.46*a,.13*a)))
    # Z: shtrixlar uchqun ortidan yonadi va soviydi
    pB=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join);pE=skia.Paint(pB)
    for c in(b,e):c.save();c.translate(x,CY);c.scale(k,k)
    zq=0 if h<0 else math.exp(-h*5)
    for (P,w,t0,dr),T in zip(SH,TAYYOR):
        a=t-t0
        if a<=0:continue
        u=a/dr;pt=T if u>=1 else yol(P,u);H0=math.exp(-a*3.1);H1=max(H0,zq)
        tk=0 if h<0 else ss(0,.35,h)
        r0,g0,b0=issiq(.16+.84*H1);xi=.80 if h<0 else 1
        c0=(r0*xi*(1-tk)+tk,g0*xi*(1-tk)+.945*tk,b0*xi*(1-tk)+.878*tk)
        pB.setStrokeWidth(w);pB.setColor4f(rang(*c0));b.drawPath(pt,pB)
        q=H0*.9+(.16*(1-tk) if h<0 else .6*zq)
        if q>.01:pE.setStrokeWidth(w);pE.setColor4f(rang(*(v*q for v in issiq(.25+.75*H1))));e.drawPath(pt,pE)
    # uchqunning uchi
    for i,(A,B) in enumerate(SEG):
        a0,b0=CH[i];z=1. if a0<=t<=b0 else (math.exp(-(t-b0)*26) if t>b0 else ss(a0-.22,a0,t)**2 if i==0 else ss(a0-.05,a0,t))
        if z>.02:
            T=A+(B-A)*uch(i,t);v=(uch(i,t+.004)-uch(i,t-.012))/.016*np.hypot(*(B-A))
            d=(B-A)/np.hypot(*(B-A));L=min(150,v*.055)
            if L>4:
                q=skia.Path();n=np.array([-d[1],d[0]])*17*z;q.moveTo(*(T+n));q.lineTo(*(T-d*L));q.lineTo(*(T-n));q.close();e.drawPath(q,skia.Paint(AntiAlias=True,Color4f=rang(1,.72,.34)))
            for c,r in((e,19),(b,12)):c.drawCircle(*T,r*z*(1+.12*math.sin(t*160)),skia.Paint(AntiAlias=True,Color4f=rang(1,.95,.82)))
    for c in(b,e):c.restore()
    # yozuv: harflar tanga ortidan cho'g' bo'lib chiqadi, sovib oqaradi
    by=CY+34
    if t>YOZUV:
        qq=skia.Path();qq.addCircle(x,CY,R*nafas+10);qq.setFillType(skia.PathFillType.kInverseWinding)
        for c in(b,e):c.save();c.clipPath(qq,True)
        for i,(c,gx,gw) in enumerate(G1):
            z=t-YOZUV-.24-i*.034
            if z<=0 or c==' ':continue
            u=out(0,.62,z,4);al=ss(0,.16,z);hh=math.exp(-z*4.6);X=TX+gx-(1-u)*150;Y=by
            r0,g0,b0=issiq(.35+.65*hh);w0=1-hh
            pt=skia.Paint(AntiAlias=True,Color4f=rang(r0*hh+.985*w0,g0*hh+.965*w0,b0*hh+.94*w0,al))
            b.drawString(c,X,Y,F1,pt)
            if hh>.02:e.drawString(c,X,Y,F1,skia.Paint(AntiAlias=True,Color4f=rang(r0*hh*.75*al,g0*hh*.75*al,b0*hh*.75*al)))
        for c in(b,e):c.restore()
    if t>AI:
        u=out(AI,AI+.7,t,3);G2,W2=joyla(F2,'Made with AI',1.2+(1-u)*9)
        for i,(c,gx,gw) in enumerate(G2):
            al=ss(AI+i*.022,AI+.34+i*.022,t);b.drawString(c,TX+7+gx,by+100,F2,skia.Paint(AntiAlias=True,Color4f=rang(.96,.65,.38,al)))
    # uchqunlar
    ps=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap)
    def joy(p,v,z,gr):f=(1-math.exp(-z*2.6))/2.6;return p[0]+v[0]*f,p[1]+v[1]*f+gr*z*z/2
    for t0,p,v,um,r,gr in UQ:
        z=t-t0
        if 0<z<um:
            l=1-z/um;q=issiq(l);g=l**.7*(.75+.25*math.sin(z*90+r*9));x1,y1=joy(p,v,z,gr);x0,y0=joy(p,v,max(0,z-.022),gr);ps.setStrokeWidth(r*(.45+.55*l));ps.setColor4f(rang(q[0]*g,q[1]*g,q[2]*g));e.drawLine(x0,y0,x1+.01,y1,ps)
    ka=ss(ZARBA,ZARBA+.6,t)
    if ka>0:
        for X,Y,v,f,r,a in CH2:
            y=(Y-v*(t-ZARBA)*3)%H;g=ka*a*(.4+.3*math.sin(t*2.2+f));e.drawCircle(X+22*math.sin(t*.8+f),y,r,skia.Paint(AntiAlias=True,Color4f=rang(g,.45*g,.12*g)))
    return sB.toarray(colorType=skia.kRGBA_8888_ColorType),sE.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3],x
yy,xx=np.mgrid[0:H//4,0:W//4].astype('f4')*4
VIN=None
def kadr(t):
    n=1 if t<CH[0][0]-.2 or t>AI+1. else 8 if 0<=t-ZARBA<.3 else 4       # harakat xiraligi
    A=0;E=0
    for j in range(n):
        a,e,x=chiz(t+j*.5/FPS/n);a=a.astype('f4')/255;al=a[...,3:4];rgb=a[...,:3]    # toarray alfasi ajratilgan
        A=A+np.concatenate([(rgb**2.2)*al,al],2)/n;E=E+(e.astype('f4')/255)**1.8/n
    h=t-ZARBA
    # fon: iliq qorong'ilik, olovdan yorishadi
    en=.10*ss(.1,1.4,t) if h<0 else .30+.95*math.exp(-h*5)
    d=((xx-(CX+(x-CX)*.35))/980)**2+((yy-CY)/560)**2
    f=np.exp(-d*1.25)[...,None]*np.array([.062,.021,.017],'f4')*en*1.35+np.array([.0021,.0017,.0028],'f4')
    fon=cv2.resize(f,(W,H),interpolation=cv2.INTER_LINEAR)
    I=fon*(1-A[...,3:4])+A[...,:3]
    # olov nuri: uch xil kenglikda taraladi
    s2=cv2.resize(E,(W//2,H//2),interpolation=cv2.INTER_AREA);s8=cv2.resize(E,(W//8,H//8),interpolation=cv2.INTER_AREA)
    bl=cv2.resize(cv2.GaussianBlur(s2,(0,0),4),(W,H))*.75+cv2.resize(cv2.GaussianBlur(s8,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC)*.8+cv2.resize(cv2.GaussianBlur(s8,(0,0),22),(W,H),interpolation=cv2.INTER_CUBIC)*.9
    I=I+E*1.25+np.maximum(bl,0)
    I=np.where(I<.8,I,.8+.2*(1-np.exp(-(np.maximum(I,.8)-.8)/.2)))    # yorug'i yumshoq to'yinadi
    I*=ss(0,.2,t)*(1-ss(SOK,OXIR-.05,t))
    o=np.clip(I,0,1)**(1/2.2)*255
    return np.clip(o+np.random.default_rng(int(t*1000)).normal(0,.75,(H,W,1)),0,255).astype('u1')
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='look':
        T=[float(v) for v in sys.argv[3:]];K=[cv2.resize(kadr(t),(780,360),interpolation=cv2.INTER_AREA) if len(T)>1 else kadr(t) for t in T]
        while len(K)%3 and len(K)>1:K.append(K[0]*0)
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(K[i:i+3]) for i in range(0,len(K),3)]) if len(K)>1 else K[0],cv2.COLOR_RGB2BGR),[1,93])
    else:
        from multiprocessing import Pool
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','mix.wav','-c:v','libx264','-preset','medium','-crf','15','-maxrate','24M','-bufsize','30M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
        with Pool(4) as P:
            for k in P.imap(kadr,[i/FPS for i in range(int(OXIR*FPS))],2):p.stdin.write(k.tobytes())
        p.stdin.close();p.wait()
