"""Sado: original score (MIDI -> FluidSynth), sound design and mix.  python3 score.py -> audio/mix.wav"""
import os, sys, subprocess as sp, numpy as np, mido
from scipy import signal
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D); SR = 48000; rng = np.random.default_rng(4)
import re; src = open('film.py').read(); SH = eval(re.search(r'^SHOTS = (\[.*?\])$', src, re.M).group(1)); T = {}; t = 0
for k, d in SH: T[k] = t; t += round(d * 24) / 24
END = t; HIT = T['I'] + float(re.search(r'^STRIKE = ([\d.]+)', src, re.M).group(1)); N = int((END + .05) * SR)
# ------------------------------------------------------------------ score
P = dict(D2=38, A2=45)
def n(s):
    m = re.match(r'([A-G])([#b]?)(-?\d)', s); return dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)[m[1]] + dict({'#': 1, 'b': -1, '': 0})[m[2]] + 12 * (int(m[3]) + 1)
class Part:
    def __init__(s, name, prog, gain=1., pan=0., drum=False): s.name, s.prog, s.gain, s.pan, s.drum, s.ev, s.cc = name, prog, gain, pan, drum, [], []; PARTS.append(s)
    def play(s, t, notes, d, v=70):
        for q in ([notes] if isinstance(notes, (str, int)) else notes): s.ev.append((max(0, t + rng.normal(0, .006)), n(q) if isinstance(q, str) else q, d, int(np.clip(v + rng.normal(0, 3), 1, 127))))
    def swell(s, pts):                                                       # expression curve (time, 0..127)
        for (a, x), (b, y) in zip(pts, pts[1:]):
            for u in np.arange(a, b, .04): s.cc.append((u, int(x + (y - x) * (u - a) / (b - a))))
    def render(s):
        m = mido.MidiFile(ticks_per_beat=960); tr = mido.MidiTrack(); m.tracks.append(tr); ch = 9 if s.drum else 0; E = [(0, 0, mido.Message('program_change', channel=ch, program=s.prog))]
        for t, k, d, v in s.ev: E += [(t, 2, mido.Message('note_on', channel=ch, note=k, velocity=v)), (t + d, 1, mido.Message('note_off', channel=ch, note=k))]
        for t, v in s.cc: E.append((t, 0, mido.Message('control_change', channel=ch, control=11, value=min(max(v, 0), 127))))
        E.sort(key=lambda e: (e[0], e[1])); p = 0
        for t, _, x in E: k = int(round(t * 1920)); x.time = max(k - p, 0); p = max(k, p); tr.append(x)
        f = f'audio/_{s.name}'; m.save(f + '.mid'); sp.run(['fluidsynth', '-ni', '-R', '0', '-C', '0', '-g', '.6', '-r', str(SR), '-F', f + '.wav', '/usr/share/sounds/sf2/FluidR3_GM.sf2', f + '.mid'], check=True, capture_output=True); x = rd(f + '.wav', 2); os.remove(f + '.wav'); os.remove(f + '.mid'); y = np.zeros((N, 2)); k = min(N, len(x)); y[:k] = x[:k]; a = (s.pan + 1) * np.pi / 4; return y * s.gain * np.array([np.cos(a), np.sin(a)]) * 1.414
