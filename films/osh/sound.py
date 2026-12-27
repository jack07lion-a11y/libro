"""Tovushlar: hammasi hodisa vaqtiga bog'langan (events.json). Ovoz: ElevenLabs."""
import numpy as np,json,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;F=1600;N=382;L=N*F;VO=json.load(open('events.json'));rg=np.random.default_rng(7);mix=np.zeros((L+SR*2,2));vb=np.zeros(L+SR*2)
def bp(x,a,b,o=2):return sosfilt(butter(o,[a/(SR/2),min(b/(SR/2),.99)],'band',output='sos'),x)
def t(d):return np.arange(int(d*SR))/SR
def put(x,fr,g=1.,pan=0.,bus=None):
    i=int(fr*F);n=min(len(x),len(mix)-i);mix[i:i+n,0]+=x[:n]*g*np.cos((pan+1)*np.pi/4);mix[i:i+n,1]+=x[:n]*g*np.sin((pan+1)*np.pi/4)
def load(n,rate=1.):
    p=f',asetrate=48000*{rate},aresample=48000,atempo={1/rate}' if rate!=1 else ''
    a=np.frombuffer(subprocess.run(f'ffmpeg -v error -i audio/{n}.mp3 -af "aresample=48000{p},highpass=f=90" -f f32le -ac 1 -',shell=True,capture_output=True).stdout,np.float32).astype(float)
    return a/np.abs(a).max()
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
# hovli havosi: chigirtka, olov chirsillashi, osh vaqirlashi
M=len(mix);X=np.arange(M)/SR
cr=np.sin(2*np.pi*4300*X)*(np.sin(2*np.pi*31*X)>.1)*(np.sin(2*np.pi*1.15*X)>.15);cr=bp(cr,3500,5200);mix[:,0]+=cr*.006;mix[:,1]+=cr*.011
r=np.cumsum(rg.normal(0,1,M));r=bp(r,50,400,1);r/=np.abs(r).max();mix+=(r*.03)[:,None]
fire=np.zeros(M)
for _ in range(230):
    k=int(rg.uniform(0,L-3000));z=t(.03);fire[k:k+len(z)]+=bp(rg.normal(0,1,len(z)),900,7000)*np.exp(-z*rg.uniform(120,320))*rg.uniform(.1,1)
bub=np.zeros(M)
for _ in range(150):
    k=int(rg.uniform(0,L-9000));z=t(.07);bub[k:k+len(z)]+=np.sin(2*np.pi*np.cumsum(rg.uniform(170,380)*(1+z*7))/SR)*np.sin(np.pi*z/.07)*rg.uniform(.2,1)
g=np.ones(M)
for a,b in((188,224),(314,382)):g[a*F:b*F]=.25
mix+=((fire*.07+bub*.030)*g)[:,None]
# dutor kuyi
mus=np.zeros(M);sc=[220,261.6,293.7,329.6,349.2,392,440]
def riff(a,b,pat,st,g):
    for i,fr in enumerate(np.arange(a,b,st)):
        for q in(pat[i%len(pat)],None if i%2 else -7):
            if q is not None:
                p=pluck(sc[q%7]*2**(q//7));k=int(fr*F);m=min(len(p),M-k);mus[k:k+m]+=p[:m]*g*(1 if q>=0 else .7)
riff(0,84,[0,3,4,3,2,3,1,2],5.2,.5);riff(84,119,[4,5,6,7,6,5,4,3],4.4,.5);riff(174,188,[0,1,2,3,4,5,6,7],1.9,.5);riff(189,224,[2,4,3,2,1,2,0,-1],5,.45);riff(226,274,[0,2,3,2],6,.36);riff(278,335,[3,4,5,4,3,2,1,2],5,.42);riff(356,378,[7,6,5,4,3,2,1,0],2.6,.5)
mus=bp(mus,150,5000);mix+=(mus*.16)[:,None]
x=t(.5);thump=np.sin(2*np.pi*58*x)*np.exp(-x*11)
S=[(whoosh(.2,400,1300),4.5,.3,.3),(clink(.6),1,.10,.1),(whoosh(.18,600,1500),18.5,.3,.3),(whoosh(.16,500,1200),41,.2,-.3),(whoosh(.18,600,1500),61.5,.24,-.3),
 (whoosh(.2,500,1600),90.5,.3,.3),(shaker(),96,.55,.25),(shaker(),104,.55,.25),(shaker(),112,.6,.25),(pop(),116,.5,.2),(whoosh(.35,900,350),117,.25,.2),(pour(.62),121,.42,.05),(thump,124,.6,0),(clink(1.2),129.5,.3,.2),(clink(.8),134,.16,.2),(meow(),125.5,.10,-.75),
 (thump,142,.5,0),(whoosh(.2,600,2000),142,.3,0),(clink(.5),160.5,.07,0),(clink(.5),167.5,.07,.2),(whoosh(.16,500,1500),172,.3,0)]
S+=[(scrape(),175+i*3.3,.26,(-1)**i*.35) for i in range(4)]
S+=[(whoosh(.18,500,1400),188.5,.28,-.3),(wood(),190,.12,.3),(wood()*.7,212,.12,-.2),(wood()*.7,220,.12,-.2),(whoosh(.18,500,1500),221.5,.28,.4),(whoosh(.14,700,1700),246,.24,.4),(whoosh(.2,900,400),271,.3,0),(whoosh(.2,400,1500),276.5,.36,0),(dong(),278.5,.34,0),(thump,278.5,.45,0),
 (whoosh(.16,500,1400),318,.24,.3),(clink(.5),314.5,.10,.1),(scrape()*.5,326,.10,.1),(scrape()*.5,331,.10,.1),(whoosh(.2,500,2200),341,.4,0),(dong(),342,.42,0),(thump,342,.6,0),(whoosh(.18,500,1500),350.5,.3,0),(clink(.7),353,.16,-.3)]
S+=[(gulp(),358+i*4.2,.55,-.05) for i in range(6)]
for y,fr,gn,pn in S:put(y,fr,gn,pn)
dry=np.zeros(M)
for n,a,b,fr,gn in VO:
    y=load(n)[int(a*F):int(b*F)].copy();y/=np.abs(y).max();k=400;y[:k]*=np.linspace(0,1,k);y[-k*3:]*=np.linspace(1,0,k*3);i=int(fr*F);dry[i:i+len(y)]+=y*gn
env=np.convolve(np.abs(dry),np.ones(4800)/4800,'same');mix*=(1-.5*np.clip(env*9,0,1))[:,None]
ir=rg.normal(0,1,int(.28*SR))*np.exp(-t(.28)*20);ir=bp(ir,300,5000);ir/=np.sqrt((ir**2).sum());wet=fftconvolve(dry,ir)[:len(dry)]
mix+=(dry+wet*.10)[:,None];mix=mix[:L];mix[-6000:]*=np.linspace(1,0,6000)[:,None]
mix=np.tanh(mix*1.15)/1.05;wavfile.write('audio/mix_raw.wav',SR,(mix*32000/max(1,np.abs(mix).max())).astype(np.int16))
subprocess.run('ffmpeg -v error -y -i audio/mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.72:level=0:attack=2:release=60 -ar 48000 audio/mix.wav && rm audio/mix_raw.wav',shell=True)
