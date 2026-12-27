import cairocffi as cairo, math, random, numpy as np
W,H=720,1280
INK=(26,20,22);BOIL=[0];_n=[0];ANT=1.   # ANT: mo'ylov balandligi
def rgb(c,a=1.): return (c[0]/255,c[1]/255,c[2]/255,a)
def ease(u): u=min(1,max(0,u));return u*u*(3-2*u)
def back(u): u=min(1,max(0,u))-1;return 1+u*u*(2.7*u+1.7)
def lerp(a,b,u): return a+(b-a)*u
def jit(p,amp):
    _n[0]+=1;r=random.Random(_n[0]*31+BOIL[0]*7919);return [(x+r.uniform(-amp,amp),y+r.uniform(-amp,amp)) for x,y in p]
def spline(c,p,closed=True,k=1/6):
    n=len(p);c.move_to(*p[0])
    for i in range(n if closed else n-1):
        g=(lambda j:p[j%n]) if closed else (lambda j:p[min(max(j,0),n-1)])
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2)
        c.curve_to(b[0]+(d[0]-a[0])*k,b[1]+(d[1]-a[1])*k,d[0]-(e[0]-b[0])*k,d[1]-(e[1]-b[1])*k,*d)
    if closed:c.close_path()
def shape(c,p,fill=None,line=INK,w=3.,closed=True,a=1.,amp=.5,k=1/6,shade=None):
    c.new_path();spline(c,jit(p,amp),closed,k)
    if fill: c.set_source_rgba(*rgb(fill,a));c.fill_preserve()
    if shade:
        x0,y0,x1,y1=c.path_extents();path=c.copy_path();c.save();c.clip()
        c.rectangle(x0-20,y0-20,x1-x0+40,y1-y0+40);c.save();c.translate(-(x1-x0)*.13,-(y1-y0)*.07);c.append_path(path);c.restore()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.set_source_rgba(*rgb(shade,.85*a));c.fill();c.restore();c.new_path();c.append_path(path)
    if line and w>0:
        c.set_source_rgba(*rgb(line,a));c.set_line_width(w);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_cap(cairo.LINE_CAP_ROUND);c.stroke()
    c.new_path()
def line(c,p,col=INK,w=3.,a=1.,amp=.5): shape(c,p,None,col,w,False,a,amp)
def ell(x,y,rx,ry,n=14): return [(x+rx*math.cos(i/n*6.2832),y+ry*math.sin(i/n*6.2832)) for i in range(n)]
def oval(c,x,y,rx,ry,fill,line=INK,w=3.,a=1.,amp=.4,shade=None): shape(c,ell(x,y,rx,ry),fill,line,w,True,a,amp,.1745,shade)
def ik(ax,ay,bx,by,l1,l2,side):
    dx,dy=bx-ax,by-ay;d=max(math.hypot(dx,dy),1e-3)
    if d>=l1+l2-.5: return (ax+dx*l1/(l1+l2),ay+dy*l1/(l1+l2))
    d=max(d,abs(l1-l2)+.5);u=(l1*l1-l2*l2+d*d)/(2*d);h=math.sqrt(max(l1*l1-u*u,0))
    return (ax+dx/d*u-dy/d*h*side,ay+dy/d*u+dx/d*h*side)