PARTS = []
def rd(f, ch=1): b = sp.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; x = np.frombuffer(b, np.float32).astype(float); return x if ch == 1 else x.reshape(-1, ch)
low = Part('low', 48, .95, .15); st = Part('str', 48, .85, -.12); hi = Part('hi', 49, .60, -.2); vio = Part('vio', 40, .30, -.25); trem = Part('trem', 44, .5, .1); vc = Part('vc', 42, .85, .25); fl = Part('fl', 73, .75, -.15); hp = Part('harp', 46, .85, .3); cel = Part('cel', 8, .55, .35); hn = Part('horn', 60, .80, .2); ch = Part('choir', 52, .55, 0); br = Part('brass', 61, .42, .1); piz = Part('pizz', 45, .9, -.1); tk = Part('taiko', 116, 1.0, 0); tim = Part('timp', 47, .85, .05); bsn = Part('bsn', 70, .8, .15); cl = Part('cl', 71, .6, -.1); cym = Part('cym', 0, .45, 0, True); pno = Part('pno', 0, .55, -.05)
A, B, C_, D_, E_, F_, G_, H_, I_, J_, K_, L_, M_ = (T[k] for k, _ in SH)
# A-B lonely: open fifths and a flute that asks a question
low.play(0, ['D2', 'A2'], C_ + .5, 58); low.swell([(0, 20), (1.8, 80), (3.4, 62), (C_, 78), (C_ + 1.2, 40)]); st.play(.8, ['D4', 'F4'], 2.6, 46); st.play(B + .2, ['C4', 'E4'], 1.4, 46); st.play(B + 1.62, ['Bb3', 'D4', 'F4'], 1.35, 54); st.swell([(.6, 10), (2.2, 70), (B, 50), (B + 1.5, 40), (B + 2.6, 95), (C_ + .2, 60)])
for q, a, d, v in ((.55, 'A4', .5, 60), (1.0, 'D5', .8, 68), (1.75, 'E5', .35, 62), (2.08, 'F5', 1.0, 72), (3.15, 'E5', .45, 60), (3.62, 'C5', .85, 56)): fl.play(q, a, d, v)
hp.play(1.0, ['D3'], 2, 50); hp.play(2.08, ['F3', 'A3'], 2, 46)
for i, q in enumerate(('F4', 'Bb4', 'D5', 'F5', 'Bb5')): hp.play(B + 1.66 + i * .085, q, 1.5, 52 + 4 * i); 
for i, q in enumerate(('F6', 'D6', 'A6', 'F6', 'D6', 'A5')): cel.play(C_ + .05 + i * .2, q, .8, 58 - 5 * i)
trem.play(C_ - .1, ['Bb4', 'D5'], .9, 48); trem.play(C_ + .8, ['A4', 'C#5'], 1.3, 44); trem.swell([(C_ - .1, 30), (C_ + .4, 80), (C_ + 1.2, 55), (D_ + .5, 15)])
# D the light is gone; then the frown
for q, a, d, v in ((.1, 'A3', .55, 70), (.6, 'G3', .35, 62), (.92, 'F3', .62, 68)): vc.play(D_ + q, a, d, v)
low.play(D_ + .1, ['D2'], 1.4, 50); tk.play(D_ + 1.62, 50, .8, 84); piz.play(D_ + 1.62, ['D3', 'A3', 'D4'], .4, 88); piz.play(D_ + 1.95, ['D3'], .3, 66); piz.play(D_ + 2.12, ['E3'], .3, 72)
# E-F small hero, big drums: 0.24 s grid
g = .235; t0 = E_ + .02; k = 0; bass = ['D3', 'D3', 'F3', 'D3', 'G3', 'D3', 'A3', 'C4']
while t0 + k * g < G_ - .08:
    q = t0 + k * g; u = k * g / (G_ - E_); piz.play(q, bass[k % 8], .2, 62 + 45 * u); 
    if k % 4 in (0, 3): tk.play(q, 45 if k % 4 else 41, .6, 62 + 55 * u)
    if q > F_: st.play(q, [bass[k % 8].replace('3', '4').replace('C4', 'C5')], g * .8, 60 + 50 * u)
    k += 1
