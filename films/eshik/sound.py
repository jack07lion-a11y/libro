"""Musiqa: MIDI (FluidR3, erkin). Tovushlar: vidIQ tekin kutubxonasi + sintez. Hammasi film.py dagi vaqtlarga bog'langan."""
import numpy as np, subprocess, sys, os, struct
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; IN0,INS=22.4,5.4; END=33.9+INS; OUT=sys.argv[1]; SF=sys.argv[2]; N=int(SR*END); rng=np.random.default_rng(1)
import mido
TPS=960; ev=[]; PR={}
def ch(n,prog,vol=100,pan=64,rev=60): PR[n]=(prog,vol,pan,rev)
ch(0,0,104,60,70);ch(1,45,104,50,55);ch(2,48,88,64,90);ch(3,71,92,74,60);ch(4,70,100,84,50);ch(5,78,70,58,80);ch(6,8,92,72,80);ch(7,58,96,88,50);ch(8,42,100,80,80);ch(10,47,110,64,70);ch(11,55,96,64,70);ch(12,73,80,52,70);ch(13,46,90,40,80);ch(14,44,70,64,70)
sh=lambda t: t+INS if t>=IN0 else t     # ichki sahna 22.4 da qo'yilgan
def nt(c,t,d,p,v=80,raw=0):
    t=t if raw else sh(t); ev.append((t,1,c,p,v)); ev.append((t+d,0,c,p,0))
def seq(c,t,step,ps,d=.9,v=80,dv=0):
    for i,p in enumerate(ps):
        if p is None: continue
        for q in (p if isinstance(p,(tuple,list)) else (p,)): nt(c,t+i*step,step*d,q,int(np.clip(v+dv*i+rng.normal()*3,1,127)))
# 0: beg'am hushtak, oyna sinadi
seq(5,.02,.17,[72,76,79,81,79,76],v=82); seq(1,.02,.34,[(48,64),(55,67),(48,64)],.5,70)
# yugurish
seq(1,1.45,.105,[60,64,67,72,71,67,64,67,69,72],.7,76,2); nt(11,2.66,.5,60,70); nt(14,2.7,.75,68,64); nt(14,2.7,.75,71,64); nt(14,2.7,.75,74,64)
# oyoq uchida, qo'rquv
seq(1,3.55,.26,[45,None,48,None,51,None,50],.4,72); seq(4,3.55,.52,[33,36,39],.5,62)
for t in(4.95,5.22): nt(10,t,.4,36,112)
seq(14,5.32,.05,[63,64,65,66,67,68,69],1,60,6)
# chol!
for p in(43,55,58,61,67): nt(11,5.74,.5,p,112)
nt(10,5.74,.8,31,120); seq(7,5.95,.14,[43,42,41],.8,92)
seq(4,6.35,.12,[43,47,50],.8,88); nt(4,6.75,.2,52,84); seq(4,7.0,.12,[52,48,45],.8,88); nt(4,7.42,.22,41,84)
seq(1,7.7,.18,[53,None,54],.5,64); seq(3,8.2,.11,[72,70,67,63,60],.95,72); nt(7,8.76,.35,38,96); nt(7,8.80,.3,41,80)
# bola: uyalgan klarnet
seq(3,9.45,.16,[72,76,75,76,79],.85,68); nt(3,10.3,.35,68,64); nt(1,10.32,.2,56,62); seq(6,10.98,.09,[84,88,91],1.5,72); 
nt(2,11.5,2.6,57,48); nt(2,11.5,2.6,60,48); nt(2,11.5,2.6,64,46); seq(3,11.7,.42,[76,74,72],.95,62); seq(4,12.3,.3,[45,44,43],.9,60)
# mavzu: F major
def theme(c,t,b,v,o=0): 
    for u,d,p in((0,1,65),(1,.5,69),(1.5,.5,72),(2,1.5,77),(3.5,.5,76),(4,1,74),(5,1,72)): nt(c,t+u*b,d*b*.98,p+o,int(v+(4 if u==2 else 0)))
theme(0,14.72,.29,66); 
for i,cd in enumerate(((41,60,65),(46,62,65),(48,58,64))): 
    for p in cd: nt(2,14.72+i*.55,.6,p,46+i*5)
