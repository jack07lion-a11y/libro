"""Sound track of the film: every natural sound on its millisecond, plus the voices.   python3 mix.py
Cues are (shot, seconds into the shot, sound, dB, pan -1..1, options). cues.json is what the animation follows
(hooves, lightning, steps, fall of the grain), so picture and sound share the same times."""
import os, sys, json, subprocess as sp, numpy as np
from scipy.signal import oaconvolve as fftconvolve, butter, sosfilt
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '../src'); import shots
SR = 48000; T0, END = shots.starts(); N = int(END * SR); LEN = {s['id']: s['sec'] for s in shots.SHOTS}
rng = np.random.default_rng(3)
def load(f):
    b = sp.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).astype(np.float64)
def level(x, w=.3):                                   # loudest 0.3 s
    n = min(len(x), int(w * SR)); c = np.cumsum(np.r_[0, x * x]); return np.sqrt((c[n:] - c[:-n]).max() / n)
SFX = {}
for f in os.listdir('sfx'):
    x = load('sfx/' + f); x = sosfilt(butter(2, 28, 'hp', fs=SR, output='sos'), x); SFX[f[:-4]] = x * 10 ** (-20 / 20) / level(x)
def filt(x, lp=None, hp=None):
    if lp: x = sosfilt(butter(2, lp, 'lp', fs=SR, output='sos'), x)
    if hp: x = sosfilt(butter(2, hp, 'hp', fs=SR, output='sos'), x)
    return x
def speed(x, r): return x if r == 1 else np.interp(np.arange(0, len(x) - 1, r), np.arange(len(x)), x)
def ir(sec, lp, seed):
    r = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    h = filt(r.normal(size=(2, n)) * np.exp(-6.9 * t / sec), lp, 180); h[:, :int(.012 * SR)] = 0; return h / np.sqrt((h ** 2).sum(1, keepdims=True))
HALL, FIELD = ir(1.9, 3800, 1), ir(1.1, 2200, 2)
bus = dict(bed=np.zeros((2, N)), sfx=np.zeros((2, N)), vo=np.zeros((2, N))); send = dict(hall=np.zeros(N), field=np.zeros(N)); LOG = []
def put(x, t, db=0, pan=0, to='sfx', fi=.004, fo=.03, hall=0, field=0):
    x = x.copy(); a, b = int(min(fi, len(x) / SR / 2) * SR), int(min(fo, len(x) / SR / 2) * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a))
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b))
    x *= 10 ** (db / 20); i = int(round(t * SR)); j = max(0, -i); x = x[j:N - i]; i = max(i, 0); s = slice(i, i + len(x)); p = (pan + 1) * np.pi / 4
    bus[to][0, s] += x * np.cos(p) * 1.414; bus[to][1, s] += x * np.sin(p) * 1.414
    if hall: send['hall'][s] += x * hall
    if field: send['field'][s] += x * field
