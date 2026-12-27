// thin rigid discs, position based dynamics with sub-steps (after Mueller 2020).  units cm, s
#include <cstdio>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std; typedef double F;
struct V3{F x,y,z;}; struct Q4{F w,x,y,z;};
inline V3 operator+(V3 a,V3 b){return{a.x+b.x,a.y+b.y,a.z+b.z};} inline V3 operator-(V3 a,V3 b){return{a.x-b.x,a.y-b.y,a.z-b.z};} inline V3 operator*(V3 a,F s){return{a.x*s,a.y*s,a.z*s};}
inline F dot(V3 a,V3 b){return a.x*b.x+a.y*b.y+a.z*b.z;} inline V3 cr(V3 a,V3 b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};} inline F len(V3 a){return sqrt(dot(a,a));}
const F R=1.35,H=.092,RI=R-H,G=981,IA=1/(.5*R*R),ID=1/(.25*R*R),MU=.32;
inline V3 qn(Q4 q){return{2*(q.x*q.z+q.w*q.y),2*(q.y*q.z-q.w*q.x),1-2*(q.x*q.x+q.y*q.y)};}
inline V3 qx(Q4 q){return{1-2*(q.y*q.y+q.z*q.z),2*(q.x*q.y+q.w*q.z),2*(q.x*q.z-q.w*q.y)};}
inline V3 inv(V3 n,V3 v){return v*ID+n*((IA-ID)*dot(n,v));}
inline Q4 rot(Q4 q,V3 w){Q4 o{q.w-.5*(w.x*q.x+w.y*q.y+w.z*q.z),q.x+.5*(w.x*q.w+w.y*q.z-w.z*q.y),q.y+.5*(w.y*q.w+w.z*q.x-w.x*q.z),q.z+.5*(w.z*q.w+w.x*q.y-w.y*q.x)};F l=1/sqrt(o.w*o.w+o.x*o.x+o.y*o.y+o.z*o.z);return{o.w*l,o.x*l,o.y*l,o.z*l};}
inline V3 disc(V3 c,V3 n,V3 p){V3 d=p-c;d=d-n*dot(d,n);F l=len(d);if(l>RI)d=d*(RI/l);return c+d;}
int M,NF,SUB,NK;F DT;vector<V3>X,V,W,N,X0;vector<Q4>Q,Q0;vector<int>act,slp,out;vector<F>CV,CF,S;
F REST=.42,SOFT=1;vector<float>SD;vector<F>HS;vector<int>ST;int sx,sy,sz;F so[3];
inline F sd(V3 p){F a=p.x-so[0],b=p.y-so[1],c=p.z-so[2];if(a<0||b<0||a>=sx-1||b>=sy-1||c>=sz-1)return 9;if(c<0)c=0;int i=a,j=b,k=c;a-=i;b-=j;c-=k;const float*q=&SD[(i*sy+j)*sz+k];int Y=sz,X_=sy*sz;
  return (1-a)*((1-b)*(q[0]*(1-c)+q[1]*c)+b*(q[Y]*(1-c)+q[Y+1]*c))+a*((1-b)*(q[X_]*(1-c)+q[X_+1]*c)+b*(q[X_+Y]*(1-c)+q[X_+Y+1]*c));}
inline V3 sg(V3 p){const F h=.6;V3 n{sd({p.x+h,p.y,p.z})-sd({p.x-h,p.y,p.z}),sd({p.x,p.y+h,p.z})-sd({p.x,p.y-h,p.z}),sd({p.x,p.y,p.z+h})-sd({p.x,p.y,p.z-h})};F l=len(n);return l>1e-6?n*(1/l):V3{0,0,1};}
inline void hit(int i,int j,V3 pi,V3 pj,V3 nr,F dep,F mu,V3 tw){
  V3 ri=pi-X[i],a=cr(ri,nr),rj{0,0,0};F wi=1+dot(a,inv(N[i],a)),wj=0;bool mj=j>=0&&act[j]!=2;
  if(j>=0){rj=pj-X[j];if(mj){V3 b=cr(rj,nr);wj=1+dot(b,inv(N[j],b));}}
  F s=min(dep*(j<0?SOFT:1),F(.06))/(wi+wj);V3 J=nr*s;V3 vr=V[i]+cr(W[i],ri)-(j>=0?V[j]+cr(W[j],rj):tw);F vn=dot(vr,nr);V3 vt=vr-nr*vn;F l=len(vt);
  if(l>1e-6)J=J-vt*(min(mu*s,l*DT/(wi+wj)*.9)/l);
  if(vn<-18)J=J-nr*((j<0?REST:.30)*vn/(wi+wj)*DT);
  X[i]=X[i]+J;Q[i]=rot(Q[i],inv(N[i],cr(ri,J)));if(mj){X[j]=X[j]-J;Q[j]=rot(Q[j],inv(N[j],cr(rj,J))*-1);}
  CV[i]=max(CV[i],-vn);if(j>=0)CV[j]=max(CV[j],-vn);}
