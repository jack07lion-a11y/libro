import cv2,sys,numpy as np
d,out,n,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);I=[]
for f in sys.argv[5].split(','):
    a=cv2.imread(f'{d}/{int(f):04d}.png');a=np.full((640,360,3),60,np.uint8) if a is None else a;a=cv2.resize(a,(w,w*16//9),interpolation=cv2.INTER_AREA);cv2.putText(a,f'{f}  {int(f)/30:.2f}s',(6,18),0,.5,(0,255,255),1);I.append(a)
while len(I)%n: I.append(I[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
