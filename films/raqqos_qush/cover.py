"""python3 cover.py crop4.png isnet.onnx fon.png chiqish.jpg "KICHIK SO'Z" "KATTA SO'Z"  (crop4: tiniqlashtirilgan hayvon rasmi)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); D=os.path.dirname(os.path.abspath(__file__))
from art import *; import cv2, onnxruntime as ort
bird,net,fon,out,T1,T2=sys.argv[1:7]; W,H=1080,1920
b=cv2.imread(bird); h0,w0=b.shape[:2]
s=ort.InferenceSession(net,providers=['CPUExecutionProvider']); x=cv2.cvtColor(cv2.resize(b,(1024,1024)),4).astype(np.float32); x=x/x.max()-.5
m=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0]; m=(m-m.min())/(m.max()-m.min()); m=np.clip((cv2.resize(m,(w0,h0),interpolation=2)-.35)/.5,0,1)
S0=.86; EX,EY=482,238; PX,PY=430,985                                    # ko'z nuqtasi: rasmda / obloshkada
M=np.float32([[S0,0,PX-EX*S0],[0,S0,PY-EY*S0]]); B=cv2.warpAffine(b,M,(W,H),flags=2,borderMode=1).astype(np.float32); A=np.clip(cv2.warpAffine(m,M,(W,H),flags=1),0,1)[...,None]
P2=lambda x,y:np.array([x*S0+M[0,2],y*S0+M[1,2]]); SH=P2(640,350); k=2.27; feet=int(P2(0,735)[1])
def surf():
    a=np.zeros((H,W,4),np.uint8); return a,skia.Surface(a,colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
def over(bg,a,mm=None):
    al=a[...,3:].astype(np.float32)/255; c=a[...,:3].astype(np.float32); mm=1 if mm is None else mm; return bg*(1-al*mm)+c*mm
bg=cv2.resize(cv2.imread(fon)[:700],(W,H),interpolation=2); bg=cv2.GaussianBlur(bg,(0,0),9).astype(np.float32)
yy,xx=np.mgrid[:H,:W].astype(np.float32); g=np.random.RandomState(1).normal(0,1,(H//2,W//2)).astype(np.float32); tex=cv2.resize(cv2.GaussianBlur(g,(0,0),1.1),(W,H))*26
fl=np.clip((yy-700)/160,0,1)[...,None]; bg=bg*(1-fl*.55)+fl*(np.array([74,66,66],np.float32)*.6)+(tex[...,None]*fl)
bg=bg*.42*np.array([1.35,.95,1.05],np.float32)
glow=np.exp(-(((xx-560)/560)**2+((yy-1020)/520)**2))[...,None]; bg+=glow*np.array([120,70,95],np.float32)*.8
NEON=[(255,60,180),(50,205,255),(255,205,60),(140,95,255),(80,245,150)]
a,sf=surf(); c=sf.getCanvas(); hz=560
g2=lambda X,j:(560+X*330*((feet+20-hz)/(1+.21*j))/(feet+20-hz),hz+(feet+20-hz)/(1+.21*j))
r=np.random.RandomState(4)
for j in range(-3,7):
    for i in range(-7,7):
        q=[g2(i+.02+.4,j+.02),g2(i+.98+.4,j+.02),g2(i+.98+.4,j+.98),g2(i+.02+.4,j+.98)]; n=NEON[r.randint(5)]; v=r.choice([.95,.6,.28],p=[.4,.3,.3])*min(1,1.25-abs(j)*.13); cc=0xFF000000|n[0]<<16|n[1]<<8|n[2]
        if v<=0: continue
        p=skia.Path(); p.addPoly([skia.Point(*z) for z in q],True); qx=sum(z[0] for z in q)/4; qy=sum(z[1] for z in q)/4
        c.drawPath(p,P(AntiAlias=True,Shader=rad((qx,qy),230,[col(cc,.9*v),col(cc,.5*v)]))); c.drawPath(p,stroke(col(0xFFFFFFFF,.35+.5*v),4))
T=a[...,:3].astype(np.float32); shd=1-.75*np.exp(-(((xx-(PX+130))/330)**2+((yy-feet+8)/46)**2))[...,None]
bg+=(T*(.36+bg/150)*shd)+cv2.GaussianBlur(T,(0,0),34)*.45
a,sf=surf(); c=sf.getCanvas()                                            # nur dastalari + shar
for i,(x1,w1) in enumerate(((330,150),(640,210),(980,190),(60,120),(1250,200))):
    n=NEON[i]; cc=0xFF000000|n[0]<<16|n[1]<<8|n[2]; p=skia.Path(); p.addPoly([skia.Point(170,650),skia.Point(x1-w1,1500),skia.Point(x1+w1,1500)],True); c.drawPath(p,P(AntiAlias=True,Shader=rad((170,650),900,[col(cc,.42),col(cc,0)]),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)))
bg=over(bg,a); a,sf=surf(); c=sf.getCanvas(); ball(c,170,655,128,.75,1,-10)
# narigi qo'l: shlyapa chetida
tilt=-10; hd=np.array([PX+25*k,PY-39*k]); FO=SH+k*np.array([-14,-34]); fp=hd+k*np.array([-66,30]); 
arm(c,tuple(FO),tuple((FO+fp)/2+np.array([-30,-150])),tuple(fp),math.radians(-68),POSE['pinch'],-1,.9*k,0,.3,False); bg=over(bg,a)
gr=np.array([.92,.96,1.1],np.float32); Bc=np.clip((B-14)*1.28*gr,0,255); dist=cv2.GaussianBlur(A[...,0],(0,0),9); rim=np.clip(A[...,0]-dist,0,1)[...,None]*2
rim*=np.clip((xx-300)/90,.12,1)[...,None]; side=np.clip((xx-PX-40)/500,0,1)[...,None]; Bc=Bc+rim*(np.array([255,150,60],np.float32)*(1-side)*.8+np.array([200,60,255],np.float32)*side)*1.0
bg=bg*(1-A)+np.clip(Bc,0,255)*A
np_=SH+k*np.array([128,-112]); el=SH+k*np.array([104,-22]); a,sf=surf(); c=sf.getCanvas(); arm(c,tuple(SH),tuple(el),tuple(np_),math.radians(-66),POSE['point'],1,.95*k,1,.3,True); near=a
a2,sf=surf(); c=sf.getCanvas(); c.translate(*hd); c.rotate(tilt); hat(c,.80*k,1,.3)
for q,(dx,dy) in((near,(12,26)),(a2,(4,24))): sh=np.roll(np.roll(cv2.GaussianBlur(q[...,3],(0,0),13),dy,0),dx,1).astype(np.float32)/255; bg*=1-.55*(sh[...,None]*A)
bg=over(bg,a2); bg=over(bg,near)
a,sf=surf(); c=sf.getCanvas(); d=np.array([math.cos(math.radians(-66)),math.sin(math.radians(-66))]); tip=np_+d*92*k*.95
star(c,tip[0],tip[1]-10,95,1,rot=.2); star(c,hd[0]-120,hd[1]-10,62,1,rot=.5)
for kd,x,t_,cc,mood in((0,150,'10',0xFF1E9A4A,0),(1,490,'9',0xFFD0342C,1),(2,820,'10',0xFF1E9A4A,0)):
    y=1610+(0,14,0)[kd]; card(c,x+140,1500+(0,-16,0)[kd],t_,(6,-5,7)[kd],1,cc,1.02); c.save(); c.translate(x,y); c.scale(1.2,1.2); worm(c,0,330,330,kd,math.atan2(PY-y,PX-x),1.1+kd*.01,(-math.sin(3*(1.1+kd*.01)+kd*2)*9,0),mood); c.restore()
r=np.random.RandomState(9)
for i in range(60):
    x,y=r.uniform(0,W),r.uniform(200,1350); n=NEON[r.randint(5)]
    if 330<x<900 and 760<y or y<590 and 60<x<1020 or x>700 and 560<y<1000: continue
    c.save(); c.translate(x,y); c.rotate(r.uniform(0,180)); z=r.uniform(.8,1.7); rr=skia.Rect.MakeXYWH(-10*z,-6*z,20*z,12*z); c.drawRect(rr,stroke(INK,5)); c.drawRect(rr,fill(0xFF000000|n[0]<<16|n[1]<<8|n[2])); c.restore()
# sarlavha
tf=skia.Typeface.MakeFromFile(D+'/rubik900.ttf')
def title(t,wd,y,cs,mx=300):
    f=skia.Font(tf,100); f.setSize(min(mx,100*wd/f.measureText(t))); f.setEdging(skia.Font.Edging.kAntiAlias); w=f.measureText(t); z=f.getSize(); p=skia.Path(); 
    blob=skia.TextBlob(t,f); X=(W-w)/2
    c.drawTextBlob(blob,X,y+16,P(AntiAlias=True,Color=0x99000000,Style=P.kStrokeAndFill_Style,StrokeWidth=z*.17,StrokeJoin=P.kRound_Join,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16)))
    for i in range(int(z*.07),-1,-1): c.drawTextBlob(blob,X,y+i,P(AntiAlias=True,Color=INK,Style=P.kStrokeAndFill_Style,StrokeWidth=z*.15,StrokeJoin=P.kRound_Join))
    c.drawTextBlob(blob,X,y,P(AntiAlias=True,Shader=lin((0,y-z*.75),(0,y),cs)))
title(T1,480,330,[0xFFFFFFFF,0xFFDCE6FF],96); title(T2,880,530,[0xFFFFF27A,0xFFFFB01F],230)
bg=over(bg,a); v=1-.45*np.clip(((xx/W-.5)*1.5)**2+((yy/H-.52)*1.35)**2-.25,0,1); bg*=v[...,None]
cv2.imwrite(out,np.clip(bg,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
