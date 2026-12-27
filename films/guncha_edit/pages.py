import cv2,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
d,o=sys.argv[1:3];F=list(range(0,362,int(sys.argv[3])))
def g(f): a=cv2.resize(cv2.imread(f'{d}/{f:04d}.png'),(150,267),interpolation=cv2.INTER_AREA);cv2.putText(a,str(f),(3,14),0,.45,(0,255,255),1);return a
with T(4) as t: I=list(t.map(g,F))
n=13;I+=[I[0]*0]*(-len(I)%n)
R=[np.hstack(I[i:i+n]) for i in range(0,len(I),n)]
for k in range(0,len(R),7): cv2.imwrite(f'{o}{k//7}.jpg',np.vstack(R[k:k+7]))
