"""Compositing: depth fog, soft particles (dust, smoke, spray, embers, breath), bloom, camera shake, film look."""
import sys,os,math,numpy as np,cv2,types;sys.path.insert(0,'.')
import OpenEXR,PyOpenColorIO as OC;import act
S_='/tmp/claude-0/s/480294628634/scratchpad/';CAM=np.array([.35,-14.2,1.35]);TGT=np.array([-.15,0,5.05]);HF=46.
C_=OC.Config.CreateFromFile('/usr/local/lib/python3.13/dist-packages/bpy/5.3/datafiles/colormanagement/config.ocio')
def proc(look='AgX - Medium High Contrast'):
    d=[x for x in C_.getDisplays() if x.startswith('sRGB')][0];g=OC.GroupTransform();lk=[l.getName() for l in C_.getLooks() if 'Medium High' in l.getName() and 'AgX' in l.getName()]
    g.appendTransform(OC.LookTransform(src='Linear Rec.709',dst='Linear Rec.709',looks=lk[0]) if lk else OC.MatrixTransform());g.appendTransform(OC.DisplayViewTransform(src='Linear Rec.709',display=d,view='AgX'));return C_.getProcessor(g).getDefaultCPUProcessor()
PR=proc()
fw=TGT-CAM;fw/=np.linalg.norm(fw);rt=np.cross(fw,(0,0,1));rt/=np.linalg.norm(rt);up=np.cross(rt,fw)
def load(p):
    with OpenEXR.File(p) as f:
        ch={}
        for pt in f.parts:
            for k,v in pt.channels.items(): ch[k]=v.pixels
    c=[k for k in ch if 'Combined' in k][0];z=[k for k in ch if 'Depth' in k or k.endswith('.Z')][0];a=ch[c][...,:3].astype(np.float32);d=ch[z];d=d[...,0] if d.ndim==3 else d;return np.nan_to_num(a),np.minimum(np.nan_to_num(d,posinf=1e4),1e4).astype(np.float32)
def noise_tex(seed,n=512,o=6,b=4):
    r=np.random.default_rng(seed);s=np.zeros((n,n),np.float32);A=1
    for i in range(o):
        k=b*2**i;g=r.random((k,k)).astype(np.float32);g=np.pad(g,2,mode='wrap');z=cv2.resize(g,None,fx=n/k,fy=n/k,interpolation=cv2.INTER_CUBIC);c=int(2*n/k);s+=A*z[c:c+n,c:c+n];A*=.55
    s-=s.min();return s/s.max()
