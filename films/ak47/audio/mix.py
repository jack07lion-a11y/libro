"""Ovoz + aniq joyiga qo'yilgan tovushlar. python3 audio/mix.py -> audio/mix.wav"""
import sys, os, subprocess, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000; G1, G2 = 42.1, 77.1
def T(v): return v+.25+(.9 if v > G1 else 0)+(1.6 if v > G2 else 0)
END = T(82.3)+1.15; N = int(END*SR); BANG = T(G1)+.02; BURST = [T(G2)+.25+.1*i for i in range(5)]
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, 'f4').reshape(-1, 2).copy()
S = {f[:-4]: load(f'{D}/sfx/{f}') for f in os.listdir(D+'/sfx') if f.endswith('.mp3')}
def onset(a): e = np.abs(a).max(1); return int(np.argmax(e > .18*e.max()))
for k in S: S[k] = S[k]/np.abs(S[k]).max()
def spd(a, r): n = int(len(a)/r); x = np.linspace(0, len(a)-1, n); return np.c_[np.interp(x, np.arange(len(a)), a[:, 0]), np.interp(x, np.arange(len(a)), a[:, 1])]
fx = np.zeros((N, 2)); big = np.zeros((N, 2))
def put(name, t, g=.3, rate=1., pan=0., dur=None, fade=.08, hit=True, bus=None, start=0.):
    """hit: tovushning zarbasi aynan t ga tushadi"""
    a = spd(S[name], rate) if rate != 1 else S[name].copy(); a = a[int(start*SR):]
    if dur: a = a[:int(dur*SR)]
    f = min(int(fade*SR), len(a)); a[-f:] *= np.linspace(1, 0, f)[:, None]; i = int(t*SR)-(onset(a) if hit else 0)
    if i < 0: a = a[-i:]; i = 0
    a = a[:max(0, N-i)]; (fx if bus is None else bus)[i:i+len(a)] += a*g*np.array([1-max(0, pan), 1+min(0, pan)])
# --- sahna bo'yicha
put('lamp', .06, .42); put('lift', .55, .40); put('whoosh', T(3.2), .30); put('trigger', T(3.95), .55); put('whoosh', T(4.5), .28, .9)
for i, w in enumerate((4.85, 5.1, 5.35, 5.6, 5.85, 6.1)): put('tag', T(w)+.05, .20+.02*i, 1.25+.07*i)
put('slow', T(6.75), .22, hit=False); put('tag', T(9.75), .30); put('whoosh', T(8.75), .22)
put('mag_out', T(10.45), .55); put('tag', T(12.85), .28); put('spring_load', T(12.9), .32, hit=False); put('spring_go', T(14.1), .38); put('spring_load', T(15.0), .2, 1.5, hit=False); put('mag_in', T(16.05), .55)
put('cover', T(16.62), .55); put('tag', T(17.0), .28); put('trigger', T(18.9), .62); put('spring_go', T(19.35), .22, .8); put('slow', T(19.6), .20, hit=False); put('hammer', T(21.55), .72); put('tag', T(21.05), .24); put('whoosh', T(21.7), .20, .8); put('hammer', T(22.9), .40, 1.5)
put('whoosh', T(23.75), .34, .75); put('time' if 'time' in S else 'slow', T(24.0), .18, hit=False); put('tag', T(26.35), .28); put('powder', T(27.5), .42, hit=False); put('tag', T(28.75), .24); put('tag', T(31.05), .24)
put('piston', T(31.8), .30, .8); put('bullet', T(32.0), .34, hit=False); put('tag', T(34.25), .26); put('whoosh', T(35.95), .36); put('bullet', T(36.0), .42, 1.2, hit=False); put('whoosh', T(38.5), .32, 1.1); put('bullet', T(38.7), .55, 1.18, hit=False)
put('shot', BANG, 1.0, bus=big); put('shot', BANG, .45, .6, bus=big); put('whoosh', T(42.24)+.12, .34, 1.1); put('gas', T(42.6), .13, .7, hit=False)
put('slow', T(45.15), .26, hit=False); put('whoosh', T(46.55), .48, .85); put('gas', T(48.15), .34, hit=False); put('gas', T(49.4), .24, .85, hit=False); put('tag', T(48.15), .24); put('piston', T(51.55), .75); put('tag', T(51.25), .24); put('rod', T(52.35), .40); put('piston', T(54.2), .36, 1.15)
put('whoosh', T(54.95), .28, .9); put('tag', T(55.65), .24); put('trigger', T(57.2), .5, .6); put('whoosh', T(58.6), .28); put('tag', T(59.35), .26); put('bolt', T(61.75), .45, 1.1); put('bolt', T(63.2), .60)
put('piston', T(64.95), .50); put('shell', T(65.5), .40); put('home', T(65.95), .40, .85); put('whoosh', T(66.8), .28); put('spring_load', T(67.6), .46, hit=False); put('tag', T(67.75), .26); put('spring_go', T(69.35), .55); put('rod', T(70.2), .32, 1.1); put('tag', T(71.45), .22); put('mag_in', T(71.75), .30, 1.3); put('home', T(72.6), .85)
put('cover', T(73.6), .60, .95); put('lift', T(74.2), .34); put('tag', T(75.1), .32, .8)
for i in range(5): put('trigger', T(75.72+.17*i), .30, 1.6)
put('lamp', T(76.55), .3, 1.3)
for i, b in enumerate(BURST): put('shot', b, .62 if i < 4 else .85, 1.04, dur=.16 if i < 4 else None, fade=.05 if i < 4 else .4, bus=big); put('home', b+.07, .24, 1.5, dur=.1, fade=.04); put('shell', b+.55+.05*i, .16, 1+.06*i)
put('tag', T(77.55), .34, .8); put('whoosh', T(78.95), .30, .8); put('tag', T(79.05), .24); put('slow', T(79.3), .20, hit=False); put('tag', T(80.98), .40, 1.1); put('lamp', END-.33, .4)
# --- ovoz
v = load(D+'/voice_raw.mp3'); vo = np.zeros((N, 2)); cuts = [0, G1, G2, len(v)/SR]
for a, b in zip(cuts, cuts[1:]):
    s = v[int(a*SR):int(b*SR)].copy(); f = 240; s[:f] *= np.linspace(0, 1, f)[:, None]; s[-f:] *= np.linspace(1, 0, f)[:, None]; i = int(T(a+1e-3)*SR-48); vo[i:i+len(s)] += s[:N-i]
