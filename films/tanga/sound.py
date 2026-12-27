"""Sound made from the REAL coin dropped into the REAL bucket (ovoz/haqiqiy_tanga.wav, cut from the footage), timed by the physics.
python3 sound.py sim.npz original.wav out.wav [jingle 0..1] [clinks 0..1]     jingle: how much metal of the falling coins is heard over the bucket"""
import sys, os, subprocess, numpy as np, scipy.io.wavfile as wf
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.ndimage import minimum_filter1d, uniform_filter1d
D = os.path.dirname(os.path.abspath(__file__)) + '/ovoz/'; SR = 48000; FPS = 30000 / 1001; T0 = 263 / FPS; END = 526 / FPS; n = int(END * SR); g = np.random.default_rng(11); JN = float(sys.argv[4]) if len(sys.argv) > 4 else .5; CK = float(sys.argv[5]) if len(sys.argv) > 5 else .5; tm = np.arange(n) / SR
def load(f): return np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', D + f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']), np.float32).astype(float)
def put(o, a, t, gain=1., pan=0.):
    i = int(t * SR); m = min(len(a), n - i)
    if i >= 0 and m > 0: o[i:i + m, 0] += a[:m] * gain * np.cos((pan + 1) * np.pi / 4) * 1.414; o[i:i + m, 1] += a[:m] * gain * np.sin((pan + 1) * np.pi / 4) * 1.414
def pitch(a, r): return np.interp(np.arange(0, len(a) - 1, r), np.arange(len(a)), a)
def eq(a, f0, p): F = np.fft.rfft(a); q = np.fft.rfftfreq(len(a), 1 / SR); return np.fft.irfft(F / (1 + (q / f0) ** p), len(a))      # the phone's soft top end, so that recordings sit in the same room as the footage
def even(a):      # loud part of a recording with its slow swells taken out; the knocks stay
    e = np.sqrt(uniform_filter1d(a * a, int(.35 * SR))); i = np.where(e > e.max() * .16)[0]; a, e = a[i[0]:i[-1]], e[i[0]:i[-1]]; return a / e * .1
def stream(L, r):      # endless overlap of the same recordings at slightly different speeds
    o = np.zeros((n, 2)); t = T0 - .3; j = 0
    while t < END:
        a = pitch(L[j % len(L)], r * g.uniform(.94, 1.06)); k = int(.3 * SR); a = a.copy(); a[:k] *= np.linspace(0, 1, k) ** .5; a[-k:] *= np.linspace(1, 0, k) ** .5; put(o, a, t, 1., (-.3, .3)[j % 2]); t += len(a) / SR - .3; j += 1
    return o
R = load('haqiqiy_tanga.wav'); R = R - np.mean(R); R /= np.abs(R).max(); hits = [.013, .041, .118, .143, .188, .245]; knock = []
for i, h in enumerate(hits):
    a = R[int((h - .001) * SR):int((h + .2) * SR)].copy(); a[:30] *= np.linspace(0, 1, 30); a *= np.exp(-np.arange(len(a)) / ((.05 if i == 1 else .022) * SR)); knock.append(a / np.abs(a).max())
W = [1.6, 3, 1, 1, 1, .8]; W = np.array(W) / sum(W); kn = lambda lo, hi: pitch(knock[g.choice(6, p=W)], g.uniform(lo, hi))
pail = stream([even(eq(load(f'satil{i}.mp3'), 2600, 2.4)) for i in (1, 2, 3)], 1.); floor = stream([even(eq(load(f'pol{i}.mp3'), 3000, 2.6)) for i in (1, 2, 3)], .74)
z = np.load(sys.argv[1]); X, C, H, St = z['X'], z['C'], z['hit'], z['S']; nf = len(X); t0 = float(z['t0']); mv = np.zeros_like(C); mv[1:] = np.linalg.norm(np.diff(X, axis=0), axis=2); ft = T0 + t0 + np.arange(nf) / 30
# coins on their way through the mouth of the bucket, per frame
inn = (np.hypot(X[..., 0], X[..., 1]) < 6.5) & (X[..., 2] < 13) & (St > 0); out = np.zeros(nf); out[1:] = (inn[:-1] & ~inn[1:] & (X[1:, :, 2] > 11)).sum(1); up = np.sqrt(out / max(np.quantile(out, .98), 1)); up = np.convolve(np.pad(up, 2, 'edge'), [.05, .15, .4, .25, .15], 'valid')
E = (np.minimum(C, 450) ** 2 * ((St == 1) & (C > 110) & (mv > 1.6))).sum(1); E = np.sqrt(E / np.quantile(E, .985)); E = np.convolve(np.pad(E, 2, 'edge'), [.1, .2, .4, .2, .1], 'valid'); cv = lambda e: np.interp(tm, ft, np.clip(e, 0, 1.1), left=0)[:, None]
print('out of the bucket per 0.5 s', [int(out[a:a + 15].sum()) for a in range(0, nf, 15)])
kb = np.zeros((n, 2)); t = -1.45
while t < 0:      # the coin inside knocks the shaking bucket, faster and harder until it bursts
    u = 1 + t / 1.45; put(kb, kn(.92, 1.1), T0 + t, (.22 + .75 * u ** 1.3) * g.uniform(.6, 1), g.uniform(-.15, .15)); t += g.uniform(.6, 1.4) * (.135 - .095 * u)
