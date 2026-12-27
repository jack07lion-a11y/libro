"""Chizmalar: qo'l, kaft, shlyapa, disko shar, chuvalchang hakamlar (skia)."""
import skia, math, numpy as np
P=skia.Paint; INK=0xFF17141C
def col(c,a=1.0): return (int(((c>>24)&255)*a)<<24)|(c&0xFFFFFF)
def fill(c,**k): return P(AntiAlias=True,Color=c,**k)
def stroke(c,w,cap=skia.Paint.kRound_Cap,**k): return P(AntiAlias=True,Color=c,Style=P.kStroke_Style,StrokeWidth=w,StrokeCap=cap,StrokeJoin=P.kRound_Join,**k)
def lin(a,b,cs,ps=None): return skia.GradientShader.MakeLinear([a,b],cs,ps)
def rad(c,r,cs,ps=None): return skia.GradientShader.MakeRadial(c,r,cs,ps)
def mix(a,b,t): return a+(b-a)*t
def star(c,x,y,r,a,color=0xFFFFFFFF,rot=0):
    if a<=0 or r<=0: return
    p=skia.Path()
    for i in range(8):
        q=r if i%2==0 else r*.16; t=rot+i*math.pi/4; f=(p.moveTo if i==0 else p.lineTo); f(x+q*math.cos(t),y+q*math.sin(t))
    p.close(); c.drawCircle(x,y,r*.55,P(AntiAlias=True,Shader=rad((x,y),max(r*.55,.1),[col(color,.55*a),col(color,0)]))); c.drawPath(p,fill(col(color,a)))

# ---------- kaft -------------  o'q: bilakdan barmoqlar tomonga +x ; bosh barmoq -y tomonda
#            (egilish 0..1 har barmoq: ko'rsatkich, o'rta, jimjiloq, bosh), yoyilish
POSE=dict(splay=(0,0,0,0,1.0),open=(.08,.08,.12,.1,.45),fist=(1,1,1,.9,.2),point=(0,1,1,.8,.2),snap=(.35,.72,1,.25,.3),grip=(.78,.8,.85,.55,.2),flat=(.03,.03,.05,.45,.12),pinch=(.5,.55,.35,.45,.5))
def hand(c,pose,s=1.0,glove=0.0,t=0.0):
    f=pose[:4]; sp=pose[4]; c.save(); c.scale(s,s)
    base=[(38,-13),(42,1),(37,14)]; ang=[-24*sp,2*sp,27*sp]; ln=[(20,17),(22,18),(17,14)]
    skin=(0xFFF6D9A6,0xFFDDAE6B); wh=(0xFFFFFFFF,0xFFC9D2E6)
    def m(a,b): # rang aralashtirish
        r=0
        for sh in(24,16,8,0): r|=int(mix((a>>sh)&255,(b>>sh)&255,glove))<<sh
        return r
    c1,c2=m(skin[0],wh[0]),m(skin[1],wh[1]); sh=lin((0,-22),(0,26),[c1,c1,c2],[0,.45,1])
    W=14.5; fg=[]
    for i in range(3):
        k=f[i]; a=math.radians(ang[i]*(1-k)); bx,by=base[i]; L1,L2=ln[i]
        a1=a+0; 
        if k<.55:
            q=k/.55; L1q=L1*(1-.35*q); mx,my=bx+L1q*math.cos(a1),by+L1q*math.sin(a1); a2=a1+q*1.9*(-1); L2q=L2*(1-.25*q)
            fg.append((i,[(bx-8,by),(mx,my),(mx+L2q*math.cos(a2),my+L2q*math.sin(a2))],k))
        else:
            q=(k-.55)/.45; x1=bx+L1*(.62-.32*q); fg.append((i,[(x1-5,by),(x1+3,by-1),(bx-9-6*q,by-3)],k))
    kt=f[3]; ta=math.radians(mix(-78,-8,kt)); tb=(14,-17); L=mix(15,13,kt)
    tm=(tb[0]+L*math.cos(ta),tb[1]+L*math.sin(ta)); tb2=math.radians(mix(-50,38,kt)); te=(tm[0]+13*math.cos(tb2),tm[1]+13*math.sin(tb2))
    def pth(pts):
        p=skia.Path(); p.moveTo(*pts[0]); p.quadTo(*pts[1],*pts[2]) if 0 else (p.lineTo(*pts[1]),p.lineTo(*pts[2])); return p
    palm=skia.Path(); palm.moveTo(-6,-13); palm.cubicTo(6,-22,24,-24,40,-20); palm.cubicTo(48,-12,48,14,40,21); palm.cubicTo(26,25,6,21,-6,13); palm.close()
    fs=P(AntiAlias=True,Shader=sh,Style=P.kStroke_Style,StrokeCap=P.kRound_Cap,StrokeJoin=P.kRound_Join)
    ext=[x for x in fg if x[2]<.55]; cur=[x for x in fg if x[2]>=.55]
    thumb=pth([tb,tm,te])
    for x in ext: c.drawPath(pth(x[1]),stroke(INK,W+7))
    if kt<.5: c.drawPath(thumb,stroke(INK,W+8))
    c.drawPath(palm,stroke(INK,7))
    for x in ext: fs.setStrokeWidth(W); c.drawPath(pth(x[1]),fs)
    if kt<.5: fs.setStrokeWidth(W+1); c.drawPath(thumb,fs)
    c.drawPath(palm,P(AntiAlias=True,Shader=sh))
    if ext: # barmoqlar orasidagi chiziq
        for y in(-6,8): c.drawLine(38,y,47,y+(.8 if y>0 else -.8),stroke(col(INK,.55),2))
    for x in cur:
        c.drawPath(pth(x[1]),stroke(INK,W+5)); fs.setStrokeWidth(W); c.drawPath(pth(x[1]),fs)
        a=x[1][1]; c.drawLine(a[0]-3,a[1]-4,a[0]+1,a[1]-3,stroke(0x99FFFFFF,2.2))
    if kt>=.5: c.drawPath(thumb,stroke(INK,W+6)); fs.setStrokeWidth(W+1); c.drawPath(thumb,fs)
    if glove>.05:
        for y in(-9,0,9): c.drawLine(12,y,27,y*1.15,stroke(col(0xFF8D99B8,.75*glove),2))   # qo'lqop choklari
        r=np.random.RandomState(3)
        for i in range(34):
            x,y=r.uniform(0,42),r.uniform(-17,18); b=.5+.5*math.sin(t*13+i*2.4)
            c.drawCircle(x,y,1.5,fill(col([0xFF9FB4E8,0xFFFFFFFF,0xFFE8C8FF][i%3],glove*(.35+.6*b))))
    else: c.drawLine(8,9,24,11,stroke(col(0xFFB9803F,.7),2))
    c.restore()

