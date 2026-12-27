"""Muqova 1080x1920. Muhim narsa y 240-1680 ichida (profil kesimi 3:4). python3 cover.py out.png"""
import sys,cv2
from art import *; import art
OW,OH,K,Q=1080,1920,1.5,2          # Q: ikki barobar katta chizib kichraytiriladi
rn=random.Random(5)
def surf(alpha=True):
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,OW*Q,OH*Q);c=cairo.Context(sf);c.scale(K*Q,K*Q);return sf,c
def arr(sf): sf.flush();return np.frombuffer(sf.get_data(),np.uint8).reshape(OH*Q,OW*Q,4).astype(np.float32)/255
def over(b,f): return f[...,:3]+b*(1-f[...,3:])
blur=lambda a,s: cv2.GaussianBlur(a,(0,0),s*Q)
def shift(a,dx,dy): return cv2.warpAffine(a,np.float32([[1,0,dx*Q],[0,1,dy*Q]]),(OW*Q,OH*Q))
# --- shom payti cho'l
HZ=700;SX,SY=360,600
sf,c=surf()
grad(c,-10,HZ,[(28,26,74),(74,44,112),(176,66,104),(244,120,72),(255,196,104)])
for i in range(70):
    x,y=rn.uniform(0,W),rn.uniform(0,330)**1.0;c.arc(x,y,rn.uniform(.6,1.7),0,6.3);c.set_source_rgba(1,.96,.88,rn.uniform(.25,.9)*(1-y/360));c.fill()
c.save();c.translate(SX,SY)
for i in range(22):
    a=i/22*6.283+.1;c.new_path();c.move_to(0,0);c.line_to(1000*math.cos(a-.06),1000*math.sin(a-.06));c.line_to(1000*math.cos(a+.06),1000*math.sin(a+.06));c.close_path()
    g=cairo.RadialGradient(0,0,150,0,0,720);g.add_color_stop_rgba(0,1,.84,.5,.30);g.add_color_stop_rgba(1,1,.8,.5,0);c.set_source(g);c.fill()
g=cairo.RadialGradient(0,0,150,0,0,470);g.add_color_stop_rgba(0,1,.86,.5,.85);g.add_color_stop_rgba(.35,1,.66,.36,.4);g.add_color_stop_rgba(1,1,.5,.3,0);c.set_source(g);c.arc(0,0,470,0,6.3);c.fill()
g=cairo.LinearGradient(0,-215,0,215);g.add_color_stop_rgb(0,1,.96,.74);g.add_color_stop_rgb(1,1,.72,.30);c.set_source(g);c.arc(0,0,215,0,6.3);c.fill();c.restore()
for x,y,s in ((90,470,1.1),(640,430,1.0),(600,560,.7)):        # shafaqli bulutlar
    for dx,dy,r in ((-90,6,26),(-40,-6,36),(20,-10,42),(76,0,32),(130,8,20)):
        g=cairo.RadialGradient(x+dx*s,y+dy*s,0,x+dx*s,y+dy*s,r*s*1.4);g.add_color_stop_rgba(0,1,.72,.62,.6);g.add_color_stop_rgba(1,1,.55,.5,0);c.set_source(g);c.arc(x+dx*s,y+dy*s,r*s*1.4,0,6.3);c.fill()
def dune(p,top,bot,y1):
    c.new_path();c.move_to(-20,H+20);c.line_to(*p[0]);spline_pts=p
    for a,b in zip(p,p[1:]): m=(a[0]+b[0])/2;c.curve_to(m,a[1],m,b[1],*b)
    c.line_to(W+20,H+20);c.close_path();g=cairo.LinearGradient(0,min(q[1] for q in p),0,y1);g.add_color_stop_rgb(0,*rgb(top)[:3]);g.add_color_stop_rgb(1,*rgb(bot)[:3]);c.set_source(g);c.fill_preserve();c.set_source_rgba(1,.86,.6,.55);c.set_line_width(2.6);c.stroke()
dune([(-20,HZ-34),(130,HZ-74),(300,HZ-26),(480,HZ-52),(640,HZ-92),(740,HZ-50)],(196,92,92),(150,62,84),HZ+80)
dune([(-20,HZ+14),(180,HZ-16),(380,HZ+12),(560,HZ-10),(740,HZ+22)],(226,128,76),(168,78,66),HZ+170)
dune([(-20,HZ+70),(160,HZ+52),(400,HZ+40),(600,HZ+62),(740,HZ+44)],(240,166,88),(128,62,52),H)
# yo'l: ufqdagi quyoshga ketgan mayda izlar
def path(u): return (SX-6+70*math.sin(u*4.2)*(u**1.1)+u*60,HZ+44+u**1.7*560)
for i in range(46):
    u=i/45;x,y=path(u);s=.12+u*1.15;sd=1 if i%2 else -1
    c.save();c.translate(x+sd*15*s,y);c.scale(s,s*.5);c.arc(0,0,9,0,6.3);c.restore();c.set_source_rgba(.36,.14,.14,.5);c.fill()
art._n[0]=0
for i in range(26):
    u=rn.random();y=HZ+90+u*460;crack(c,rn.uniform(0,W),y,.5+u*1.5,rn)
for x,y,s in ((60,985,1.5),(668,960,1.4),(28,1180,2.0),(690,1200,2.1),(150,850,.7),(560,840,.7)): tuft(c,x,y,s,int(x),0)
for i in range(20):
    u=rn.random();y=HZ+80+u*480;w=5+u*17;x=rn.uniform(0,W);oval(c,x+w*.3,y+w*.3,w,w*.3,(70,30,34),None,a=.4);oval(c,x,y,w*.65,w*.4,(188,120,86),(70,34,34),2)
