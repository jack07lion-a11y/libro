"""Loudness per shot, speech over background, hit timing."""
import subprocess as sp, numpy as np, json
def L(f, ss=None):
    b = sp.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(b,np.float32)
c=json.load(open('cues.json')); full=L('listen/5_film_ovozi_toliq.mp3'); nat=L('listen/6_faqat_tabiiy.mp3'); SR=48000
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
T=c['shots']; ids=list(T); ends=[T[i] for i in ids[1:]]+[c['end']]
off=np.median([db(full[int(T[i]*SR):int(e*SR)])-db(nat[int(T[i]*SR):int(e*SR)]) for i,e in zip(ids,ends) if i in('s01','s02','s03','s04','s05','s06','s18','s19')])
print('peak',np.abs(full).max(),'len',len(full)/SR,'gain diff',round(off,1))
print('head',round(db(full[:int(2.5*SR)]),1),' '.join(f'{i}:{db(full[int(T[i]*SR):int(e*SR)]):.0f}' for i,e in zip(ids,ends)))
for q in c['cues']:
    if '_' in q['sound'] and q['sound'][0]=='s' and q['sound'][1].isdigit():
        a,b=int(q['t']*SR),int((q['t']+q['sec'])*SR); print(q['sound'], 'speech over background dB', round(db(full[a:b])-(db(nat[a:b])+off),1))
