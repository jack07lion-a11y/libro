"""Namuna tovushi: sharshara, mayin shabada, qushlar (hisoblangan) va ustozning "Baland qasrlar" jumlasi."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter, sosfilt
sr = 48000; D = float(sys.argv[2]); n = int(sr * D); r = np.random.default_rng(4); t = np.arange(n) / sr
bp = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x)
def slow(f): return np.interp(t, np.arange(0, D + 1, 1 / f), r.uniform(.55, 1, len(np.arange(0, D + 1, 1 / f))))
S = []
for c in (0, 1):
    w = bp(r.normal(size=n), 180, 1400) * .9 * slow(3) + bp(r.normal(size=n), 1400, 6500) * .35 * slow(9); w *= .030 * (1 + .9 * t / D); wind = bp(r.normal(size=n), 90, 420) * .035 * slow(1.2); S.append(w / np.abs(w).std() * .016 * (1 + .8 * t / D) + wind)
S = np.stack(S, -1)
for _ in range(9):
    t0 = r.uniform(.2, D - .6); pan = r.uniform(.2, .8); f = r.uniform(2600, 4300)
    for k in range(r.integers(2, 5)):
        L = r.uniform(.05, .12); m = int(L * sr); u = np.linspace(0, 1, m); s = np.sin(2 * np.pi * np.cumsum(f * (1 + .22 * np.sin(np.pi * u * r.uniform(.8, 2.2)))) / sr) * np.sin(np.pi * u) ** 1.5 * .011; i = int((t0 + k * .13) * sr)
        for q in (0, .07, .15):
            j = i + int(q * sr)
            if j + m < n: S[j:j + m] += (s * (.4 ** (q / .07)))[:, None] * [1 - pan, pan]
v, _ = sf.read('out/jannat_toza_ovoz.wav'); v = v[int(25.52 * sr):int(26.85 * sr)]; f = int(.03 * sr); v[:f] *= np.linspace(0, 1, f); v[-f:] *= np.linspace(1, 0, f); i = int(1.3 * sr); S[i:i + len(v)] += v[:, None] * .9
for k, (d, g) in enumerate(((.061, .10), (.113, .075), (.197, .05), (.31, .03))): j = i + int(d * sr); e = min(len(v), n - j); S[j:j + e, k % 2] += v[:e] * g
f = int(.25 * sr); S[:f] *= np.linspace(0, 1, f)[:, None]; S[-f:] *= np.linspace(1, 0, f)[:, None]; sf.write(sys.argv[1], S, sr); print('eng baland', abs(S).max().round(2))
