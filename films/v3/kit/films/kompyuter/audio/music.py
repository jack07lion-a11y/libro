"""fon musiqasi - koddan: past bo'rdon, asta o'sadigan akkordlar, yurak zarbi puls"""
import numpy as np, os, subprocess
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR = 48000; D = os.path.dirname(os.path.abspath(__file__)); L = 99.; N = int(L*SR); t = np.arange(N)/SR; out = np.zeros((N, 2))
hz = lambda m: 440*2**((m-69)/12)
CH = [(38, 50, 53, 57), (34, 46, 50, 53), (31, 43, 46, 50), (33, 45, 49, 52)]   # Dm Bb Gm A
BAR = 8.
for i in range(int(L/BAR)+1):
    a = int(i*BAR*SR); n = int((BAR+2)*SR)
    if a >= N: break
    u = np.arange(n)/SR; env = np.minimum(1, u/2.2)*np.minimum(1, (BAR+2-u)/2.2)
    for k, m in enumerate(CH[i % 4]):
        for ch, det in ((0, -.12), (1, .12)):
            f = hz(m)*2**(det/12*.6); w = sum(np.sin(2*np.pi*f*h*u+h*k)/h**1.8 for h in range(1, 7))
            seg = w*env*(.5 if k == 0 else .22); b = min(N, a+n); out[a:b, ch] += seg[:b-a]
beat = .75
for i in range(int(L/beat)):
    a = int(i*beat*SR); n = int(.5*SR); u = np.arange(n)/SR
    k = np.sin(2*np.pi*(46+50*np.exp(-u*30))*u)*np.exp(-u*9)*(.9 if i % 4 == 0 else .45)*min(1, i*beat/20+.25)
    b = min(N, a+n); out[a:b] += k[:b-a, None]
    m = CH[int(i*beat/BAR) % 4][1+i % 3]+12; n2 = int(.7*SR); u = np.arange(n2)/SR
    p = np.sin(2*np.pi*hz(m)*u)*np.exp(-u*6)*.16*min(1, max(0, i*beat-24)/20); b = min(N, a+n2); out[a:b, i % 2] += p[:b-a]
out = sosfilt(butter(2, 2600, fs=SR, output='sos'), out, axis=0); out /= np.abs(out).max()
wavfile.write(D+'/music.wav', SR, (out*30000).astype(np.int16))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', D+'/music.wav', '-b:a', '192k', D+'/sfx/music.mp3'], check=True); os.remove(D+'/music.wav')
