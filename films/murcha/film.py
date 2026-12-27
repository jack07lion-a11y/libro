import sys,math,random,subprocess,numpy as np,cv2,cairocffi as cairo
from art import *; import art
from dialog import SUBS,mouth,END
from multiprocessing import Pool
FPS=30;OW,OH=1080,1920;K=1.5;P=.93
def ph(t): return 6.2832*t/P
def blink(t,ts): return any(a<=t<a+.13 for a in ts)
BL=[2.36,5.75,7.75,9.6,12.35,16.45,18.75,19.55]
def curve(t,k):
    for (a,x),(b,y) in zip(k,k[1:]):
        if t<=b: return x if t<a else lerp(x,y,ease((t-a)/(b-a)))
    return k[-1][1]
def arm_mix(a,b,u): return (lerp(a[0],b[0],u),lerp(a[1],b[1],u))
def top_view(c,kind,x,y,rot,s,walk,amp,T,up=0):
    c.save();c.translate(x,y);oval(c,-26*s,30*s,60*s,34*s,(80,60,40),None,a=.3);c.rotate(rot);c.scale(s,s)   # rot=0 o'ngga
    A=kind=='a'
    for sd in (-1,1):
        f=math.sin(walk+(0 if sd>0 else 3.14))*30*amp
        f*=1 if A else 2;line(c,[(-6,sd*13),(f,sd*18),(f+15,sd*19)],INK,11)
        g=lerp(-f*.9,34,up if sd>0 else 0);q=0 if A else 22;line(c,[(4,sd*(26+q)),(g*.5+4,sd*(42+q+16*up*(sd>0))),(g+8,sd*(44+q+34*up*(sd>0)))],INK,10)
        if A: line(c,[(-12,sd*20),(-14-f*.4,sd*40)],INK,8)
    if A:
        oval(c,-52,0,42,31,(150,60,38),INK,5,shade=(118,44,32))
        for k in (-66,-48,-32): line(c,[(k,-26),(k-6,0),(k,26)],(104,38,28),3)
        oval(c,0,0,21,31,(248,244,234),INK,5)
        line(c,[(30,-34),(-10,-32),(-62,-42)],(116,74,42),8);oval(c,-70,-44,25,24,(206,46,58),INK,5);oval(c,-74,-46,8,12,(246,196,62),None);oval(c,-60,-38,6,8,(250,246,236),None)
        w=math.sin(walk)*6
        for sd in (-1,1): line(c,[(58,sd*16),(84,sd*24+w*.4),(118,sd*28+w)],INK,6);oval(c,118,sd*28+w,7,7,(232,158,58),INK,4)
        oval(c,34,0,40,37,(190,86,48),INK,5.5,shade=(158,64,38))
    else:
        oval(c,-4,0,30,64,(48,92,168),INK,5)
        for k in (-56,-47,47,56): line(c,[(-16,k),(8,k)],(236,190,70),3.4)
        oval(c,8,0,44,44,(38,28,28),INK,5);oval(c,4,0,37,37,(24,96,84),INK,5,shade=(16,72,66))
        for i in range(6): oval(c,4+20*math.cos(i*1.047),20*math.sin(i*1.047),4.5,7,(250,246,236),None)
        oval(c,4,0,5,5,(206,58,58),None)
    c.restore()
SHOTS=[0,1.2,3.36,7.62,9.2,11.87,13.4,15.97,17.97,19.9,99]
def antf(c,t,x,y,s,yaw,**k):
    w=ph(t);k.setdefault('ant',math.sin(w-.7)*.8);k.setdefault('mo',mouth('a',t));k.setdefault('walk',w)
    if blink(t,BL): k['lid']=1
    figure(c,'a',x,y,s,yaw,t,**k)
