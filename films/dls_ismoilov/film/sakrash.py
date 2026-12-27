# Kadrlar orasidagi kutilmagan sakrashlarni topadi (sahna almashishidan tashqari)
import json,re,glob,os,numpy as np
from PIL import Image
from multiprocessing import Pool
S=json.loads(re.search(r'SH=(\[.*?\]),LAB=',open(os.path.dirname(__file__)+'/data.js').read(),re.S).group(1))
def g(f):
    p=f'/tmp/kadr/{f:05d}.jpg'
    
    if not os.path.exists(p): return None
    i=Image.open(p);i.draft('L',(135,240));return np.asarray(i.convert('L'))
def job(s):
    out=[];F=[g(f) for f in range(s['s'],s['e'])];d=[float(np.abs(a.astype(int)-b).mean()) if a is not None and b is not None else np.nan for a,b in zip(F,F[1:])]
    for i,x in enumerate(d):
        m=np.nanmedian(d[max(0,i-6):i+7])
        if x>max(6,m*2.6): out.append((s['s']+i+1,round(x,1),round(float(m),1)))
    return s['n'],out,sum(f is None for f in F)
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(job,S): print(*r)