# ---------- personaj: bitta "skelet", yaw = burilish (0 kameraga, pi/2 o'ngga, pi orqa)
def head(c,kind,x,y,yaw,lw,tilt=0,look=(0,0),lid=.4,brow=0,mo=(0,1),ant=0,T=0,frown=.4):
    c.save();c.translate(x,y);c.rotate(tilt)
    A=kind=='a';rx,ry=(56,67) if A else (58,60)
    skin,shd=((190,86,48),(158,64,38)) if A else ((250,246,236),(222,214,204))
    s,co=math.sin(yaw),math.cos(yaw)
    def antenna(front):
        for sd in (-1,1):
            z=sd*s*.5+co*.4
            bx=sd*24*co+20*s;by=-ry+7-abs(sd*co)*1.5
            sw=ant*(1+.25*sd)
            p=[(bx,by),(bx+sd*7*co+sw*7,by-32),(bx+sd*12*co+sw*20+8*s,by-60),(bx+sd*24*co+sw*42+30*s,by-84+abs(sw)*8),(bx+sd*34*co+sw*62+50*s,by-92+abs(sw)*22)]
            p=[(q[0],by+(q[1]-by)*ANT) for q in p]
            line(c,p,INK,lw*1.45);oval(c,*p[-1],7.5,7.5,(232,158,58),INK,lw*.8,amp=.12)
    if A: antenna(0)
    pts=ell(0,0,rx,ry,16)
    if A: pts=[(px*(1-.10*(py/ry)),py) for px,py in pts]
    shape(c,pts,skin,INK,lw,shade=shd)
    # hamma yuz qismlari bosh ichida qirqiladi
    c.save();c.new_path();spline(c,pts);c.clip()
    def fx(a,r=1.): return rx*r*math.sin(yaw+a),math.cos(yaw+a)
    if A:                                   # yonoq va dog'lar
        for a in (-.72,.72):
            X,z=fx(a,.95)
            if z>.05: oval(c,X,16,11*z,7,(214,106,62),None)
    for a in (-.47,.47):
        X,z=fx(a,.93)
        if z<.06: continue
        sq=min(1,z*1.08);ex=(21.5 if A else 15)*sq;ey=22 if A else 17;Y=-13 if A else -2
        E=ell(X,Y,ex,ey,14);shape(c,E,(252,250,242),INK,lw*.62,amp=.2,k=.1745)
        c.save();c.new_path();spline(c,E,k=.1745);c.clip()
        px=X+look[0]*ex*.55+s*3;py=Y+look[1]*ey*.5
        oval(c,px,py,8.6*sq,10,(24,16,18),None);oval(c,px+3*sq,py-4,2.7*sq,2.9,(255,255,255),None,amp=0)
        ly=Y-ey+2*ey*lid
        if lid>0:
            t=(skin if A else (240,232,220))
            shape(c,[(X-40,Y-40),(X+40,Y-40),(X+40,ly),(X,ly+1.5),(X-40,ly)],t,None,k=0,amp=0);line(c,[(X-ex,ly),(X,ly+1.5),(X+ex,ly)],INK,lw*.8)
        c.restore()
        shape(c,E,None,INK,lw*.62,amp=.2,k=.1745)
        sd=1 if a>0 else -1;by=Y-ey-7-brow*7
        shape(c,[(X-sd*17*sq,by+(frown*5)),(X+sd*2*sq,by-4),(X+sd*19*sq,by-frown*2+2),(X+sd*2*sq,by+2.5)],INK,INK,lw*.55)
        if A: line(c,[(X-sd*3*sq-6,Y+ey+7),(X+sd*2,Y+ey+10),(X+6,Y+ey+8)],(120,48,30),lw*.35)
    X,z=fx(0,.9)
    if z>.03:
        o,wd=mo;m=17*wd*min(1,z+.12);Y=35 if A else 30
        if A:                               # chumoli jag'lari
            for sd in (-1,1): 
                line(c,[(X+sd*(m+3),Y-7),(X+sd*(m+8),Y+2+o*5),(X+sd*(m+2),Y+9+o*9)],INK,lw*.75)
        if o<0: line(c,[(X-m*1.05,Y-4),(X-m*.4,Y+5),(X+m*.4,Y+5),(X+m*1.05,Y-5)],INK,lw*.85)
        elif o<.08: line(c,[(X-m*.85,Y+3),(X,Y-.5),(X+m*.85,Y+3)],INK,lw*.85)
        else:
            hh=4+13*o;M=[(X-m,Y-2),(X-m*.5,Y-4),(X,Y-4.5),(X+m*.5,Y-4),(X+m,Y-2),(X+m*.72,Y+hh*.72),(X,Y+hh),(X-m*.72,Y+hh*.72)]
            shape(c,M,(92,26,32),INK,lw*.7,amp=.3);c.save();c.new_path();spline(c,M);c.clip()
            c.rectangle(X-m,Y-6,2*m,6.5+2*o);c.set_source_rgba(*rgb((250,246,236)));c.fill()
            if o>.35: oval(c,X,Y+hh+1,m*.6,hh*.42,(218,104,98),None)
            c.restore();shape(c,M,None,INK,lw*.7,amp=.2)
    c.restore()
    if not A:                               # quloq, soch, toqi
        for a in (-1.5,1.5):
            X,z=fx(a,1.)
            if z>-.5 and abs(X)>rx*.55: oval(c,X*1.05,4,8,11,skin,INK,lw*.8)
        back_=co<-.2
        hair=[(-rx-1,8 if back_ else -8),(-rx+4,-34),(0,-ry-2),(rx-4,-34),(rx+1,8 if back_ else -8)]
        n=9
        for i in range(n):
            u=i/(n-1);hair.append((lerp(rx,-rx,u),(26 if back_ else -20-9*math.sin(u*3.14))+(8 if i%2 else -3)))
        shape(c,hair,(38,28,28),INK,lw*.7,k=.06)
        cap=[(-52,-30),(-47,-56),(-30,-78),(0,-84),(30,-78),(47,-56),(52,-30),(26,-25),(0,-23),(-26,-25)]
        shape(c,cap,(24,96,84),INK,lw,shade=(16,72,66),k=.13)
        c.save();c.new_path();spline(c,cap);c.clip()
        line(c,[(-56,-40),(0,-33),(56,-40)],(240,214,150),lw*.7)
        for i in range(-3,4):                # bodom gullar
            gx=i*17+18*s
            shape(c,[(gx-5,-48),(gx,-62),(gx+6,-52),(gx+1,-45)],(250,246,236),None);oval(c,gx+1,-51,1.8,2.2,(206,58,58),None)
        c.restore()
    c.restore()

