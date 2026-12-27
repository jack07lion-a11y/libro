"""Tovushlar: hammasi hodisa vaqtiga bog'langan (events.json). Ovoz: ElevenLabs."""
import numpy as np,json,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;F=1600;N=374;L=N*F;E=json.load(open('events.json'));rg=np.random.default_rng(7);mix=np.zeros((L+SR*2,2));vb=np.zeros(L+SR*2)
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
# xona havosi
r=np.cumsum(rg.normal(0,1,len(mix)));r=bp(r,60,500,1);r/=np.abs(r).max();mix+=(r*.02)[:,None]
for f0 in(22,29,61,70,118,126,301,352):   # derazadan qush
    x=t(.13);put(np.sin(2*np.pi*np.cumsum(3100+900*np.sin(x*70)+rg.uniform(-300,300))/SR)*np.sin(np.pi*x/.13)**2,f0,.012,-.7)
# dutor: bola aybsiz yurgan joyda yengil, vaza sinishidan oldin to'xtaydi
mus=np.zeros(len(mix));sc=[220,261.6,293.7,329.6,349.2,392,440]
def riff(a,b,pat,st,g):
    for i,fr in enumerate(np.arange(a,b,st)):
        for q in(pat[i%len(pat)],None if i%2 else -7):
            if q is not None:
                p=pluck(sc[q%7]*2**(q//7));k=int(fr*F);m=min(len(p),len(mus)-k);mus[k:k+m]+=p[:m]*g*(1 if q>=0 else .7)
riff(28,104,[0,3,4,3,2,3,1,2],4.5,.5);riff(114,158,[4,5,6,5,4,3,2,1],3,.42);riff(238,254,[0,2,3,4],4,.45);riff(358,372,[4,2,0,0],3.5,.5)
mus=bp(mus,150,5000);mix+=(mus*.15)[:,None]
for e in E['ev']:
    p=(e[3]-540)/700
    if e[1]=='bounce' and e[0]<240:put(boing(e[2]),e[0]-.3,.34*e[2]**.8,p)
    if e[1]=='hit':put(wood(),e[0]-.3,.42,p)
for a,v in E['rock']:put(clink(1),a-.2,.17*v**.6,.4)
for fr,d,a,b,g in((4.5,.2,300,900,.25),(26,.26,900,350,.4),(27.6,.16,700,1700,.35),(37,.14,600,1500,.22),(44,.15,700,1500,.28),(94,.17,500,1200,.25),(159.5,.18,600,1500,.25),(169,.2,500,1300,.25),(221,.14,500,900,.12),(246,.22,300,700,.15),(253,.3,1100,350,.4),(316,.13,700,1400,.18)):put(whoosh(d,a,b),fr,g)
put(crash(),261.6,.5,.6);x=t(.5);put(np.sin(2*np.pi*62*x)*np.exp(-x*12),261.6,.45)
z=t(.9);put(sum(np.sin(2*np.pi*f*z)*np.exp(-z*9) for f in(2600,3900))*.5*(1+np.sin(2*np.pi*11*z))/2,272,.05,.6)   # bitta parcha aylanib to'xtaydi
V=E['vo'];d1=load('dada1');u=load('uff')[int(1.12*SR):int(2.05*SR)];u*=np.minimum(1,np.arange(len(u))/900);u/=np.abs(u).max()
vo=[(d1,V['dada1'],.80),(load('xop',1.13),V['xop'],.72),(u,213,.55),(load('vaza',1.13),V['vaza'],.74)]
dry=np.zeros(len(mix))
for a,fr,g in vo:i=int(fr*F);dry[i:i+len(a)]+=a*g
env=np.convolve(np.abs(dry),np.ones(4800)/4800,'same');mix*=(1-.55*np.clip(env*9,0,1))[:,None]
ir=rg.normal(0,1,int(.28*SR))*np.exp(-t(.28)*20);ir=bp(ir,300,5000);ir/=np.sqrt((ir**2).sum());wet=fftconvolve(dry,ir)[:len(dry)]
mix+=(dry+wet*.10)[:,None];mix=mix[:L];mix[-2400:]*=np.linspace(1,0,2400)[:,None]
mix=np.tanh(mix*1.15)/1.05;wavfile.write('audio/mix_raw.wav',SR,(mix*32000/max(1,np.abs(mix).max())).astype(np.int16))
subprocess.run('ffmpeg -v error -y -i audio/mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.72:level=0:attack=2:release=60 -ar 48000 audio/mix.wav && rm audio/mix_raw.wav',shell=True)
