import cv2,numpy as np
R=np.load('rect.npy').astype(np.float32);R-=cv2.GaussianBlur(R,(0,0),14)
R/=R[250:700,150:700].std()
# pairs: bottom copy (x,y)  <-  transposed right copy (x,y)
P=np.array([[148,744,157,749],[407,771,405,770],[511,787,506,788],[343,897,340,889],[500,956,498,945],[690,765,682,766],[590,952,590,940],[222,801,223,797],[360,745,365,749],[640,745,640,750],[812,790,815,780],[785,820,780,825],[655,870,652,870],[465,820,463,817]],float)
X=np.c_[np.ones(len(P)),P[:,0]-500,P[:,1]-850,(P[:,0]-500)**2/300];C=np.linalg.lstsq(X,P[:,2:],rcond=None)[0];print(np.abs(X@C-P[:,2:]).max(0))
yy,xx=np.mgrid[0:1024,0:1024].astype(np.float32)
B=np.stack([np.ones_like(xx),xx-500,yy-850,(xx-500)**2/300],-1)@C
T=cv2.remap(R.T.copy(),B[...,0].astype(np.float32),B[...,1].astype(np.float32),1)
def solve(I1,I2,lam=.02,I2w=1.):
    f=np.fft.fftfreq(1024)*2j*np.pi;fx=f[None];fy=f[:,None]
    a=np.fft.fft2(I1);b=np.fft.fft2(I2)
    H=(np.conj(fy)*a+I2w*np.conj(fx)*b)/(abs(fy)**2+I2w*abs(fx)**2+lam**2)
    return np.fft.ifft2(H).real
clip=lambda a:np.clip(a,-4,4)
m=(xx<=yy+3)
h=solve(clip(R),clip(T));np.save('h_orn.npy',h)
h1=solve(clip(R),clip(R)*0,.02,.35);np.save('h_txt.npy',h1)
def s(a):return np.clip(128+a*14,0,255).astype(np.uint8)
np.save('T.npy',T)
cv2.imwrite('h.png',cv2.resize(s(h)[720:980,130:960],None,fx=2,fy=2,interpolation=2));cv2.imwrite('h1.png',s(h1))
