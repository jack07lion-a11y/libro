"""tez ko'rish: python3 sinov.py out.jpg "Kadr nomi" t1 t2 ... """
import sys,importlib;from kino import *
for m in('jang','zarba','olam'):
    try:importlib.import_module(m)
    except ModuleNotFoundError as e:
        if e.name!=m:raise
def one(a):n,t=a;i=[s['name'] for s in SHOTS].index(n);s=Shot(i,900);return s.frame(t if t>=0 else SHOTS[i]['key']*SHOTS[i]['sec'])
if __name__=='__main__':
    J=[];n=None
    for a in sys.argv[2:]:
        try:t=float(a)
        except ValueError:n=a;J.append((n,-1));continue
        if J[-1]==(n,-1):J.pop()
        J.append((n,t))
    with Pool(4) as p:I=p.map(one,J,1)
    if len(I)%2:I.append(I[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[k:k+2]) for k in range(0,len(I),2)])[...,::-1])
