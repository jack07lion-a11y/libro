"""Ovozlarni joylash + shamol, qadam, qum, mato tovushlari (hammasi koddan). python3 sound.py out.wav"""
import numpy as np,subprocess,sys
from scipy.signal import butter,sosfiltfilt
from dialog import LINES,SRC,END
SR=48000;N=int(END*SR);rng=np.random.default_rng(7);P=.93
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def bp(x,a,b): return sosfiltfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
RAW={'b':load('audio/boy.mp3'),'a':load('audio/ant.mp3')}
vo=np.zeros((N,2));act=np.zeros(N)
SHOT=lambda t: .72 if 13.4<=t<17.97 else .62 if t>19.9 else 1.   # uzoq planda sal pastroq
for w,i,j,t in LINES:
    x=RAW[w];s=SRC[w];nx=s[j+1][1]-.03 if j+1<len(s) else len(x)/SR;pv=s[i-1][2]+.02 if i else 0
    a=max(pv,s[i][1]-.07);b=min(nx,s[j][2]+.14);y=x[int(a*SR):int(b*SR)].copy();n=len(y);f=int(.012*SR);y[:f]*=np.linspace(0,1,f);y[-f*2:]*=np.linspace(1,0,2*f)
    e=np.abs(y)>.02;y*=.12/np.sqrt((y[e]**2).mean());y=np.tanh(y*1.4)/1.4
    k=int((t-(s[i][1]-a))*SR);pan=(-.22 if w=='b' else .1);y=y*SHOT(t)**.5
    vo[k:k+n,0]+=y*(1-pan);vo[k:k+n,1]+=y*(1+pan);act[k:k+n]=1;print(w,i,j,'%.2f-%.2f'%(k/SR,(k+n)/SR))
am=np.zeros((N,2));tt=np.arange(N)/SR
for ch in range(2):
    n=rng.standard_normal(N);g=.6+.25*np.sin(tt*.9+ch)+.15*np.sin(tt*2.3+ch*2)
    am[:,ch]+=bp(n,90,520)*g*.10+bp(rng.standard_normal(N),700,2200)*np.clip(np.sin(tt*.8+1.3+ch*.5),0,1)**2*.035
def put(y,t,g,pan=0):
    k=int(t*SR);n=min(len(y),N-k)
    if k>=0 and n>0: am[k:k+n,0]+=y[:n]*g*(1-pan);am[k:k+n,1]+=y[:n]*g*(1+pan)
def nrm(y): return y/np.abs(y).max()
def step(heavy=0):
    n=int(.17*SR);u=np.arange(n)/SR;y=bp(rng.standard_normal(n)*(.3+(rng.random(n)<.03)*3),500 if heavy else 1100,5200)*np.minimum(1,u/.008)*np.exp(-u/.035)
    return nrm(nrm(y)+np.sin(2*np.pi*(85 if heavy else 130)*u)*np.exp(-u/.03)*(.9 if heavy else .35))
def cloth(d=.28): n=int(d*SR);return nrm(bp(rng.standard_normal(n),900,5000)*np.sin(np.pi*np.linspace(0,1,n))**1.5)
def steps(a,b,per,g,heavy=0,pan=0):
    k=np.ceil(a/per)
    while k*per<b: put(step(heavy),k*per,g*rng.uniform(.8,1.1),pan);k+=1
steps(.02,1.2,P/3,.075,0,-.2);steps(.62,1.2,P/2.2,.13,1,-.5);steps(1.2,13.4,P/2,.085);steps(13.4,14.4,P/2.8,.05,0,.1);steps(13.4,14.8,P/2.4,.08,1,-.3);steps(16.75,17.97,P/2,.09);steps(19.9,22.3,P/2,.035)
for t in (10.75,11.62,14.2,14.62,16.72,17.25,20.72): put(cloth(),t,.05)
for t in (4.1,15.2,18.3,20.4):                              # uzoqdagi qush
    for k in range(3):
        n=int(.09*SR);u=np.arange(n)/SR;put(np.sin(2*np.pi*np.cumsum(np.linspace(3300,2500+300*k,n))/SR)*np.sin(np.pi*np.linspace(0,1,n))**2,t+k*.15,.018,.5)
d=np.convolve(act[::480],np.ones(12)/12,'same');duck=1-.5*np.interp(np.arange(N),np.arange(len(d))*480,d)
# asl videoning minus musiqasi (minus.py -> music.py), xuddi o'sha vaqtda; gap ostida 3 dB past
r=subprocess.run(['ffmpeg','-v','error','-i','audio/music.flac','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
mu=np.zeros((N,2));r=np.frombuffer(r,np.float32).reshape(-1,2)[:N];mu[:len(r)]=r;mu*=np.clip((22.33-tt)/.9,0,1)[:,None]
MG=1.45;db=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9);on=act>0
mu*=MG*(1-.3*np.interp(np.arange(N),np.arange(len(d))*480,d))[:,None]
print('gap ostida: ovoz %.1f dB, musiqa %.1f dB; gapsiz joyda musiqa %.1f dB'%(db(vo[on]),db(mu[on]),db(mu[~on])))
m=vo+mu+am*.45*duck[:,None];m*=np.clip((END-.1-tt)/.9,0,1)[:,None]**.7
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),sys.argv[1]],input=m.astype(np.float32).tobytes())
