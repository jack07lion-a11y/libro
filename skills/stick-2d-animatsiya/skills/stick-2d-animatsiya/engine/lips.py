"""Ovozdan lab: mp3 + so'z vaqtlari -> [(kadr,shakl)]. Harf shaklni, ovoz kuchi og'iz ochilishini beradi."""
import subprocess,numpy as np
FPS=30
V={}
for ch,v in(('aаäáàآأاعہ','A'),('oоóòö','O'),('uуўūüюوُ','U'),('eеэёiиыйyíéêièيىئ','E'),('mbpмбпمب','M'),('fvwвфف','E')):
    for c in ch:V[c]=v
def rms(mp3,fps=FPS):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mp3,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.int16)/32768;n=16000/fps
    return np.array([np.sqrt((a[int(i*n):int((i+1)*n)]**2).mean()) for i in range(int(len(a)/n))])
def table(mp3,words,start,cut=0.,after=None,fps=FPS):
    """words=[(so'z,t0,t1)] soniyada (ElevenLabs beradi; [teg] larni tashla); start: ovoz filmda qaysi kadrda; cut: mp3 boshidan qirqilgan soniya; after: gapdan keyingi og'iz"""
    r=rms(mp3,fps);r=np.sqrt(r/max(r.max(),1e-6));out=[]
    for w,t0,t1 in words:
        w=[c for c in w.lower().replace("o'",'o').replace('oʻ','o').replace("g'",'g') if c.isalpha()]
        if not w:continue
        seq=[]
        for c in w:
            v=V.get(c,'N')
            if not seq or seq[-1]!=v:seq.append(v)
        wt=np.array([1.7 if v in'AOUE' else 1. for v in seq]);e=np.r_[0,np.cumsum(wt)/wt.sum()]
        for v,a in zip(seq,e[:-1]):
            t=t0+(t1-t0)*a;i=min(int(round(t*fps)),len(r)-1);k=r[i:i+3].max() if i<len(r) else 0
            if v=='A' and k<.45:v='E'
            if v=='E' and k<.22:v='N'
            out.append([start+int(round((t-cut)*fps))-1,v])          # lab ovozdan 1 kadr oldin
        out.append([start+int(round((t1-cut)*fps)),None])
    res=[]
    for f,v in sorted(out,key=lambda x:x[0]):
        if res and f-res[-1][0]<2:
            if v is None or res[-1][1] is None or v in'AOM':res[-1]=[res[-1][0],v] if v is not None else [f,None]
            continue
        if res and res[-1][1]==v:continue
        res.append([f,v])
    if after and res:res[-1][1]=after
    return [tuple(x) for x in res]