N1,N2=noise_tex(1),noise_tex(2,b=6)
PUFF=[]
yy,xx=np.mgrid[-1:1:128j,-1:1:128j].astype(np.float32)
for i in range(8): r=np.hypot(xx,yy);n=noise_tex(40+i,128,5,3);a=np.clip((1-r)*1.7,0,1)*np.clip((n-.28-.35*r)*2.6+.35,0,1);PUFF.append(a.astype(np.float32))
BR=np.random.default_rng
def particles(f):
    """list of (x,y,z,radius,alpha,rgb,kind,rot) in world space; everything periodic in 18 s"""
    t=f/24;L=[]
    warm,cold=np.array([.30,.155,.075]),np.array([.060,.075,.100])
    for h,(t0,k,x,y) in enumerate(act.HITS[:4]):
        d=(t-t0)%18
        if d<5.5:
            r=BR(100+h)
            for i in range(int(64*k)+10):
                a=r.random()*6.28;sp=r.uniform(.5,2.7)*k**.5;q=sp*(1-math.exp(-d*1.9))/1.0;zz=.12+r.uniform(0,1.5)*(1-math.exp(-d*1.4))*k;life=r.uniform(2.2,5.2);u=d/life
                if u<1: L.append((x+math.cos(a)*(.5+q),y+math.sin(a)*(.5+q)*.8,zz,.35+r.uniform(.6,1.4)*(1-math.exp(-d*1.6)),.22*(1-u)**1.4*min(d*14,1),(warm*.40+cold*.40)*r.uniform(.7,1.25),i%8,r.random()*6+d*.2*(-1)**i))
    r=BR(7)          # smoke columns of the burning houses, lit from below
    for hx,hy,hz in((6.9,5.,4.2),(-9.6,13.5,4.),(1.,29.,3.6)):
        for i in range(46):
            per=9.;u=((t+r.random()*per)%per)/per;x=hx+r.normal(0,.6)+2.6*u**1.4*(1 if hx>0 else .7);z=hz+11*u;gl=math.exp(-u*7);L.append((x+.3*math.sin(u*9+i),hy+r.normal(0,.5),z,.55+2.6*u,.30*min(u*10,1)*(1-u)**1.2,np.array([.55,.20,.05])*gl+np.array([.020,.024,.031]),i%8,r.random()*6+u*2))
    for x,y,z0,wd in((-21.,60.3,1.,6.5),(15.,74.5,2.,5.)):
        for i in range(34): per=6.;u=((t+r.random()*per)%per)/per;L.append((x+r.normal(0,wd*.5),y+r.normal(0,1),z0+7*u*r.random()+1,2.0+3.2*u,.26*min(u*6,1)*(1-u),np.array([.20,.26,.35])*r.uniform(.8,1.2),i%8,r.random()*6))
    for i in range(26):      # low mist creeping over the meadow and the river
        k=r.integers(1,3)*(-1 if i%2 else 1);u=(t/18*k+r.random())%1;y=r.uniform(-7.5,16);hw=(y+14.2)*.42+4;L.append((-hw+2*hw*u,y,.25+r.random()*.35,1.5+r.random()*1.8,.13*math.sin(math.pi*u),np.array([.075,.092,.122])*r.uniform(.8,1.2),i%8,r.random()*6))
    d=(t-11.42)%18             # hot breath towards the lens while it stares
    if d<1.5:
        for i in range(22):
            b=d-i*.018
            if 0<b<1.05: a=r.normal(0,.22);L.append((-.75+a*1.3+.3*b,-3.6-3.2*(1-math.exp(-1.9*b)),5.55-1.5*b+r.normal(0,.2),.28+1.1*b,.15*(1-b/1.05)*min(b*8,1),np.array([.12,.12,.125]),i%8,r.random()*6+b))
    return L
def project(p): v=np.asarray(p,float)-CAM;z=v@fw;return v@rt/z,v@up/z,z
def camM(f,w,h):
    """2D camera motion : handheld drift, slam shake, slow push during the stare"""
    t=f/24;k=w/1080
    s0=act.shake(t);w0=2*math.pi*f/432;tx=(5.5*math.sin(2*w0)+3*math.sin(5*w0+1)+1.2*math.sin(17*w0)+15*s0)*k;ty=(4*math.sin(3*w0+.6)+2*math.sin(7*w0)+1.*math.sin(19*w0+2)+24*act.shake(t-.012))*k;push=1.032+.022*math.exp(-(((t-10.9+9)%18-9)/1.25)**2)+.004*s0;ro=.12*math.sin(2*w0+.5)+.35*s0
    M=cv2.getRotationMatrix2D((w/2-0.04*w,h*.40),ro,push);M[0,2]+=tx;M[1,2]+=ty;return M