const V3 Z{0,0,0},UP{0,0,1};F C3[3],S3[3],C3b[3],S3b[3],C8[8],S8[8];
void step(vector<pair<int,int>>&PA,F zp,F up){
  for(int i=0;i<M;i++){X0[i]=X[i];Q0[i]=Q[i];if(act[i]==1){V[i].z-=G*DT;F sp=len(V[i]);V[i]=V[i]*(1-.00035*sp*DT);W[i]=W[i]*(1-.25*DT);X[i]=X[i]+V[i]*DT;Q[i]=rot(Q[i],W[i]*DT);}if(act[i])N[i]=qn(Q[i]);}
  for(auto&pp:PA){int i=pp.first,j=pp.second;if(act[i]!=1)swap(i,j);if(act[i]!=1)continue;V3 d=X[i]-X[j];if(dot(d,d)>4*R*R)continue;F c=dot(N[i],N[j]);
    F hh=dot(d,N[j]);if(fabs(hh)>2*H+RI*sqrt(max(0.,1-c*c)))continue;
    if(fabs(c)>.93){bool h=false;F sg=hh>=0?1:-1;V3 nj=N[j]*sg,u=qx(Q[i]),v=cr(N[i],u);
      for(int m=0;m<3;m++){V3 p=X[i]+(u*C3[m]+v*S3[m])*RI,q=disc(X[j],N[j],p),e=p-q;F l=dot(e,nj),r2=dot(e,e)-l*l;if(r2<.01&&l<2*H){hit(i,j,p,q,nj,2*H-l,MU,Z);h=true;}}
      u=qx(Q[j]);v=cr(N[j],u);V3 nn=N[i]*(c>0?sg:-sg);
      for(int m=0;m<3;m++){V3 q=X[j]+(u*C3b[m]+v*S3b[m])*RI,p=disc(X[i],N[i],q),e=p-q;F l=dot(e,nn),r2=dot(e,e)-l*l;if(r2<.01&&l<2*H){hit(i,j,p,q,nn,2*H-l,MU,Z);h=true;}}
      if(h)continue;}
    V3 p=disc(X[i],N[i],X[j]),q=p;for(int m=0;m<7;m++){q=disc(X[j],N[j],p);p=disc(X[i],N[i],q);}V3 e=p-q;F l=len(e);
    if(l<2*H){if(l>1e-3)hit(i,j,p,q,e*(1/l),2*H-l,MU,Z);else hit(i,j,p,q,N[j]*(hh>=0?1.:-1.),2*H,MU,Z);}}
  for(int i=0;i<M;i++){if(act[i]!=1)continue;N[i]=qn(Q[i]);V3 x=X[i];F r=hypot(x.x,x.y);bool in=r<5.7&&x.z>zp-1.5&&x.z<11.6&&!out[i];F zf=in?zp:0;
    if(x.z<zf+R+.2){V3 u=qx(Q[i]),v=cr(N[i],u),nv=UP-N[i]*N[i].z,tv{0,0,in?up:0};F l=len(nv);
      if(l>.15){V3 p=X[i]-nv*(RI/l);if(p.z<zf+H)hit(i,-1,p,p,UP,zf+H-p.z,.38,tv);}
      for(int m=0;m<8;m+=2){V3 p=X[i]+(u*C8[m]+v*S8[m])*RI;if(p.z<zf+H)hit(i,-1,p,p,UP,zf+H-p.z,.38,tv);}}
    x=X[i];r=hypot(x.x,x.y);
    if(r<9&&x.z<13.2){if(x.z<12.9&&r>3.6){F f=atan2(x.y,x.x);for(int m=-1;m<2;m++){F a=f+.17*m;V3 q{5.52*cos(a),5.52*sin(a),11.05},p=disc(X[i],N[i],q),e=p-q;F l=len(e);if(l<H+.24)hit(i,-1,p,p,l>1e-3?e*(1/l):UP,H+.24-l,.25,Z);}}
      V3 u=qx(Q[i]),v=cr(N[i],u);for(int m=0;m<8;m++){V3 p=X[i]+(u*C8[m]+v*S8[m])*RI;if(p.z>11)continue;F rp=hypot(p.x,p.y);V3 k=V3{p.x,p.y,0}*(1/max(rp,1e-6));F rc=4.6+.079*max(p.z,0.);
        if(in){if(rp>rc-.11-H)hit(i,-1,p,p,k*-1,rp-rc+.11+H,.25,Z);}else if(x.z<10.8){F ro=rc+(p.z>9.3?.5:0);if(rp<ro+H)hit(i,-1,p,p,k,ro+H-rp,.25,Z);}}}
    V3 wn[4]={{-.9979,-.0643,0},{0,-1,0},{1,0,0},{1,0,0}};F wo[4]={-41.82,-43,-58,-38};
    for(int w=0;w<4;w++){if(w==3&&(X[i].y<22||X[i].x>-30))continue;V3 n=wn[w];if(dot(X[i],n)-wo[w]>R+.2)continue;V3 nv=n-N[i]*dot(n,N[i]);F l=len(nv);V3 p=X[i]-nv*(RI/max(l,.05));F g=dot(p,n)-wo[w];if(g<H)hit(i,-1,p,p,n,H-g,.3,Z);}
    F d0=sd(X[i]);if(d0<R+.25){V3 u=qx(Q[i]),v=cr(N[i],u);bool box=X[i].y>-24&&X[i].x<-36;REST=box?.32:.06;SOFT=box?1:.45;F mu=box?.35:.30;   // film of the bags swallows the bounce, card board does not
      for(int m=-1;m<8;m++){V3 p=m<0?X[i]:X[i]+(u*C8[m]+v*S8[m])*RI;F g=sd(p);if(g<H){V3 n=sg(p);F vv=-dot(V[i],n);if(vv>HS[i])HS[i]=vv;if(n.z<.86)ST[i]=4;hit(i,-1,p,p,n,H-g,mu,Z);}}REST=.42;SOFT=1;}}
  for(int i=0;i<M;i++){if(act[i]!=1){X[i]=X0[i];Q[i]=Q0[i];continue;}V[i]=(X[i]-X0[i])*(1/DT);Q4 a=Q[i],b=Q0[i];F s=(a.w*b.w+a.x*b.x+a.y*b.y+a.z*b.z)>=0?2/DT:-2/DT;
    W[i]={s*(-a.w*b.x+a.x*b.w-a.y*b.z+a.z*b.y),s*(-a.w*b.y+a.x*b.z+a.y*b.w-a.z*b.x),s*(-a.w*b.z-a.x*b.y+a.y*b.x+a.z*b.w)};F l=len(W[i]);if(l>90)W[i]=W[i]*(90/l);l=len(V[i]);if(l>900)V[i]=V[i]*(900/l);}}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");int h[4];fread(h,4,4,f);M=h[0];NF=h[1];SUB=h[2];NK=h[3];F p[3];fread(p,8,3,f);F FPS=p[0],t=p[1],ZR=p[2];DT=1/FPS/SUB;vector<F>KT(NK),KU(NK);fread(&KT[0],8,NK,f);fread(&KU[0],8,NK,f);
  X.resize(M);V.assign(M,Z);W=V;N=V;X0=V;Q.resize(M);Q0=Q;act.assign(M,0);slp=act;out=act;CV.assign(M,0);CF=CV;S.resize(M);for(int i=0;i<M;i++){fread(&X[i],8,3,f);fread(&Q[i],8,4,f);fread(&S[i],8,1,f);}fclose(f);f=fopen(v[3],"rb");int d[3];fread(d,4,3,f);sx=d[0];sy=d[1];sz=d[2];fread(so,8,3,f);SD.resize(sx*sy*sz);fread(&SD[0],4,SD.size(),f);fclose(f);HS.assign(M,0);ST.assign(M,0);
  for(int m=0;m<3;m++){C3[m]=cos(2.0944*m);S3[m]=sin(2.0944*m);C3b[m]=cos(2.0944*m+.5);S3b[m]=sin(2.0944*m+.5);}for(int m=0;m<8;m++){C8[m]=cos(.7854*m);S8[m]=sin(.7854*m);}
  FILE*o=fopen(v[2],"wb");F A=0;mt19937 g(11);uniform_real_distribution<F>un(0,1);normal_distribution<F>no(0,1);vector<pair<int,int>>PA;const F mg=.9,C=2*R+mg;const int nx=48,ny=110,nz=90;vector<int>head(nx*ny*nz),nxt(M),cx(M),cy(M),cz(M);vector<float>B(M*16);
  for(int fr=0;fr<NF;fr++){fill(CF.begin(),CF.end(),0);vector<int>tc(M,0);F top=0;for(F b:{.8,1.2,1.5,2.1,2.6,3.2,4.26,5.0,5.5,6.04,6.9,7.4,7.8})if(fabs(t-b)<.5/FPS)for(int i=0;i<M;i++)if(act[i]==2&&(hypot(X[i].x,X[i].y)<16||X[i].z>14)){act[i]=1;slp[i]=0;}
    for(int s=0;s<SUB;s++){t+=DT;int k=0;while(k<NK-2&&KT[k+1]<t)k++;F U=KU[k]+(KU[k+1]-KU[k])*min(1.,max(0.,(t-KT[k])/(KT[k+1]-KT[k])));A+=U*DT;top=min(ZR,.6+A);
      for(int i=0;i<M;i++)if(!act[i]){F z=ZR-(S[i]-A);X[i].z=z;if(z>=ZR){act[i]=1;F a=un(g)*6.2832,b=min(1.,U/300),k=b>.3?.50+.56*un(g):.9,lat=U*(.03+.29*pow(un(g),1.15))*b,rr=hypot(X[i].x,X[i].y)+.3;V[i]={lat*(.6*cos(a)+.5*X[i].x/rr),lat*(.6*sin(a)+.5*X[i].y/rr)-(.10+(un(g)<.10?.30*un(g):0))*U*b,U*k};W[i]=V3{no(g),no(g),no(g)}*(16*b+1);}}
      if(s%2==0){PA.clear();fill(head.begin(),head.end(),-1);auto cl=[](int a,int n){return min(max(a,0),n-1);};
        for(int i=0;i<M;i++){if(!act[i])continue;cx[i]=cl((X[i].x+80)/C,nx);cy[i]=cl((X[i].y+320)/C,ny);cz[i]=cl(X[i].z/C,nz);
          for(int a=max(cx[i]-1,0);a<min(cx[i]+2,nx);a++)for(int b=max(cy[i]-1,0);b<min(cy[i]+2,ny);b++)for(int d=max(cz[i]-1,0);d<min(cz[i]+2,nz);d++)for(int j=head[(a*ny+b)*nz+d];j>=0;j=nxt[j])if(act[i]==1||act[j]==1){V3 e=X[i]-X[j];if(dot(e,e)<C*C)PA.push_back({i,j});}
          int q=(cx[i]*ny+cy[i])*nz+cz[i];nxt[i]=head[q];head[q]=i;}shuffle(PA.begin(),PA.end(),g);}
      for(int i=0;i<M;i++)if(act[i]==1&&CV[i]>-900&&!ST[i]&&X[i].z<45&&dot(V[i],V[i])<1600){V[i]=V[i]*.965;W[i]=W[i]*.95;}fill(CV.begin(),CV.end(),-1000);step(PA,top,U);
      for(int i=0;i<M;i++){CF[i]=max(CF[i],CV[i]);if(s>=SUB/2&&CV[i]>-900)tc[i]++;if(act[i]==2&&CV[i]>95){act[i]=1;slp[i]=0;}if(act[i]==1&&(X[i].x*X[i].x+X[i].y*X[i].y>40))out[i]=1;}}
    int na=0,ns=0;F mz=0;
    for(int i=0;i<M;i++){if(act[i]==1){na++;mz=max(mz,X[i].z);F l=len(V[i]),sp=l+R*len(W[i])*.5;bool on=tc[i]>5&&!ST[i];if(ST[i])ST[i]--;slp[i]=on&&sp<30?slp[i]+1:0;if(on&&sp<32&&X[i].z<45){V[i]=V[i]*.72;W[i]=W[i]*.6;}if(slp[i]>2&&X[i].z<45){act[i]=2;V[i]=Z;W[i]=Z;}}ns+=act[i]==2;
      float*q=&B[i*16];q[0]=X[i].x;q[1]=X[i].y;q[2]=X[i].z;q[3]=Q[i].w;q[4]=Q[i].x;q[5]=Q[i].y;q[6]=Q[i].z;q[7]=V[i].x;q[8]=V[i].y;q[9]=V[i].z;q[10]=W[i].x;q[11]=W[i].y;q[12]=W[i].z;q[13]=act[i];q[14]=CF[i];q[15]=HS[i];HS[i]=0;}
    float tp=top;fwrite(&tp,4,1,o);fwrite(&B[0],4,M*16,o);if(fr%20==0){printf("%d t%.2f fly %d rest %d pairs %zu top %.0f\n",fr,t,na,ns,PA.size(),mz);fflush(stdout);}}
  fclose(o);}
