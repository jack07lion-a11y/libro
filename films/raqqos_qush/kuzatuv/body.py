import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
z=np.load('bird.npz'); I=list(z['I']); E=z['E']; cv2.setNumThreads(1)
G={i:cv2.GaussianBlur(cv2.cvtColor(cv2.imread(f'fr/{i:04d}.png'),6),(0,0),1) for i in I}
def tmpl(f,off,rot0=0):
    e=E[I.index(f)]; s=e+off; T=[]
    for a in range(-30,31,3):
        M=cv2.getRotationMatrix2D((float(s[0]),float(s[1])),a,1); M[:,2]+=np.array([24,24])-s
        T.append((a+rot0,cv2.warpAffine(G[f],M,(92,56),flags=cv2.INTER_CUBIC)))
    return T
def match(i,T,c,rad):
    e=E[I.index(i)]; x0,y0=np.round(e+c).astype(int)-24-rad
    P=cv2.copyMakeBorder(G[i],0,0,150,150,cv2.BORDER_REPLICATE)[y0:y0+56+2*rad,x0+150:x0+150+92+2*rad]; b=(-1,)
    for a,t in T:
        r=cv2.matchTemplate(P,t,cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r)
        if v>b[0]: b=(v,l[0]+x0+24-e[0],l[1]+y0+24-e[1],-a)
    return b
O=np.array([37.,26.]); refs=[tmpl(202,O)]; used=[202]
def al(): 
    with ThreadPoolExecutor(4) as ex: return np.array(list(ex.map(lambda i:max((match(i,T,np.array([34,30]),26) for T in refs),key=lambda b:b[0]),I)))
R=al(); print('median',np.median(R[:,0]),'low',[(I[k],round(R[k,0],2)) for k in np.argsort(R[:,0])[:12]])
# add refs from confident frames far from ref
for f in (62,120,286,370,454,510):
    k=I.index(f); print(f,np.round(R[k],2))
    if R[k,0]>.6: refs.append([( -(-a+R[k,3])*1.0,t) for a,t in tmpl(f,R[k,1:3])])
R2=al(); print('median',np.median(R2[:,0]),'low',[(I[k],round(R2[k,0],2)) for k in np.argsort(R2[:,0])[:12]])
np.savez('body.npz',I=I,R=R2)
t=[]
for f in list(range(34,529,24))[:18]+list(range(490,529,7)):
    k=I.index(f); im=cv2.imread(f'fr/{f:04d}.png'); s=E[k]+R2[k,1:3]; a=np.radians(R2[k,3]); d=s+np.array([np.cos(a),np.sin(a)])*60
    cv2.line(im,tuple(np.round(s).astype(int)),tuple(np.round(d).astype(int)),(255,255,0),2); cv2.circle(im,tuple(np.round(s).astype(int)),4,(0,255,0),-1)
    cx,cy=map(int,np.clip(E[k]+[50,30],[130,100],[590,1100])); c=cv2.resize(im[cy-100:cy+100,cx-130:cx+130],(390,300)); cv2.putText(c,f'{f} {R2[k,0]:.2f}',(5,25),0,.8,(0,255,255),2); t.append(c)
cv2.imwrite('tr.jpg',np.vstack([np.hstack(t[a:a+6]) for a in(0,6,12,18)]))
