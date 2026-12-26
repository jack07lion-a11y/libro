"""Seamless 18 s sound mix from the generated clips; every tail wraps round to the start of the loop."""
import numpy as np,subprocess,sys,act
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
W='/tmp/claude-0/s/480294628634/scratchpad/';SR=48000;N=18*SR;M=np.zeros((N,2));B={}
def ld(n,af=None): 
    c=['ffmpeg','-v','error','-i',W+f'snd/{n}.mp3']+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-'];return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
nz=lambda a,p=1.:a*p/np.abs(a).max()
flt=lambda a,k,f:sosfilt(butter(2,np.array(f)/(SR/2),k,output='sos'),a,axis=0)
fade=lambda a,i=.004,o=.08:a*np.minimum(1,np.minimum(np.arange(len(a))/(i*SR+1),(len(a)-1-np.arange(len(a)))/(o*SR+1)))[:,None]
def put(a,t,g,pan=0.):
    i=(int(round(t*SR))+np.arange(len(a)))%N;np.add.at(M,i,a*g*np.array([min(1,1-pan),min(1,1+pan)]))
def loop(a,xf=1.5):      # circular equal-power crossfade to exactly 18 s
    k=int(xf*SR);
    if len(a)<N+k: a=np.concatenate([a,a[:N+k-len(a)]])
    b=a[:N].copy();w=np.linspace(0,np.pi/2,k)[:,None];b[:k]=a[:k]*np.sin(w)+a[N:N+k]*np.cos(w);return b
r=lambda a,d:a/np.sqrt((a**2).mean())*10**(d/20)
on=lambda a:np.argmax(np.abs(a).max(1)>.25*np.abs(a).max())
rng=np.random.default_rng(4);ir=rng.normal(0,1,(int(1.9*SR),2))*np.exp(-np.arange(int(1.9*SR))/SR*3.4)[:,None];ir=flt(flt(ir,'low',3200),'high',160);ir/=np.sqrt((ir**2).sum(0))
def space(a,w=.3): return np.stack([np.r_[a[:,c],np.zeros(len(ir))][:len(a)+len(ir)-1]+w*fftconvolve(a[:,c],ir[:,c]) for c in(0,1)],1)
# duck the bed whenever the creature does something loud
t=np.arange(N)/SR;d=np.zeros(N)
for c,a,w in((act.GR,.45,.8),(act.GL,.45,.8),(act.BR,.4,.6),(act.BL,.4,.6),(11.6,.55,1.1)): q=((t-c+9)%18)-9;d=np.maximum(d,a*np.where(q<0,np.exp(q/.10),np.exp(-q/w)))
duck=(1-d)[:,None]
mus=loop(ld('music','atrim=0.98:21.98,asetpts=PTS-STARTPTS,atempo=0.888889'),2.0);M+=r(mus,-23)*duck
M+=r(loop(np.tile(ld('amb'),(2,1)),1.),-33)
cr=loop(np.tile(ld('crowd'),(2,1)),1.);cr=space(cr,.35);cr=np.concatenate([cr,np.zeros((max(0,2*N-len(cr)),2))]);cr=cr[:N]+cr[N:2*N];M+=r(cr,-25.5)*duck
h=ld('horse');put(space(r(h,-24)),1.2,.55,-.4);put(space(r(h[::1],-24)),10.2,.45,.45)
s1,s2=ld('slam1'),ld('slam2')
for (x,k,_,_),a,p in zip(act.HITS[:4],(s1,s2,s2,s1),(-.3,-.3,.3,.3)):
    a=nz(a);a=a+1.1*nz(flt(a,'low',90));put(space(fade(nz(a)),.25),x-on(a)/SR,.80 if k>.9 else .42,p)
for x,a in((act.BR,ld('bite1')),(act.BL,ld('bite2'))): a=nz(a);a=a[on(a)-int(.012*SR):];put(space(fade(a,.002),.2),x+.02,.62)
for x,a,p in((act.GR+.25,ld('men1'),-.35),(act.GL+.25,ld('men2'),.35)):
    a=flt(nz(a),'low',5200);L=int((2.3)*SR);a=a[:L];put(space(fade(a,.05,.12),.3),x,.20,p)       # cut off by the bite
g=nz(ld('gulp1'));put(space(fade(g,.01,.4),.15),1.66,.50);put(fade(nz(ld('gulp2'))[:int(.8*SR)],.01,.2),8.92,.35)
ro=nz(ld('roar2'));put(space(fade(ro,.05,.5),.45),11.62-on(ro)/SR-.42,.72);ro=nz(flt(ld('roar1'),'low',700));put(fade(ro,.3,.6),9.75,.22);put(fade(ro,.3,.8),2.3,.18)
# one crunch per real closing of the jaw
c=np.concatenate([ld('chew1'),ld('chew2')]);e=np.abs(flt(c,'high',200)).max(1);e=np.convolve(e,np.ones(960)/960,'same');pk=[]
for i in np.argsort(-e)[::200]:
    if all(abs(i-j)>.45*SR for j in pk) and .1*SR<i<len(e)-.4*SR: pk.append(i)
    if len(pk)==9: break
P=np.array([act.phase(x) for x in np.arange(0,18,1/480)]);X=np.arange(0,18,1/480);n=0
for i in range(1,len(P)):
    if np.floor(P[i])>np.floor(P[i-1]) and P[i]-P[i-1]<.1 and float(act.CH(X[i]))>.15:
        j=pk[n%len(pk)];a=nz(c[j-int(.09*SR):j+int(.36*SR)]);a=a+.6*flt(a,'low',220);put(space(fade(nz(a),.02,.14),.12),X[i]-.09,.30*float(act.CH(X[i]))*rng.uniform(.8,1.1),rng.uniform(-.12,.12));n+=1
print('chews',n)
M3=np.tile(M,(3,1));M3=np.tanh(flt(M3,'high',28)*1.15)/1.15;wavfile.write(W+'m3.wav',SR,M3.astype(np.float32))
lim=lambda g:subprocess.run(['ffmpeg','-y','-v','error','-i',W+'m3.wav','-af',f'volume={g}dB,alimiter=limit=0.80:attack=4:release=90:level=0:latency=1','-c:a','pcm_f32le',W+'l3.wav'],check=True)
def lufs(): return float([l for l in subprocess.run(['ffmpeg','-hide_banner','-i',W+'l3.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('\n') if ' I: ' in l][-1].split()[1])
G=0.
for _ in range(4): lim(G);L=lufs();G+=-14.5-L
lim(G);a=wavfile.read(W+'l3.wav')[1][N:2*N];wavfile.write(W+'loop.wav',SR,a);print('LUFS',lufs(),'gain',round(G,1),'peak',np.abs(a).max().round(3),'join',np.abs(a[0]-a[-1]).max().round(4),'typical step',np.abs(np.diff(a,axis=0)).mean().round(4),len(a)/SR)