def comp(rgb,Z,f,shake=True):
    Z=cv2.medianBlur(cv2.medianBlur(Z,5),5)
    # moving, blurred people : their depth edge is hard and too wide, which left a dark saw-tooth rim against the dust
    kz=max(3,int(round(Z.shape[1]/1080*5))|1);ZD=cv2.dilate(Z,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(kz,kz)));near=(Z<24)&(ZD<400)&(ZD>Z*1.12);Z=np.where(near,ZD,Z);ed=cv2.GaussianBlur(cv2.dilate(near.astype(np.float32),np.ones((5,5))),(0,0),1.5)[...,None]
    h,w=Z.shape;F=w/2/math.tan(math.radians(HF/2));t=f/24;v,u=np.mgrid[0:h,0:w].astype(np.float32);dx=(u-w/2)/F;dy=-(v-h/2)/F;ln=np.sqrt(1+dx*dx+dy*dy);D=Z;hgt=CAM[2]+(D*(fw[2]+dx*rt[2]+dy*up[2]))        # Z is planar depth
    # aerial perspective + valley fog, thicker low down, drifting with a period of the loop
    s=(f%432)/432;px=((np.arctan2(dx,1)*260+w)%512).astype(np.float32);sample=lambda N,ax,ay,sc:cv2.remap(N,((dx*sc*512+ax*512)%512).astype(np.float32),((dy*sc*512*1.8+ay*512)%512).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    n=.55*sample(N1,s,.1,1.)+.45*sample(N2,-s*1.,.5+0*s,1.);dist=np.minimum(D,700.);hh=np.clip(hgt,-1,200)
    od=np.maximum(dist-10,0)*.0052+np.maximum(dist-15,0)*.021*np.exp(-hh/7.)*(.35+1.3*n);od=np.where(D>5e3,.0,od);A=1-np.exp(-od);A=np.minimum(A,.93).astype(np.float32);A=cv2.GaussianBlur(A,(0,0),.9)*(1-ed[...,0])+cv2.GaussianBlur(A,(0,0),2.2)*ed[...,0]
    moon=np.array([.262,.80,.80]);mx,my,_=project(CAM+moon*100);g=np.exp(-((dx-mx)**2+(dy-my)**2)/.18);fog=np.array([.030,.041,.060])[None,None]*(1+1.9*g[...,None])*(.85+.4*n[...,None])
    wl=np.exp(-((dx-.30)**2/.02+(dy+.18)**2/.03))+.6*np.exp(-((dx+.33)**2/.012+(dy+.17)**2/.02));fog=fog+wl[...,None]*np.array([.060,.022,.006]);img=rgb*(1-A[...,None])+fog*A[...,None]
    hor=np.where(D>5e3,np.exp(-np.maximum(dy+.02,0)*4.2)*.55*(.6+.8*n),0)[...,None];img=img*(1-hor)+fog*1.15*hor
    P=particles(f);P=[(project(p[:3]),p) for p in P];P.sort(key=lambda a:-a[0][2])
    for (x,y,z),p in P:
        if z<1.: continue
        R=p[3]/z*F;cx,cy=w/2+x*F,h/2-y*F;x0,x1,y0,y1=int(max(cx-R,0)),int(min(cx+R,w)),int(max(cy-R,0)),int(min(cy+R,h))
        if x1-x0<2 or y1-y0<2: continue
        c,s_=math.cos(p[7]),math.sin(p[7]);M=np.array([[c,-s_,0],[s_,c,0]],np.float32)*(R/64);M[:,2]=(cx-x0-(M[0,0]+M[0,1])*64,cy-y0-(M[1,0]+M[1,1])*64);a=cv2.warpAffine(PUFF[p[6]],M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);q=np.clip((D[y0:y1,x0:x1]-z)/(p[3]*.8)+.5,0,1).astype(np.float32);qe=ed[y0:y1,x0:x1,0];q=q*(1-qe)+cv2.GaussianBlur(q,(0,0),2.2)*qe;a=a*p[4]*q*min(max(z-1.5,0)/2,1);img[y0:y1,x0:x1]=img[y0:y1,x0:x1]*(1-a[...,None])+p[5]*a[...,None]
    # embers
    r=BR(3);em=np.zeros_like(img)
    for i in range(230):
        src=[(6.9,5.,4.),(-9.6,13.5,4.),(-.7,-4.9,.6),(-4.6,-2.2,1.7),(4.35,-3.9,1.7)][i%5];per=[6.,6.,4.5,3.,3.][i%5];o=r.random()*per;e=r.normal(0,1,6);u=((t+o)%per)/per
        def pt(u): return (src[0]+e[0]*.35+1.9*u*(.6+e[1]*.5)+.25*math.sin(u*11+i),src[1]+e[2]*.35+e[3]*u*.7,src[2]+(6.5 if i%5<2 else 5.)*u*(1+.25*e[4])+.15*math.sin(u*17+i))
        a_,b_=project(pt(u)),project(pt(min(u+.42/24/per,1)));q=[(w/2+k[0]*F,h/2-k[1]*F) for k in(a_,b_)]
        if not(0<=q[0][0]<w-1 and 0<=q[0][1]<h-1) or D[int(q[0][1]),int(q[0][0])]<a_[2]: continue
        b=(1-u)**1.5*(.5+.5*math.sin(u*40+i))*r.uniform(1.5,6)*min(9/a_[2],1.5);cv2.line(em,(int(q[0][0]*16),int(q[0][1]*16)),(int(q[1][0]*16),int(q[1][1]*16)),(1.*b,.36*b,.07*b),max(1,int(round(w/1080*(1.6 if a_[2]>14 else 2.4)))),cv2.LINE_AA,4)
    img=img+em
    # dark drops when the teeth close
    for tb,mx_ in((act.BR,-.95),(act.BL,-.8)):
        d=(t-tb-.05)%18
        if d<1.5:
            r=BR(int(tb*10))
            for i in range(22):
                e=r.normal(0,1,3);b=d-.02*r.random();p0=np.array([mx_+e[0]*.45,-2.75,6.6]);v0=np.array([e[1]*.75,-1.3-abs(e[2])*.9,r.uniform(-.2,1.9)]);q=lambda b:p0+v0*b+np.array([0,0,-4.9*b*b])
                if b<=0 or q(b)[2]<.1: continue
                a_,b_=project(q(b)),project(q(b+.017));s1,s2=(int((w/2+a_[0]*F)*16),int((h/2-a_[1]*F)*16)),(int((w/2+b_[0]*F)*16),int((h/2-b_[1]*F)*16));X,Y=s1[0]//16,s1[1]//16
                if 0<=X<w and 0<=Y<h and D[Y,X]>a_[2]-.4: cv2.line(img,s1,s2,(.030,.012,.010),max(1,int(round(w/1080*r.uniform(.8,2.0)))),cv2.LINE_AA,4)
    # lens: bloom, vignette
    lum=np.minimum(img,6.);b=np.maximum(lum-.75,0);k=w/1080
    small=cv2.resize(b,(w//4,h//4),interpolation=cv2.INTER_AREA);bl=.10*cv2.GaussianBlur(small,(0,0),2.2*k)+.07*cv2.GaussianBlur(small,(0,0),8*k)+.05*cv2.GaussianBlur(small,(0,0),28*k);img=img+cv2.resize(bl,(w,h),interpolation=cv2.INTER_LINEAR)
    img*=(1-.42*np.clip(((dx/.424)**2*.55+(dy/.754)**2*.75),0,1.4)**1.5)[...,None];img*=EXPO
    img=np.ascontiguousarray(np.maximum(img,0),np.float32);PR.applyRGB(img);img=np.clip(img,0,1)
    if shake:
        M=camM(f,w,h);img=cv2.warpAffine(img,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);img=np.clip(img,0,1)
    if w>=1000: img=np.clip(img+.35*(img-cv2.GaussianBlur(img,(0,0),1.1)),0,1)
    g=BR(9000+f).normal(0,1,(h,w)).astype(np.float32);g=cv2.GaussianBlur(g,(0,0),.7*k+.01)*1.5;img=img+(.011*g*(1-.5*img.mean(2)))[...,None];return np.clip(img*255+.5,0,255).astype(np.uint8)
EXPO=1.9
if __name__=='__main__':
    src,dst=sys.argv[1:3];os.makedirs(dst,exist_ok=True)
    fs=sorted(x for x in os.listdir(src) if x.endswith('.exr') and not x.startswith('tmp'))
    if len(sys.argv)>4: a,b=int(sys.argv[3]),int(sys.argv[4]);fs=[x for x in fs if int(x[:4])%b==a]
    for x in fs:
        o=f'{dst}/{x[:4]}.png'
        if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(f'{src}/{x}') and 'force' not in sys.argv: continue
        a,z=load(f'{src}/{x}');cv2.imwrite(o,comp(a,z,int(x[:4]))[...,::-1])
