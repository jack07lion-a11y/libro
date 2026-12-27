"""Tovushlar kutubxonasi (hammasi koddan) + miks. Har funksiya to'lqin qaytaradi, Mix.put uni kadrga qo'yadi."""
import numpy as np,subprocess,os
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;FPS=30;F=SR//FPS;rg=np.random.default_rng(7)
def bp(x,a,b,o=2):return sosfilt(butter(o,[a/(SR/2),min(b/(SR/2),.99)],'band',output='sos'),x)
def t(d):return np.arange(int(d*SR))/SR
def boing(v):
    x=t(.38);f=95+150*np.exp(-x*34)+38*v;p=2*np.pi*np.cumsum(f)/SR
    b=np.sin(p)*np.exp(-x*15)+.35*np.sin(2.7*p+.4)*np.exp(-x*24);r=np.sin(2*np.pi*np.cumsum(420+240*(1-np.exp(-x*20)))/SR)*np.exp(-x*22)*.16
    return b+r+bp(rg.normal(0,1,len(x)),700,3200)*np.exp(-x*140)*.5
def clink(a):
    x=t(.32);y=sum(g*np.sin(2*np.pi*f*x+i)*np.exp(-x*d) for i,(f,g,d) in enumerate(((1190,.8,26),(2070,.6,34),(3320,.5,44),(4710,.3,60),(610,.5,40))));return (y+bp(rg.normal(0,1,len(x)),500,2500)*np.exp(-x*170)*.9)*a
def wood():
    x=t(.3);return np.sin(2*np.pi*165*x)*np.exp(-x*26)+.6*np.sin(2*np.pi*392*x)*np.exp(-x*38)+bp(rg.normal(0,1,len(x)),300,1800)*np.exp(-x*90)*1.2
def whoosh(d,a,b):
    x=t(d);n=rg.normal(0,1,len(x));e=np.sin(np.pi*x/d)**2;k=x/d;return (bp(n,a,a*2.2)*(1-k)+bp(n,b,b*2.2)*k)*e
def crash():
    x=t(1.5);y=bp(rg.normal(0,1,len(x)),900,9000)*np.exp(-x*17)*1.7+bp(rg.normal(0,1,len(x)),90,400)*np.exp(-x*20)*2
    for i in range(46):
        o=0 if i<12 else rg.exponential(.17);k=int(o*SR);z=t(.35);f=rg.uniform(1500,7600);g=rg.uniform(.1,.42)*np.exp(-o*2.4)
        s=(np.sin(2*np.pi*f*z)+.5*np.sin(2*np.pi*f*1.52*z))*np.exp(-z*rg.uniform(16,46))*g
        if k<len(y):m=min(len(s),len(y)-k);y[k:k+m]+=s[:m]
    return y
def pluck(f,d=.7):   # dutor (Karplus-Strong)
    n=int(SR/f);b=rg.uniform(-1,1,n);b=np.convolve(b,np.ones(5)/5,'same');y=np.empty(int(d*SR));y[:n]=b
    for i in range(n,len(y),n-1):
        m=min(n-1,len(y)-i);s=y[i-n:i-n+m+1];y[i:i+m]=.4965*(s[:m]+s[1:m+1])
    return y*np.exp(-t(d)[:len(y)]*2.2)
def shaker():
    x=t(.13);n=bp(rg.normal(0,1,len(x)),3200,11000);return n*(np.exp(-((x-.03)/.012)**2)+.7*np.exp(-((x-.085)/.016)**2))
def pour(d):
    x=t(d);n=bp(rg.normal(0,1,len(x)),1500,9000)+.5*bp(rg.normal(0,1,len(x)),250,900);return n*np.minimum(1,x/.05)*np.minimum(1,(d-x)/.16)*(1+.25*np.sin(x*61))
def scrape():
    x=t(.2);y=bp(rg.normal(0,1,len(x)),900,4200)*np.sin(np.pi*x/.2)**1.5
    for f,g in((1430,.25),(2210,.18),(3350,.1)):y+=g*np.sin(2*np.pi*f*x)*np.exp(-x*20)
    return y
def pop():x=t(.09);return np.sin(2*np.pi*np.cumsum(380+1500*x/.09)/SR)*np.sin(np.pi*x/.09)
def gulp():x=t(.17);f=300-150*np.sin(np.pi*x/.17)+260*(x/.17)**3;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/.17)**1.3
def dong():x=t(.7);return sum(g*np.sin(2*np.pi*f*x)*np.exp(-x*d) for f,g,d in((196,.9,8),(523,.5,11),(988,.35,15),(1660,.2,22)))
def meow(d=.42):
    x=t(d);k=x/d;f=560+330*np.sin(np.pi*k)**.8-90*k;p=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*7*x)))/SR;y=sum(np.sin(h*p)/h**1.1 for h in range(1,9));return (bp(y,700,1500)*(1-k)+bp(y,1200,2800)*k+.25*y)*np.sin(np.pi*k)**.6

