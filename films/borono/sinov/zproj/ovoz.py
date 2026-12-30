"""python3 ovoz.py -> mix.wav. Dutor notasi, doira zarbasi, uchqun: xom/ dan (ElevenLabs, 11 kredit)."""
import subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from vaqt import *
SR=48000;N=int(OXIR*SR);rng=np.random.default_rng(7)
def och(n):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'xom/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype(float)
def filt(x,f,t,o=2):return sosfilt(butter(o,f,t,fs=SR,output='sos'),x)
dry=np.zeros((N+SR*3,2));wet=dry.copy()
def qoy(x,t,g,pan=0.,w=.25):
    i=int(t*SR);p=np.broadcast_to(np.asarray(pan,float),x.shape);a=(p+1)*np.pi/4;s=np.stack([x*np.cos(a),x*np.sin(a)],1)*g*1.414
    b=max(0,-i);i=max(0,i);s=s[b:len(dry)-i+b];dry[i:i+len(s)]+=s;wet[i:i+len(s)]+=s*w
D=och('dutar');k=int(abs(D).argmax());st=max(0,k-int(.03*SR));D=D[st:]
o=np.argmax(abs(D)>.12*abs(D).max());D=D[max(0,o-60):]/abs(D).max();D[:40]*=np.linspace(0,1,40)
def nota(hz,uz=1.):          # bitta haqiqiy nota istalgan balandlikka
    r=hz/202.1;x=np.interp(np.arange(0,len(D)-1,r),np.arange(len(D)),D);n=len(x);f=int(.12*SR);x[-f:]*=np.linspace(1,0,f);return x*np.exp(-np.arange(n)/SR/uz*.6)
def chert(hz,t,g,pan=0,w=.35):  # dutorning ikki tori: asosiy va kvinta pastda, sal kech
    qoy(nota(hz),t,g,pan,w);qoy(nota(hz/1.5),t+.013,g*.42,pan*.5,w)
for (a,b),hz,g,p in zip(CH,(220,261.63,329.63),(.40,.44,.50),(-.35,.3,-.1)):chert(hz,a,g,p)
# uchqun: chiziq bilan birga chapdan o'ngga yuradi
U=och('uchqun');U=filt(U,900,'highpass')[int(.47*SR):];U/=abs(U).max()
for (a,b),(p0,p1),q in zip(CH,((-.8,.8),(.7,-.7),(-.8,.8)),(0,.28,.12)):
    n=int((b-a+.28)*SR);x=U[int(q*SR):int(q*SR)+n].copy();n=len(x);t=np.arange(n)/SR;e=np.minimum(1,t/.04)*np.where(t<b-a,1,np.exp(-(t-(b-a))/.07));x=np.tanh(x*3)/1.5*e
    qoy(x,a,.42,np.interp(t,(0,b-a),(p0,p1)),.2)
# nafas: zarbaga so'riluvchi teskari dutor
R=nota(146.83)[:int(.9*SR)][::-1]*np.linspace(0,1,int(.9*SR))**2.2;qoy(R,ZARBA-.9-.03,.34,0,.3)
Z=och('zarba');h=int(np.argmax(abs(Z)>.35*abs(Z).max()));Z=Z/abs(Z).max();qoy(Z,ZARBA-h/SR,.85,0,.12)
for hz,g,p in((73.42,.55,0),(146.83,.5,-.15),(220,.3,.25),(293.66,.34,.1)):qoy(nota(hz,1.6),ZARBA+(hz/293.66)*.012,g,p,.5)
# yozuvga javob: ikki yengil nota, keyin Made with AI ga bittasi
for i,(hz,g) in enumerate(((440,.17),(493.88,.17),(587.33,.24))):qoy(nota(hz),(YOZUV+.20,YOZUV+.35,YOZUV+.52)[i],g,(-.3,0,.35)[i],.7)
qoy(nota(880),AI+.05,.11,.15,1.)
qoy(nota(1174.66),AI+.2,.06,-.2,1.)
t=np.arange(int(2.2*SR))/SR   # iliq zal aks-sadosi
ir=np.stack([filt(filt(rng.standard_normal(len(t)),5200,'lowpass',1),180,'highpass')*np.exp(-t/.48)*np.minimum(1,t/.012) for _ in'lr'],1);ir/=np.sqrt((ir**2).sum(0))
m=dry+np.stack([fftconvolve(wet[:,c],ir[:,c])[:len(dry)] for c in(0,1)],1)*.55
m=m[:N];m=np.tanh(m*1.15)/1.15;f=int((OXIR-SOK)*SR);m[-f:]*=(np.cos(np.linspace(0,np.pi,f))[:,None]+1)/2;m*=10**(-1.5/20)/abs(m).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s16le','mix.wav'],input=m.astype('f4').tobytes(),check=True)
print('peak',abs(m).max(),' '.join('%.1f:%d'%(i/10,20*np.log10(np.sqrt((m[int(i*.1*SR):int((i+1)*.1*SR)]**2).mean())+1e-6)) for i in range(int(OXIR*10))))
