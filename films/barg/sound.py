"""Tovushlar: ESC-50 (CC BY-NC 3.0) haqiqiy yozuvlari; qog'oz/mato/cho'tka koddan.
Yozuvlar repoda saqlanmaydi: fetch() ularni GitHub'dan oladi."""
import os, csv, glob, subprocess, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve, resample

SR = 48000
ESC = os.environ.get('ESC50', '/tmp/esc50')
RAW = 'https://raw.githubusercontent.com/karolpiczak/ESC-50/master/'
CATS = ['rain', 'wind', 'thunderstorm', 'footsteps', 'coughing', 'breathing', 'clock_tick', 'chirping_birds',
        'door_wood_creaks', 'door_wood_knock', 'drinking_sipping', 'glass_breaking', 'crackling_fire']
rg = np.random.default_rng(5)

def fetch():
    os.makedirs(ESC, exist_ok=True)
    meta = f'{ESC}/esc50.csv'
    if not os.path.exists(meta): subprocess.run(['curl', '-sSf', '-o', meta, RAW + 'meta/esc50.csv'], check=True)
    n = {}
    cfg = []
    for r in csv.DictReader(open(meta)):
        c = r['category']
        if c in CATS:
            n[c] = n.get(c, 0) + 1
            if (n[c] - 1) % 4 == 0 and n[c] <= 40:
                p = f"{ESC}/{c}__{r['filename']}"
                if not os.path.exists(p): cfg += [f'url = "{RAW}audio/{r["filename"]}"', f'output = "{p}"']
    if cfg:
        open(f'{ESC}/cfg', 'w').write('\n'.join(cfg))
        subprocess.run(['curl', '-sSf', '--parallel', '-K', f'{ESC}/cfg'], check=True)

def load(p):
    sr, x = wavfile.read(p)
    x = x.astype(np.float32) / 32768
    if x.ndim > 1: x = x.mean(1)
    if sr != SR: x = resample(x, int(len(x) * SR / sr)).astype(np.float32)
    return x

def files(c): return sorted(glob.glob(f'{ESC}/{c}__*.wav'))

def env(x, w=.01):
    n = int(w * SR); m = len(x) // n
    return np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1) + 1e-12), n

def filt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo / (SR / 2), 'high', output='sos'), x)
    if hi: x = sosfilt(butter(o, min(hi / (SR / 2), .99), 'low', output='sos'), x)
    return x.astype(np.float32)

def fade(x, a=.004, b=.03):
    x = x.copy(); na, nb = max(int(a * SR), 1), max(int(b * SR), 1)
    x[:na] *= np.linspace(0, 1, na); x[-nb:] *= np.linspace(1, 0, nb) ** 2
    return x

def norm(x, peak=1.0): return x * (peak / (np.abs(x).max() + 1e-9))

def slices(c, length, k=8, min_gap=.25, pre=.012):
    """yozuvlardan eng toza alohida zarbalarni (qadam, yo'tal ...) kesib oladi"""
    found = []
    for p in files(c):
        x = load(p); e, n = env(x)
        floor = np.percentile(e, 30) + 1e-5
        i = 0
        while i < len(e) - 2:
            if e[i] > max(floor * 5, e.max() * .3):
                a = max(i * n - int(pre * SR), 0)
                seg = x[a:a + int(length * SR)]
                if len(seg) > length * SR * .7:
                    found.append((e[i:i + 20].max() / floor, fade(norm(seg.copy()), .006, min(.12, length * .4))))
                i += int(max(min_gap, length) / .01)
            else: i += 1
    found.sort(key=lambda t: -t[0])
    assert found, c
    return [s for _, s in found[:k]]

