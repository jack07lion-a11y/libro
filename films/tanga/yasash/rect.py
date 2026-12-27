import cv2,numpy as np
from scipy.optimize import least_squares
med=np.load('stack.npy');b=cv2.GaussianBlur(med,(0,0),4)
k=2000/1932
# inner edge of the rim (dark line) picked by eye on the stack, then snapped to darkest ridge
P=np.array([[930,125],[1200,155],[1400,235],[1600,385],[1760,590],[1835,800],[1845,980],[1800,1250],[1650,1480],[1450,1640],[1200,1760],[1000,1795],[800,1770],[560,1660],[330,1480],[180,1280],[100,1080],[75,900],[95,710],[180,540],[330,370],[520,235],[720,155]],float)*k
e=cv2.fitEllipse(P.astype(np.float32));print(e)
def ell(e,t,s=1):
    (x,y),(w,h),a=e;a=np.radians(a);u=w/2*s*np.cos(t);v=h/2*s*np.sin(t);return np.stack([x+u*np.cos(a)-v*np.sin(a),y+u*np.sin(a)+v*np.cos(a)],-1)
c=cv2.cvtColor(cv2.imread('stack.png'),6);v=cv2.cvtColor(c,8)
t=np.linspace(0,2*np.pi,400)
cv2.polylines(v,[ell(e,t).round().astype(np.int32)],True,(0,0,255),3)
(x,y),(w,h),a=e;a=np.radians(a);Rm=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
M=Rm@np.diag([w/2,h/2])@Rm.T   # unit circle -> image (no extra rotation)
N=1024;r=440   # inner rim radius in px
best=None
# baseline direction of the letters in image: from C bottom to Y bottom
p=np.array([[395,1392],[1405,1198]])*k;d=np.linalg.inv(M)@(p[1]-p[0]);th=np.arctan2(d[1],d[0]);print('rot',np.degrees(th))
q=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])
Q=M@q/r;A=np.array([[Q[0,0],Q[0,1],x-Q@np.array([N/2,N/2])@[1,0]],[Q[1,0],Q[1,1],y-Q@np.array([N/2,N/2])@[0,1]]])
np.save('A.npy',A)
R=cv2.warpAffine(med,A,(N,N),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP);np.save('rect.npy',R)
sh=R+1.2*(R-cv2.GaussianBlur(R,(0,0),4));I=np.clip(128+40*sh,0,255).astype(np.uint8);cv2.imwrite('rect.png',I)
f=I.T   # mirror over the diagonal is found below
cv2.imwrite('chk.jpg',np.hstack([cv2.resize(v,(1024,1024)),cv2.cvtColor(I,8)]))