vo = sosfilt(butter(2, 75, 'hp', fs=SR, output='sos'), vo, axis=0); vo /= np.sqrt((vo[np.abs(vo).max(1) > .02]**2).mean()); vo *= .16
vo = np.tanh(vo*1.15)/1.15
e = np.sqrt(np.convolve((vo**2).mean(1), np.ones(4800)/4800, 'same')); duck = 1-.42*np.clip(e/.09, 0, 1); duck = np.convolve(duck, np.ones(3600)/3600, 'same')
# --- past guvillash
d = S['drone']; L = len(d); X = SR*2; loop = d.copy(); loop[:X] = d[:X]*np.linspace(0, 1, X)[:, None]+d[-X:]*np.linspace(1, 0, X)[:, None]; loop = loop[:L-X]; dr = np.tile(loop, (int(N/len(loop))+2, 1))[:N]; dr *= .085/np.sqrt((dr**2).mean())*.42
dr[:SR] *= np.linspace(0, 1, SR)[:, None]; dr[-SR:] *= np.linspace(1, 0, SR)[:, None]; k = int(BANG*SR); dr[k-SR//3:k] *= np.linspace(1, 0, SR//3)[:, None]; dr[k:k+SR] *= np.linspace(0, 1, SR)[:, None]
out = vo+fx*.62*duck[:, None]+big*.62+dr*(.55+.45*duck[:, None]); out = np.tanh(out*1.05)/1.05
wavfile.write(D+'/pre.wav', SR, (out/max(1, np.abs(out).max())*32000).astype(np.int16)); wavfile.write(D+'/fxonly.wav', SR, (np.clip((fx*.62*duck[:, None]), -1, 1)*32000).astype(np.int16))
print('ovoz/tovush RMS dB', 20*np.log10(np.sqrt((vo**2).mean())), 20*np.log10(np.sqrt((fx**2).mean())*.62), 'END', END)
import json, re
m = subprocess.run(['ffmpeg', '-i', D+'/pre.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(m[m.rindex('{'):m.rindex('}')+1]); print(j['input_i'], j['input_tp'])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', D+'/pre.wav', '-af', f"volume={-15-float(j['input_i'])}dB,alimiter=limit=0.82:attack=2:release=60:level=false,aresample=48000", D+'/mix.wav'], check=True)