def bed(c, dur, lo=None, hi=None, pick=0):
    """eng tekis yozuvlardan uzluksiz fon (ulanishlar silliq)"""
    cand = []
    for p in files(c):
        x = load(p); e, _ = env(x, .1)
        cand.append((np.std(e) / (np.mean(e) + 1e-9), p, x))
    cand.sort(key=lambda t: t[0])
    xs = [filt(t[2], lo, hi) for t in cand[pick:pick + 3]]
    xs = [x / (np.sqrt((x ** 2).mean()) + 1e-9) * .1 for x in xs]
    out = np.zeros(int(dur * SR) + SR * 6, np.float32); pos = 0; i = 0; f = int(1.2 * SR)
    while pos < int(dur * SR):
        x = xs[i % len(xs)].copy(); x[:f] *= np.sin(np.linspace(0, np.pi / 2, f)); x[-f:] *= np.cos(np.linspace(0, np.pi / 2, f))
        out[pos:pos + len(x)] += x; pos += len(x) - f; i += 1
    return out[:int(dur * SR)]

def speed(x, k): return resample(x, int(len(x) / k)).astype(np.float32)

def noise(d, lo, hi, shape):
    n = int(d * SR); x = filt(rg.normal(0, 1, n), lo, hi)
    return norm(x * shape(np.linspace(0, 1, n))).astype(np.float32)

def rustle(d, lo, hi, grains=30):
    n = int(d * SR); e = np.zeros(n)
    for _ in range(grains):
        a = rg.integers(0, n - 400); L = int(rg.uniform(.004, .03) * SR); b = min(a + L, n)
        e[a:b] += np.hanning(b - a) * rg.uniform(.2, 1)
    x = filt(rg.normal(0, 1, n), lo, hi) * e * np.sin(np.linspace(0, np.pi, n)) ** .7
    return norm(x).astype(np.float32)

class Bank:
    def __init__(s):
        fetch()
        s.steps = [filt(x, 80, 7000) for x in slices('footsteps', .22, 10, .3)]
        s.cough = slices('coughing', .42, 6, .5)
        s.breath = slices('breathing', .9, 4, 1.0, .05)
        s.creak = slices('door_wood_creaks', 1.1, 5, 1.2)
        s.knock = slices('door_wood_knock', .3, 6, .4)
        s.sip = slices('drinking_sipping', .55, 6, .7)
        s.glass = slices('glass_breaking', .7, 3, .9)
        s.thunder = []
        for p in files('thunderstorm'):
            x = load(p); e, n = env(x, .1)
            s.thunder.append((e.max() / (np.median(e) + 1e-9), fade(norm(x), .08, 1.2)))
        s.thunder = [x for _, x in sorted(s.thunder, key=lambda t: -t[0])[:3]]
        s.i = 0

    def get(s, kind):
        s.i += 1; i = s.i
        pick = lambda L: L[i % len(L)]
        if kind.startswith('step_'):
            k = dict(momiq=1.22, ohu=1.05, bobo=.82, hakim=.95)[kind[5:]]
            g = dict(momiq=.16, ohu=.2, bobo=.26, hakim=.18)[kind[5:]]
            return speed(pick(s.steps), k * rg.uniform(.94, 1.06)), g
        if kind == 'cough': return speed(pick(s.cough), 1.18), .34
        if kind == 'sigh': return filt(speed(pick(s.breath), .92), 150, 5000), .16
        if kind == 'gasp': return speed(pick(s.breath)[:int(.5 * SR)], 1.3), .22
        if kind == 'door': return pick(s.creak), .2
        if kind == 'ladder': return fade(np.concatenate([pick(s.knock), speed(s.knock[0], .8)]), .002, .1), .42
        if kind == 'rung': return filt(speed(pick(s.knock), .9), 100, 4000), .24
        if kind == 'wood': return speed(pick(s.knock), 1.1), .26
        if kind == 'thud': return filt(speed(pick(s.knock), .55), None, 500), .4
        if kind == 'slip': return fade(np.concatenate([pick(s.creak)[:int(.3 * SR)], pick(s.knock), pick(s.knock)]), .002, .1), .5
        if kind == 'clank': return speed(pick(s.glass), .95), .42
        if kind == 'sip': return pick(s.sip), .3
        if kind == 'spoon': return filt(speed(pick(s.glass)[:int(.09 * SR)], 1.5), 1500), .07
        if kind == 'place': return filt(speed(pick(s.knock)[:int(.12 * SR)], 1.5), 200, 3000), .12
        if kind == 'thunder': return pick(s.thunder), .75
        if kind == 'cloth': return rustle(.38, 250, 3200, 45), .085
        if kind == 'paper': return rustle(.45, 900, 8000, 40), .1
        if kind == 'curtain': return rustle(.95, 200, 4200, 130), .15
        if kind == 'catch': return rustle(.16, 800, 6000, 10), .11
        if kind == 'leaf': return rustle(.7, 1400, 7000, 26), .12
        if kind == 'pencil': return noise(.34, 1800, 6500, lambda u: np.sin(u * np.pi) * (.55 + .45 * np.sin(u * 41) ** 2)), .06
        if kind == 'brush': return noise(.42, 500, 3200, lambda u: np.sin(u * np.pi) ** 1.6), .075
        if kind == 'swish': return noise(.3, 300, 2400, lambda u: np.sin(u * np.pi) ** 2.2), .09
        if kind == 'flame': return noise(.8, 80, 700, lambda u: np.sin(u * np.pi) * (1 + .5 * np.sin(u * 70))), .08
        raise KeyError(kind)

