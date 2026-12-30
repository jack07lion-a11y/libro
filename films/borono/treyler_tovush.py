"""Treyler tovushi: hammasi koddan (bepul). -> $OUT/mix.wav"""
import numpy as np,os
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
import treyler as T
SR=48000;g=np.random.default_rng(7);sec=[s['sec'] for s in T.SHOTS];st=np.r_[0,np.cumsum(sec)];N=int(st[-1]*SR);B=np.zeros((N,2));W=np.zeros((N,2));S={s['name']:st[i] for i,s in enumerate(T.SHOTS)}
t=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b,o=2):return sosfilt(butter(o,[a/(SR/2),min(b/(SR/2),.99)],'band',output='sos'),x)
no=lambda d:g.normal(0,1,int(d*SR))
def put(x,at,v=1.,pan=0.,wet=.2):
    i=int(at*SR);n=min(len(x),N-i)
    if n<=0:return
    for c,p in((0,np.cos((pan+1)*np.pi/4)),(1,np.sin((pan+1)*np.pi/4))):B[i:i+n,c]+=x[:n]*v*p;W[i:i+n,c]+=x[:n]*v*p*wet
def env(d,a,r):x=t(d);return np.minimum(1,x/a)*np.minimum(1,(d-x)/r)
def heart():x=t(.5);b=lambda o,v:v*np.sin(2*np.pi*(52*(x-o)+7*np.exp(-(x-o)*30)*-1))*np.exp(-(x-o)*16)*(x>o);return b(0,1)+b(.19,.7)
def boom(f=42,d=2.6):x=t(d);p=2*np.pi*np.cumsum(f+70*np.exp(-x*22))/SR;return np.tanh(2.2*np.sin(p)*np.exp(-x*2.1))+bp(no(d),60,900)*np.exp(-x*9)*1.6
def drum(f=60):x=t(1.2);p=2*np.pi*np.cumsum(f+50*np.exp(-x*30))/SR;return np.sin(p)*np.exp(-x*5)+bp(no(1.2),150,1400)*np.exp(-x*40)*.8
def bell(f=220,d=4):x=t(d);return sum(a*np.sin(2*np.pi*f*k*x)*np.exp(-x*q) for k,a,q in((.5,.5,.8),(1,.8,1.),(1.19,.5,1.4),(1.56,.35,1.9),(2,.4,2.2),(2.66,.2,3.2),(3.76,.14,4.5)))*.5
def creak(d):   # ip va yog'och g'ichiri: mayda uzilib-sirpanishlar
    y=np.zeros(int(d*SR)+4000);p=0.
    while p<d-.02:k=int(p*SR);z=t(.03);f=g.uniform(500,900);y[k:k+len(z)]+=np.sin(2*np.pi*f*z)*np.exp(-z*190)*g.uniform(.4,1)*(.4+p/d);p+=g.uniform(.012,.05)*(1.4-p/d)
    return bp(y[:int(d*SR)],250,3000)
