"""Position based cloth in numba: garments collide with the moving body capsules and feel the wind of the run."""
import numpy as np
from numba import njit
@njit(cache=True,fastmath=True)
def solve(X,V,pin,PX0,PX1,C0,C1,Rc,E,L,K,wind,dt,sub,it,seed,floor):
    n=len(X);m=len(E);nc=C0.shape[0];h=dt/sub
    for s in range(sub):
        a=(s+1)/sub;P=X.copy()
        for i in range(n):
            if pin[i]>=0:
                for k in range(3): X[i,k]=PX0[pin[i],k]*(1-a)+PX1[pin[i],k]*a
                continue
            g=.75+.5*np.sin(X[i,0]*9+seed)*np.sin(X[i,2]*7+seed*1.7+s*.4)
            V[i,2]-=9.81*h
            for k in range(3): V[i,k]+=(wind[k]*g-V[i,k])*2.6*h
            for k in range(3): X[i,k]+=V[i,k]*h
        for q in range(it):
            for e in range(m):
                i,j=E[e,0],E[e,1];wi=0. if pin[i]>=0 else 1.;wj=0. if pin[j]>=0 else 1.
                if wi+wj==0: continue
                d0=X[i,0]-X[j,0];d1=X[i,1]-X[j,1];d2=X[i,2]-X[j,2];l=np.sqrt(d0*d0+d1*d1+d2*d2)+1e-9;c=(l-L[e])/l*K[e]/(wi+wj)
                X[i,0]-=wi*c*d0;X[i,1]-=wi*c*d1;X[i,2]-=wi*c*d2;X[j,0]+=wj*c*d0;X[j,1]+=wj*c*d1;X[j,2]+=wj*c*d2
            for i in range(n):
                if pin[i]>=0: continue
                for c in range(nc):
                    A=C0[c,0]*(1-a)+C1[c,0]*a;B=C0[c,1]*(1-a)+C1[c,1]*a;D=B-A;L2=D[0]*D[0]+D[1]*D[1]+D[2]*D[2]+1e-9
                    t=((X[i,0]-A[0])*D[0]+(X[i,1]-A[1])*D[1]+(X[i,2]-A[2])*D[2])/L2;t=min(max(t,0.),1.);r=Rc[c,0]*(1-t)+Rc[c,1]*t+.012
                    e0=X[i,0]-A[0]-t*D[0];e1=X[i,1]-A[1]-t*D[1];e2=X[i,2]-A[2]-t*D[2];l=np.sqrt(e0*e0+e1*e1+e2*e2)+1e-9
                    if l<r: f=(r-l)/l;X[i,0]+=e0*f;X[i,1]+=e1*f;X[i,2]+=e2*f
                if X[i,2]<floor: X[i,2]=floor
        for i in range(n):
            for k in range(3): V[i,k]=(X[i,k]-P[i,k])/h*.995
def grid_edges(X,nu,nv,wrap):
    I=np.arange(nu*nv).reshape(nu,nv);E=[];K=[]     # nu rows down, nv around
    def ad(a,b,k): E.append(np.stack([a.ravel(),b.ravel()],1));K.append(np.full(a.size,k))
    J=np.c_[I,I[:,:1]] if wrap else I;ad(J[:,:-1],J[:,1:],1.);ad(I[:-1],I[1:],1.);ad(J[:-1,:-1],J[1:,1:],.35);ad(J[:-1,1:],J[1:,:-1],.35);ad(I[:-2],I[2:],.12)
    J2=np.c_[I,I[:,:2]] if wrap else I;ad(J2[:,:-2],J2[:,2:],.10);E=np.concatenate(E);K=np.concatenate(K);r=np.random.default_rng(1).permutation(len(E));E,K=E[r],K[r]
    F=np.stack([J[:-1,:-1].ravel(),J[:-1,1:].ravel(),J[1:,1:].ravel(),J[1:,:-1].ravel()],1);return E.astype(np.int64),np.linalg.norm(X[E[:,0]]-X[E[:,1]],axis=1),K,F
