"""O'yin tovushlari (hammasi koddan): python3 sound.py log.json chiqish.wav"""
import sys, json, numpy as np, wave
L = json.load(open(sys.argv[1])); FPS = 30; R = 48000; N = int(len(L) / FPS * R); out = np.zeros((N, 2)); r = np.random.default_rng(4)
def add(t, x, pan=0., g=1.):
    i = int(t * R)
    if i >= N: return
    x = x[:N - i]; out[i:i + len(x), 0] += x * g * (1 - max(0, pan)); out[i:i + len(x), 1] += x * g * (1 + min(0, pan))
def band(n, lo, hi):
    X = np.fft.rfft(r.normal(0, 1, n)); f = np.fft.rfftfreq(n, 1 / R); X *= np.clip((f - lo * .7) / (lo * .3 + 1), 0, 1) * np.clip((hi * 1.3 - f) / (hi * .3), 0, 1); x = np.fft.irfft(X, n); return x / (np.abs(x).max() + 1e-9)
env = lambda n, a, d: np.minimum(np.arange(n) / (a * R), 1) * np.exp(-np.arange(n) / (d * R))
def tone(f, dur, d): n = int(dur * R); return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / R) * env(n, .005, d)
# xona: chuqur gumburlash va mayin havo
t = np.arange(N) / R; room = band(N, 40, 180) * .055 + band(N, 300, 1400) * .008; out += room[:, None]
add(0, (tone(58, len(L) / FPS, 99) + .5 * tone(87.3, len(L) / FPS, 99)) * np.minimum(t * 2, 1) * (.6 + .4 * np.sin(t * 2.1)), 0, .035)
# oyoq: har qadamda uchta mayda "chiq" (olti oyoq)
last = -1
for i, q in enumerate(L):
    k = int(q['dist'] / .27)
    if k != last and q['speed'] > .5:
        for j in range(3):
            n = int(.05 * R); wall = q['th'] > .4
            add(i / FPS + j * .019 + r.uniform(0, .008), band(n, 1800 if wall else 900, 7000 if wall else 4200) * env(n, .001, .008), (-1) ** (k + j) * .45, .20 * r.uniform(.6, 1))
            n = int(.07 * R); add(i / FPS + j * .019, band(n, 90, 420) * env(n, .002, .016), 0, .09)
    last = k
# atrofdagi chumolilar shitiri va malika
for k in range(int(len(L) / FPS * 22)):
    n = int(.02 * R); add(r.uniform(0, len(L) / FPS), band(n, 2500, 8000) * env(n, .001, .004), r.uniform(-.8, .8), r.uniform(.012, .05))
for i, q in enumerate(L):
    if i and abs(q['th'] - L[i - 1]['th']) > .05 and (i < 2 or abs(L[i - 1]['th'] - L[i - 2]['th']) <= .05): n = int(.45 * R); add(i / FPS, band(n, 500, 3000) * np.sin(np.linspace(0, np.pi, n)) ** 2, 0, .16)
    if q['warn'] and (i == 0 or not L[i - 1]['warn']): add(i / FPS, tone(330, .16, .09), 0, .22); add(i / FPS + .18, tone(294, .24, .12), 0, .22)
    if i and L[i - 1]['carry'] and not q['carry']:
        n = int(.09 * R); add(i / FPS, band(n, 200, 1500) * env(n, .001, .022), 0, .5)
        for j, f in enumerate((523.3, 659.3, 784, 1046.5)): add(i / FPS + .12 + j * .11, tone(f, 1.0, .28) + .3 * tone(f * 2, 1.0, .12), (j - 1.5) * .2, .17)
# malika yaqinlashgan sari pastroq, kuchliroq nafas
d = np.interp(t, np.arange(len(L)) / FPS, [np.hypot(33.2 - q['s'], 3.1 - q['lat']) for q in L]); g = np.clip((9 - d) / 7, 0, 1); out += (band(N, 50, 220) * g * np.maximum(0, np.sin(t * 2 * np.pi * .8)) ** 2 * .16)[:, None]
out *= .89 / np.abs(out).max(); w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((out * 32767).astype('<i2').tobytes())
