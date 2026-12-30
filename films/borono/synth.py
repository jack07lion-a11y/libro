"""Koddan yasaladigan tovushlar (bepul): zarba, yurak, gumbur, shamol."""
import numpy as np
from scipy.signal import butter,sosfilt
SR=48000;g=np.random.default_rng(7)
t=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b,o=2):return sosfilt(butter(o,[a/(SR/2),min(b/(SR/2),.99)],'band',output='sos'),x)
no=lambda d:g.normal(0,1,int(d*SR))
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
