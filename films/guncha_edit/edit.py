"""MONTAJ: 20 kadr, zarb jadvali, vaqt va kamera krivayalari, pozalar. Blender kerak emas"""
import poses as p
from poses import *
FPS=30;NF=362
CUT=[0,55,73,91,109,128,146,156,165,174,183,201,220,238,257,275,294,312,330,349,362]   # music hits, measured in the reference
NS=20
def shot_of(f): return int(np.searchsorted(CUT,f,'right')-1)
def ramp_(x,b=.16,k=5,c=.5):
    """speed curve: fast in, almost still in the middle, fast out. c: where the calm point is"""
    q=(x-c)/np.where(x<c,c,1-c);v=b*q+(1-b)*np.sign(q)*np.abs(q)**k;return np.where(x<c,c+c*v,c+(1-c)*v)
# camera key: azimuth (0 = in front, + = to his left), camera height, distance, target (x,y,z), lens (mm, vertical 36), roll
def S(look,sun,a,b,pose,acc='',b_=.16,k=5,c=.5,L=1.0,fs=2.8,foc=None): return dict(look=look,sun=sun,a=a,b=b,pose=pose,acc=acc,sp=(b_,k,c),L=L,fs=fs,foc=foc)
C=lambda az,h,r,t,l,roll=0.: np.array([az,h,r,*t,l,roll],float)
OPEN=C(-34,1.3,16.5,(0,0,1.5),46)
SH=[
 S('gold',12,OPEN,C(8,1.35,7.9,(0,0,1.52),46),'hips','',.10,3,.62,2.0,3.2),                                      # 0 kirish
 S('gold',-60,C(-160,1.85,2.9,(-.1,0,2.0),40),C(-116,2.0,4.6,(0,0,1.85),42),'back','',L=.9),                      # 1 yelka ortidan
 S('blue',150,C(5,2.10,.36,(.246,-.515,2.12),62),C(-14,1.95,4.5,(0,-.1,1.98),50),'smirk','',.10,3,.74,L=.9,fs=3.2), # 2 ko'z ichidan
 S('gold',28,C(30,1.0,7.6,(0,0,1.35),44),C(-22,1.15,7.0,(0,0,1.45),44),'hips2','',L=.9),                         # 3 to'liq bo'y
 S('dusk',10,C(-4,1.9,17,(0,0,1.6),50),C(14,1.75,9.0,(0,0,1.6),50),'stare','',.12,5,.5,L=.8),                    # 4 uchib kelish (alohida egri)
 S('blue',-35,C(-20,.10,3.3,(0,0,1.75),27,16),C(16,.14,3.9,(0,0,1.62),27,8),'cross','gc',L=.9,fs=5.),            # 5 oyoq tomondan
 S('gold',22,C(-3,1.45,6.2,(0,0,1.62),46),C(3,1.45,5.9,(0,0,1.62),46),'p1','',.5,3,L=.45),                       # 6-9 bir joy, to'rt poza
 S('gold',22,C(-3,1.45,6.2,(0,0,1.62),46),C(3,1.45,5.9,(0,0,1.62),46),'p2','g',.5,3,L=.45),
 S('gold',22,C(-3,1.45,6.2,(0,0,1.62),46),C(3,1.45,5.9,(0,0,1.62),46),'p3','gc',.5,3,L=.45),
 S('gold',22,C(-3,1.45,6.2,(0,0,1.62),46),C(3,1.45,5.9,(0,0,1.62),46),'p4','gc',.5,3,L=.45),
 S('dusk',4,C(-48,.9,11.5,(0,0,1.75),44),C(34,1.0,10.0,(0,0,1.75),44),'hips','',L=.9,fs=4.),                     # 10 quyosh botishi
 S('blue',60,C(62,1.7,6.4,(0,0,1.6),48),C(12,1.5,5.4,(0,0,1.62),48),'cross','c',L=.9),                           # 11 qo'l qovushtirgan
 S('gold',160,C(-96,2.05,4.6,(0,-.1,2.05),62),C(-58,2.1,3.7,(0,-.2,2.05),62),'turn','',L=1.0,fs=3.2),            # 12 yon yuz
 S('dusk',178,C(150,1.1,7.2,(0,.2,1.45),42),C(222,1.3,6.4,(0,.2,1.5),42),'lookout','',L=.9),                     # 13 orqadan
 S('blue',-30,C(28,2.15,3.5,(0,-.4,2.05),60,-20),C(-10,2.05,3.1,(0,-.4,2.05),60,-9),'cool','gc',L=.9,fs=3.6),    # 14 ko'zoynak yaqin
 S('gold',120,C(-20,7.4,2.9,(0,-.1,1.7),36,-12),C(18,6.0,2.5,(0,-.15,1.9),36,6),'lookup','',L=.9,fs=4.),         # 15 kalla tepasidan
 S('dusk',14,C(26,2.4,24,(0,0,.6),40),C(-16,1.6,18,(0,0,1.0),40),'hips','',L=.9,fs=8.),                          # 16 keng manzara
 S('gold',-28,C(16,.34,2.6,(0,-.05,.30),42),C(-8,1.5,5.0,(0,0,1.72),42),'fists','gc',.13,3,.80,L=.9,fs=3.6),      # 17 panjadan tepaga
 S('blue',24,C(-70,1.5,6.0,(0,0,1.7),50),C(8,1.95,3.7,(0,-.2,1.98),50),'smile','gc',L=1.,fs=3.2),                # 18 yuzga aylanib
 S('gold',12,C(20,1.3,9.5,(0,0,1.5),46),OPEN,'hips','',.10,3,.38,L=.5,fs=3.2),                                   # 19 boshiga qaytish
]
def tau(f,k):
    a,b=CUT[k],CUT[k+1];x=(f-a)/(b-a);bb,kk,c=SH[k]['sp'];s=float(np.clip(ramp_(np.clip(x,0,1),max(bb,.22),3,c),0,1));s+= (min(x,0)+max(x-1,0))*1.5;return s*SH[k]['L']