for p in(47,48,54): nt(0,16.52,.3,p,92)
nt(7,16.55,.45,37,100); nt(7,16.8,.3,36,88); nt(10,17.86,.7,29,118)
# yolg'iz: d minor
for u,d,p in((0,.9,69),(.9,.3,67),(1.2,1.1,65),(2.3,.35,64),(2.65,1.0,62)): nt(0,18.98+u,d,p,58); 
for t,cd in((18.98,(50,57)),(20.18,(46,58)),(21.63,(45,52,61))):
    for k,p in enumerate(cd): nt(0,t+k*.12,1.1,p,44)
for t,d,p in((20.1,1.2,53),(21.3,1.3,50)): nt(8,t,d,p,66)
nt(2,22.4,2.0,57,34); nt(2,22.4,2.0,62,34)
for t,p in((24.05,72),(24.33,76),(24.62,79)): nt(1,t,.2,p,64); nt(6,t,.4,p+12,52)
# eshik ortida: soat, violonchel, keyin surat: mavzu qutichadek
for t,d,p,v in((22.55,1.5,50,56),(22.55,1.5,57,50),(23.95,.9,46,54),(23.95,.9,58,48)): nt(2,t,d,p,v,1)
nt(8,22.7,1.2,57,62,1); nt(8,23.9,.8,53,60,1)
B=.40
for u,d,p in((0,1,65),(1,.5,69),(1.5,.5,72),(2,1.5,77),(3.5,.5,76),(4,1,74),(5,1.4,72)): nt(6,24.72+u*B,d*B*1.6,p+12,66,1); nt(0,24.72+u*B,d*B*1.3,p,50,1)
for i,cd in enumerate(((41,53,60,65),(46,58,62,65),(48,55,58,64))):
    for p in cd: nt(2,24.72+i*2*B,2*B+.1,p,44+i*5,1)
for k,p in enumerate((72,76,79,84,88)): nt(13,27.12+k*.06,1.,p,66,1)
nt(1,27.3,.2,60,74,1); nt(1,27.48,.2,64,78,1); nt(1,27.64,.2,67,84,1)
# qaytish: mavzu gullaydi
nt(4,25.1,.25,48,60); nt(4,25.55,.16,55,58); nt(4,25.95,.16,53,58)
theme(0,26.25,.27,82); theme(12,26.25,.27,58,12)
for i,cd in enumerate(((41,53,60,65,69),(46,58,62,65,70),(48,55,60,64,70))):
    for p in cd: nt(2,26.25+i*.54,.6,p,58+i*8)
seq(13,27.7,.07,[53,57,60,65,69,72,77,81,84],2.5,66,4)
theme(2,28.45,.115,104,0); theme(12,28.45,.115,92,12)
for t,cd in((28.45,(41,53,57,60,65)),(28.9,(48,55,60,64))):
    for p in cd: nt(2,t,.5,p,92); nt(0,t,.5,p,86)
nt(10,28.45,.6,41,96)
seq(1,29.1,.115,[65,69,72,77,76,72,69,72,74,77,81],.7,88); seq(5,29.1,.23,[77,81,84,81],.8,78); seq(1,29.1,.23,[41,48,41,48],.5,84)
# jim ... qarash ... kulgi
seq(1,31.02,.27,[48,None,49],.5,72); seq(3,31.62,.085,[72,74,76,77,79,81],.9,80,3)
theme(2,31.95,.12,100); theme(12,31.95,.12,86,12); 
for t,cd in((31.95,(41,53,60,65,69)),(32.43,(48,58,64,70))): [nt(2,t,.45,p,88) or nt(0,t,.45,p,80) for p in cd]
for p in(29,41,53,57,60,65,72,77): nt(2,32.92,.28,p,104); nt(0,32.92,.4,p,96); nt(1,32.92,.3,p,100)
nt(10,32.92,.4,41,112)
mf=mido.MidiFile(ticks_per_beat=480); tr=mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=500000))
for c,(p,v,pa,re) in PR.items(): tr.append(mido.Message('program_change',channel=c if c!=9 else 15,program=p)); tr.append(mido.Message('control_change',channel=c,control=7,value=v)); tr.append(mido.Message('control_change',channel=c,control=10,value=pa)); tr.append(mido.Message('control_change',channel=c,control=91,value=re))
last=0
for t,on,c,p,v in sorted(ev,key=lambda e:(e[0],e[1])):
    k=int(max(t,0)*TPS); tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=int(p),velocity=int(v),time=k-last)); last=k
mf.save(OUT+'/m.mid'); subprocess.run(['fluidsynth','-ni','-q','-g','.6','-r',str(SR),'-F',OUT+'/m.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',OUT+'/m.mid'],check=True)
def rd(p):
    q=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(q,np.float32).reshape(-1,2).copy()