st.swell([(D_, 90), (E_, 80), (G_, 127)]); hn.play(E_ + .62, ['D4'], .5, 78); hn.play(E_ + 1.1, ['A4'], .8, 86); hn.play(F_ + .42, ['D4', 'A4'], .32, 86); hn.play(F_ + .82, ['F4', 'C5'], .38, 92); hn.play(F_ + 1.36, ['G4', 'D5'], .44, 100); hn.play(F_ + 1.82, ['A4', 'E5'], .42, 108); br.play(F_ + 1.36, ['G3', 'D4', 'Bb4'], .44, 92); br.play(F_ + 1.82, ['A3', 'E4', 'C#5'], .42, 104)
for i in range(int(.92 / .06)): tim.play(F_ + 1.38 + i * .06, 45, .1, 45 + 4 * i)
for i, q in enumerate(('D5', 'E5', 'F5', 'G5', 'A5', 'Bb5', 'C#6')): hi.play(F_ + 1.38 + i * .128, q, .14, 70 + 7 * i)
cym.play(F_ + 1.5, 59, 1., 60)
# G deflated: bassoon goes down with him
for i, q in enumerate(('A3', 'G#3', 'G3', 'F#3', 'F3', 'E3', 'D3')): bsn.play(G_ + .80 + i * .10, q, .11, 74 - 3 * i)
piz.play(G_ + 1.53, ['D3', 'A2'], .3, 88); bsn.play(G_ + 1.86, 'D2', .32, 78)
# H defeat, heartbeat, and a chord that opens
for q, a, d, v in ((.15, 'D4', .7, 48), (.15, 'A3', 1.2, 40), (.85, 'C4', .6, 44)): pno.play(H_ + q, a, d + .4, v)
vc.play(H_ + .10, 'F3', .75, 56); vc.play(H_ + .85, 'E3', .55, 50); vc.swell([(D_, 100), (H_, 90), (H_ + 1.4, 40), (H_ + 1.9, 60), (H_ + 3.6, 110), (I_ + 1, 60)])
hi.play(H_ + 2.02, ['F5', 'C6'], 2.3, 46); hi.swell([(F_, 110), (G_, 110), (H_ + 2, 15), (H_ + 3.4, 85), (I_ + .4, 70), (I_ + 2.2, 46), (HIT - .35, 24), (HIT - .2, 0), (J_ - .5, 0), (J_ - .1, 80)]); st.play(H_ + 2.38, ['F3', 'A3', 'C4'], 1.0, 54); st.play(H_ + 3.3, ['Bb3', 'D4', 'F4'], .95, 60); st.swell([(H_ + 2.3, 25), (H_ + 3.6, 88), (I_ + .3, 60)]); low.swell([(D_, 60), (D_ + 1.5, 40), (H_ + 2.3, 40), (H_ + 3.6, 85), (I_ + 1.2, 50), (HIT - .3, 30), (HIT - .15, 0)]); low.play(H_ + 2.38, 'F2', .95, 52); low.play(H_ + 3.3, 'Bb1', 1.3, 56)
for i, q in enumerate(('A4', 'C5', 'F5', 'A5')): cel.play(H_ + 2.06 + i * .11, q, .9, 50 + 3 * i)
cl.play(H_ + 2.75, 'C5', .5, 52); cl.play(H_ + 3.2, 'D5', .3, 56); cl.play(H_ + 3.5, 'F5', .9, 60)
# I one breath
hi.play(I_ + .25, ['A5', 'E6'], 2.35, 42); low.play(I_ + .3, ['A1', 'E2'], 2.2, 44); fl.play(I_ + .9, 'E5', .55, 48); fl.play(I_ + 1.45, 'A5', .95, 52)
# J the mountain answers: D major, everyone
bar = 1.18; j = HIT + .30
def chord(t, d, lo, mid, v): low.play(t, lo, d, v); st.play(t, mid, d, v - 6); ch.play(t, mid, d, v - 14)
CH = [(['D2', 'A2'], ['D4', 'F#4', 'A4']), (['B1', 'B2'], ['D4', 'F#4', 'B4']), (['G1', 'G2'], ['D4', 'G4', 'B4']), (['A1', 'A2'], ['E4', 'A4', 'C#5'])]
low.swell([(HIT + .1, 50), (J_ + 1.2, 118), (K_ - .2, 112), (K_ + .3, 58), (L_ + .3, 66), (M_ + .3, 112), (M_ + 2.4, 88), (END - 1.6, 60), (END, 25)]); st.swell([(HIT + .1, 30), (J_ + 1.2, 120), (K_ - .2, 112), (K_ + .3, 60), (L_ + .3, 72), (M_ + .4, 118), (M_ + 2.4, 88), (END - 1.6, 62), (END, 20)]); ch.swell([(HIT, 10), (J_ + 1.3, 115), (K_ - .1, 95), (K_ + .4, 30), (L_ + 1, 50), (M_ + .4, 105), (END - 2, 60), (END, 15)])
for i in range(3): chord(j + .35 + i * bar, bar * 1.04, *CH[i], 88 + 4 * i)
for i in range(16): tim.play(J_ + .2 + i * .075, 38, .12, 34 + 5 * i)
tim.play(J_ + 1.42, [38, 45], 1.5, 112); cym.play(J_ + 1.42, 49, 3., 96); cym.play(J_ + .5, 59, 2., 46)
mel = [(0, 'D5', .55), (.55, 'E5', .30), (.84, 'F#5', .62), (1.44, 'A5', .95), (2.36, 'B5', .60), (2.94, 'A5', .55)]
for q, a, d in mel: hn.play(J_ + 1.42 - .84 + q, a.replace('5', '4'), d, 92); hi.play(J_ + 1.42 - .84 + q, a, d, 88); vio.play(J_ + 1.42 - .84 + q, a, d, 84)
hi.swell([(J_, 80), (J_ + 1.4, 124), (K_ - .1, 100), (K_ + .4, 60), (L_, 72), (M_ + .4, 122), (M_ + 2.4, 88), (END - 1.6, 58), (END, 15)])
for b in range(3):
    for i, q in enumerate((['D3', 'A3', 'D4', 'F#4', 'A4', 'D5'], ['B2', 'F#3', 'B3', 'D4', 'F#4', 'B4'], ['G2', 'D3', 'G3', 'B3', 'D4', 'G4'])[b]): hp.play(j + .35 + b * bar + i * .09, q, 1.2, 66)
