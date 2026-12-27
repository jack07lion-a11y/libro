import cv2,numpy as np
S=5
R=52
g=lambda i:cv2.cvtColor(cv2.imread('c/f%03d.png'%i),6)
ref=g(R);cx,cy,r=346,491,186
cl=cv2.createCLAHE(3,(8,8));sf=cv2.SIFT_create(3000,contrastThreshold=.01)
def feats(im,m):return sf.detectAndCompute(cl.apply(im),m)
m=np.zeros_like(ref);cv2.circle(m,(cx,cy),r-6,255,-1)
kr,dr=feats(ref,m);out=[];hp=[];H0=np.eye(3)
A=np.array([[S,0,-S*(cx-200)],[0,S,-S*(cy-200)],[0,0,1.]])
def go(rng):
    H=np.eye(3)
    for i in rng:
        im=g(i);mm=cv2.warpPerspective(m,np.linalg.inv(H),(720,1280));mm=cv2.dilate(mm,np.ones((9,9)))
        k,d=feats(im,mm)
        if d is None:break
        M=[a for a,b in cv2.BFMatcher().knnMatch(d,dr,k=2) if a.distance<.78*b.distance]
        if len(M)<25:print('stop',i,len(M));break
        Hn,inl=cv2.findHomography(np.float32([k[a.queryIdx].pt for a in M]),np.float32([kr[a.trainIdx].pt for a in M]),cv2.RANSAC,1.5)
        if Hn is None or inl.sum()<20:print('stop',i);break
        H=Hn;w=cv2.warpPerspective(im,A@H,(400*S,400*S),flags=cv2.INTER_CUBIC).astype(np.float32)
        w-=cv2.GaussianBlur(w,(0,0),16*S);w/=w[600:1400,600:1400].std()
        out.append((i,w,int(inl.sum())))
go(range(R,190));go(range(R-1,15,-1))
print(len(out),[(o[0],o[2]) for o in out][::8])
sh=[o for o in out if o[2]>60] or out
a=np.stack([o[1][::1,::1] for o in sorted(sh,key=lambda o:-o[2])[:36]])
med=np.median(a,0);np.save('stack.npy',med)
sharp=med+1.5*(med-cv2.GaussianBlur(med,(0,0),S*1.4))
cv2.imwrite('stack.png',np.clip(128+40*sharp,0,255).astype(np.uint8))
w=cv2.warpPerspective(cv2.imread('c/f052.png'),A,(2000,2000),flags=cv2.INTER_CUBIC);cv2.imwrite('ref5.png',w)