mu=np.zeros((N,2)); m=rd(OUT+'/m.wav')[:N]; mu[:len(m)]=m
fx=np.zeros((N,2))
def put(a,t,g=1.,pan=0.,rate=1.,cut=None,fade=.03,skip=0.,raw=0):
    t=t if raw else sh(t)
    a=np.atleast_2d(a); a=a[int(skip*SR):]
    if rate!=1: x=np.arange(0,len(a)-1,rate); a=np.stack([np.interp(x,np.arange(len(a)),a[:,k]) for k in(0,1)],1)
    if cut: a=a[:int(cut*SR)]
    a=a.copy(); f=min(len(a),int(fade*SR)); a[-f:]*=np.linspace(1,0,f)[:,None]; a/=max(abs(a).max(),1e-6); i=int(t*SR); a=a[:max(0,N-i)]; fx[i:i+len(a)]+=a*g*np.array([min(1,1-pan),min(1,1+pan)])
def on(a,th=.12): i=np.argmax(abs(a).max(1)>th*abs(a).max()); return a[max(0,i-60):]
def st(x): return np.repeat(np.asarray(x)[:,None],2,1)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
T=lambda d: np.arange(int(d*SR))/SR
def gulp(): t=T(.24); f=np.interp(t,[0,.09,.14,.24],[260,120,150,430]); return st(np.sin(2*np.pi*np.cumsum(f)/SR)*np.interp(t,[0,.02,.1,.14,.2,.24],[0,1,.7,.25,.8,0]))
def step(k): t=T(.09); return st(bp(rng.normal(size=len(t)),180,1900)*np.exp(-t*60)+.8*np.sin(2*np.pi*95*t)*np.exp(-t*55))
def thud(f=62,d=.35): t=T(d); return st(np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*22))/22*2))*np.exp(-t*13)+.3*bp(rng.normal(size=len(t)),70,420)*np.exp(-t*24))
def coin(): t=T(.9); return st(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((4180,1,7),(6310,.6,10),(8870,.35,14))))
def swish(d,lo,hi): t=T(d); return st(bp(rng.normal(size=len(t)),lo,hi)*np.sin(np.pi*t/d)**2)
def ding(f,d=.8): t=T(d); return st(np.sin(2*np.pi*f*t)*np.exp(-t*7)+.3*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*12))
def cloth(d=.28): return swish(d,700,4200)
def sbounce(): t=T(.22); f=175-60*t/.22; return st(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*24)+.35*bp(rng.normal(size=len(t)),300,2600)*np.exp(-t*90))
def skick(): t=T(.25); return st(np.sin(2*np.pi*(78*t+4*(1-np.exp(-t*40))))*np.exp(-t*20)+.8*bp(rng.normal(size=len(t)),250,3000)*np.exp(-t*70))
def sslam():
    t=T(.8); w=sum(a*np.sin(2*np.pi*f*t+p)*np.exp(-t*d) for f,a,d,p in((71,1.,11,0),(113,.7,14,1),(187,.5,20,2),(296,.35,28,.5),(431,.2,36,1.5)))
    x=w+1.1*bp(rng.normal(size=len(t)),120,3800)*np.exp(-t*48); r=np.zeros(len(t)); k=int(.115*SR); r[k:]=x[:-k]*.22; return st(x+r)
def L(n):          # vidIQ yozuvi bo'lsa o'sha, bo'lmasa ESC-50 (CC BY-NC) yoki sintez
    if os.path.exists(f'{SF}/{n}.wav'): return rd(f'{SF}/{n}.wav')
    if n in('bounce','kick','slam','sand'): return {'bounce':sbounce,'kick':skick,'slam':sslam,'sand':lambda:swish(.35,900,5200)}[n]()
    return rd(f'{SF}/esc_{n}.wav')
amb=np.zeros((N,2))
for n,g in(('birds',.5),('leaves',.35)):
    a=L(n); a=a/abs(a).max(); k=int(1.2*SR); w=np.ones(len(a)); w[:k]=np.linspace(0,1,k); w[-k:]=np.linspace(1,0,k); i=0
    while i<N: q=min(len(a),N-i); amb[i:i+q]+=(a*w[:,None])[:q]*g; i+=len(a)-k
