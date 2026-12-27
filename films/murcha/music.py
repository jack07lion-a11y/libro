"""inst.wav + voc.wav (minus.py dan) -> music.wav: kuyning gapga qo'shilib ketgan qismini qaytaradi"""
import sys,numpy as np
from scipy.io import wavfile
from scipy.signal import stft,istft
from scipy.ndimage import median_filter
D=sys.argv[1];sr,I=wavfile.read(D+'/inst.wav');_,Vv=wavfile.read(D+'/voc.wav');I=I.T/32768;Vv=Vv.T/32768;n=I.shape[1]
GAP=[(10.33,10.90),(12.25,12.92),(13.90,14.12),(16.55,17.06),(19.10,19.42),(20.08,20.80)]      # asl videoda gap yo'q joylar
g=np.zeros(n);t=np.arange(n)/sr
for a,b in GAP: g=np.maximum(g,np.clip(np.minimum((t-a)/.12,(b-t)/.12),0,1))
g=np.sin(g*np.pi/2)**2
N=4096;H=512;f,tt,Z=stft(Vv,sr,nperseg=N,noverlap=N-H);A=np.abs(Z)
med=np.stack([median_filter(a,size=(1,61)) for a in A])          # ~0,7 s cho'zilgan tovush = kuy, qisqasi = gap
peak=med/(np.stack([median_filter(a,size=(41,1)) for a in med])+1e-7)   # faqat ingichka chiziqlar (nota)
M=np.minimum(1,med/(A+1e-9))*np.clip((peak-1.6)/1.6,0,1);M[:,(f<150)|(f>5000)]=0
_,s=istft(Z*M,sr,nperseg=N,noverlap=N-H);s=s[:,:n]
m=I+Vv*g+s*(1-g)*1.25
db=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9)
e=lambda x:np.array([np.sqrt((x[:,i:i+2205]**2).mean()) for i in range(0,n-2205,2205)])
print('qaytgan kuy %.1f dB, inst %.1f, gap bilan bog\'liqlik: %.2f -> %.2f'%(db(s),db(I),*[np.corrcoef(np.log(e(q)+1e-5),np.log(e(Vv)+1e-5))[0,1] for q in (I,s)]))
print(' '.join('%d'%db(m[:,j:j+sr//4]) for j in range(0,n,sr//4)))
wavfile.write(D+'/music.wav',sr,(np.clip(m.T,-1,1)*32767).astype(np.int16))
