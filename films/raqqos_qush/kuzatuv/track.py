import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
N=529; G=[cv2.cvtColor(cv2.imread(f'fr/{i:04d}.png'),6) for i in range(N)]
# world (road near bird) and dash : LK affine chains
K=np.array([(0,140,212),(.67,140,212),(1,145,195),(1.33,145,185),(1.67,130,198),(2,120,215),(3,140,232),(4,155,235),(5,150,250),(7,140,255),(9,140,255),(11,145,262),(13,145,275),(14,145,268),(15,145,258),(16,140,245),(17,145,245),(18,140,255),(19,120,260),(20,120,262),(20.67,85,250),(21,65,235),(22,60,227)])
def dashy(i):  # rough top of dash (source px)
    return np.interp(i/24,[0,.67,1,1.33,1.67,2,3,5,7,9,11,13,14,15,16,17,18,19,20,21,22],np.array([228,228,240,258,282,300,318,335,345,342,340,345,350,350,345,338,342,345,348,335,322]))*8/3
def step(i,kind):
    a,b=G[i],G[i+1]; m=np.zeros_like(a); y=int(dashy(i))
    if kind=='w':
        bx,by=np.interp(i/24,K[:,0],K[:,1])*8/3,np.interp(i/24,K[:,0],K[:,2])*8/3
        m[max(0,int(by)-190):y-14]=255; cv2.ellipse(m,(int(bx),int(by)),(165,80),0,0,360,0,-1)
    else: m[y+25:]=255
    p=cv2.goodFeaturesToTrack(a,900,.004,5,mask=m)
    q,s,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(25,25),maxLevel=5)
    r,s2,_=cv2.calcOpticalFlowPyrLK(b,a,q,None,winSize=(25,25),maxLevel=5)
    ok=(s.ravel()>0)&(np.linalg.norm((r-p)[:,0],axis=1)<.6)
    A,inl=cv2.estimateAffinePartial2D(p[ok],q[ok],ransacReprojThreshold=1.5)
    return A,int(inl.sum()),int(ok.sum())
with ThreadPoolExecutor(4) as ex:
    W=list(ex.map(lambda i:step(i,'w'),range(N-1))); D=list(ex.map(lambda i:step(i,'d'),range(N-1)))
np.savez('cam.npz',W=np.array([w[0] for w in W]),D=np.array([w[0] for w in D]))
print('w inl min',min(w[1] for w in W),'d',min(w[1] for w in D),[ (i,w[1:]) for i,w in enumerate(D) if w[1]<25][:20])
for n,X in(('W',W),('D',D)):
    P=np.eye(3)
    for i in range(24,N-1):
        P=np.vstack([X[i][0],[0,0,1]])@P
        if i%48==0: print(n,i+1,np.round(P[:2].ravel(),2))