a0,a1=int(IN0*SR),int((IN0+INS)*SR); amb[a0:a1]=sosfilt(butter(2,420,'low',fs=SR,output='sos'),amb[a0:a1],axis=0)*.8   # ichkarida tashqari bo'g'iq
fx+=amb*.16
def tick(f): t=T(.05); return st(np.sin(2*np.pi*f*t)*np.exp(-t*160)+.4*bp(rng.normal(size=len(t)),1500,6000)*np.exp(-t*220))
for k in range(10): put(tick(1500 if k%2 else 1150),22.6+k*.5,.13,.3,raw=1)
for k in range(4): put(sosfilt(butter(2,300,'low',fs=SR,output='sos'),step(k),axis=0),22.5+k*.45,.20-.04*k,-.4,raw=1)   # bola uzoqlashadi
put(swish(1.1,250,1100),22.62,.16,-.2,raw=1); put(swish(1.2,180,800),23.25,.20,-.2,raw=1)      # xo'rsinish
put(cloth(.3),24.1,.22,raw=1); put(cloth(.22),27.26,.34,raw=1)
if os.path.exists(f'{SF}/kids.wav'):
    q=sosfilt(butter(2,[300,2600],'band',fs=SR,output='sos'),rd(f'{SF}/kids.wav')[:int(2.6*SR)],axis=0); w=np.sin(np.pi*np.linspace(0,1,len(q)))[:,None]; e=q*w
    for d_,g_ in((.13,.5),(.29,.35),(.47,.2)): k=int(d_*SR); e[k:]+=q[:-k]*w[:-k]*g_
    put(e,24.6,.30,.2,raw=1)          # xotiradagi stadion
put(swish(.55,500,2600),.5,.4,-.2); put(on(L('glass')),1.05,.95,.5); put(on(L('glass2')),1.12,.4,.5)
for i in range(7): put(step(i),1.5+i*.156,.34,-.55+i*.08)
put(L('sand'),2.48,.35,-.1,cut=.35); put(cloth(.2),2.66,.25)
put(gulp(),4.44,.6)
put(thud(58),4.95,.8,.3); put(thud(54),5.22,1.,.3); put(on(L('creak')),5.6,.35,.1,rate=2.2,cut=.3); put(thud(80,.25),5.78,.8,.1); put(step(0),5.95,.4,-.2)
for t in(6.4,7.08): put(cloth(.3),t,.32,.1)
put(ding(1900,.4),9.5,.10); put(cloth(.2),10.6,.35); put(coin(),11.0,.30); put(cloth(.35),12.3,.32); put(cloth(.3),14.8,.28); put(cloth(.16),16.55,.35); put(cloth(.3),17.3,.34)
put(on(L('slam'),.7),17.86,1.1,.1); put(thud(50,.5),17.87,.9)
f=1.12
for i in range(6): put(step(i),21.5+i/(2*f),.26,-.2-i*.04)
put(on(L('creak2')),22.72,.45,.12,cut=1.25,fade=.25)
b=on(L('bounce'))
for t,g in((23.78,.35),(24.05,.8),(24.33,.6),(24.62,.42)): put(b,t,g,.1-(t-23.8)*.5,cut=.24,fade=.12)
put(cloth(.2),24.82,.25); put(cloth(.3),27.05,.4); put(ding(2350,.6),28.5,.12)
for i in range(3): put(step(i),29.53+i*.11,.34,-.45)
put(on(L('kick')),29.9,1.,-.4); put(swish(.45,600,3200),29.92,.45,.1); put(cloth(.3),30.0,.4,.2); put(on(L('glass')),30.36,1.,.5,rate=1.12); put(on(L('glass2')),30.45,.4,.5)
put(cloth(.3),31.1,.3); put(b,30.78,.25,.5,cut=.24,fade=.12)
# musiqa tovush zarbasida pasayadi
env=np.ones(N)
for t,d,g in((1.02,.4,.15),(17.84,1.05,.12),(30.34+INS,.65,.12),(4.93,.5,.6)):
    i=int(t*SR); j=min(N,i+int(d*SR)); env[i:j]=np.minimum(env[i:j],g)
k=int(.06*SR); env=np.convolve(np.pad(env,k,mode='edge'),np.ones(k)/k,'same')[k:-k]
x=mu/abs(mu).max()*.8*env[:,None]+fx*.62; x[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]; x=np.tanh(x*1.1)
wavfile.write(OUT+'/raw.wav',SR,x.astype(np.float32))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',OUT+'/raw.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=14','-ar',str(SR),OUT+'/mix.wav'],check=True)