def bez(S,E,W):
    p=skia.Path(); p.moveTo(*S); k=.62
    p.cubicTo(mix(S[0],E[0],k),mix(S[1],E[1],k),mix(W[0],E[0],k),mix(W[1],E[1],k),*W); return p
def arm(c,S,E,W,ha,pose,flip=1,s=1.0,glove=0.0,t=0.0,near=True):
    """S yelka, E tirsak, W bilak (px), ha kaft burchagi"""
    b=bez(S,E,W); w=29*s; pm=skia.PathMeasure(b,False); L=pm.getLength()
    if L<4: return
    sleeve=skia.Path(); pm.getSegment(0,L*.9,sleeve,True)
    red=0xFFD8202B if near else 0xFFB51A26; dk=0xFF7E0E1B
    c.drawPath(sleeve,stroke(INK,w+8*s)); c.drawPath(sleeve,stroke(dk,w)); 
    c.save(); c.translate(-2.2*s,-3.4*s); c.drawPath(sleeve,stroke(red,w*.72)); c.restore()
    c.drawPath(sleeve,stroke(0xFF1A1218,w*.2,cap=P.kButt_Cap))                       # qora lampas
    c.save(); c.translate(-3.2*s,-8*s); c.drawPath(sleeve,stroke(0x66FFB3A8,w*.11)); c.restore()
    for q in(.36,.45,.54):                                                            # tirsak burmalari
        (p,tg)=pm.getPosTan(L*q); n=(-tg.fY,tg.fX); c.drawLine(p.fX+n[0]*w*.12,p.fY+n[1]*w*.12,p.fX+n[0]*w*.42+tg.fX*3,p.fY+n[1]*w*.42+tg.fY*3,stroke(0xAA3E0610,2.4*s))
    (p,tg)=pm.getPosTan(L*.06); 
    c.save(); c.translate(*W); c.rotate(math.degrees(ha)); c.scale(1,flip)
    # oq manjet + tilla tugma
    c.save(); c.scale(s,s); hand(c,pose,1.0,glove,t)
    r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-19,-18.5,-3,18.5),5,5); c.drawRRect(r,stroke(INK,6)); c.drawRRect(r,P(AntiAlias=True,Shader=lin((0,-18),(0,18),[0xFFFFFFFF,0xFFB7BFD2])))
    r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-33,-20.5,-17,20.5),5,5); c.drawRRect(r,stroke(INK,6)); c.drawRRect(r,P(AntiAlias=True,Shader=lin((0,-20),(0,20),[0xFFFFE08A,0xFFF0B02C,0xFF9A6212],[0,.45,1])))
    c.drawLine(-25,-15,-25,15,stroke(0x88704408,2)); c.drawCircle(-25,-6,3.6,fill(0xFFFFF3C8)); c.drawCircle(-25,6,3.6,fill(0xFFFFE9A6))
    c.restore(); c.restore()