def scene(c,t,tr):
    """t - 12 kadr/s ga bo'lingan vaqt (asl videodagidek "ikkitada bir" harakat), tr - silliq vaqt"""
    n=max(i for i,a in enumerate(SHOTS) if tr>=a);u=tr-SHOTS[n];w=ph(t)
    if n==0:
        desert(c,850,tr,2);tuft(c,640,985,1.2,3,tr)
        if t>.62: figure(c,'b',-90+(t-.62)*300,1190,1.5,1.35,t,walk=ph(t)*1.1,lean=.1,look=(.6,.5),lid=.15,mo=mouth('b',t),armR=None)
        for i in range(5):                   # chang
            a=(tr*1.8+i*.37)%1;oval(c,80+t*225-45-a*60,1130-a*24,9+a*18,6+a*10,(232,210,166),None,a=.5*(1-a))
        antf(c,t,80+t*225,1130,1.02,1.25,lean=.5,look=(.2,0),lid=.36,walk=ph(t)*1.5)
    elif n in (1,3,5):
        desert(c,1010,tr,4+n,1.3);sx=math.sin(w)*16;by=abs(math.sin(w))*-26
        s=4.25;x=(350,372,352)[n//2]+sx;yh=655+by-(6*u)
        if n==1:
            e=curve(t,[(1.2,0),(2.3,0),(2.5,1)]);look=(lerp(-.85,0,e),lerp(-.6,-.1,e));lid=lerp(.03,.44,e);br=lerp(.9,0,e);fr=lerp(-.6,.45,e);kw={}
        elif n==3:
            e=curve(t,[(7.62,1),(7.95,1),(8.1,0)]);look=(lerp(0,.8,e),lerp(-.05,.5,e));lid=lerp(.42,.5,e);br=curve(t,[(8.1,0),(8.3,.5),(8.8,.1)]);fr=.4;kw={}
        else:
            e=0;look=(0,-.05);lid=.42;br=curve(t,[(11.9,.7),(12.4,.5),(13,0)]);fr=.1;kw={}
        antf(c,t,x,yh+243*s,s,.06*math.sin(w*.5)-.06,bob=0,look=look,lid=lid,brow=br,frown=fr,tilt=math.sin(w)*.035,**kw)
    elif n in (2,4):
        desert(c,890,tr,6+n,1.1);s=2.75;x=350+math.sin(w)*17;yh=802-abs(math.sin(w))*24;kw={}
        if n==2:
            look=(curve(t,[(5.8,0),(6,-.75),(6.9,-.7),(7.1,.75)]),curve(t,[(5.8,-.05),(6,.15)]));lid=.44;br=curve(t,[(3.8,0),(3.9,.6),(4.4,0),(5.9,0),(6.2,.35)]);fr=.35
        else:
            look=(0,-.05);lid=.43;br=curve(t,[(10.8,0),(11.05,.9),(11.8,.7)]);fr=curve(t,[(10.8,.4),(11.05,-.5)])
            g=curve(t,[(10.75,0),(11.02,1),(11.6,1),(11.8,.55)])
            if g>0: kw=dict(armR=arm_mix((17,74),(62,-40-6*math.sin(t*14)),back(g) if g<1 else 1),tilt=-.07*g)
        kw.setdefault('tilt',math.sin(w)*.035)
        antf(c,t,x,yh+243*s,s,.05*math.sin(w*.5),bob=0,look=look,lid=lid,brow=br,frown=fr,**kw)
    elif n==6:
        ground_top(c,tr);st=ease((t-14.15)/.5);g=min(t,14.35)-13.4
        top_view(c,'a',330+g*165,430-0*g,lerp(0,1.95,st),1.12,ph(t)*1.4,1-st,t,up=back((t-14.6)/.3)*(1+.1*math.sin(t*9)) if t>14.6 else 0)
        g=min(t,14.75)-13.4;st=ease((t-14.5)/.4)
        top_view(c,'b',150+g*140,800,lerp(0,-1.0,st),1.5,ph(t)*1.2,1-st,t)
    elif n==7:
        desert(c,790,tr,21,1.15)
        yaw=curve(t,[(16.62,.72),(16.95,1.7),(17.25,2.85),(17.45,3.05)]);wk=ease((t-16.7)/.3);go=max(0,t-16.9)
        s=2.0-.12*go;yy=1240-55*go;g=curve(t,[(17.25,0),(17.5,1),(17.97,1)]);wv=curve(t,[(16.5,1),(16.8,0)])
        kw={}
        if wv>0: kw['armL']=arm_mix((-17,74),(-46-10*math.sin(t*9),-62),wv)
        if g>0: kw.update(armL=arm_mix((17,74),(66,-30-8*math.sin(t*12)),back(g)),armR=arm_mix((-17,74),(-66,-30+8*math.sin(t*12)),back(g)))
        antf(c,t,330+go*20,yy,s,yaw,amp=wk,look=(-.1,-.05),lid=.42,brow=.25,frown=-.1,tilt=.05*math.sin(t*3),lean=.12,**kw)
    elif n==8:
        desert(c,1120,tr,31,1.3);z=1+.012*u;c.translate(360,600);c.scale(z,z);c.translate(-360,-600)
        br=math.sin(t*2.6)*4;s=3.7
        d=curve(t,[(18.0,0),(18.7,.25),(19.1,1)])
        figure(c,'b',350,440+300*s+br,s,.12+.1*d,t,walk=0,amp=0,bob=0,look=(.5-.3*d,.05+.5*d),lid=1 if blink(t,BL) else .12+.2*d,brow=.45+.35*d,frown=-.7-.5*d,mo=(.0,.72),tilt=.05*d)
    else:
        desert(c,650,tr,41,1.1);tuft(c,130,860,1.7,5,tr);go=t-19.9;s=.86-.055*go;g=curve(t,[(20.7,0),(20.95,1),(21.9,1)])
        kw={}
        if g>0: kw['armR']=arm_mix((-17,74),(-48-20*math.sin(t*13),-66),back(g))
        antf(c,t,300+go*26,850-go*17,s,2.95 if g==0 else lerp(2.95,2.6,g),lid=.4,**kw)
def spark(c,x,y,r,a):
    if a<=0:return
    for k in range(4):
        q=k*1.5708+.785*0;c.save();c.translate(x,y);c.rotate(q+.35);g=cairo.LinearGradient(0,0,r,0);g.add_color_stop_rgba(0,1,1,.92,a);g.add_color_stop_rgba(1,1,1,.8,0);c.set_source(g)
        c.move_to(0,-1.5);c.line_to(r,0);c.line_to(0,1.5);c.close_path();c.fill();c.restore()
    c.set_source_rgba(1,1,.95,a);c.arc(x,y,2.3,0,6.3);c.fill()
def overlay(c,t):
    dim=1-ease((t-21.75)/.85)
    c.rectangle(0,612,W,54);c.set_source_rgba(.13,.13,.15,.74*dim);c.fill()
    for y in (612,666): c.rectangle(0,y-1.2,W,2.4);c.set_source_rgba(.97,.95,.68,.85*dim);c.fill()
    for i,x in enumerate((70,205,410,615)): spark(c,x,612,40+13*math.sin(t*5+i*2),(.6+.4*math.sin(t*6.3+i*1.7))*dim)
    for k in range(3):
        q=int(t*2.2+k*.33);f=(t*2.2+k*.33)%1;r=random.Random(q*7+k);spark(c,r.uniform(60,660),r.uniform(560,1120),30*math.sin(f*3.14),math.sin(f*3.14)*.8*dim)
    for a,b,x in SUBS:
        if a<=t<b:
            z=1+.12*(1-ease((t-a)/.09));c.select_font_face('Inter',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);c.set_font_size(36)
            e=c.text_extents(x);c.save();c.translate(W/2,639);c.scale(z*.86,z);c.move_to(-e[2]/2-e[0],13);c.text_path(x);c.set_source_rgba(0,0,0,.6);c.set_line_width(4);c.set_line_join(cairo.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(1,1,.98);c.fill();c.restore()
rg=np.random.default_rng(4);GR=[cv2.resize(rg.standard_normal((OH//2,OW//2)).astype(np.float32),(OW,OH))[...,None]*5.2 for _ in range(6)]
yy,xx=np.mgrid[0:OH,0:OW];VIG=(1-.2*(((xx/OW-.5)**2+(yy/OH-.5)**2)*2)**1.2).astype(np.float32)[...,None];SCAN=(1-.035*(yy%4<2)).astype(np.float32)[...,None]
def frame(i):
    t=i/FPS;tq=max(int(t*12+1e-6)/12,0);tq=max(tq,max(a for a in SHOTS if a<=t+1e-6));BOIL[0]=int(t*8)%3;art._n[0]=0
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,OW,OH);c=cairo.Context(sf);c.scale(K,K);c.save();scene(c,tq,t+1e-6);c.restore()
    im=np.frombuffer(sf.get_data(),np.uint8).reshape(OH,OW,4)[...,:3].astype(np.float32)
    im[...,2]=np.roll(im[...,2],2,1);im[...,0]=np.roll(im[...,0],-2,1)          # eski kasseta ranglari
    im=im*.9+18;im=(im+GR[(i//2)%6])*VIG*SCAN;r=random.Random(i//2)
    for _ in range(3): 
        x,y=r.randrange(OW-40),r.randrange(OH-6);im[y:y+3,x:x+r.randrange(6,34)]+=60
    im*=1-ease((t-21.75)/.85)
    im=np.clip(im,0,255).astype(np.uint8);b=np.dstack([im,np.full((OH,OW),255,np.uint8)]).copy();sf=cairo.ImageSurface(cairo.FORMAT_RGB24,OW,OH,memoryview(b.reshape(-1)));c=cairo.Context(sf);c.scale(K,K);overlay(c,t);sf.flush()
    return b[...,:3].tobytes()
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[3:]];ims=[cv2.resize(np.frombuffer(frame(round(t*30)),np.uint8).reshape(OH,OW,3),(360,640),interpolation=cv2.INTER_AREA) for t in ts]
        while len(ims)%5: ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[k:k+5]) for k in range(0,len(ims),5)]))
    else:
        N=round(END*FPS);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','12','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        with Pool(4) as q:
            for b in q.imap(frame,range(N),4): p.stdin.write(b)
        p.stdin.close();p.wait()
