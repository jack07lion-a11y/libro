"""python3 tekshir.py: mix.wav dagi notalar va zarbalar vaqti rasmga mosmi."""
import subprocess,numpy as np
from vaqt import *
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','mix.wav','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4')
def f0(t,lo,hi):
    a=int(t*48000);w=x[a:a+12000]*np.hanning(12000);S=abs(np.fft.rfft(w,1<<17));f=np.fft.rfftfreq(1<<17,1/48000);m=(f>lo)&(f<hi);return round(f[m][S[m].argmax()],1)
print('nota',f0(.42,200,360),f0(.83,240,360),f0(1.3,300,360),'zarba',f0(1.95,130,160),f0(1.95,280,310))
def e(t):a=int(t*48000);return 20*np.log10(np.sqrt((x[a:a+576]**2).mean())+1e-6)
for n,t in(('chiziq1',CH[0][0]),('chiziq2',CH[1][0]),('chiziq3',CH[2][0]),('zarba',ZARBA)):print(n,t,' '.join('%.0f'%e(t+d) for d in(-.036,-.024,-.012,0,.012,.024,.036,.048)))
