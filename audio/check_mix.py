"""Loudness per shot, speech over background, hit timing."""
import subprocess as sp, numpy as np, json
def L(f, ss=None):
    b = sp.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(b,np.float32)
c=json.load(open('cues.json')); full=L('listen/5_film_ovozi_toliq.mp3'); nat=L('listen/6_faqat_tabiiy.mp3'); mus=L('listen/8_faqat_musiqa.mp3'); SR=48000
from scipy.signal import butter,sosfilt
ph=lambda x: sosfilt(butter(4,350,'hp',fs=SR,output='sos'),x)
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
T=c['shots']; ids=list(T); ends=[T[i] for i in ids[1:]]+[c['end']]; fp,np_,mp=ph(full),ph(nat),ph(mus)
print('shot: full/phone | natural phone | music phone (music file level, before ducking)')
print('  '.join(f'{i}:{db(full[int(T[i]*SR):int(e*SR)]):.0f}/{db(fp[int(T[i]*SR):int(e*SR)]):.0f}|{db(np_[int(T[i]*SR):int(e*SR)]):.0f}|{db(mp[int(T[i]*SR):int(e*SR)]):.0f}' for i,e in zip(ids,ends)))