def build(shots, total, out):
    B = Bank()
    n = int(total * SR) + SR
    L = np.zeros(n, np.float32); R = np.zeros(n, np.float32); wet = np.zeros(n, np.float32)
    def put(x, t, g, pan=0., rev=.12):
        a = int(t * SR); b = min(a + len(x), n)
        if a >= n or a < 0: return
        y = x[:b - a] * g
        L[a:b] += y * np.sqrt((1 - pan) / 2) * 1.41; R[a:b] += y * np.sqrt((1 + pan) / 2) * 1.41
        wet[a:b] += y * rev
    for sh in shots:
        indoor = sh.name in ('blank', 'doctor', 'count', 'notebook', 'soup', 'ask', 'storm_room', 'dawn', 'live', 'news', 'studio')
        for t, kind, g, x in sh.sfx:
            y, base = B.get(kind)
            put(y, sh.start + max(t, 0), base * g, float(np.clip((x - 960) / 1600, -.5, .5)), .18 if indoor else .06)
        d = sh.dur + .8
        for name, lv in sh.amb.items():
            cat, lo, hi, g, pick = dict(
                rain=('rain', 120, 9000, .9, 0), wind=('wind', 60, 3500, .75, 0), birds=('chirping_birds', 900, None, .28, 0),
                clock=('clock_tick', 500, 6000, .22, 0))[name]
            x = bed(cat, d, lo, hi, pick)
            if name == 'clock': x = np.clip(x * 1.0, -.6, .6)
            if indoor and name in ('rain', 'wind'): x = filt(x, None, 1600) * .8      # deraza ortidan
            x = fade(x, .5, .8)
            put(x, max(sh.start - .2, 0), lv * g * .5, -.12, 0)
            put(np.roll(x, SR // 3), max(sh.start - .2, 0), lv * g * .5, .12, 0)
    ir = rg.normal(0, 1, int(1.1 * SR)) * np.exp(-np.linspace(0, 7, int(1.1 * SR)))
    ir = filt(ir, 250, 4500); ir /= np.sqrt((ir ** 2).sum())
    r = fftconvolve(wet, ir)[:n].astype(np.float32)
    L += r * .6; R += np.roll(r, 700) * .6
    y = np.stack([L, R], 1)[:int(total * SR)]
    y = np.tanh(y * 1.1) / 1.1
    wavfile.write(out, SR, (np.clip(y, -1, 1) * 32767).astype(np.int16))