# K held breath, hope
chord(K_ + .02, 1.05, ['G2'], ['B3', 'D4', 'G4'], 54); chord(K_ + 1.08, 1.25, ['A2'], ['C#4', 'E4', 'A4'], 60); fl.play(K_ + .10, 'B5', .42, 60); fl.play(K_ + .52, 'A5', .5, 58); fl.play(K_ + 1.12, 'C#6', .55, 72); fl.play(K_ + 1.66, 'E6', .65, 74)
for i, q in enumerate(('A4', 'C#5', 'E5', 'A5', 'C#6')): cel.play(K_ + 1.12 + i * .08, q, .8, 60)
# L she is there: running strings
chord(L_ + .02, 1.25, ['B1', 'F#2'], ['D4', 'F#4', 'B4'], 66); chord(L_ + 1.27, .62, ['G1', 'G2'], ['D4', 'G4', 'B4'], 78); chord(L_ + 1.88, .66, ['A1', 'A2'], ['E4', 'G4', 'C#5'], 90)
fl.play(L_ + .1, 'F#5', .55, 66); fl.play(L_ + .62, 'D5', .5, 62); hn.play(L_ + .62, 'F#4', .62, 72)
for i, q in enumerate(('D5', 'E5', 'F#5', 'G5', 'A5', 'B5', 'C#6', 'D6', 'E6')): hi.play(L_ + 1.30 + i * .135, q, .15, 66 + 5 * i); piz.play(L_ + 1.30 + i * .135, q.replace('6', '5').replace('5', '4'), .1, 60 + 3 * i)
for i in range(9): tim.play(L_ + 1.9 + i * .07, 45, .1, 36 + 6 * i)
# M home
h = M_ + .42; tim.play(h, [38, 50], 2, 100); cym.play(h, 49, 3, 72); chord(h, 1.32, ['D2', 'A2'], ['D4', 'F#4', 'A4'], 94); chord(h + 1.32, 1.1, ['G1', 'D2'], ['D4', 'G4', 'B4'], 76); chord(h + 2.42, 1.0, ['A1', 'E2'], ['C#4', 'E4', 'A4'], 66); chord(h + 3.42, 2.2, ['D2', 'A2'], ['D4', 'F#4', 'A4'], 60)
for q, a, d in ((0, 'F#5', .62), (.62, 'A5', .70), (1.32, 'B5', .55), (1.86, 'A5', .28), (2.12, 'G5', .30), (2.42, 'F#5', .5), (2.92, 'E5', .5), (3.42, 'D5', 1.8)): hi.play(h + q, a, d, 84); vio.play(h + q, a, d, 78); hn.play(h + q, a.replace('5', '4'), d, 74 if q < 2 else 54)
for b, c in enumerate((['D3', 'A3', 'D4', 'F#4', 'A4', 'D5', 'F#5'], ['G2', 'D3', 'G3', 'B3', 'D4', 'G4', 'B4'], ['A2', 'E3', 'A3', 'C#4', 'E4', 'A4'], ['D3', 'A3', 'D4', 'F#4', 'A4', 'D5', 'F#5', 'A5', 'D6'])):
    for i, q in enumerate(c): hp.play(h + (0, 1.32, 2.42, 3.42)[b] + i * .10, q, 1.6, 62)