def hat(c,s=1.0,squash=1.0,t=0.0,band=0xFFF2F4FA):
    """markaz = soyabon chizig'i o'rtasi, chapga qaragan"""
    c.save(); c.scale(s,s*squash)
    brimB=skia.Path(); brimB.moveTo(-88,5); brimB.cubicTo(-74,-15,72,-20,86,-8); brimB.cubicTo(92,4,70,17,20,18); brimB.cubicTo(-30,20,-80,20,-88,5); brimB.close()
    cr=skia.Path(); cr.moveTo(-51,4); cr.cubicTo(-52,-30,-49,-60,-36,-71); cr.cubicTo(-22,-80,-10,-66,4,-65); cr.cubicTo(20,-64,34,-76,45,-62); cr.cubicTo(54,-46,56,-18,56,2); cr.cubicTo(28,14,-26,15,-51,4); cr.close()
    c.drawPath(brimB,stroke(INK,8)); c.drawPath(cr,stroke(INK,8))
    c.drawPath(brimB,P(AntiAlias=True,Shader=lin((-80,-16),(40,20),[0xFF565365,0xFF2B2935,0xFF16141C],[0,.4,1])))
    c.drawPath(cr,P(AntiAlias=True,Shader=lin((-52,-50),(58,-20),[0xFF3A3846,0xFF5B586B,0xFF2A2834,0xFF14121A],[0,.25,.6,1])))
    c.save(); c.clipPath(cr,True)
    d=skia.Path(); d.moveTo(-28,-74); d.cubicTo(-6,-44,14,-44,38,-72); c.drawPath(d,stroke(0xCC0C0A10,9)); c.drawPath(d,stroke(0x446F6C80,2.4))
    b=skia.Path(); b.moveTo(-60,-19); b.cubicTo(-30,-7,30,-8,62,-21); b.lineTo(62,4); b.cubicTo(30,18,-30,18,-60,6); b.close()
    c.drawPath(b,stroke(INK,4)); c.drawPath(b,P(AntiAlias=True,Shader=lin((-55,0),(58,0),[0xFFB9C0D4,0xFFFFFFFF,0xFFD5DAE8,0xFF8790A8],[0,.3,.6,1])))
    for x in range(-44,60,13):
        v=.5+.5*math.sin(t*9+x); c.drawCircle(x,-1.5+3*math.cos(x/40),2.5,fill(col(0xFF7E8BB5,.8))); c.drawCircle(x-.6,-2.3+3*math.cos(x/40),1.3,fill(col(0xFFFFFFFF,v)))
    r=np.random.RandomState(5)
    for i in range(46):
        x,y=r.uniform(-50,54),r.uniform(-70,-20); c.drawLine(x,y,x+2.5,y-1.5,stroke(0x22FFFFFF,1.1))
    c.restore()
    e=skia.Path(); e.moveTo(-82,3); e.cubicTo(-68,-9,-56,-11,-50,-12); c.drawPath(e,stroke(0x99A8A6BC,3))
    e=skia.Path(); e.moveTo(-80,10); e.cubicTo(-40,17,30,16,78,3); c.drawPath(e,stroke(0x55A8A6BC,2.2)); c.restore()

