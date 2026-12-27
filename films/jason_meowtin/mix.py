"""python3 mix.py out.wav : everything placed on the picture's own clock"""
import sys, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 48000; N = 10 * SR; A, B, C, D = 0, 64 / 24, 112 / 24, 152 / 24
def ld(n): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'audio/{n}.mp3', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).astype(float)
def cut(a, s, e, fi=.01, fo=.05): a = a[int(s * SR):int(e * SR)].copy(); n, m = int(fi * SR), int(fo * SR); a[:n] *= np.linspace(0, 1, n)[:, None]; a[-m:] *= np.linspace(1, 0, m)[:, None]; return a
bus = {k: np.zeros((N, 2)) for k in ('voice', 'fx', 'amb', 'mus')}
def put(b, a, t, pk, pan=0.):
    a = a / np.abs(a).max() * pk * np.array([1 - max(pan, 0), 1 + min(pan, 0)]); i = int(t * SR); a = a[:N - i]; bus[b][i:i + len(a)] += a
put('voice', cut(ld('call1'), 0, 2.4), .15, .62); put('voice', cut(ld('joy1'), 0, 2.72), C + .25, .66)
r = ld('rustle'); put('fx', cut(r, .95, 1.45, .01, .25), B + .20, .30); put('fx', cut(r, 1.55, 2.3, .01, .4), B + .66, .40); put('voice', cut(ld('meow1'), .05, .95), B + 1.07, .58)
put('fx', cut(ld('hug'), 0, 1.4, .01, .3), D - .14, .55); p = ld('purr'); put('fx', cut(p, 9.5, 12.6, .7, .7), D + .75, .26)
put('amb', cut(ld('birds'), 0, 10, .15, .6), 0, .085); m = cut(ld('music'), 0, 10, .02, .7); put('mus', m, 0, .34)
env = np.abs(bus['voice']).max(1); s = sosfilt(butter(1, 5, fs=SR, output='sos'), env); s = s / s.max(); bus['mus'] *= (1 - .50 * np.clip(s * 1.8, 0, 1))[:, None]
x = sum(bus.values()); x = np.tanh(x * 1.15) / 1.15; sf.write('/tmp/_mix.wav', x, SR); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_mix.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', str(SR), sys.argv[1]], check=True)
