"""Sound locked to the physics: every audible hit of the simulation gets its own clink.  python3 sound.py sim.npz original.wav out.wav"""
import sys, os, subprocess, numpy as np, scipy.io.wavfile as wf
from scipy.signal import fftconvolve, butter, sosfilt
D = os.path.dirname(os.path.abspath(__file__)) + '/ovoz/'; SR = 48000; FPS = 30000 / 1001; T0 = 263 / FPS; END = 526 / FPS; n = int(END * SR); g = np.random.default_rng(7)
def load(f): a = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', D + f + '.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']), np.float32).copy(); a = sosfilt(butter(4, 180, 'hp', fs=SR, output='sos'), a); p = np.sqrt(np.convolve(a * a, np.ones(480) / 480, 'same')); i = np.where(p > p.max() * .04)[0]; a = a[i[0]:i[-1]]; return a / np.abs(a).max()
def put(o, a, t, gain=1., pan=0.):
    i = int(t * SR); 
    if i < 0: a = a[-i:]; i = 0
    m = min(len(a), n - i)
    if m > 0: o[i:i + m, 0] += a[:m] * gain * np.cos((pan + 1) * np.pi / 4) * 1.414; o[i:i + m, 1] += a[:m] * gain * np.sin((pan + 1) * np.pi / 4) * 1.414
def fade(a, i=.01, o=.1): a = a.copy(); k = int(i * SR); q = int(o * SR); a[:k] *= np.linspace(0, 1, k); a[-q:] *= np.linspace(1, 0, q); return a
def grains(a, m, L=.22):
    e = np.convolve(np.abs(a), np.ones(96) / 96, 'same'); d = np.maximum(e[240:] - e[:-240] * 1.4, 0); G = []
    for _ in range(m):
        i = int(d.argmax())
        if d[i] <= 0: break
        d[max(0, i - 1400):i + 1400] = 0; s = a[max(0, i - 40):i + int(L * SR)].copy(); s *= np.exp(-np.arange(len(s)) / (.055 * SR)); s[:40] *= np.linspace(0, 1, len(s[:40])); G.append(s / (np.sqrt((s[:3000] ** 2).mean()) + 1e-6) * .1)
    return G
hov = [load('hovuch1'), load('hovuch2')]; rain = [load('yomgir1'), load('yomgir2')]; rat = [load('qaltir1'), load('qaltir2')]; bag = load('salafan'); G = grains(hov[0], 22) + grains(hov[1], 26); B = grains(bag, 16, .16); print('grains', len(G), len(B))
z = np.load(sys.argv[1]); X, C, H, St = z['X'], z['C'], z['hit'], z['S']; nf = len(X); mv = np.zeros_like(C); mv[1:] = np.linalg.norm(np.diff(X, axis=0), axis=2); ft = T0 + float(z['t0']) + np.arange(nf) / 30
clk = np.zeros((n, 2)); bg = np.zeros((n, 2))
for f in range(1, nf):
    m = np.where((St[f] == 1) & (C[f] > 110) & (C[f] > C[f - 1] * 1.3) & (np.maximum(mv[f], mv[f - 1]) > 1.6) & (H[f] < 20))[0]; k = len(m)
    if k > 26: m = g.choice(m, 26, False)
    for i in m: v = min(C[f, i], 480) / 480; put(clk, G[g.integers(len(G))][::1], ft[f] + g.uniform(-.017, .017), .55 * v ** 1.1 * max(1, k / 26) ** .35 * g.uniform(.5, 1), np.clip(X[f, i, 0] / 55, -.8, .8))
    m = np.where((H[f] > 45) & (H[f - 1] < 45))[0]; k = len(m)
    if k > 10: m = g.choice(m, 10, False)
    for i in m: put(bg, B[g.integers(len(B))], ft[f] + g.uniform(-.017, .017), .5 * min(H[f, i], 400) / 400 * max(1, k / 10) ** .4, -.6)