def ball(c,x,y,R,rot,lit,top):
    c.drawLine(x,top,x,y-R-14,stroke(INK,7)); c.drawLine(x,top,x,y-R-14,stroke(0xFFB9BDCB,3))
    for q in range(int((y-R-14-top)//12)): c.drawCircle(x,y-R-20-q*12,3.4,fill(0xFFE9ECF5))
    if lit>0: c.drawCircle(x,y,R*2.5,P(AntiAlias=True,Shader=rad((x,y),R*2.5,[col(0xFFFFF2D0,.55*lit),col(0xFFFFB8F0,.24*lit),0],[.36,.52,1])))
    r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-17,y-R-17,x+17,y-R+6),5,5); c.drawRRect(r,stroke(INK,7)); c.drawRRect(r,P(AntiAlias=True,Shader=lin((x-17,0),(x+17,0),[0xFF8D7230,0xFFFFE9A0,0xFF8D6A20])))
    c.drawCircle(x,y,R+4,fill(INK)); c.drawCircle(x,y,R,fill(0xFF3C4258)); nl=13; tilt=.22
    def pr(la,lo):
        X=math.cos(la)*math.sin(lo); Y=math.sin(la); Z=math.cos(la)*math.cos(lo); return X,Y*math.cos(tilt)-Z*math.sin(tilt)*-1*.0-Z*math.sin(tilt),Y*math.sin(tilt)+Z*math.cos(tilt)
    tint=[(255,255,255),(255,150,225),(140,225,255),(255,220,130),(190,170,255)]
    for i in range(nl):
        a0=-math.pi/2+math.pi*i/nl; a1=a0+math.pi/nl*.9; n=max(4,int(26*math.cos((a0+a1)/2)))
        for j in range(n):
            l0=2*math.pi*j/n+rot; l1=l0+2*math.pi/n*.9; v=[pr(a0,l0),pr(a0,l1),pr(a1,l1),pr(a1,l0)]
            if min(q[2] for q in v)<=0.02: continue
            nx,ny,nz=pr((a0+a1)/2,(l0+l1)/2); d=max(0,-.5*nx-.62*ny+.6*nz)
            g=((math.sin(i*12.9+j*78.2)*43758.5)%1); gl=max(0,math.sin(rot*7+g*40))**6
            b=.30+.62*d**1.5+.28*g+lit*.75*gl; tc=tint[int(g*50)%5]; k=.25+.55*lit*gl+.2*lit
            C=[int(min(255,255*b*mix(.86+.05*z,tc[z]/255,k))) for z in range(3)]
            p=skia.Path(); p.addPoly([skia.Point(x+R*q[0],y+R*q[1]) for q in v],True); c.drawPath(p,fill(0xFF000000|C[0]<<16|C[1]<<8|C[2]))
            if gl*lit>.93: star(c,x+R*nx,y+R*ny,R*.34,(gl-.9)*10*lit,rot=.4)
    c.drawCircle(x,y,R,P(AntiAlias=True,Shader=rad((x-R*.35,y-R*.4),R*1.5,[0x30FFFFFF,0x00000000,0x99100C24],[0,.45,1])))

FONT=skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'),92)
def card(c,x,y,txt,ang,fx,color,s=1.0):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s)
    c.drawLine(0,40,0,330,stroke(INK,21)); c.drawLine(0,40,0,330,stroke(0xFFC58B4C,13)); c.drawLine(-3,60,-3,330,stroke(0x88FFE0AE,3))
    c.scale(max(abs(fx),.04),1); r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-82,-72,82,72),24,24)
    c.save(); c.translate(6,9); c.drawRRect(r,P(AntiAlias=True,Color=0x66000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7))); c.restore()
    c.drawRRect(r,stroke(INK,10)); c.drawRRect(r,P(AntiAlias=True,Shader=lin((0,-72),(0,72),[0xFFFFFFFF,0xFFF3EEDF])))
    r2=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-70,-60,70,60),16,16); c.drawRRect(r2,stroke(color,6))
    w=FONT.measureText(txt); c.drawString(txt,-w/2+3,36,FONT,fill(0x33000000)); c.drawString(txt,-w/2,33,FONT,fill(color)); c.restore()

