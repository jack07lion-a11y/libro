import re,numpy as np
s=open('body.py').read().split("R=al()")[0]
exec(s)
from scipy.ndimage import gaussian_filter1d as gf
R=np.load('body.npz')['R'].copy(); T=tmpl(511,np.array([19.,38.]))
for f in range(499,529):
    k=I.index(f); b=match(f,T,np.array([24,34]),22); b=(b[0],b[1],b[2],b[3]+28)
    print(f,np.round(R[k],2),np.round(b,2))
    if f>=502 and (b[0]>R[k,0] or f>505): R[k]=b
ok=R[:,0]>.5; x=np.arange(len(I)); 
for c in(1,2,3): R[:,c]=gf(np.interp(x,x[ok],R[ok,c]),.7)
S=E+R[:,1:3]
# early frames by world chain
W=np.load('cam.npz')['W']; N=529
eye=np.zeros((N,2)); sh=np.zeros((N,2)); ang=np.zeros(N); sc=np.ones(N)
for k,i in enumerate(I): eye[i]=E[k]; sh[i]=S[k]; ang[i]=R[k,3]
for i in range(int(I[0])-1,-1,-1):
    A=np.vstack([W[i],[0,0,1]]); V=np.linalg.inv(A)
    eye[i]=(V@[*eye[i+1],1])[:2]; sh[i]=(V@[*sh[i+1],1])[:2]; ang[i]=ang[i+1]; sc[i]=sc[i+1]/np.hypot(A[0,0],A[1,0])
np.savez('rig.npz',eye=eye,sh=sh,ang=ang,sc=sc); print(I[0],sc[[0,16,20,24,28,32]],eye[[0,16,20,24,28,32]])
