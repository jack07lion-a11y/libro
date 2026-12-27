"""Sign the finished film frames.   signed.py <in> <out> [i n]"""
import sys,os,cv2,sign
a,b=sys.argv[1:3];i,n=map(int,sys.argv[3:5]) if len(sys.argv)>4 else(0,1);os.makedirs(b,exist_ok=True)
for x in sorted(os.listdir(a)):
    if int(x[:4])%n==i: cv2.imwrite(f'{b}/{x}',sign.sign(cv2.imread(f'{a}/{x}'),1.5,cx=.27,cy=.06,width=.38))
