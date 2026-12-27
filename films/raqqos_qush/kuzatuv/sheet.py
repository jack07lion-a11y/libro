import cv2,sys,numpy as np
d=sys.argv[1]; F=[int(x) for x in sys.argv[2].split(',')]; w=int(sys.argv[3]); r=[]
for f in F:
    im=cv2.imread(f'{d}/{f:04d}.png'); im=cv2.resize(im,(w,w*16//9),interpolation=3); cv2.putText(im,f'{f} b{(f/24-.1)/.5125:.1f}',(5,24),0,.7,(0,255,255),2); r.append(im)
n=int(sys.argv[4]); r+=[r[0]*0]*(-len(r)%n); cv2.imwrite('sheet.jpg',np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
