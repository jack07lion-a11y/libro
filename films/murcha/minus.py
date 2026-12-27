"""Videodan gapni ajratib, faqat musiqasini qoldirish (UVR MDX-Net modellar, bepul).
python3 minus.py orig.wav papka : papkada modellar; inst.wav va voc.wav chiqadi"""
import sys,numpy as np,onnxruntime as ort
from scipy.io import wavfile
HOP=1024;T=256
def run(path,mix,nfft,comp):
    s=ort.InferenceSession(path);F=s.get_inputs()[0].shape[2];nm=s.get_inputs()[0].name;w=np.hanning(nfft+1)[:-1].astype(np.float32)
    trim=nfft//2;size=HOP*(T-1);gen=size-2*trim;st=gen//2;n=mix.shape[1]
    x=np.pad(mix,((0,0),(trim+gen,trim+2*gen)));out=np.zeros_like(x);wt=np.zeros(x.shape[1]);k=0
    fade=np.zeros(size);fade[trim:-trim]=np.hanning(gen+2)[1:-1]
    while k+size<=x.shape[1]:
        seg=np.pad(x[:,k:k+size],((0,0),(trim,trim)),mode='reflect')
        Z=np.stack([np.fft.rfft(seg[:,i*HOP:i*HOP+nfft]*w,axis=1) for i in range(T)],2)[:,:F]     # ch,f,t
        inp=np.stack([Z[0].real,Z[0].imag,Z[1].real,Z[1].imag])[None].astype(np.float32);inp[:,:,:3]=0
        o=(s.run(None,{nm:inp})[0]-s.run(None,{nm:-inp})[0])[0]*.5
        Y=np.zeros((2,nfft//2+1,T),complex);Y[0,:F]=o[0]+1j*o[1];Y[1,:F]=o[2]+1j*o[3]
        y=np.zeros((2,size+nfft));ww=np.zeros(size+nfft)
        for i in range(T):
            y[:,i*HOP:i*HOP+nfft]+=np.fft.irfft(Y[:,:,i],nfft,axis=1)*w;ww[i*HOP:i*HOP+nfft]+=w*w
        y=(y/np.maximum(ww,1e-6))[:,trim:-trim][:,:size]
        out[:,k:k+size]+=y*fade;wt[k:k+size]+=fade;k+=st
    return (out/np.maximum(wt,1e-6))[:,trim+gen:trim+gen+n]*comp
sr,a=wavfile.read(sys.argv[1]);mix=a.T.astype(np.float32)/32768;D=sys.argv[2]
i3=run(D+'/UVR-MDX-NET-Inst_HQ_3.onnx',mix,6144,1.022);i4=run(D+'/UVR-MDX-NET-Inst_HQ_4.onnx',mix,5120,1.01);v=run(D+'/Kim_Vocal_2.onnx',mix,7680,1.009)
k=mix-v;db=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9)
for n,q in(('mix',mix),('i3',i3),('i4',i4),('kim',k),('voc',v)):print(n,'%.1f dB'%db(q))
c=lambda p,q:np.corrcoef(p.ravel(),q.ravel())[0,1];print('corr i3-i4 %.3f i3-kim %.3f i3-voc %.3f'%(c(i3,i4),c(i3,k),c(i3,v)))
inst=(i3+i4+k)/3
for n,q in(('inst',inst),('voc',mix-inst)):wavfile.write(f'{D}/{n}.wav',sr,(np.clip(q.T,-1,1)*32767).astype(np.int16))
for n,q in(('mix',mix),('inst',inst),('voc',mix-inst)):print(n,' '.join('%d'%db(q[:,j:j+sr//2]) for j in range(0,q.shape[1],sr//2)))