def wind(d,a=250,b=900,v=.35):x=t(d);n=bp(no(d),a,b,1);return n*(.55+.45*np.sin(2*np.pi*v*x+g.uniform(0,6)))*env(d,min(.6,d/3),min(.6,d/3))
def rumble(d,up=1):x=t(d);k=(x/d)**2 if up else 1;return (bp(np.cumsum(no(d))*.02,28,110)*2+.5*np.sin(2*np.pi*37*x))*k
def whoosh(d,a,b):x=t(d);n=no(d);k=x/d;return (bp(n,a,a*2.2)*(1-k)+bp(n,b,b*2.2)*k)*np.sin(np.pi*k)**2
def horn(f,d):x=t(d);p=2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*4.5*x)))/SR;y=sum(np.sin(h*p+h)/h**1.05*(1 if h<4 else .5) for h in range(1,12));return bp(y,40,900)*env(d,.35,.8)
def waves(d):x=t(d);return bp(no(d),250,2600,1)*(.35+.65*np.sin(np.pi*x/2.6)**2)*env(d,.4,.4)
def chirp():x=t(.14);return np.sin(2*np.pi*np.cumsum(3000+g.uniform(-300,500)+900*np.sin(x*70))/SR)*np.sin(np.pi*x/.14)**2
def crick(d):x=t(d);return bp(np.sin(2*np.pi*4300*x)*(np.sin(2*np.pi*31*x)>.1)*(np.sin(2*np.pi*1.15*x)>.1),3500,5200)*env(d,.4,.03)
def breath(d,inn=True):x=t(d);return bp(no(d),*((900,3200) if inn else (400,1800)),1)*np.sin(np.pi*x/d)**(1.2)
def clang(f=1):x=t(1.4);return sum(a*np.sin(2*np.pi*q*f*x)*np.exp(-x*r) for q,a,r in((410,.8,6),(1130,.7,8),(1870,.6,10),(2960,.4,14),(4300,.3,20)))+bp(no(1.4),1500,8000)*np.exp(-x*60)*1.6
def twang():x=t(.9);return np.sin(2*np.pi*np.cumsum(150+60*np.exp(-x*20))/SR)*np.exp(-x*9)+bp(no(.9),600,4000)*np.exp(-x*70)*1.5
def growl(d):x=t(d);p=2*np.pi*np.cumsum(46+10*np.sin(2*np.pi*.7*x))/SR;return bp(np.tanh(3*np.sin(p)*(1+.7*np.sin(2*np.pi*23*x))+no(d)*.4),60,700)*np.sin(np.pi*x/d)**1.2
z=S["Ko'z"];[put(heart(),z+a,.75) for a in(.5,1.55,2.55)];put(breath(1.1),z+1.7,.10);put(rumble(3.4),z,.35)
z=S['Ip'];put(creak(1.8),z,.55);put(rumble(1.8),z,.8);put(heart(),z+.3,.7);put(heart(),z+1.1,.8)
z=S["Ota va o'g'il"];put(wind(5.2,300,1400),z,.05);[put(chirp(),z+g.uniform(.3,8.8),g.uniform(.02,.06),g.uniform(-.8,.8),.4) for _ in range(22)];put(bell(262,4),z+.6,.13,.3,.8);put(bell(262,4),z+3.,.10,.3,.8)
z=S['Birinchi saboq'];put(wind(4.2,300,1400),z,.05);put(creak(1.9),z+1.9,.22,.1);put(breath(1.),z+2.6,.08,.1)
z=S["O'q uchdi"];put(twang(),z-.03,.6);put(whoosh(.9,700,3000),z,.6)
z=S['Tushgan yulduz'];put(crick(7.1),z+.1,.020,.4);put(waves(5.4),z,.03);put(rumble(8.2),z+.3,.7);put(whoosh(4.5,200,900),z+1,.10,-.3)
z=S['Oyoq'];put(np.r_[0:1]*0,z);put(boom(),z+.75,1.,0,.5);put(boom(30,3),z+.75,.6,0,.3)
z=S["Bo'sh chodirlar"];put(wind(4.6,220,700,.3),z,.20,-.3);put(wind(4.6,900,1500,.5),z,.045,.5);put(creak(.8),z+2.2,.06,-.6)
z=S["Uch ko'z"];put(growl(2.6),z,.20);[put(drum(),z+a,.6+i*.2,0,.5) for i,a in enumerate((.37,.97,1.67))]
z=S['Millionlar'];put(rumble(4.8),z,.6);put(horn(55,4.4),z+.3,.16,0,.5);[put(drum(52),z+a,.8,0,.5) for a in(.1,1.2,2.2)];[(put(drum(46),z+a,1.,0,.6),[put(drum(80),z+a+g.uniform(0,.05),.12,g.uniform(-1,1),.5) for _ in range(10)]) for a in(3.,3.6,4.2)]
z=S["Bolg'a"];put(clang(),z,.55,0,.5);put(drum(),z,.9);z=S['Yelkan'];put(whoosh(.3,300,900),z-.12,.5);put(drum(48),z,1.,0,.5);put(bp(no(.4),200,1500)*np.exp(-t(.4)*14),z,.8);z=S['Tumshuq'];put(bp(no(1.),300,5000)*np.exp(-t(1.)*3.2),z,.40);put(drum(44),z,1.,0,.5)
z=S['Tetis ustida'];put(waves(4.2),z,.08);put(horn(65.4,3.2),z+.5,.13,-.5,.8);put(horn(49,3.2),z+.6,.12,-.4,.8)
z=S["Bola ko'rmayapti"];put(waves(6.6),z,.13);u=0
for i,(f,d) in enumerate(((392,.45),(440,.45),(494,.6),(440,.4),(392,.8),(330,.7))):x=t(d);p=2*np.pi*np.cumsum(f*(1+.008*np.sin(2*np.pi*5.5*x)))/SR;put(bp(np.sin(p)+.35*np.sin(2*p)+.12*np.sin(3*p),250,1500)*env(d,.08,.15),z+.8+u,.07,-.4,.4);u+=d
put(rumble(3.5),z+2.4,.45)
z=S['Olma'];put(whoosh(.6,120,300),z+.6,.35);put(boom(),z+1.15,1.,0,.5);put(boom(30,3),z+1.15,.6)
z=S["Otaning ko'zi"];x=t(3.2);put(np.sin(2*np.pi*3150*x)*np.exp(-x*1.1),z,.03);put(bp(no(3.2),80,400)*env(3.2,.3,.5),z,.09);[put(heart(),z+a,.8) for a in(.35,1.2,2.2)];put(breath(.8,False),z+1.4,.12)
z=S["Mash'allar"]
for i in range(5):put(bell(131*(1,1.125,1.25,1.5,2)[i],4),z+.3+i*.5,.20+.05*i,-.7+i*.35,.7);put(whoosh(.4,200,700),z+.25+i*.5,.35,-.7+i*.35);put(drum(56),z+.3+i*.5,.45+.1*i,0,.4)
z=S['Oxirgi saf'];put(wind(4.6,250,900,.3),z,.14);[put(bp(no(.12),200,900)*np.exp(-t(.12)*30),z+a,.25,g.uniform(-.7,.7)) for a in(.7,1.1,1.9,2.3,2.6,3.5)];put(horn(43.6,4),z+.4,.17,0,.6);put(rumble(4.6),z,.4)
z=S['Kamon tortiladi'];put(creak(2.9),z+.1,.55);put(rumble(3.),z,.6);[put(heart(),z+a,.7) for a in(.6,1.5,2.3)]
z=S["Yana o'sha ko'z"];[put(heart(),z+a,.95) for a in(.25,1.15,2.05)];put(breath(.8),z+.5,.12)
z=S["O'q bizga"];put(twang(),z-.02,1.);put(whoosh(.6,500,4000),z,1.)
z=S['BORONO'];put(boom(38,3.4),z+.9,1.,0,.7);put(bell(131,3.4),z+1.,.28,0,.9);put(horn(65.4,2.8),z+1.,.10,0,.8)
ir=np.stack([bp(no(2.4)*np.exp(-t(2.4)*2.4),120,4500) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));M=B+np.stack([fftconvolve(W[:,c],ir[:,c])[:N] for c in(0,1)],1)*1.1
def mute(a,b):i,j=int(a*SR),int(b*SR);r=int(.02*SR);M[i:i+r]*=np.linspace(1,0,r)[:,None];M[i+r:j]=0   # rejissyor sukuti
mute(S['Ip']+1.86,S["Ota va o'g'il"]);mute(S['Oyoq'],S['Oyoq']+.74);mute(S['Olma']+.98,S['Olma']+1.14);mute(S['BORONO'],S['BORONO']+.89)
M=np.tanh(M*.85);M[-SR//2:]*=np.linspace(1,0,SR//2)[:,None];wavfile.write(T.TMP+'/raw.wav',SR,(M/np.abs(M).max()*30000).astype(np.int16));print(np.isfinite(M).all(),N/SR)
