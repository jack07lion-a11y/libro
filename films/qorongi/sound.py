"""6 s harakat sinovining tovushi: python3 sound.py <tovushlar papkasi> <chiqish.wav>"""
import numpy as np, subprocess, sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=48000; N=6*SR; D,OUT=sys.argv[1:3]; rng=np.random.default_rng(2); x=np.zeros((N,2))
def rd(n): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'{D}/{n}.wav','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def flt(a,k,f): return sosfilt(butter(2,f,k,fs=SR,output='sos'),a,axis=0)
def on(a): i=np.argmax(abs(a).max(1)>.12*abs(a).max()); return a[max(0,i-60):]
def put(a,t,g,pan=0,cut=None,rate=1.,fade=.05):
    a=a if a.ndim==2 else np.repeat(a[:,None],2,1)
    if rate!=1: q=np.arange(0,len(a)-1,rate); a=np.stack([np.interp(q,np.arange(len(a)),a[:,k]) for k in(0,1)],1)
    if cut: a=a[:int(cut*SR)]
    a=a/max(abs(a).max(),1e-6); f=min(len(a),int(fade*SR)); a[-f:]*=np.linspace(1,0,f)[:,None]; i=int(t*SR); a=a[:N-i]; x[i:i+len(a)]+=a*g*np.array([min(1,1-pan),min(1,1+pan)])
T=lambda d: np.arange(int(d*SR))/SR
def tone(f,d,k): t=T(d); return np.sin(2*np.pi*f*t)*np.exp(-t*k)+.25*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*k*2)
def air(d,lo,hi): t=T(d); return flt(rng.normal(size=len(t)),'band',[lo,hi])*np.sin(np.pi*t/d)**1.5
c=rd('crick')[:N]; c/=abs(c).max(); e=np.interp(np.arange(N)/SR,[0,1.9,2.3,6],[1,1,.12,.12]); x[:len(c)]+=c*.22*e[:len(c),None]   # ko'z ochilganda chirildoq jim bo'ladi
put(rd('owl'),.1,.07,-.5)
for t,p in((.35,72),(.62,76),(.89,79),(1.25,76)): put(tone(440*2**((p-69)/12),.7,5),t,.10,-.2)      # mitti xirgoyi
put(air(1.7,60,420),1.25,.30,.4); put(rd('squish'),1.98,.34,.4,cut=.6,rate=.55); put(on(rd('boom')),2.5,.55,.2,rate=.9)
put(flt(rd('growl'),'low',500),2.6,.30,.4,rate=.7); put(air(.16,900,5000),2.94,.22,-.2)            # nafasi qaytadi
h=rd('heart'); put(h,3.0,.55,-.1,cut=2.5)
for k in range(9): put(tone(196*2**(k/12),.13,18),3.32+k*.13,.07+.006*k)                            # ko'z sekin orqaga
put(rd('squish'),4.05,.22,.4,cut=.35,rate=.6)
t=T(.24); put(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.09,.14,.24],[260,120,150,430]))/SR)*np.interp(t,[0,.02,.1,.14,.2,.24],[0,1,.7,.25,.8,0]),4.72,.42,-.1)
put(tone(1318,.4,9),5.06,.10); put(air(.18,500,4000),5.5,.3,.3)
x[int(5.62*SR):]*=.5; f=int(.12*SR); x[-f:]*=np.linspace(1,0,f)[:,None]
wavfile.write(OUT+'.raw.wav',SR,np.tanh(x).astype(np.float32)); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',OUT+'.raw.wav','-af','loudnorm=I=-17:TP=-1.5:LRA=14','-ar',str(SR),OUT],check=True)