def bed(name, t0, t1, db, fi=.4, fo=.4, lp=None, off=0, pan=0, r=1, hall=0):          # looped, two decorrelated reads for width
    x = speed(filt(SFX[name], lp), r); n = int((t1 - t0) * SR); c = int(.5 * SR)
    y = x.copy(); y[:c] = x[:c] * np.linspace(0, 1, c) ** .5 + x[-c:] * np.linspace(1, 0, c) ** .5; y = y[:-c]
    for k, side in ((0, -.75), (len(y) // 2, .75)):
        put(np.take(y, np.arange(n) + k + int(off * SR), mode='wrap'), t0, db - 3, np.clip(side + pan, -1, 1), 'bed', fi, fo, hall)
    LOG.append((t0, name, 'fon', round(t1 - t0, 2)))
def cue(shot, at, name, db, pan=0, r=1, lp=None, hp=None, start=0, dur=None, **k):
    x = SFX[name][int(start * SR):]; x = x[:int(dur * SR)] if dur else x; x = filt(speed(x, r), lp, hp)
    put(x, T0[shot] + at, db, pan, **k); LOG.append((round(T0[shot] + at, 3), name, shot, round(len(x) / SR, 2)))
def onset(name, th=.5):                               # first strong hit inside a take
    x = np.abs(SFX[name]); return np.argmax(x > th * x.max()) / SR
S = lambda s, d=0: T0[s] + d
E_ = lambda s: T0[s] + LEN[s]

# ---------- 1. storm and chase (black opening .. s08)
bed('rain', 0, E_('s11') + .3, -9, 1.6, .6); bed('wind', 0, E_('s08'), -9, 2.2, 1.2); bed('wind', S('s09'), E_('s11') + .2, -15, 1, .5)
FLASH = dict(s01=.70, s07=1.0, s25=.25)
cue('s01', -2.2, 'thunder_far', -12, -.4, fi=.8, field=.2)
cue('s01', FLASH['s01'] - onset('thunder_near', .4) + .04, 'thunder_near', 2, .15, field=.25)
bed('gallop', S('s01', .2), E_('s01'), -12, .9, .1, lp=2600); bed('cavalry', S('s01', 1.4), E_('s01'), -14, 1.6, .15, lp=1100)
STRIDE = .48; HOOF = [0, .11, .19, .30]               # four beats of the gallop; the horse animation uses the same clock
def hooves(a, b, db, amp=1):
    t, k = a, 0
    while t < b:
        for j, h in enumerate(HOOF):
            if t + h < b:
                put(speed(SFX['hoof_splash'][int(.185 * SR):int(.75 * SR)], rng.uniform(.82, 1.12)), t + h - .018, db + rng.uniform(-2, 1) - (j == 1) * 2, (.25, -.25, .3, -.3)[j] * amp, fo=.2)
                LOG.append((round(t + h, 3), 'hoof', 'tuyoq', .6))
        t += STRIDE; k += 1
hooves(S('s02', .06), E_('s02'), -5, 1.6); bed('gallop', S('s02'), E_('s02'), -7, .05, .05); bed('cavalry', S('s02'), E_('s02'), -13, .05, .05, lp=1300)
bed('gallop', S('s03'), E_('s03'), -6, .05, .05); cue('s03', 0, 'horse_breath', -7, .35, dur=2.5); cue('s03', .05, 'cloak', -7, -.4, start=1.1, dur=2.4); bed('harness', S('s03'), E_('s03'), -14, .05, .1)
bed('cavalry', S('s04'), E_('s04'), 3, .3, .05, off=6.5); bed('harness', S('s04'), E_('s04'), -7, .3, .05); bed('torch', S('s04'), E_('s04'), -6, .3, .05)
bed('torch', S('s05'), E_('s05'), -2, .04, .04, off=2.3); bed('cavalry', S('s05'), E_('s05'), -4, .04, .04, off=8, lp=1800); cue('s05', .1, 'horse_breath', -5, -.3, start=.9, dur=1.6, r=.88); bed('harness', S('s05'), E_('s05'), -10, .04, .04, off=2)
bed('cavalry', S('s06'), E_('s06'), 0, .05, .3, lp=900, off=3); cue('s06', .2, 'thunder_far', -9, .4, field=.3)
bed('gallop', S('s07'), E_('s07'), -6, .1, 1, lp=1800); cue('s07', FLASH['s07'] - onset('thunder_near', .4) + .04, 'thunder_near', 0, -.3, field=.3, r=.93)
cue('s08', .35, 'neigh', -6, .25, field=.35); cue('s08', 1.9, 'horse_walk', -14, .4, start=2, dur=2.2, fo=.8)
# ---------- 2. the search (s09 .. s11)
bed('torch', S('s09'), E_('s11'), -12, .3, .4); cue('s09', 0, 'soldiers', -9, -.2, dur=6.6, fo=1.2); cue('s09', .8, 'horse_walk', -15, .6, start=1, dur=4, fo=1)
cue('s10', .35 - onset('kneel'), 'kneel', -5, .1); bed('torch', S('s10'), E_('s10'), -6, .1, .2, off=2)
cue('s11', .1, 'steps', -11, 0, dur=1.5, fo=.3); cue('s11', 3.0, 'draw', -13, .5, fo=.5); cue('s11', 6.0, 'soldiers', -10, 0, start=2, dur=3, fo=1.4, lp=2500)
# ---------- 3. inside the ruin (s12 .. s17)
bed('ruin', S('s12', -.2), E_('s17'), -10, .5, .5); bed('rain', S('s12'), E_('s17'), -22, .5, .6, lp=700); bed('ruin', S('s19'), S('s25'), -12, .8, .1, off=5); bed('rain', S('s19'), S('s25'), -24, .8, .1, lp=700)
cue('s12', .5, 'thunder_far', -17, .5, lp=400, hall=.2); cue('s12', .6, 'breath', -12, 0, hall=.25, dur=3.2, fo=.8)
cue('s13', .1, 'breath', -6, 0, start=2.4, dur=3.2, hall=.15, fo=.4); cue('s13', .8, 'soldiers', -17, -.7, lp=800, dur=6, fo=1.5, hall=.3); bed('heart', S('s13', 1), E_('s15'), -17, 1.5, 1)
cue('s14', .15 + -0.9, 'grip', -8, .15, start=.6, hall=.2); cue('s14', 4.0, 'breath', -10, 0, start=4.2, dur=1.2, hall=.15, fo=.4)
cue('s15', 4.05, 'ant', -14, .3, dur=1.6, fi=.3, fo=.2)
cue('s16', 0, 'ant', -8, .1, start=1, dur=6, fi=.05, fo=.1); cue('s16', 1.2, 'sand', -17, .2)
cue('s17', 0, 'ant', -8, -.1, start=5.5, dur=2.4, fi=.03); cue('s17', 2.0, 'sand', -6, 0, dur=1.2, fo=.4)
# ---------- 4. the fall and the climb (s18 .. s21)
DROP = 1.55
cue('s18', 0, 'fall', -10, 0, dur=1.9, fo=.5); cue('s18', DROP - onset('grain'), 'grain', -13, .05, hall=.5, fo=.3); bed('heart', S('s18', 1.7), E_('s19'), -10, .3, .4)
cue('s19', .9, 'ant', -10, .1, start=2, dur=2.1, fi=.4)
cue('s20', 0, 'ant', -11, .15, start=1.5, dur=4.5, fi=.05, fo=.8); bed('wind', S('s20'), E_('s21'), -20, 1.5, .8, lp=900)
bed('heart', S('s21'), E_('s24'), -13, 1, .1, r=1.12); cue('s21', 3.9, 'grip', -7, .1, start=1.4, dur=1.1, hall=.2)
# ---------- 5. face to face (s22 .. s25)
bed('torch', S('s22', -.3), S('s25'), -13, .5, .05, hall=.1); cue('s22', -.75, 'steps', -8, 0, dur=2.6, hall=.45, fo=.4)
cue('s23', .0, 'stand', -5, 0, start=.5, hall=.2); cue('s24', .25, 'draw', -8, .5, hall=.35, fo=.4); cue('s24', 1.2, 'soldiers', -15, .4, dur=2.4, hall=.25, fo=.1)
cue('s25', FLASH['s25'] - onset('thunder_near', .4) + .02, 'thunder_near', 1, 0, dur=1.9, fo=1, hall=.2); cue('s25', .55 - onset('clash'), 'clash', 4, 0, hall=.7, fo=1.5)
# ---------- 6. years later (s26 .. s29)
bed('fires', S('s26', -.9), END, -11, 1.4, 3.2); bed('banners', S('s26'), END, -14, 1.2, 3); bed('host', S('s26', .5), E_('s29') - 2.5, -15, 2, 2.2)
cue('s26', 0, 'horse_walk', -5, -.05, fo=.8, fi=.3); cue('s27', 2.9, 'horse_walk', -15, .4, start=5, fo=.8)
cue('s28', .3, 'neigh', -14, -.7, start=1.9, lp=1500, field=.5); bed('fires', S('s28', -.2), S('s29', .4), -4, .8, .8, off=4); bed('banners', S('s28'), S('s29', .4), -7, .8, .6, off=3); cue('s28', .1, 'cloak', -8, .4, start=1, dur=3, fo=.6); bed('wind', S('s28'), END, -17, 1.5, 3)
cue('s29', 4.6, 'thunder_far', -5, 0, fo=2, hall=.3)                       # title on black
# ---------- voices
VO = [('s09', .35, 's09_navkar', -1, .3, 0, .3), ('s11', .4, 's11_sardor', 0, 0, 0, .2), ('s14', .3, 's14_temur', -1, 0, .1, 0), ('s15', .3, 's15_temur', -1, 0, .1, 0), ('s16', .4, 's16_temur', -2, 0, .1, 0), ('s17', .35, 's17_temur', -2, 0, .1, 0),
      ('s20', .4, 's20_temur', -1, 0, .1, 0), ('s21', .3, 's21_temur', -1, 0, .1, 0), ('s22', .5, 's22_sardor', 0, .05, .3, 0), ('s23', .7, 's23_temur', 0, 0, .2, 0), ('s24', .5, 's24_temur', 0, -.1, .2, 0),
      ('s26', .7, 's26_temur_qari', 0, 0, .1, 0), ('s27', .6, 's27_temur_qari', 0, 0, .1, 0), ('s29', .8, 's29_temur_qari', 1, 0, .1, 0)]
for s, at, f, db, pan, h, fd in VO:
    x = load(f'lines/{f}.wav'); put(x, S(s, at), db, pan, 'vo', hall=h, field=fd); LOG.append((round(S(s, at), 3), f, s, round(len(x) / SR, 2)))
    assert at + len(x) / SR < LEN[s] + .05, (f, 'longer than its shot')
# ---------- mix
def rev(x, h): return np.stack([fftconvolve(x, h[c])[:N] for c in (0, 1)])
wet = rev(send['hall'], HALL) * .55 + rev(send['field'], FIELD) * .5
e = np.abs(bus['vo']).sum(0); k = int(.05 * SR); e = fftconvolve(e, np.ones(k) / k, 'same') > .01                    # beds and effects step back under speech
n = int(.35 * SR); duck = np.clip(fftconvolve(np.pad(e.astype(float), n, 'edge'), np.hanning(n) / np.hanning(n).sum(), 'same')[n:-n], 0, 1)
nat = bus['bed'] * (1 - .42 * duck) + bus['sfx'] * (1 - .30 * duck)
def out(x, name, lufs):
    x = np.tanh(x * 1.0); p = f'/tmp/_{name}.wav'
    sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', p], input=x.T.astype(np.float32).tobytes(), check=True)
    m = sp.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; I = float(m.rsplit('I:', 1)[1].split('LUFS')[0])
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-af', f'volume={lufs - I}dB,alimiter=limit=.84:level=false:attack=3:release=80', '-ar', str(SR), '-b:a', '256k', f'listen/{name}.mp3'], check=True); print(name, 'was', I)
out(nat + bus['vo'] + wet, '5_film_ovozi_toliq', -17); out(bus['bed'] + bus['sfx'] + wet, '6_faqat_tabiiy', -19)
json.dump(dict(head=shots.HEAD, end=END, shots=T0, flash=FLASH, stride=STRIDE, hoof=HOOF, drop=DROP, cues=[dict(t=a, sound=b, shot=c, sec=d) for a, b, c, d in sorted(LOG, key=lambda q: q[0])]), open('cues.json', 'w'), indent=0)
print(len(LOG), 'cues', END)