for i, q in enumerate(('F#6', 'A6', 'D7')): cel.play(h + 3.9 + i * .26, q, 1.4, 46 - 4 * i)
# ------------------------------------------------------------------ sound design
sfx = np.zeros((N, 2)); wet = np.zeros((N, 2)); LOG = []
def add(t, x, g=1., pan=0., send=.25):
    i = int(t * SR); x = np.asarray(x) * g; j = max(0, -i); i = max(i, 0); x = x[j:max(j, j + N - i)]; a = (pan + 1) * np.pi / 4; q = x[:, None] * np.array([np.cos(a), np.sin(a)]) * 1.414; sfx[i:i + len(x)] += q; wet[i:i + len(x)] += q * send
def tt(d): return np.arange(int(d * SR)) / SR
def bp(x, lo, hi): return signal.sosfilt(signal.butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def fade(x, a=.005, b=.03): x = np.array(x); i, j = max(int(a * SR), 1), max(int(b * SR), 1); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j); return x
R = {}
def rec(f, a, b, sp_=1.):                                                   # a slice of a recorded sound from the library, peak normalised
    if f not in R: R[f] = rd(f'../../audio/sfx/{f}.mp3')
    x = R[f][int(a * SR):int(b * SR)]; x = np.interp(np.arange(0, len(x) - 1, sp_), np.arange(len(x)), x); return fade(x / (np.abs(x).max() + 1e-9), .006, .05)
def gong(d, f0=58., bright=1., seed=1):
    r = np.random.default_rng(seed); t = tt(d); x = np.zeros((len(t), 2))
    for i in range(170):
        f = f0 * (1 + .42 * i ** 1.13 * .55) * (1 + r.normal(0, .012)); 
        if f > 7000: break
        w = np.exp(-f / (900 * bright)); at = .004 + .55 * min(f / 2500, 1.) ** .8; dc = 7.5 / (1 + f / 420.); am = w * (1 if i else 1.5) * r.uniform(.4, 1.) * (.9 if i > 3 else 1.6); e = (1 - np.exp(-t / at)) * np.exp(-t / dc); b = r.uniform(.15, 1.1)
        for c in (0, 1): x[:, c] += am * e * np.sin(2 * np.pi * f * t + r.uniform(0, 6.28)) * (1 + .35 * np.sin(2 * np.pi * b * t + r.uniform(0, 6.28)))
    return x / np.abs(x).max()
def chirp(seq, vib=6.):
    o = []
    for f0, f1, d, gp in seq: t = tt(d); f = f0 * (f1 / f0) ** (t / d) * (1 + .014 * np.sin(2 * np.pi * vib * t)); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sin(ph + 1.1 * np.sin(2 * ph) * np.exp(-t * 7)) + .28 * np.sin(3 * ph) * np.exp(-t * 11) + .05 * bp(rng.normal(size=len(t)), 1500, 6000); o += [x * np.minimum(t / .018, 1) * np.minimum((d - t) / (d * .45), 1).clip(0, 1), np.zeros(int(gp * SR))]
    return np.concatenate(o)
