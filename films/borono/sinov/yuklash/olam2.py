"""Ikki olam foni: chapda jannatdek Borono, o'ngda yonayotgan jirkanch yeri; o'rtada ikki daryo qo'shilgandek girdob chegara. numpy + shovqin."""
import numpy as np,cv2
_G=np.random.default_rng(7).random((512,512)).astype(np.float32)
def noise(x,y):
    mx=np.mod(x,512).astype(np.float32);my=np.mod(y,512).astype(np.float32)
    return cv2.remap(_G,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
def fbm(x,y,o=5):
    v=0;a=.5;t=0
    for i in range(o):v=v+a*noise(x*2**i+i*37.3,y*2**i+i*91.7);t+=a;a*=.52
    return v/t
def sm(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def mix_(a,b,t):return a+(np.asarray(b,np.float32)-a)*t[...,None]
def ramp(t,stops):
    p=[s[0] for s in stops];return np.stack([np.interp(t,p,[s[1][i] for s in stops]) for i in range(3)],-1).astype(np.float32)
def fon(FW,FH,SS,CX,YH,F,CH,orqa=True):
    w,h=int(FW*SS),int(FH*SS);x,y=np.meshgrid(np.arange(w,dtype=np.float32)/SS,np.arange(h,dtype=np.float32)/SS)
    img=np.zeros((h,w,3),np.float32);hy=int(YH*SS)+1
    # ---------------- osmon
    X,Y=x[:hy],y[:hy];v=Y/YH
    wx=X+260*(fbm(X/230,Y/230,4)-.5)+110*np.sin(Y/85+3*fbm(X/400,Y/400,3))
    m=sm(-170,170,wx-CX-30)                                                  # 0 jannat, 1 do'zax
    good=ramp(v,[(0,(38,108,214)),(.45,(86,170,238)),(.8,(174,226,250)),(1,(255,244,206))])
    bad=ramp(v,[(0,(14,6,16)),(.45,(52,16,28)),(.75,(150,40,28)),(.92,(240,104,30)),(1,(255,176,60))])
    def bulut(sc,thr,lx,ly,ox):     # hajmli bulut: zichlik va quyosh tomonidagi yorug'lik
        def d(dx,dy):
            u=(X+dx)/sc+ox;q=(Y+dy)/(sc*.62);return fbm(u+1.3*fbm(u*.7,q*.7,3),q,6)
        a=d(0,0);b=d(lx,ly);return sm(thr,thr+.13,a),np.clip((a-b)*5+.5,0,1),a
    cov,lit,a=bulut(300,.50,60,42,3.1)
    cov=cov*(1-sm(.78,1.0,v))
    col=ramp(lit,[(0,(132,166,214)),(.45,(214,230,248)),(1,(255,254,244))])
    good=good+(col-good)*(cov*(.96))[...,None]
    # qora bulut: qalin, pastdan olov yoritgan
    cov2,lit2,a2=bulut(360,.40,-40,-70,11.7)
    col2=ramp(lit2,[(0,(12,6,14)),(.4,(34,16,28)),(.68,(98,30,30)),(.87,(214,70,28)),(1,(255,168,64))])
    col2=col2*(.55+.75*sm(.0,1.0,v))[...,None]
    bad=bad+(col2-bad)*(cov2*(1-sm(.86,1.0,v)))[...,None]
    cov3,lit3,_=bulut(520,.52,-60,-80,23.2)                                  # tepadagi ulkan qora girdob
    r=np.hypot((X-CX-1000)/1.5,(Y-60)/.75);th=np.arctan2(Y-60,X-CX-1000)
    sw=fbm(r/120+th*2.2,th*3+r/340,5);vx=sm(640,230,r)*sm(.34,.62,sw)
    col3=ramp(sm(.42,.8,sw),[(0,(8,3,12)),(.6,(46,18,36)),(1,(150,44,44))])
    bad=bad+(col3-bad)*vx[...,None]
    sky=good+(bad-good)*m[...,None]
    # o'rtadagi nur: ikki olam to'qnashgan joy
    d=np.hypot((X-CX-20)/1.0,(Y-YH)*1.9);sky+=np.array([255,214,140],np.float32)*(np.exp(-(d/330)**2)*.62)[...,None]
    ang=np.arctan2(YH-Y,X-CX-20);ray=sm(.5,.72,fbm(ang*14,ang*.0+4.2,3))*np.exp(-d/900)
    sky+=np.array([255,230,160],np.float32)*(ray*.35*(1-m*.6))[...,None]
    img[:hy]=sky
    # ---------------- yer (dunyo koordinatasida, perspektivali)
    X,Y=x[hy:],y[hy:];Z=F*CH/np.maximum(Y-YH,6);U=(X-CX)*Z/F
    wu=U+4.2*(fbm(U/7,Z/11,4)-.5)+1.3*np.sin(Z/3.1+4*fbm(U/9,Z/9,3))
    m=sm(-.9,.9,wu-.1)
    far=sm(10,55,Z)
    def amp(k):return np.clip(1.6/(1+Z/k),0,1)       # uzoqda mayda naqsh so'nadi
    n1=fbm(U/3.2,Z/4.5,5);n2=noise(U*9,Z*6);n3=noise(U*26,Z*11)
    grass=ramp(n1+(n2-.5)*.35*amp(14),[(.2,(22,86,46)),(.42,(48,134,48)),(.58,(98,176,52)),(.74,(164,208,66)),(.9,(214,228,106))])
    grass+=((n3-.5)*46*amp(9))[...,None]
    fl=(noise(U*14+9,Z*9)>.86)&(fbm(U*1.3,Z*1.3,3)>.52)
    pal=np.array([(255,246,235),(255,190,210),(255,218,70),(190,170,255)],np.float32)[(noise(U*3,Z*3)*23).astype(int)%4]
    grass=np.where((fl&(Z<22))[...,None],pal,grass)
    # moviy daryo (chapda, ilon izi)
    rc=-13.5+4.5*np.sin(Z/9.0+.6)+2*(fbm(Z/14,Z*0+2,3)-.5);rw=1.15+Z*.012
    dr=np.abs(U-rc)/rw;water=ramp(fbm(U/1.2,Z/3,4)+(n3-.5)*.3,[(.3,(20,104,190)),(.55,(56,176,230)),(.75,(150,232,246)),(.9,(240,255,255))])
    grass=mix_(grass,(232,214,150),sm(1.5,1.05,dr));grass=grass+(water-grass)*sm(1.06,.9,dr)[...,None]
    soil=ramp(n1+(n2-.5)*.45*amp(14),[(.2,(20,10,12)),(.45,(52,26,24)),(.62,(94,46,32)),(.8,(132,76,48)),(.92,(168,112,76))])
    soil+=((n3-.5)*38*amp(9))[...,None]
    cr=np.abs(fbm(U/2.6+fbm(U,Z,3),Z/3.4,4)-.5);lava=sm(.022,.004,cr)*sm(.38,.6,fbm(U/8,Z/8,3))*sm(1.2,4.0,wu)
    glow=sm(.075,.0,cr)*sm(.38,.6,fbm(U/8,Z/8,3))*sm(1.2,4.0,wu)
    soil=soil+np.array([190,54,8],np.float32)*(glow*.6*amp(60))[...,None]
    soil=soil+(np.array([255,190,60],np.float32)-soil)*(lava*amp(45))[...,None]
    g=grass+(soil-grass)*m[...,None]
    # o'rtadagi qo'shilish chizig'i: nurli ko'pik
    edge=np.exp(-((wu-.1)/.5)**2)*sm(.42,.7,fbm(wu*2.2,Z*1.1,4))
    g+=np.array([255,224,150],np.float32)*(edge*.45*amp(30))[...,None]
    hz=mix_(np.zeros_like(g)+np.array((188,226,224),np.float32),(196,84,50),m)
    g=g+(hz-g)*(sm(16,150,Z)*.85)[...,None]
    g*=(1-.34*sm(9.5,4.5,Z))[...,None]
    img[hy:]=g
    out=np.zeros((h,w,4),np.uint8);out[...,:3]=np.clip(img,0,255);out[...,3]=255
    if not orqa:return out
    # orqa manzara: tog'lar va qora bulut
    qora_bulut(out,SS,CX);toglar(out,SS,YH)
    return out
def toglar(out,SS,YH):
    pg=[(0,(58,92,170)),(.5,(108,150,214)),(1,(214,234,250))];snow=[(0,(150,178,226)),(.5,(220,234,252)),(1,(255,252,244))]
    tizma(out,SS,-300,1050,215,YH+4,3,pg,snow);tizma(out,SS,520,1640,360,YH+4,8,pg,snow,tk=.75)
    tizma(out,SS,-200,700,455,YH+8,5,[(0,(20,74,70)),(.5,(46,128,88)),(1,(138,200,110))],tk=.45)
    tizma(out,SS,1750,2900,430,YH+4,9,[(0,(14,6,14)),(.5,(44,16,22)),(1,(140,52,30))],tuman=(190,80,40),tk=.55)
    tizma(out,SS,2500,3700,455,YH+6,4,[(0,(10,4,10)),(.5,(34,10,18)),(1,(110,36,24))],tuman=(170,66,36),tk=.5,lava=True)

# ---------------- tog'lar: qirrali, qorli, yon nurli
def tizma(img,SS,x0,x1,top,base,seed,pal,qor=None,tuman=(200,228,240),tk=.6,lava=False):
    h,w=img.shape[:2];X0,X1=max(0,int(x0*SS)),min(w,int(x1*SS));Y0,Y1=max(0,int((top-60)*SS)),min(h,int((base+6)*SS))
    x,y=np.meshgrid(np.arange(X0,X1,dtype=np.float32)/SS,np.arange(Y0,Y1,dtype=np.float32)/SS)
    t=(x-x0)/(x1-x0);u=x/170+seed*13
    ridge=1-np.abs(2*fbm(u,x*0+seed*7.7,5)-1)
    hgt=np.clip(np.sin(np.clip(t,0,1)*np.pi),0,1)**.6*(base-top)*(.25+.95*ridge**2.2)
    crest=base-hgt;al=sm(-1.0,1.0,y-crest)
    d=(y-crest)/np.maximum(base-crest,1)
    # yon bag'ir qiyaligi: qirradan pastga qiya oqqan shovqin
    def rel(dx):return fbm((x+dx+(y-crest)*.55)/62+seed,(y-(x+dx)*.35)/150,5)
    lit=np.clip((rel(0)-rel(9))*4.2+.5,0,1)
    col=ramp(lit,pal)
    if qor is not None:
        snow=sm(.02,-.02,d-(.20+.34*(fbm((x+(y-crest)*.6)/34,y/90,4)-.5)*2))*sm(.42,.62,ridge)
        col=col+(ramp(lit,qor)-col)*snow[...,None]
    if lava:
        v=np.abs(fbm((x+(y-crest)*.3)/46+seed,y/120,4)-.5);ln=sm(.02,.002,v)*sm(.55,.0,d)
        col=col+np.array([255,110,20],np.float32)*(ln*.9+sm(.08,0,v)*.25*sm(.6,0,d))[...,None]
    col=col+(np.array(tuman,np.float32)-col)*(sm(.25,1.0,d)*tk)[...,None]
    reg=img[Y0:Y1,X0:X1,:3].astype(np.float32);reg+=(col-reg)*al[...,None];img[Y0:Y1,X0:X1,:3]=np.clip(reg,0,255)
# ---------------- qora bulut to'plami (dumbul-dumbul, tagidan olov yoritgan)
def qora_bulut(img,SS,CX):
    h,w=img.shape[:2];X0=int((CX+60)*SS);Y1=int(600*SS)
    x,y=np.meshgrid(np.arange(X0,w,dtype=np.float32)/SS,np.arange(0,Y1,dtype=np.float32)/SS)
    g=np.random.default_rng(14)
    wx=x+90*(fbm(x/120,y/120,5)-.5);wy=y+90*(fbm(x/120+9,y/120+4,5)-.5)
    H=np.zeros_like(x)          # balandlik maydoni: sharsimon bulut bo'laklari
    B=[(CX+1130,170,470),(CX+720,130,340),(CX+1520,260,360),(CX+380,20,260),(CX+900,330,250),(CX+1300,390,250),(CX+600,260,210),(CX+1000,60,380)]
    for bx,by,r in B:
        for i in range(16):
            a=g.uniform(0,6.283);q=g.uniform(0,1)**.6;cx_=bx+np.cos(a)*r*q*1.25;cy_=by+np.sin(a)*r*q*.55;R=r*g.uniform(.24,.5)
            dd=1-((wx-cx_)**2+((wy-cy_)*1.25)**2)/(R*R);H=np.maximum(H,np.sqrt(np.clip(dd,0,1))*R)
    H=H+46*(fbm(x/44,y/36,5)-.5)*(H>0)
    al=sm(0,34,H+40*(fbm(x/80,y/60,5)-.5))*sm(600,470,y)
    Hb=cv2.GaussianBlur(H,(0,0),7*SS)
    gy,gx=np.gradient(Hb);gx*=SS;gy*=SS
    under=np.clip(-gy*.0+gy*-1.0,-1.5,1.5);under=np.clip(gy*-.85,0,1)          # pastga qaragan yuzlar
    top_=np.clip(gy*.85,0,1)
    rim=np.clip(al-cv2.warpAffine(al,np.float32([[1,0,0],[0,1,-15*SS]]),(al.shape[1],al.shape[0]),borderMode=cv2.BORDER_REPLICATE),0,1)
    c=np.zeros(H.shape+(3,),np.float32)+np.array([22,10,22],np.float32)
    c+=np.array([46,26,52],np.float32)*top_[...,None]
    low=sm(20,430,y)
    c+=np.array([255,84,24],np.float32)*(under*(.3+1.1*low))[...,None]
    c+=np.array([255,176,70],np.float32)*(cv2.GaussianBlur(rim,(0,0),2*SS)*(.45+1.0*low))[...,None]
    c*=(.78+.45*fbm(x/90,y/70,5))[...,None]
    reg=img[:Y1,X0:,:3].astype(np.float32);reg+=(c-reg)*(al*.98)[...,None];img[:Y1,X0:,:3]=np.clip(reg,0,255)
# ---------------- olov tili (tayyor sprite, shovqinli)
def alanga(seed,w=220,h=340,p=0.):
    """p: 0..1 loop ichidagi payt; shovqin tepaga oqadi, ikki nusxa almashib ulanadi"""
    x,y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));u=(x-w/2)/(w/2);v=(h-18-y)/(h-40)
    def f(sx,sy,add,o):
        a=fbm(x/sx+add,(y+o)/sy+add*.6,5);b=fbm(x/sx+add,(y+o-150)/sy+add*.6,5);return a*(1-p)+b*p
    n=f(34,58,seed*5,p*150);n2=f(17,26,seed,p*150)
    ux=u+(n-.5)*1.7*np.clip(v+.15,0,1);vv=v+(n2-.5)*.6
    wid=np.clip(1-vv,0,1)**.75*(.55+.3*sm(0,.25,vv))
    I=sm(wid,wid*.25,np.abs(ux))*sm(1.0,.45,vv)*sm(-.12,.05,v)
    I=I*(.45+.9*f(26,40,seed*9,p*150))
    col=ramp(np.clip(I,0,1),[(0,(120,10,6)),(.25,(214,40,8)),(.5,(255,122,12)),(.72,(255,200,50)),(.95,(255,250,206))])
    a=sm(.03,.32,I)
    gl=cv2.GaussianBlur(a,(0,0),16)*.55
    A=np.clip(a+gl*(1-a),0,1)
    rgb=(col*a[...,None]+np.array([255,90,10],np.float32)*(gl*(1-a))[...,None])
    out=np.zeros((h,w,4),np.uint8);out[...,:3]=np.clip(rgb,0,255);out[...,3]=A*255
    return out