def figure(c,kind,x,y,s,yaw,T,walk=0.,amp=1.,lean=0,armL=None,armR=None,bob=None,bundle=True,**hd):
    """x,y - oyoq ostidagi nuqta. armL/armR: (dx,dy) qo'l uchi yelkadan."""
    A=kind=='a';sn,co=math.sin(yaw),math.cos(yaw)
    c.save();c.translate(x,y);c.scale(s,s);lw=5.2/s**.42 if s>1 else 5.2;L=11.5 if A else 10.5
    if s>1: L=11.5/s**.12
    b=abs(math.sin(walk))*7*amp if bob is None else bob
    hipy=(-86 if A else -118)-b;ch=(-166 if A else -232)-b;hy=(-243 if A else -300)-b*1.15
    ln=lean*sn;hx=ln*.15*60;cx=ln*60;hxx=ln*120+math.sin(walk)*3*co*amp
    c.save();c.scale(1,.2);oval(c,-20*sn,0,62,40,(70,54,40),None,a=.33);c.restore()
    def leg(sd):
        f=math.sin(walk+(0 if sd>0 else math.pi))*36*amp;up=max(0,math.cos(walk+(0 if sd>0 else math.pi)))*17*amp
        ax=hx+sd*11*co;fxx=ax+f*sn+sd*7*co;fy=-3-up+f*.13*co
        l=(-hipy)/2+5;k=ik(ax,hipy,fxx,fy,l,l,-1 if sn>.0 else 1) if abs(sn)>.3 else ((ax+fxx)/2+sd*4*abs(co),(hipy+fy)/2)
        line(c,[(ax,hipy),k,(fxx,fy)],INK,L);line(c,[(fxx,fy),(fxx+13*sn+sd*5*co,fy+1)],INK,L)
    def arm(sd,tgt,mid=False):
        ax=cx+sd*(15 if mid else 33 if not A else 26)*co;ay=ch+(46 if mid else 8)
        if mid: ax=lerp(cx,hx,.4)+sd*25*co
        if tgt is None:
            f=math.sin(walk+(math.pi if sd>0 else 0)+(1.2 if mid else 0))*30*amp
            tgt=(sd*((9 if mid else 19)+f*.12)*co+f*sn+4*sn,(40 if mid else 83 if A else 95)-abs(f)*.2)
        l=22 if mid else (44 if A else 50);bx,by=ax+tgt[0],ay+tgt[1]
        k=ik(ax,ay,bx,by,l,l,1)
        if abs(sn)<.6:                       # tirsak tashqariga
            q=ik(ax,ay,bx,by,l,l,-1);k=max(k,q,key=lambda p:p[0]*sd*co+p[1]*.3)
        line(c,[(ax,ay),k,(bx,by)],INK,L*(.72 if mid else .92))
        if tgt[1]<20 and not mid:             # ochiq kaft: uch barmoq
            d=math.atan2(by-k[1],bx-k[0])
            for q in (-.75,0,.6): line(c,[(bx,by),(bx+17*math.cos(d+q),by+17*math.sin(d+q))],INK,L*.6)
    def bund():
        if not(A and bundle):return
        sd=-1;ax=cx+sd*20*co-4*sn;ay=ch+2
        p0=(ax+34*sn+sd*2,ay+26);p1=(ax-78*sn+sd*56*co,ay-66)
        line(c,[p0,(ax,ay-4),p1],(116,74,42),L*.72)
        bx,by=p1[0],p1[1]+30+3*math.sin(walk*2+.8)*amp
        P=[(bx-6,by-26),(bx+20,by-14),(bx+31,by+12),(bx+17,by+34),(bx-14,by+35),(bx-31,by+13),(bx-20,by-13)]
        shape(c,P,(206,46,58),INK,lw,shade=(164,32,48));c.save();c.new_path();spline(c,P);c.clip()
        for i,cl in enumerate(((246,196,62),(250,246,236),(38,128,140))):   # atlas naqsh
            X=bx-22+i*21;shape(c,[(X,by-22),(X+7,by),(X+1,by+13),(X+6,by+38),(X-6,by+18),(X-3,by-2)],cl,None)
        c.restore();line(c,[(bx-13,by-34),(bx,by-26),(bx+13,by-35)],(206,46,58),L*.7)
    def abd():
        if not A:return
        ax=hx-52*sn;ay=hipy+6;r=1 if abs(sn)>.4 else .82
        oval(c,ax,ay,lerp(35,47,abs(sn)),34*r,(150,60,38),INK,lw*1.05,shade=(118,44,32))
        for k in (-.35,.12,.55):
            if abs(sn)>.4: line(c,[(ax-k*44*sn,ay-27),(ax-(k*44+7)*sn,ay),(ax-k*44*sn,ay+27)],(104,38,28),lw*.6)
            else: line(c,[(ax-26,ay+k*30),(ax,ay+k*30+7),(ax+26,ay+k*30)],(104,38,28),lw*.6)
    front=co>-.2
    far=-1 if sn>0 else 1
    if front: abd();bund()
    leg(far)
    if A: arm(far,None,True)
    arm(far,armL if far<0 else armR)
    line(c,[(hx,hipy),((hx+cx)/2-3*sn,(hipy+ch)/2),(cx,ch-10),(lerp(cx,hxx,.6),hy+45)],INK,L*1.15)
    leg(-far)
    if A:                                    # ehromga o'xshash oq mato, yelkadan o'tgan
        w=lerp(25,15,abs(sn));fl=math.sin(walk*2)*3*amp
        shape(c,[(cx-w,ch-2),(cx,ch-9),(cx+w,ch+2),(cx+w*.9,ch+34),(hx+w*1.05,hipy-4),(hx+w*1.15+fl,hipy+20),(hx,hipy+25),(hx-w*1.15+fl,hipy+19),(hx-w,hipy-6),(cx-w*.9,ch+34)],(248,244,234),INK,lw,k=.12,shade=(216,208,196))
        line(c,[(cx-w,ch+4),(cx-w*.1,ch+27),(cx+w*.9,ch+46)],(168,158,148),lw*.6);line(c,[(cx-w*.8,ch+20),(hx,hipy-12),(hx+w*.7,hipy-2)],(168,158,148),lw*.5)
    else:                                    # bolaning choponi
        w=lerp(34,20,abs(sn))
        V=[(cx-w*.8,ch-6),(cx,ch-15),(cx+w*.8,ch-6),(cx+w,ch+40),(hx+w*1.15,hipy+4),(hx+w*1.2,hipy+18),(hx,hipy+22),(hx-w*1.2,hipy+18),(hx-w*1.15,hipy+4),(cx-w,ch+40)]
        shape(c,V,(48,92,168),INK,lw,k=.12);c.save();c.new_path();spline(c,V,k=.12);c.clip()
        for i in range(-3,4):
            X=cx+i*13+3;line(c,[(X,ch-16),(X+i*1.5,ch+50),(X+i*3,hipy+30)],((236,190,70),(196,48,60),(240,236,226))[i%3],3.4)
        if front and abs(sn)<.8: shape(c,[(cx-9,ch-20),(cx+9,ch-20),(cx+3,ch+44),(cx,ch+60),(cx-3,ch+44)],(250,246,236),INK,lw*.7,k=.05)
        c.restore();shape(c,V,None,INK,lw,k=.12);line(c,[(hx-w*1.1,hipy-8),(hx,hipy-4),(hx+w*1.1,hipy-8)],(196,48,60),7)
    if A: arm(-far,None,True)
    arm(-far,armR if far<0 else armL)
    if not front: abd();bund()
    head(c,kind,hxx,hy,yaw,lw,T=T,**hd)
    c.restore()