bg=arr(sf)[...,:3].copy()
# --- personajlar alohida qatlamda, keyin quyosh nuri bilan
def layer(fn):
    s,c=surf();fn(c);return arr(s).copy()
def light(bg,f,rim=(.42,.80,1.),k=1.,glow=.5,dx=0):
    a=f[...,3];inner=np.clip(a-shift(blur(a,2.2),-5+dx,9),0,1)*(a>.5);inner=blur(inner,.5)*k
    f=f.copy();hsh=np.linspace(0,1,OH*Q)[:,None,None];f[...,:3]*=1-.18*np.clip((hsh-.45)*2,0,1)
    f[...,:3]+=(np.array(rim)-f[...,:3])*np.clip(inner,0,1)[...,None]*.85*a[...,None]
    halo=np.clip(blur(a,14)-a*.0,0,1)[...,None]*glow;bg=bg+(np.array([.36,.70,1.])-bg)*halo*.75
    return over(bg,f)
def boy(c): art._n[0]=50;figure(c,'b',632,948,.86,-.24,0,walk=0,amp=0,bob=0,look=(-.6,-.1),lid=.0,brow=1.3,frown=-1.2,mo=(.75,.55),armR=(20,93),armL=(-20,93))
def ant(c): art._n[0]=90;art.ANT=.66;figure(c,'a',352,1118,1.84,.30,0,walk=.95,amp=1.1,lean=.25,look=(.15,-.75),lid=.17,brow=.75,frown=.0,mo=(-1,1.05),tilt=-.05,ant=.05,armR=(46,-50),armL=(-24,80))
bg=light(bg,layer(boy),k=.7,glow=.35);sh=layer(lambda c:oval(c,352,1122,175,23,(40,14,24),None,a=.75));bg=over(bg,cv2.GaussianBlur(sh,(0,0),7*Q))
bg=light(bg,layer(ant),glow=.6)
# chang va uchqunlar
s,c=surf()
for i in range(90):
    x,y=rn.uniform(0,W),rn.uniform(480,1240);r=rn.uniform(.8,3.2);c.arc(x,y,r,0,6.3);c.set_source_rgba(1,.88,.6,rn.uniform(.2,.75));c.fill()
bg=over(bg,arr(s))
yy,xx=np.mgrid[0:OH*Q,0:OW*Q].astype(np.float32);v=((xx/(OW*Q)-.5)**2*1.1+(yy/(OH*Q)-.52)**2)**1.3;bg*=(1-1.05*v)[...,None]
top=np.clip(1-(yy/(OH*Q)-.10)/.27,0,1)[...,None];bg*=1-.38*top
# --- yozuvlar
def text(lines):
    s,c=surf()
    for t,x,y,size,fill,wmax in lines:
        c.select_font_face('Inter Display Black',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);c.set_font_size(size);e=c.text_extents(t);sx=min(1,wmax/e[2])
        c.save();c.translate(x,y);c.rotate(-.035);c.scale(sx,1);c.set_line_join(cairo.LINE_JOIN_ROUND)
        for dy,w,col in ((11,18,(24,10,34)),(0,18,(24,10,34))):
            c.new_path();c.move_to(-e[2]/2-e[0],dy);c.text_path(t);c.set_source_rgb(*rgb(col)[:3]);c.set_line_width(w);c.stroke_preserve();c.fill()
        c.new_path();c.move_to(-e[2]/2-e[0],0);c.text_path(t);g=cairo.LinearGradient(0,-size*.75,0,0);g.add_color_stop_rgb(0,*rgb(fill[0])[:3]);g.add_color_stop_rgb(1,*rgb(fill[1])[:3]);c.set_source(g);c.fill();c.restore()
    return arr(s).copy()
T=text([('УМРАШ 2 МОҲ,',360,262,92,((255,255,255),(255,236,214)),560),('РОҲАШ ҲАҶ!',360,386,128,((255,238,120),(255,176,32)),610)])
a=blur(T[...,3],10)[...,None]*.55;bg=bg*(1-a);bg=over(bg,T)
def ribbon(c):
    c.save();c.translate(150,1062);c.rotate(-.05);c.scale(.82,.82)
    shape(c,[(-150,-34),(150,-38),(156,30),(-146,36)],(206,40,56),(24,10,34),7,k=.02,amp=0)
    c.select_font_face('Inter Display Black',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);c.set_font_size(41);t='МЕРАСАД?';e=c.text_extents(t);c.move_to(-e[2]/2-e[0]+3,13);c.text_path(t);c.set_source_rgb(1,1,1);c.fill();c.restore()
r=layer(ribbon);bg=bg*(1-blur(shift(r[...,3],0,8),6)[...,None]*.5);bg=over(bg,r)
bg=np.clip((bg-.5)*1.06+.51,0,1);im=cv2.resize((bg*255).astype(np.float32),(OW,OH),interpolation=cv2.INTER_AREA);im+=np.random.default_rng(1).normal(0,1.6,im.shape)
im=np.clip(im,0,255).astype(np.uint8);cv2.imwrite(sys.argv[1],im);cv2.imwrite(sys.argv[1].replace('.png','_grid.png'),cv2.resize(im[240:1680],(270,360),interpolation=cv2.INTER_AREA))
