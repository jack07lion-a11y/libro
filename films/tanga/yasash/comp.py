import numpy as np,cv2
W,H=4096,1200;k=W/1600
U=[cv2.imread(f'u{i}.png').astype(np.float32) for i in range(3)];Cw=[np.load(f'u{i}.npy') for i in range(3)]
# even out the light: white plastic -> constant
def flat(o,c):
    m=(c>.12).astype(np.float32);sm=cv2.resize(o,(W//8,H//8),interpolation=3);mm=cv2.resize(m,(W//8,H//8))
    y=sm.max(2)*(mm>.5);sat=(sm.max(2)-sm.min(2))/(sm.max(2)+1);wh=((sat<.13)&(mm>.9)).astype(np.float32)
    q=cv2.dilate(y*wh,np.ones((5,5)));wt=(q>0).astype(np.float32)
    den=cv2.GaussianBlur(wh,(0,0),11)+1e-4
    L=np.stack([cv2.GaussianBlur(sm[...,j]*wh,(0,0),11)/den for j in range(3)],-1)
    L=cv2.resize(np.maximum(L,25),(W,H));return np.clip(o/L*222,0,255)
S=[]
for a in (0,1,2):
    o=flat(U[a],Cw[a]);M=np.float32([[S0:=.966,0,W/2*(1-S0)],[0,1,0]]);S.append((cv2.warpAffine(o,M,(W,H)),cv2.warpAffine(np.clip(Cw[a],0,1).astype(np.float32),M,(W,H))))
def match(A,B,xa,xb,y0,y1,w):   # find region of A at xa (width w) in B near xb
    t=cv2.cvtColor(A[y0:y1,xa:xa+w].astype(np.uint8),6);s=cv2.cvtColor(B[y0-20:y1+20,xb-120:xb+w+120].astype(np.uint8),6)
    r=cv2.matchTemplate(s,t,5);_,v,_,p=cv2.minMaxLoc(r);print('match',round(v,3),p[0]-120+xb-xa,p[1]-20);return p[0]-120+xb-xa,p[1]-20
X=lambda x:int((x-800)*.966*k+W/2)
d1=match(S[1][0],S[0][0],X(560),X(560+388),int(110*k),int(300*k),int(85*k))
d2=match(S[2][0],S[1][0],X(260),X(260+564),int(230*k),int(330*k),int(90*k))
d2=(d2[0]+d1[0],d2[1]+d1[1]);print(d1,d2)
def shift(q,d):
    o=[]
    for a in q:o.append(np.roll(np.roll(a,d[0],1),d[1],0))
    return o
L=[S[0],shift(S[1],d1),shift(S[2],d2)]
half=W//2
num=np.zeros((H,W,3),np.float32);den=np.full((H,W),1e-6,np.float32)
for o,c in L:
    w=(np.clip(c-.12,0,1)**6)+0;w[(o.sum(2)<30)]=0;num+=o*w[...,None];den+=w
T=num/den[...,None];have=den>1e-5
# far side nobody can see in the footage: the label repeats every half turn, fill from the other half
F=np.roll(T,half,1);Fh=np.roll(den,half,1)
w1=np.clip(den/.0004,0,1);w1=cv2.GaussianBlur(cv2.erode(w1,np.ones((9,31))),(0,0),6)
T=T*w1[...,None]+F*(1-w1[...,None]);
T=np.ascontiguousarray(T.astype(np.float32))
k2=2.048;q=lambda v:int(v*k2)
E=T.copy();f=np.roll(F,q(122),1)
y0,y1=q(352),q(445);src=F[q(440):q(494),:];f[y0:y1]=cv2.resize(np.roll(src,q(122),1),(W,y1-y0))
xx=np.arange(W,dtype=np.float32)/k2
m=np.clip((xx-352)/14,0,1)*np.clip((700-xx)/10,0,1);T=T*(1-m[None,:,None])+f*m[None,:,None]
T=flat(np.clip(T,0,255).astype(np.float32),np.ones((H,W),np.float32));T=np.ascontiguousarray(np.clip(T,0,255).astype(np.uint8))
rng=np.random.default_rng(4);x=q(588)
while x<q(698):
    b=int(rng.choice([3,3,6,9]));T[q(365):q(415),x:x+b]=(62,60,60);x+=b+int(rng.choice([3,4,6,9]))
cv2.putText(T,'4 762100 52',(q(588),q(427)),0,.82,(66,64,64),2,cv2.LINE_AA)
cv2.imwrite('label_raw.png',T);cv2.imwrite('lab.jpg',cv2.resize(T,(2000,586)));cv2.imwrite('/home/user/libro/films/tanga/assets/label.jpg',T,[1,93])
