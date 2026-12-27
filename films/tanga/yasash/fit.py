import numpy as np,cv2,json
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
U='/root/.claude/uploads/f2acd874-4bc4-5ad3-95f7-2c1b512b635d/'
F=['ae291349-image.jpg','7a8cbfbf-image.jpg','0bb1c704-image.jpg']
sk=[[(230,640),(400,585),(640,555),(850,548),(1050,570),(1215,620)],[(165,697),(300,668),(500,652),(750,655),(985,697)],[(225,818),(400,785),(600,778),(800,788),(970,838)]]
bt=[[(332,1662),(350,1697),(450,1735),(600,1760),(770,1765),(950,1745),(1100,1705),(1190,1650)],[(275,1532),(330,1555),(500,1573),(700,1560),(880,1515),(970,1467)],[(287,1542),(380,1585),(550,1607),(720,1600),(870,1565),(938,1522)]]
gb=[[(318,1550),(450,1590),(620,1607),(800,1607),(1000,1580),(1130,1540),(1210,1482)],[(262,1420),(400,1445),(600,1448),(800,1420),(975,1358)],[(275,1450),(400,1482),(560,1492),(750,1482),(942,1425)]]
sl=[[(207,770),(262,1160),(300,1440),(330,1650)],[(162,735),(200,1000),(240,1300),(270,1510)],[(222,860),(248,1130),(268,1350),(284,1530)]]
sr=[[(1220,740),(1217,1000),(1216,1300),(1213,1600)],[(990,740),(988,1000),(986,1200),(983,1455)],[(977,870),(965,1100),(955,1300),(944,1515)]]
C=lambda L:[np.array(a,float)*1.008 for a in L]
sk,bt,gb,sl,sr=map(C,(sk,bt,gb,sl,sr))
def cam(p):
    R=cv2.Rodrigues(np.array(p[:3]))[0];return R,np.array(p[3:6]),p[6]*1000
def proj(p,X):
    R,t,f=cam(p);Y=X@R.T+t;return np.stack([f*Y[:,0]/Y[:,2]+756,f*Y[:,1]/Y[:,2]+1008],-1),Y
th=np.linspace(0,2*np.pi,721)
def ring(r,z):return np.stack([r*np.cos(th),r*np.sin(th),np.full_like(th,z)],-1)
def vis(p,r,z,sl_):
    X=ring(r,z);uv,Y=proj(p,X);R,t,f=cam(p);c=-R.T@t;n=np.stack([np.cos(th),np.sin(th),np.full_like(th,-sl_)],-1);d=((c-X)*n).sum(1);return uv,d>0,X
def res(q):
    rb,rs,hs,hg=q[:4];s=(rs-rb)/hs;o=[]
    for i in range(3):
        p=q[4+7*i:11+7*i]
        for pts,r,z in((sk[i],rs+.03,hs),(bt[i],rb,0.),(gb[i],rb+s*hg,hg)):
            uv,v,_=vis(p,r,z,s);k=cKDTree(uv[v]) if v.sum()>5 else cKDTree(uv);d,j=k.query(pts);uvv=k.data;j=np.clip(j,1,len(uvv)-2);tg=uvv[j+1]-uvv[j-1];tg/=np.linalg.norm(tg,axis=1)[:,None]+1e-9;e=pts-uvv[j];o.append(e[:,0]*tg[:,1]-e[:,1]*tg[:,0])
        zz=np.linspace(0,hs,14);A=[];B=[]
        for z in zz:
            uv,v,_=vis(p,rb+s*z,z,s);w=uv[v] if v.any() else uv;A.append(w[w[:,0].argmin()]);B.append(w[w[:,0].argmax()])
        for pts,L in((sl[i],np.array(A)),(sr[i],np.array(B))):
            L=L[np.argsort(L[:,1])];o.append(pts[:,0]-np.interp(pts[:,1],L[:,1],L[:,0]))
        o.append([(p[6]-1.55)*8])
    return np.concatenate(o)
# start: camera looking at the bucket along +y, up = -v
R0=np.array([[1,0,0],[0,0,-1],[0,1,0.]]);rv=cv2.Rodrigues(R0)[0].ravel()
q=[4.6,5.4,9.6,1.0]
for i in range(3):q+=list(rv)+[0,4.5,17,1.55]
s=least_squares(res,q,loss='soft_l1',f_scale=4,x_scale='jac',max_nfev=200,bounds=([4.599]+[-np.inf]*(len(q)-1),[4.601]+[np.inf]*(len(q)-1)))
r=res(s.x);print('rms',np.sqrt((r**2).mean()),'max',abs(r).max(),s.x[:4]);print(s.x[4:].reshape(3,7).round(2));np.save('cams.npy',s.x)
q=s.x;rb,rs,hs,hg=q[:4];k=(rs-rb)/hs
# unwrap: angle columns, height rows (0..hs); 20 px per degree-ish
W,Hh=4096,1200
for i in range(3):
    p=q[4+7*i:11+7*i];a=np.linspace(0,2*np.pi,W,endpoint=False);z=np.linspace(hs,0,Hh);aa,zz=np.meshgrid(a,z);rr=rb+k*zz
    X=np.stack([rr*np.cos(aa),rr*np.sin(aa),zz],-1).reshape(-1,3);uv,Y=proj(p,X);R,t,f=cam(p);c=-R.T@t
    n=np.stack([np.cos(aa),np.sin(aa),np.full_like(aa,-k)],-1).reshape(-1,3);v=c-X;co=(n*v).sum(1)/np.linalg.norm(v,axis=1)
    im=cv2.imread(U+F[i]);o=cv2.remap(im,uv[:,0].reshape(Hh,W).astype(np.float32),uv[:,1].reshape(Hh,W).astype(np.float32),2)
    co=co.reshape(Hh,W);o[co<.02]=0;s0=int(W*.75);o=np.roll(o,W//2-s0,1);co=np.roll(co,W//2-s0,1);cv2.imwrite(f'u{i}.png',o);np.save(f'u{i}.npy',co.astype(np.float32))
cv2.imwrite('u.jpg',np.vstack([cv2.resize(cv2.imread(f'u{i}.png'),(1600,470)) for i in range(3)]))