# the mass of coins: rain recordings follow the energy of all hits
E = (np.minimum(C, 450) ** 2 * ((St == 1) & (C > 110) & (mv > 1.6))).sum(1); E = np.sqrt(E / np.quantile(E, .985)); E = np.convolve(np.pad(E, 2, 'edge'), [.1, .2, .4, .2, .1], 'valid'); env = np.interp(np.arange(n) / SR, ft, np.clip(E, 0, 1.15), left=0, right=E[-1]); env *= np.interp(np.arange(n) / SR, [0, END - 1.1, END], [1, .55, .12])
rn = np.zeros((n, 2)); t = T0 - .02; j = 0
while t < END: a = fade(rain[j % 2][int(.0 * SR):int(3.0 * SR)], .25, .5); put(rn, a, t, 1., -.25 if j % 2 else .25); put(rn, fade(np.interp(np.arange(0, len(a) - 1, .86), np.arange(len(a)), a), .3, .5), t + 1.1, .8, .3 if j % 2 else -.3); t += 1.9; j += 1
rn *= (env ** 1.15)[:, None]
# bucket: rattle growing up to the first gush, kicks at each blast
rt = np.zeros((n, 2)); put(rt, fade(rat[0][:int(1.6 * SR)], .02, .12), T0 - 1.5, 1.); ge = np.interp(np.arange(n) / SR - T0, [-1.5, -1.4, -1.15, -1.0, -.7, -.2, 0, .3], [0, .25, .28, .12, .5, .95, 1, 0]); rt *= 2.4 * ge[:, None]
for b, q in ((1.5, .55), (4.26, .7), (6.04, .7)): put(rt, fade(rat[1][int(.3 * SR):int(1.05 * SR)], .01, .3), T0 + b - .12, q)
th = np.zeros((n, 2))
for b, q in ((0, .45), (1.5, .75), (4.27, 1.), (6.05, 1.)):
    s = np.arange(int(.5 * SR)) / SR; p = 2 * np.pi * np.cumsum(46 + 85 * np.exp(-s / .035)) / SR; a = np.sin(p) * np.exp(-s / .13) + .25 * sosfilt(butter(2, [250, 1400], 'bp', fs=SR, output='sos'), g.normal(0, 1, len(s))) * np.exp(-s / .05); a[:60] *= np.linspace(0, 1, 60); put(th, a, T0 + b, q)
print('clinks/0.5s', [int(((St[a:a + 15] == 1) & (C[a:a + 15] > 110) & (mv[a:a + 15] > 1.6)).sum()) for a in range(0, nf, 15)]); cg = clk * .5 + bg * .55 + rn * .5 + rt * .55 + th * .42
ir = g.normal(0, 1, (int(.45 * SR), 2)) * np.exp(-np.arange(int(.45 * SR)) / (.085 * SR))[:, None]; ir[:200] = 0; ir = sosfilt(butter(2, 5200, 'lp', fs=SR, output='sos'), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0)); cg = cg + .22 * np.stack([fftconvolve(cg[:, c], ir[:, c])[:n] for c in (0, 1)], 1)      # small bare room
_, o = wf.read(sys.argv[2]); o = o[:n].astype(float) / 32768; o = np.pad(o, ((0, n - len(o)), (0, 0))) * 3.2; o = np.where(np.abs(o) > .5, np.sign(o) * (.5 + .4 * np.tanh((np.abs(o) - .5) / .8)), o); tm = np.arange(n) / SR; o *= np.interp(tm, [0, .08, 8.2, 9., END - .5, END], [0, 1, 1, .6, .6, 0])[:, None]
print('peaks', [round(float(np.abs(q).max()), 2) for q in (clk, bg, rn, rt, th, o)]); x = cg * .8 + o; x = np.tanh(x * .9) / .9; wf.write(sys.argv[3], SR, (np.clip(x / max(1, np.abs(x).max()), -1, 1) * 32000).astype(np.int16))
