"""Umumiy miks: ovoz + aniq vaqtli tovushlar -> audio/mix.wav. M = Mix(D, T, END, gaps); M.put(...); M.finish(silence=[t])"""
import os, subprocess, json, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR = 48000
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, 'f4').reshape(-1, 2).copy()
def onset(a): e = np.abs(a).max(1); return int(np.argmax(e > .18*e.max()))
def spd(a, r): n = int(len(a)/r); x = np.linspace(0, len(a)-1, n); return np.c_[np.interp(x, np.arange(len(a)), a[:, 0]), np.interp(x, np.arange(len(a)), a[:, 1])]
class Mix:
    def __init__(s, D, T, END, gaps):
        s.D, s.T, s.END, s.N, s.gaps = D, T, END, int(END*SR), gaps; s.S = {f[:-4]: load(f'{D}/sfx/{f}') for f in os.listdir(D+'/sfx') if f.endswith('.mp3')}; s.fx = np.zeros((s.N, 2)); s.big = np.zeros((s.N, 2))
        for k in s.S: s.S[k] /= np.abs(s.S[k]).max()
    def put(s, name, t, g=.3, rate=1., pan=0., dur=None, fade=.08, hit=True, big=False, start=0., fin=0):
        """hit: zarba aynan t ga tushadi"""
        a = spd(s.S[name], rate) if rate != 1 else s.S[name].copy(); a = a[int(start*SR):]
        if dur: a = np.tile(a, (int(dur*SR/len(a))+1, 1))[:int(dur*SR)]
        f = min(int(fade*SR), len(a)); a[-f:] *= np.linspace(1, 0, f)[:, None]
        if fin: f = min(int(fin*SR), len(a)); a[:f] *= np.linspace(0, 1, f)[:, None]
        i = int(t*SR)-(onset(a) if hit else 0)
        if i < 0: a = a[-i:]; i = 0
        a = a[:max(0, s.N-i)]; (s.big if big else s.fx)[i:i+len(a)] += a*g*np.array([1-max(0, pan), 1+min(0, pan)])
    def finish(s, bed='drone', bedg=.42, silence=(), dk=.42):
        N, T, D = s.N, s.T, s.D; v = load(D+'/voice_raw.mp3'); vo = np.zeros((N, 2)); cuts = [0, *[g[0] for g in s.gaps], len(v)/SR]
        for a, b in zip(cuts, cuts[1:]):
            q = v[int(a*SR):int(b*SR)].copy(); f = 240; q[:f] *= np.linspace(0, 1, f)[:, None]; q[-f:] *= np.linspace(1, 0, f)[:, None]; i = int(T(a+1e-3)*SR-48); q = q[:N-i]; vo[i:i+len(q)] += q
        vo = sosfilt(butter(2, 75, 'hp', fs=SR, output='sos'), vo, axis=0); vo /= np.sqrt((vo[np.abs(vo).max(1) > .02]**2).mean()); vo = np.tanh(vo*.16*1.15)/1.15
        e = np.sqrt(np.convolve((vo**2).mean(1), np.ones(4800)/4800, 'same')); duck = np.convolve(1-dk*np.clip(e/.09, 0, 1), np.ones(3600)/3600, 'same')
        d = s.S[bed]; X = min(SR*2, len(d)//4); loop = d.copy(); loop[:X] = d[:X]*np.linspace(0, 1, X)[:, None]+d[-X:]*np.linspace(1, 0, X)[:, None]; loop = loop[:len(d)-X]; dr = np.tile(loop, (int(N/len(loop))+2, 1))[:N]; dr *= .085/np.sqrt((dr**2).mean())*bedg; dr[:SR] *= np.linspace(0, 1, SR)[:, None]; dr[-SR:] *= np.linspace(1, 0, SR)[:, None]
        for t in silence: k = int(t*SR); n = SR//3; dr[k-n:k] *= np.linspace(1, 0, n)[:, None]; dr[k:k+SR] *= np.linspace(0, 1, SR)[:, None]; s.fx[k-n:k] *= np.linspace(1, .15, n)[:, None]
        out = np.tanh((vo+s.fx*.62*duck[:, None]+s.big*.62+dr*(.55+.45*duck[:, None]))*1.05)/1.05; s.vo = vo; s.rest = s.fx*.62*duck[:, None]+s.big*.62+dr*(.55+.45*duck[:, None]); wavfile.write(D+'/pre.wav', SR, (out/max(1, np.abs(out).max())*32000).astype(np.int16)); print('ovoz/tovush RMS dB', 20*np.log10(np.sqrt((vo**2).mean())), 20*np.log10(np.sqrt((s.fx**2).mean())*.62), 'END', s.END)
        m = subprocess.run(['ffmpeg', '-i', D+'/pre.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(m[m.rindex('{'):m.rindex('}')+1])
        g = -15-float(j['input_i'])
        for _ in range(2):   # cheklagich pasaytirganini qoplash
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', D+'/pre.wav', '-af', f"volume={g}dB,alimiter=limit=0.80:attack=2:release=60:level=false,aresample=48000", D+'/mix.wav'], check=True)
            m = subprocess.run(['ffmpeg', '-i', D+'/mix.wav', '-af', 'loudnorm=I=-15:TP=-1.5:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(m[m.rindex('{'):m.rindex('}')+1]); g += -15-float(j['input_i'])
        print('yakun', j['input_i'], 'LUFS', j['input_tp'], 'dBTP')