for f in range(nf):      # each blast: coins drum on the plastic from inside
    for _ in range(g.poisson(min(out[f], 60) * .055)): put(kb, kn(.85, 1.35), ft[f] + g.uniform(-.017, .017), np.exp(g.normal(-1., .6)), g.uniform(-.3, .3))
kf = np.zeros((n, 2))
for f in range(1, nf):      # landing coins: the same real knock, smaller and harder
    m = np.where((St[f] == 1) & (C[f] > 110) & (C[f] > C[f - 1] * 1.3) & (np.maximum(mv[f], mv[f - 1]) > 1.6))[0]; k = len(m); m = g.choice(m, min(k, 5), False) if k else m
    for i in m: v = min(C[f, i], 480) / 480; put(kf, kn(1.5, 2.6), ft[f] + g.uniform(-.017, .017), np.exp(g.normal(-1.1, .7)) * v * (.45 if H[f, i] > 40 else 1), np.clip(X[f, i, 0] / 45, -.85, .85))
# a coin on bare concrete: single clinks cut from recordings (betonN.mp3), put on each coin's own first touch and on its bounces
CUT = {1: [.327, .509, .749], 2: [.003, .301, .474, .597], 3: [.852, 1.072, 1.189], 4: [.601, 1.256]}; clink = []; ROLL = []
for i, ts in CUT.items():
    b = load(f'beton{i}.mp3')
    for t in ts: a = b[max(0, int((t - .001) * SR)):int((t + .17) * SR)].copy(); a *= np.exp(-np.arange(len(a)) / (.028 * SR)); a[-400:] *= np.linspace(1, 0, 400); clink.append(a / np.abs(a).max())
    if i < 4: a = b[int(ts[0] * SR):int((ts[0] + 1.6) * SR)].copy(); a[-9600:] *= np.linspace(1, 0, 9600); ROLL.append(a / np.abs(a).max())      # bounces and settles
CL = [[eq(np.pad(pitch(a, r), (0, 900)), 8500, 2) for r in np.linspace(.46, .92, 9) * g.uniform(.97, 1.03)] for a in clink]; CL = [c / np.abs(c).max() for q in CL for c in q]
ks = np.zeros((n, 2)); seen = np.zeros(X.shape[1], bool); far = np.hypot(X[..., 0], X[..., 1]) > 9; cnt = 0; lone = T0
for f in range(1, nf):
    m = (St[f] == 1) & (C[f] > 90) & far[f] & (X[f, :, 2] < X[f - 1, :, 2] + 3); a = np.where(m & ~seen)[0]; b = np.where(m & seen & (C[f] > C[f - 1] * 1.4))[0]; seen |= m
    for I, k, G in ((a, g.poisson(min(.5 * len(a) ** .55, 5)), 1.), (b, g.poisson(min(len(b) / 90, 2)), .5)):
        for i in g.choice(I, min(len(I), k), False): put(ks, CL[g.integers(len(CL))], ft[f] + g.uniform(-.017, .017), G * np.clip(np.exp(g.normal(-1.15, .75)), .04, 1.3) * (.5 + .5 * min(C[f, i], 450) / 450), np.clip(X[f, i, 0] / 45, -.85, .85)); cnt += 1
    if 0 < len(a) < 9 and ft[f] > lone: put(ks, eq(pitch(ROLL[g.integers(3)], g.uniform(.5, .9)), 7500, 2), ft[f], g.uniform(.3, .6), np.clip(X[f, a[0], 0] / 45, -.85, .85)); lone = ft[f] + g.uniform(.7, 1.5)
print('clinks on the floor', cnt)
o = wf.read(sys.argv[2])[1][:n].astype(float) / 32768; o = np.pad(o, ((0, n - len(o)), (0, 0))) * 1.25; o *= np.interp(tm, [0, .08, 8.2, 9., END - .4, END], [0, 1, 1, .7, .7, 0])[:, None]
P = pail * cv(up ** 1.1 + .25 * E); F = floor * cv(E ** 1.2); L = dict(knocks=kb * .5, landings=kf * .34, pail=P * 1.7, floor=F * (.35 + 1.5 * JN), clinks=ks * CK); print({k: round(float(np.sqrt((v[int(T0 * SR):] ** 2).mean())), 3) for k, v in L.items()}); x = sum(L.values()) + o
a = np.abs(x).max(1); q = np.minimum(1, .80 / np.maximum(a, 1e-6)); q = uniform_filter1d(minimum_filter1d(q, 480), 480); x *= q[:, None]; print('most turned down %.1f dB' % (20 * np.log10(q.min()))); wf.write(sys.argv[3], SR, (x * 32000).astype(np.int16))
