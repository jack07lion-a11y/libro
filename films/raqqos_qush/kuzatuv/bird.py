import cv2,numpy as np
N=529; G=[cv2.GaussianBlur(cv2.cvtColor(cv2.imread(f'fr/{i:04d}.png'),6),(0,0),.8) for i in range(N)]
cam=np.load('cam.npz')['W']
R=192
eye={R:np.array([322.,627.])}; body={R:np.array([[1,0,0],[0,1,0]],np.float32)} # body: maps ref coords->frame
def eyefix(g,p):
    # dark disc centroid
    x,y=np.round(p).astype(int); r=10; c=g[y-r:y+r+1,x-r:x+r+1].astype(float); th=c.min()+28
    yy,xx=np.mgrid[-r:r+1,-r:r+1]; w=np.clip(th-c,0,None)*(xx**2+yy**2<r*r)
    return np.array([x+(w*xx).sum()/w.sum(),y+(w*yy).sum()/w.sum()])
eye[R]=eyefix(G[R],eye[R]); print(eye[R])
keys=[(R,body[R])]
def run(rng,d,stop):
    global keys
    et=[G[R][int(eye[R][1])-16:int(eye[R][1])+17,int(eye[R][0])-20:int(eye[R][0])+21]]
    keys=[(R,body[R])]; low=[]
    for i in rng:
        p=eye[i-d]; q=p+(p-eye.get(i-2*d,p))*.5; best=None; x0,y0=int(q[0])-44,int(q[1])-40
        s=cv2.copyMakeBorder(G[i],0,0,60,60,cv2.BORDER_REPLICATE)[max(0,y0):y0+81,max(0,x0+60):x0+60+89]
        for t in et[-3:]+et[:1]:
            r=cv2.matchTemplate(s,t,cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r)
            if best is None or v>best[0]: best=(v,l)
        e=np.array([max(-60,x0)+best[1][0]+20,y0+best[1][1]+16.]); 
        if 24<e[0]<690: e=eyefix(G[i],e)
        eye[i]=e
        if best[0]<.8: et.append(G[i][int(e[1])-16:int(e[1])+17,int(e[0])-20:int(e[0])+21])
        # body ecc
        prev=body[i-d]; bc=None
        for kf,kb in {k[0]:k for k in (keys[-2:]+keys[:1])}.values():
            # patch in keyframe
            c=kb@np.array([412,660,1]); X,Y=int(c[0])-50,int(c[1])-24
            T=G[kf][Y:Y+48,max(0,X):X+100]; X=max(0,X)
            kinv=cv2.invertAffineTransform(kb)
            M=(np.vstack([prev,[0,0,1]])@np.vstack([kinv,[0,0,1]])@np.array([[1,0,X],[0,1,Y],[0,0,1.]]))
            for off in ((0,0),(e-eye[i-d])):
                M0=M[:2].astype(np.float32).copy(); M0[:,2]+=off
                try: cc,W=cv2.findTransformECC(T,G[i],M0,cv2.MOTION_EUCLIDEAN,(3,60,1e-4),None,5)
                except cv2.error: continue
                if bc is None or cc>bc[0]:
                    B=np.vstack([W,[0,0,1]])@np.array([[1,0,-X],[0,1,-Y],[0,0,1.]])@np.vstack([kb,[0,0,1]]); bc=(cc,B[:2].astype(np.float32))
        body[i]=bc[1] if bc else prev
        if not bc or bc[0]<.86: keys.append((i,body[i]))
        low.append((i,round(best[0],2),round(bc[0],2) if bc else 0))
        if i==stop: break
    print(sorted(low,key=lambda a:a[2])[:8],sorted(low,key=lambda a:a[1])[:5],len(keys))
run(range(R+1,N),1,N-1); run(range(R-1,31,-1),-1,32)
I=sorted(eye); E=np.array([eye[i] for i in I]); B=np.array([body[i] for i in I]); np.savez('bird.npz',I=I,E=E,B=B)
t=[]
for i in list(range(34,529,28))[:18]:
    im=cv2.imread(f'fr/{i:04d}.png'); k=I.index(i)
    cv2.circle(im,tuple(np.round(E[k]).astype(int)),4,(0,0,255),1)
    for pt,c in(((363,658),(0,255,0)),((401,662),(255,255,0)),((463,666),(255,0,255))): cv2.circle(im,tuple(np.round(B[k]@[*pt,1]).astype(int)),4,c,-1)
    cx,cy=map(int,np.clip(E[k]+[50,30],[130,100],[590,1100])); t.append(cv2.resize(im[cy-100:cy+100,cx-130:cx+130],(390,300))); cv2.putText(t[-1],str(i),(5,25),0,.8,(0,255,255),2)
cv2.imwrite('tr.jpg',np.vstack([np.hstack(t[a:a+6]) for a in(0,6,12)]))