# ---------- fon
def grad(c,y0,y1,cols,y2=None):
    g=cairo.LinearGradient(0,y0,0,y1)
    for i,k in enumerate(cols): g.add_color_stop_rgba(i/(len(cols)-1),*rgb(k))
    c.set_source(g);c.rectangle(-300,y0,W+600,(y2 or y1)-y0);c.fill()
def cloud(c,x,y,s,a):
    for dx,dy,r in ((-70,8,34),(-30,-8,48),(20,-16,56),(66,2,40),(104,12,24)):
        g=cairo.RadialGradient(x+dx*s,y+dy*s,0,x+dx*s,y+dy*s,r*s*1.25);g.add_color_stop_rgba(0,1,.985,.95,a);g.add_color_stop_rgba(.55,1,.985,.95,a*.7);g.add_color_stop_rgba(1,1,1,1,0)
        c.set_source(g);c.arc(x+dx*s,y+dy*s,r*s*1.25,0,6.3);c.fill()
def tuft(c,x,y,s,seed,T):
    r=random.Random(seed)
    for i in range(int(13+4*s)):
        a=-1.57+r.uniform(-1.1,1.1);l=r.uniform(20,48)*s;sw=math.sin(T*2.2+i)*2*s
        line(c,[(x+r.uniform(-12,12)*s,y),(x+math.cos(a)*l*.55,y+math.sin(a)*l*.6),(x+math.cos(a)*l+sw,y+math.sin(a)*l)],r.choice([(132,98,42),(164,126,56),(104,80,40)]),2.6*s**.5)