# wind: carries the cold half, dies with his breath, returns as a soft morning air
w = rd('../../audio/sfx/wind.mp3'); w = np.tile(w / np.sqrt(np.mean(w ** 2)), 6)[:2 * N]; tv = np.arange(N) / SR; W = np.stack([w[:N], w[int(4.3 * SR):int(4.3 * SR) + N]], 1); env = np.interp(tv, [0, .5, B, C_, C_ + 1.2, D_, E_, H_, I_, I_ + 1.6, HIT + .4, K_, END - 1, END], [.0, 1., .75, 1.1, .9, .7, .55, .45, .40, .02, .03, .16, .12, 0]); sfx += W * env[:, None] * .040
for a, g_ in ((.2, .10), (1.35, .13), (2.3, .10)): add(a, rec('banners', .55 + a, 1.75 + a, 1.15), g_, -.6)
for a, g_ in ((.1, .06), (1.0, .05)): add(B + a, rec('cloak', .45, 1.25, 1.4), g_, .2)
# voice of a very small person
add(B + .35, chirp([(620, 540, .13, .05)]), .020); add(B + 1.70, chirp([(560, 640, .08, .04), (660, 1080, .20, 0)]), .055, .05); add(D_ + .35, chirp([(700, 520, .22, .05), (520, 400, .34, 0)]), .045, 0); add(D_ + 1.60, chirp([(420, 470, .07, .03), (470, 600, .14, 0)]), .055)
add(E_ + .60, rec('sand', .55, 1.25, 1.3), .12, -.3); add(E_ + .72, rec('cloak', .45, 1.25, 1.5), .11, -.2); add(E_ + 1.05, chirp([(500, 760, .12, 0)]), .045, -.2)
def hopland(t, g_, p=0): add(t, rec('steps', *((.16, .33), (.85, 1.02), (1.50, 1.73), (2.18, 2.35))[rng.integers(4)], 1.55), g_, p)
def hopair(t, g_, p=0): add(t - .03, rec('cloak', .43, 1.0, 1.9), g_, p)
for a, b in ((.42, .66), (.82, 1.10)): hopair(F_ + a, .10, .1); hopland(F_ + b, .20, .1)
add(F_ + 1.34, rec('cloak', .43, 1.25, 1.25), .20, 0); add(F_ + 1.40, chirp([(520, 880, .16, .03), (900, 1350, .42, 0)], 11), .085, 0)
# tink. then rubber on bronze
t = tt(1.6); tk_ = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((1180, 1, 5), (1890, .7, 7), (2960, .5, 10), (4310, .3, 15), (590, .35, 4))); add(G_, fade(tk_ / 2.6, .001, .1), .13, -.05, .5); add(G_, rec('fall', .15, .5, 1.3), .30, 0); add(G_ + .05, chirp([(520, 420, .10, 0)]), .06)
for a, d, f0, f1 in ((.64, .16, 900, 1150), (.96, .46, 760, 1350)): t = tt(d); f = f0 * (f1 / f0) ** (t / d) * (1 + .03 * np.sin(2 * np.pi * 31 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.tanh(2.2 * np.sin(ph) + .8 * np.sin(2.01 * ph)) * (.6 + .4 * np.sign(np.sin(2 * np.pi * 47 * t))); add(G_ + a, fade(bp(x, 600, 4500), .02, .05), .030, -.05, .4)
add(G_ + 1.45, rec('steps', .16, .33, 1.3), .20); add(G_ + 1.84, rec('kneel', .33, .70, 1.35), .16); add(G_ + 1.86, chirp([(430, 330, .13, 0)]), .05)
# H: heart inside the bronze
add(H_ + .30, rec('breath', 0., .45, 1.5), .10); add(H_ + .55, chirp([(560, 380, .5, 0)], 4), .032)
hum = gong(3.2, 72, .22, 5).mean(1)
for i, (a, g_) in enumerate(((1.42, .30), (2.38, .36), (3.30, .42))): add(H_ + a, rec('heart', .74, 1.12), g_, 0, .1); add(H_ + a + .04, fade(hum, .02, .6), .030 + .014 * i, 0, .6); add(H_ + a + .23, fade(hum[:int(2.6 * SR)], .02, .6), .018 + .009 * i, 0, .6)
add(H_ + 2.05, chirp([(520, 600, .07, .03), (620, 900, .13, 0)]), .055); add(H_ + 3.5, chirp([(560, 720, .16, 0)]), .035)
# I: one breath in, one palm
add(I_ + .75, rec('breath', 1.24, 1.64, .62), .12); add(I_ + 2.45, rec('breath', 2.76, 3.22, 1.1), .10); add(I_ + .55, rec('heart', .74, 1.12), .20, 0, .1); add(I_ + 1.45, rec('heart', .74, 1.12), .15, 0, .1); add(HIT - .16, rec('cloak', .43, .85, 1.6), .12)
G = gong(9., 55, 1., 1); i = int(HIT * SR); m = min(len(G), N - i); g1 = G[:m] * np.interp(np.arange(m) / SR, [0, 3.2, 9], [1, .62, .15])[:, None]; sfx[i:i + m] += g1 * .40; wet[i:i + m] += g1 * .16
t = tt(1.8); add(HIT, np.sin(2 * np.pi * np.cumsum(44 + 50 * np.exp(-t * 18)) / SR) * np.exp(-t * 2.8), .42, 0, .1); add(HIT, fade(rec('strike', .34, .60, .8), .001, .05), .10)
x = bp(rng.normal(size=int(3.2 * SR)), 90, 900); q = np.arange(len(x)) / SR; add(HIT + .15, x * np.interp(q, [0, .5, 3.2], [0, 1, 0]) ** 2, .10, .2, .3)     # the wave leaving over the clouds
add(J_ + 1.12, chirp([(620, 900, .12, 0)]), .02, -.5); hopland(J_ + 1.31, .06, -.5)
# K-L-M
add(K_ + .55, chirp([(560, 620, .1, 0)]), .030); add(K_ + 1.06, chirp([(600, 700, .07, .03), (760, 1280, .24, 0)]), .070)
add(L_ + .95, chirp([(700, 980, .10, .04), (980, 860, .16, .06), (860, 1180, .20, 0)]), .075, -.05)
for a in (.18, .60, 1.02, 1.42): add(L_ + a, rec('steps', 1.50, 1.73, .95), .09, .15, .3)
for a, b in ((1.30, 1.60), (1.72, 2.02)): hopair(L_ + a, .10); hopland(L_ + b, .15)
hopair(L_ + 2.14, .12); add(M_ + .41, rec('fall', .15, .6, 1.05), .16); add(M_ + .44, rec('cloak', .43, 1.25, .9), .14); add(M_ + .62, chirp([(640, 520, .16, .05), (540, 470, .30, 0)], 5), .050, -.1); add(M_ + 1.55, rec('breath', 1.24, 1.64, .85), .06); add(M_ + 2.6, chirp([(300, 330, .22, .05), (340, 280, .42, 0)], 5), .035, .1)
# ------------------------------------------------------------------ mix
def reverb(x, secs, lp, pre=.018):
    r = np.random.default_rng(9); t = tt(secs); o = np.zeros_like(x)
    for c in range(2): h = r.normal(size=len(t)) * np.exp(-6.9 * t / secs); h = signal.sosfilt(signal.butter(1, lp, 'low', fs=SR, output='sos'), h); h = signal.sosfilt(signal.butter(1, 160, 'high', fs=SR, output='sos'), h); h = np.r_[np.zeros(int(pre * SR)), h]; h /= np.sqrt((h ** 2).sum()); o[:, c] = signal.oaconvolve(x[:, c], h)[:len(x)]
    return o
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex: S = list(ex.map(lambda p: p.render(), PARTS))
    mu = sum(S); mu = mu + .42 * reverb(mu, 2.6, 5200); mu *= .50 / np.abs(mu).max()
    duck = np.interp(tv, [HIT - .3, HIT - .12, HIT + .25, HIT + 1.0], [1, 0.15, .35, 1.]); gap = np.interp(tv, [G_ - .02, G_, G_ + .55, G_ + .7], [1, .18, .18, 1.]); mu *= (duck * gap * np.interp(tv, [L_, L_ + 2.3, M_ + 2.6, END - 1.5], [1.1, 1.75, 1.55, 1.35]))[:, None]
    mix = mu * 1.05 + sfx * .95 + reverb(wet, 1.9, 4200) * .8; mix = signal.sosfilt(signal.butter(2, 28, 'high', fs=SR, output='sos'), mix, axis=0); mix *= np.interp(tv, [0, .25, END - .9, END], [0, 1, 1, 0])[:, None]
    import wave
    def save(f, a):
        with wave.open(f, 'w') as q: q.setnchannels(2); q.setsampwidth(3); q.setframerate(SR); d = (np.clip(a, -1, 1) * 8388607).astype(np.int32); q.writeframes(d.reshape(-1, 1).view(np.uint8).reshape(-1, 4)[:, :3].tobytes())
    mix *= .8 / np.abs(mix).max(); save('audio/raw.wav', mix)
    j = sp.run(['ffmpeg', '-hide_banner', '-i', 'audio/raw.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', j)[-1]); gain = -16 - I
    sp.run(['ffmpeg', '-y', '-v', 'error', '-i', 'audio/raw.wav', '-af', f'volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.80:attack=4:release=120:level=false,aresample=48000', '-c:a', 'pcm_s24le', 'audio/mix.wav'], check=True)
    j = sp.run(['ffmpeg', '-hide_banner', '-i', 'audio/mix.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; print('raw', I, 'gain', gain, [re.findall(k + r':\s+(-?[\d.]+)', j)[-1] for k in ('I', 'LRA', 'Peak')], 'len', END); os.remove('audio/raw.wav')
    f = np.sqrt(np.mean(mix[:len(mix) // 4800 * 4800].reshape(-1, 4800 * 2) ** 2, 1)); print('level per 0.5 s dB:', ' '.join('%d' % (20 * np.log10(f[i:i + 5].mean() + 1e-6)) for i in range(0, len(f), 5)))