def worm(c,x,yb,h,kind,look,t,nod,mood,s=1.0):
    """yb pastki uchi, h bo'yi, look = qushga yo'nalish (rad), mood 0 zavq / 1 norozi / 2 qo'rqqan"""
    if h<12: return
    sw=math.sin(t*3+kind*2)*9; hx,hy=x+sw+nod[0],yb-h+nod[1]; w=70*s
    b=skia.Path(); b.moveTo(x+(-26,18,26)[kind],yb+60); b.cubicTo(x-34*(1,-1,1)[kind],yb-h*.35,x+30*(1,-1,1)[kind],yb-h*.6,hx,hy)
    base=[(0xFFF2A08E,0xFFB9574F,0xFFFFD3C2),(0xFFD98F86,0xFF94474A,0xFFF7C4B6),(0xFFF7AFA6,0xFFC4625F,0xFFFFDDD2)][kind]
    c.drawPath(b,stroke(INK,w+10)); c.drawPath(b,stroke(base[1],w))
    c.save(); c.translate(-6,-3); c.drawPath(b,stroke(base[0],w*.76)); c.translate(-9,-4); c.drawPath(b,stroke(col(base[2],.55),w*.24)); c.restore()
    pm=skia.PathMeasure(b,False); L=pm.getLength(); d=L-52
    while d>0:
        p,tg=pm.getPosTan(d); n=(-tg.fY,tg.fX); q=skia.Path(); r=w/2-1
        q.moveTo(p.fX-n[0]*r,p.fY-n[1]*r); q.quadTo(p.fX-tg.fX*11,p.fY-tg.fY*11,p.fX+n[0]*r,p.fY+n[1]*r); c.drawPath(q,stroke(col(base[1],.85),3)); d-=19
    p1=skia.Path(); pm.getSegment(L-118,L-84,p1,True); 
    if kind!=0: c.drawPath(p1,stroke(INK,w+13,cap=P.kButt_Cap)); c.drawPath(p1,stroke(base[2],w+5,cap=P.kButt_Cap)); 
    c.save(); c.translate(hx,hy)
    # ko'zlar
    lx,ly=math.cos(look),math.sin(look); bl=1.0 if (t*1.0+kind*1.37)%2.9>.13 else .08
    R=(21,19,22)[kind]*(1.12 if mood==2 else 1)
    for sx in(-1,1):
        ex,ey=sx*19,-12
        c.save(); c.translate(ex,ey); c.scale(1,bl); c.drawCircle(0,0,R+3.5,fill(INK)); c.drawCircle(0,0,R,P(AntiAlias=True,Shader=rad((-3,-5),R*1.4,[0xFFFFFFFF,0xFFFFFFFF,0xFFC8CDE0],[0,.6,1])))
        pr=R*(.36 if mood==2 else .52); ox,oy=lx*(R-pr-2),ly*(R-pr-2); c.drawCircle(ox,oy,pr,fill([0xFF3E6B2F,0xFF5B3A1E,0xFF2C5FA8][kind])); c.drawCircle(ox,oy,pr*.62,fill(0xFF0D0A10)); c.drawCircle(ox-pr*.35,oy-pr*.4,pr*.33,fill(0xFFFFFFFF)); c.restore()
        if mood==1: # og'ir qovoq
            c.save(); c.clipPath(skia.Path().addCircle(ex,ey,R+1),True); c.drawRect(skia.Rect.MakeLTRB(ex-R-3,ey-R-3,ex+R+3,ey-3),fill(base[0])); c.drawLine(ex-R,ey-3,ex+R,ey-3,stroke(INK,4)); c.restore()
        br=skia.Path(); up=(0,9,0)[mood] if mood<2 else -9; tilt=(0,9,-7)[mood]
        br.moveTo(ex-14,ey-R-8+up-(tilt if sx>0 else -0)*1*(1 if sx>0 else 0)+ (tilt if sx>0 else -0)); br.quadTo(ex,ey-R-16+up,ex+14,ey-R-8+up)
        c.save(); c.rotate(sx*(-14 if mood==1 else 9 if mood==2 else 0),ex,ey-R); c.drawPath(br,stroke(INK,7 if kind==1 else 4.5)); c.restore()
    m=skia.Path()
    if mood==0:
        o=8+6*abs(math.sin(t*6.1)); m.moveTo(-15,17); m.quadTo(0,21,15,17); m.cubicTo(13,17+o*2.2,-13,17+o*2.2,-15,17); m.close(); c.drawPath(m,fill(0xFF5A1020)); c.save(); c.clipPath(m,True); c.drawCircle(2,17+o*1.9,9,fill(0xFFF0707C)); c.restore(); c.drawPath(m,stroke(INK,4))
    elif mood==1: m.moveTo(-14,25); m.quadTo(0,14,15,23); c.drawPath(m,stroke(INK,4.5))
    else:
        m.moveTo(-15,20); 
        for i in range(6): m.lineTo(-15+5*(i+1),20+(4 if i%2==0 else -2))
        c.drawPath(m,stroke(INK,4.2))
        for sx,ph in((-1,0),(1,.5)):
            q=(t*1.6+ph)%1; dx,dy=sx*39,-22+q*46; c.drawCircle(dx,dy,6.5,fill(INK)); c.drawCircle(dx,dy,4.5,fill(0xFF8FDBFF)); c.drawCircle(dx-1.4,dy-1.4,1.4,fill(0xFFFFFFFF))
    for sx in(-1,1): c.drawCircle(sx*27,11,8,P(AntiAlias=True,Shader=rad((sx*27,11),8,[0x99FF5A6A,0x00FF5A6A])))
    if kind==0: # ko'zoynak + kapalak bo'yinbog'
        for sx in(-1,1): c.drawCircle(sx*20,-12,26,stroke(INK,7)); c.drawCircle(sx*20,-12,26,stroke(0xFFF2C043,3)); 
        for sx in(-1,1): c.drawArc(skia.Rect.MakeLTRB(sx*20-21,-33,sx*20+21,9),200,55,False,stroke(0xAAFFFFFF,3))
        for sx in(-1,1):
            q=skia.Path(); q.moveTo(0,57); q.lineTo(sx*31,42); q.quadTo(sx*37,57,sx*31,73); q.close(); c.drawPath(q,stroke(INK,6)); c.drawPath(q,fill(0xFF2E6BE0)); c.drawLine(sx*9,57,sx*24,53,stroke(0xFF173C8C,2.5)); [c.drawCircle(sx*a,b_,2.4,fill(0xFFFFFFFF)) for a,b_ in((20,62),(26,50))]
        c.drawCircle(0,57,8,fill(INK)); c.drawCircle(0,57,5.5,fill(0xFF5C93FF))
    if kind==1: # mo'ylov + silindr shlyapa
        for sx in(-1,1):
            q=skia.Path(); q.moveTo(0,10); q.cubicTo(sx*12,3,sx*26,10,sx*36,2); q.cubicTo(sx*34,20,sx*14,24,0,14); q.close(); c.drawPath(q,fill(0xFF3B2417)); c.drawPath(q,stroke(INK,2.5))
        c.save(); c.translate(3,-43); c.rotate(6); r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-27,-56,27,0),6,6); c.drawRRect(r,stroke(INK,8)); c.drawRRect(r,P(AntiAlias=True,Shader=lin((-27,0),(27,0),[0xFF2E3A52,0xFF5A6C90,0xFF1B2233],[0,.3,1])))
        c.drawRect(skia.Rect.MakeLTRB(-27,-18,27,-5),fill(0xFFB5313C)); r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-45,-6,45,5),6,6); c.drawRRect(r,stroke(INK,7)); c.drawRRect(r,fill(0xFF38465F)); c.drawLine(-38,-3,20,-3,stroke(0x668FA4D0,2)); c.restore()
    if kind==2: # kipriklar + pushti bant
        for sx in(-1,1):
            for a in(-.95,-.55,-.15): c.drawLine(sx*19+sx*22*math.cos(a),-12+22*math.sin(a),sx*19+sx*33*math.cos(a),-12+34*math.sin(a),stroke(INK,4))
        c.save(); c.translate(21,-43); c.rotate(16)
        for sx in(-1,1):
            q=skia.Path(); q.moveTo(0,0); q.cubicTo(sx*14,-26,sx*40,-22,sx*35,0); q.cubicTo(sx*40,20,sx*14,20,0,0); q.close(); c.drawPath(q,stroke(INK,6)); c.drawPath(q,P(AntiAlias=True,Shader=lin((0,-20),(0,18),[0xFFFF8AC6,0xFFD52F86]))); c.drawLine(sx*8,-2,sx*22,-7,stroke(0xFF9C1B5E,2.5))
        c.drawCircle(0,0,10,fill(INK)); c.drawCircle(0,0,7.5,fill(0xFFFF6BB4)); c.drawCircle(-2,-2,2.4,fill(0xFFFFFFFF)); c.restore()
    c.restore()