def camkey(f,k):
    a,b=CUT[k],CUT[k+1];x=(f-a)/(b-a);q=SH[k];bb,kk,c=q['sp'];s=float(ramp_(np.clip(x,0,1),bb,kk,c));e=(bb+(1-bb)*kk);s+=(min(x,0)+max(x-1,0))*e*.6;A,B=q['a'].copy(),q['b'].copy();v=A+(B-A)*s
    for i in(2,): v[i]=A[i]*(B[i]/A[i])**s
    if k==4:    # out in the wide, dive into the face, hang there, pull out
        d=float(np.interp(x,[-1,0,.12,.45,.55,.85,1,2],[0,0,.18,1,1,.30,0,0]));d=d*d*(3-2*d);v=np.array([-10+20*s,1.9+.12*d,17*(4.1/17)**d,0,-.25*d,1.62+.43*d,50,0])
    return v
def cam(f,k):
    az,h,r,x,y,z,l,ro=camkey(f,k);a=np.radians(az);t=V3(x,y,z);return V3(x+np.sin(a)*r,y-np.cos(a)*r,h),t,l,ro
WIND={k:((np.cos(k*1.7)*2.3+1.4,np.sin(k*2.1)*1.4,.15),.9,1.1) for k in range(NS)};WIND[11]=((-5.2,.8,.4),1.,1.3);WIND[13]=((3.4,1.6,.3),1.,1.2);WIND[0]=((2.6,.8,.1),.9,1.1);WIND[19]=WIND[0];WIND[1]=((-.6,3.6,.3),.9,1.1);WIND[17]=((-3.8,.6,.3),1.,1.2)
SIG={4:(.12,.42,-5,5),6:(.10,.45,-6,4),12:(.30,.55,-6,4),14:(.20,.55,-6,4)}      # shot: when the 'sigma' face comes, and the nod
def pose(t,k):
    n=SH[k]['pose'];L=SH[k]['L'];u=t/L;P=base(t+k*1.7);feet(P);cm=cam(CUT[k]+(CUT[k+1]-CUT[k])*np.clip(u,0,1),k)[0];P.gaze=V3(0,-8,2.2);bl=()
    if n=='hips': hips_hands(P);face(P);P.rot('head','z',float(key(u,[(0,-8),(1,6)])))
    elif n=='hips2': hips_hands(P);face(P,.40,.4,.4,.06);P.rot('head','z',float(key(u,[(.1,18),(.7,-10)])));P.rot('head','x',float(key(u,[(.1,5),(.7,-3)])));P.gaze=cm
    elif n=='back': fists(P);face(P,.2,.1,.5,.02);P.rot('head','z',float(key(u,[(0,-6),(.75,-52)])));P.rot('chest','z',float(key(u,[(0,0),(.8,-14)])));P.gaze=cm;bl=(.12,);[P.rot(f'tail{i}','z',-9) for i in range(1,8)]
    elif n=='smirk': relaxed(P,t);face(P,.40,.2,.35,.05,.28,.2);P.rot('head','y',float(key(u,[(.3,0),(.9,7)])));P.rot('head','z',-6);P.gaze=cm
    elif n=='stare': fists(P);face(P,.05,.0,.85,.0,.27,.22);P.k['frown.L']=P.k['frown.R']=.25;P.rot('head','x',7);P.gaze=cm
    elif n=='cross': crossed(P);face(P,.35,.45,.4,.03);P.rot('head','y',float(key(u,[(0,-6),(1,6)])));P.rot('head','x',float(key(u,[(0,4),(.8,-5)])));P.gaze=cm
    elif n=='p1': hips_hands(P);face(P,.45,.35,.4,.05);P.gaze=cm
    elif n=='p2': crossed(P);face(P,.3,.4,.4,.03);P.rot('head','y',7);P.rot('hips','z',-10);P.gaze=cm
    elif n=='p3': arms(P,(22,-6,24,0),(30,70,86,0));fingers(P,'L',62,0,50);fingers(P,'R',(8,70,74),6,55);face(P,.6,.4,.2,.14);P.rot('head','z',-38);P.rot('head','x',-3);P.rot('hips','z',30);P.rot('chest','z',14);P.gaze=cm
    elif n=='p4': wide(P);face(P,.95,.1,.0,.55);P.rot('head','x',-15);P.rot('chest','x',-6);P.gaze=cm
    elif n=='turn': fists(P);face(P,.25,.10,.45,.03);P.rot('head','z',float(key(u,[(.12,4),(.70,-58)])));P.rot('head','x',float(key(u,[(.1,-4),(.4,3),(.8,-1)])));P.gaze=V3(0,-8,2.2)*(1-float(ez((u-.05)/.4)))+cm*float(ez((u-.05)/.4))
    elif n=='lookout': hips_hands(P);face(P);tailp(P,t,9,16,1.3);P.rot('head','z',float(key(u,[(0,-14),(1,16)])))
    elif n=='cool': fists(P);face(P,.5,.55,.25,.08);P.rot('head','x',float(key(u,[(0,9),(.6,-3)])));P.rot('head','y',float(key(u,[(0,-7),(.8,5)])));P.k['brow_up.L']=.8*float(ez((u-.3)/.3));P.gaze=cm
    elif n=='lookup': fists(P);face(P,.5,.3,.35,.10,.10,.10);P.rot('neck','x',-10);P.rot('head','x',float(key(u,[(0,-10),(.6,-26)])));P.gaze=cm
    elif n=='fists': fists(P);face(P,.45,.2,.4,.06);P.rot('chest','x',float(key(u,[(0,8),(.7,-4)])));P.rot('head','x',float(key(u,[(0,12),(.7,-4)])));P.gaze=cm
    elif n=='smile': crossed(P);face(P,.95,.15,.0,.34,.2,.35);P.rot('head','z',float(key(u,[(0,-34),(.7,4)])));P.rot('head','y',float(key(u,[(.4,0),(1,-6)])));P.gaze=cm
    if k in SIG: a0,a1,n0,n1=SIG[k];sigma(P,float(ez((u-a0)/(a1-a0))),float(key(u,[(a0,0),((a0+a1)/2,n0),(a1+.25,n1)])))
    eyes(P,t,bl);return P