def thump():x=t(.5);return np.sin(2*np.pi*58*x)*np.exp(-x*11)
def step():x=t(.12);return np.sin(2*np.pi*95*x)*np.exp(-x*45)+bp(rg.normal(0,1,len(x)),300,1500)*np.exp(-x*90)*.5
def ding():x=t(.9);return sum(g*np.sin(2*np.pi*f*x)*np.exp(-x*d) for f,g,d in((1568,.7,6),(3136,.3,9),(4704,.15,14)))
def slide(up=True,d=.35):x=t(d);k=x/d if up else 1-x/d;return np.sin(2*np.pi*np.cumsum(350+900*k**1.3)/SR)*np.sin(np.pi*x/d)**.5
class Mix:
    """m=Mix(N); m.put(boing(1),kadr,kuch,pan); m.amb('night'); m.riff(...); m.voice(mp3,cut0,cut1,kadr,kuch); m.finish('audio/mix.wav')"""
    def __init__(s,N):s.L=N*F;s.M=s.L+SR*2;s.b=np.zeros((s.M,2));s.mus=np.zeros(s.M);s.dry=np.zeros(s.M);s.X=np.arange(s.M)/SR
    def put(s,x,fr,g=1.,pan=0.):
        i=max(0,int(fr*F));n=min(len(x),s.M-i)
        if n>0:s.b[i:i+n,0]+=x[:n]*g*np.cos((pan+1)*np.pi/4);s.b[i:i+n,1]+=x[:n]*g*np.sin((pan+1)*np.pi/4)
    def amb(s,kind,g=1.):
        """room | night (chigirtka) | street | wind | fire | birds"""
        r=np.cumsum(rg.normal(0,1,s.M));r=bp(r,50,dict(street=900,wind=700).get(kind,400),1);r/=np.abs(r).max();k=dict(street=.06,wind=.09).get(kind,.03)
        if kind=='wind':r=r*(.6+.4*np.sin(2*np.pi*.23*s.X))
        s.b+=(r*k*g)[:,None]
        if kind=='night':c=np.sin(2*np.pi*4300*s.X)*(np.sin(2*np.pi*31*s.X)>.1)*(np.sin(2*np.pi*1.15*s.X)>.15);c=bp(c,3500,5200);s.b[:,0]+=c*.006*g;s.b[:,1]+=c*.011*g
        if kind=='birds' or kind=='street':
            for _ in range(int(s.L/SR*1.6)):
                f0=rg.uniform(0,s.L/F);x=t(.13);s.put(np.sin(2*np.pi*np.cumsum(3100+900*np.sin(x*70)+rg.uniform(-300,300))/SR)*np.sin(np.pi*x/.13)**2,f0,.012*g,rg.uniform(-.8,.8))
        if kind=='fire':
            for _ in range(int(s.L/SR*18)):z=t(.03);s.put(bp(rg.normal(0,1,len(z)),900,7000)*np.exp(-z*rg.uniform(120,320))*rg.uniform(.1,1),rg.uniform(0,s.L/F),.07*g)
    def riff(s,a,b,pat,st,g=.5,scale=(220,261.6,293.7,329.6,349.2,392,440)):
        """torli kuy: a..b kadr, st kadrda bir nota; kulgi oldidan TO'XTAT, jimlik kulgini kuchaytiradi"""
        for i,fr in enumerate(np.arange(a,b,st)):
            for q in(pat[i%len(pat)],None if i%2 else -7):
                if q is not None:
                    p=pluck(scale[q%7]*2**(q//7));k=int(fr*F);m=min(len(p),s.M-k);s.mus[k:k+m]+=p[:m]*g*(1 if q>=0 else .7)
    def voice(s,mp3,c0,c1,fr,g=.8,rate=1.):
        """c0..c1 soniya: mp3 dan kesib olinadi; rate>1 baland ovoz (bola)"""
        fl=f',asetrate=48000*{rate},aresample=48000,atempo={1/rate}' if rate!=1 else ''
        y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mp3,'-af','aresample=48000'+fl+',highpass=f=90','-f','f32le','-ac','1','-'],capture_output=True).stdout,np.float32).astype(float)[int(c0*SR):int(c1*SR)].copy()
        y/=np.abs(y).max();k=400;y[:k]*=np.linspace(0,1,k);y[-3*k:]*=np.linspace(1,0,3*k);i=int(fr*F);n=min(len(y),s.M-i);s.dry[i:i+n]+=y[:n]*g
    def finish(s,out):
        m=s.b+(bp(s.mus,150,5000)*.16)[:,None];env=np.convolve(np.abs(s.dry),np.ones(4800)/4800,'same');m*=(1-.5*np.clip(env*9,0,1))[:,None]
        ir=rg.normal(0,1,int(.28*SR))*np.exp(-t(.28)*20);ir=bp(ir,300,5000);ir/=np.sqrt((ir**2).sum());m+=(s.dry+fftconvolve(s.dry,ir)[:s.M]*.10)[:,None]
        m=m[:s.L];m[-6000:]*=np.linspace(1,0,6000)[:,None];m=np.tanh(m*1.15)/1.05;os.makedirs(os.path.dirname(out) or '.',exist_ok=True);wavfile.write(out+'.raw.wav',SR,(m*32000/max(1,np.abs(m).max())).astype(np.int16))
        subprocess.run(['ffmpeg','-v','error','-y','-i',out+'.raw.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.72:level=0:attack=2:release=60','-ar','48000',out],check=True);os.remove(out+'.raw.wav')