def crack(c,x,y,s,r,flat=.4):
    a=r.uniform(0,6.3);p=[(x,y)]
    for _ in range(r.randint(3,6)):
        a+=r.uniform(-.9,.9);p.append((p[-1][0]+math.cos(a)*s*r.uniform(8,20),p[-1][1]+math.sin(a)*s*flat*r.uniform(8,20)))
    c.new_path();c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.set_source_rgba(*rgb((122,92,54),.6));c.set_line_width(1.4+s*.7);c.stroke()
def desert(c,hz,T,seed=1,near=1.,sx=0):
    grad(c,-60,hz,[(88,160,204),(128,186,214),(176,208,216),(226,224,208)])
    c.save();c.translate(600,150);g=cairo.RadialGradient(0,0,20,0,0,260);g.add_color_stop_rgba(0,1,.97,.8,.75);g.add_color_stop_rgba(.2,1,.95,.75,.35);g.add_color_stop_rgba(1,1,.95,.8,0);c.set_source(g);c.arc(0,0,260,0,6.3);c.fill()
    oval(c,0,0,46,46,(255,246,206),None);c.restore()
    cloud(c,150+T*5+sx*.1,250,1.25,.5);cloud(c,470+T*3.5+sx*.1,400,.9,.42);cloud(c,60+T*3,480,.7,.35)
    r=random.Random(seed);h2=r.uniform(-30,30)
    shape(c,[(-80,hz+6),(60+h2,hz-26),(190+h2,hz-44),(330,hz-14),(470,hz-34),(600,hz-58),(820,hz-10),(820,hz+20),(-80,hz+20)],(206,178,140),(150,122,96),2.4)
    grad(c,hz,H+60,[(222,192,132),(206,170,104),(184,142,82)])
    shape(c,[(-80,hz+2),(200,hz-3),(460,hz+3),(820,hz-2)],None,(140,108,70),3,False)
    r=random.Random(seed+5)
    for i in range(46):
        u=r.random()**1.6;yy=hz+12+u*(H-hz);crack(c,r.uniform(-20,740)+sx*u,yy,(.35+u*1.7)*near,r)
    for i in range(16):
        u=r.random()**1.4;yy=hz+14+u*(H-hz-20);w=(8+u*22)*near;x=r.uniform(-20,740)+sx*u
        oval(c,x+w*.2,yy+w*.24,w,w*.24,(120,88,52),None,a=.35);oval(c,x,yy,w*.6,w*.34,(170,140,102),(90,68,48),2)
    for i in range(5):
        u=.1+.18*i+r.random()*.08;tuft(c,r.choice([r.uniform(10,190),r.uniform(530,710)])+sx*u,hz+20+u*(H-hz)*.85,.45+u*1.3,i+seed,T)
def ground_top(c,T):
    grad(c,-60,H+60,[(202,168,106),(210,176,112),(194,156,94)]);r=random.Random(9)
    for i in range(60): crack(c,r.uniform(0,W),r.uniform(0,H),1.6,r,1.)
    for i in range(34):
        x,y,w=r.uniform(0,W),r.uniform(0,H),r.uniform(5,15);oval(c,x+4,y+5,w,w*.8,(120,88,52),None,a=.35);oval(c,x,y,w,w*.8,(176,146,106),(90,68,48),2)
    r=random.Random(3)
    oval(c,480,1070,150,120,(110,78,44),None,a=.3)
    for i in range(90):
        a=r.uniform(0,6.3);l=r.uniform(40,150);x,y=460+math.cos(a)*l*.3,1050+math.sin(a)*l*.3;sw=math.sin(T*2+i)*3
        line(c,[(x,y),(x+math.cos(a)*l*.5,y+math.sin(a)*l*.5),(x+math.cos(a+.2)*l+sw,y+math.sin(a+.2)*l*.85)],r.choice([(132,98,42),(172,132,58),(104,80,40),(190,150,70)]),3.4)
