import librosa,numpy as np
y,sr=librosa.load('a.wav',sr=22050)
o=librosa.onset.onset_strength(y=y,sr=sr,hop_length=256)
t,b=librosa.beat.beat_track(onset_envelope=o,sr=sr,hop_length=256,units='time')
print(t,np.round(b,3)); print(np.round(np.diff(b),3))
yl=librosa.effects.percussive(y)
S=np.abs(librosa.stft(yl,hop_length=256)); f=librosa.fft_frequencies(sr=sr)
low=np.maximum(0,np.diff(S[f<150].sum(0))); hi=np.maximum(0,np.diff(S[(f>1500)&(f<8000)].sum(0)))
for n,e in(('low',low),('hi',hi)):
    p=librosa.util.peak_pick(e,pre_max=8,post_max=8,pre_avg=30,post_avg=30,delta=e.max()*.15,wait=12)
    print(n,[(round(i*256/sr,2),int(100*e[i]/e.max())) for i in p])
r=librosa.feature.rms(y=y,hop_length=11025//2)[0]; print(np.round(r,3))
