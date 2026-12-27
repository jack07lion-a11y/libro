"""Ovoz: o'zimizning musiqa (MIDI -> FluidSynth) + kadrga aniq mos tabiiy tovushlar (fizik modal sintez). python3 sound.py chiqish.wav"""
import numpy as np, mido, subprocess, sys, os, scipy.signal as sg
from scipy.io import wavfile
SR = 48000; DUR = 10.0; N = int(SR * DUR); S_ = '/tmp/claude-0/s/266285049041/scratchpad/'; g = np.random.default_rng(7); f2s = lambda f: f / 24
BEAT = 13 / 24  # walking step = one beat (110.8 bpm); beat 0 at the first heel strike, frame 79
T0 = f2s(79)
# ---------- musiqa ----------
def music():
    m = mido.MidiFile(ticks_per_beat=960); tk = mido.MidiTrack(); m.tracks.append(tk); tk.append(mido.MetaMessage('set_tempo', tempo=500000)); E = []
    INS = dict(pizz=(0, 45, 64, 88), cel=(1, 8, 84, 78), cla=(2, 71, 74, 86), bas=(3, 70, 50, 84), str=(4, 48, 60, 74), glo=(5, 9, 95, 76), xyl=(6, 13, 40, 74), tub=(7, 58, 60, 80), hrn=(8, 60, 80, 66), har=(10, 46, 88, 80), flu=(11, 73, 90, 74), gtr=(12, 24, 44, 78))
    for c, p, pan, vol in INS.values(): E += [(0, mido.Message('program_change', channel=c, program=p)), (0, mido.Message('control_change', channel=c, control=10, value=pan)), (0, mido.Message('control_change', channel=c, control=7, value=vol)), (0, mido.Message('control_change', channel=c, control=91, value=0))]
    def n(i, t, p, d, v): t += g.normal(0, .004); c = INS[i][0]; E.append((max(0, t), mido.Message('note_on', channel=c, note=p, velocity=int(np.clip(v + g.normal(0, 3), 1, 127))))); E.append((t + d, mido.Message('note_off', channel=c, note=p)))
    def dr(t, p, v): E.append((max(0, t), mido.Message('note_on', channel=9, note=p, velocity=int(v)))); E.append((t + .1, mido.Message('note_off', channel=9, note=p)))
    # wake-up: sleepy music box in F, one question
    for t, p, v in ((.10, 77, 50), (.45, 81, 46), (.80, 84, 52), (1.02, 86, 44)): n('cel', t, p, .9, v); n('glo', t, p, .7, v - 18)
    for p in (53, 60, 65, 69): n('str', .05, p, 1.45, 34)
    for i, p in enumerate((60, 64, 67, 70, 72, 76, 79, 82)): n('har', f2s(35) + i * .034, p, .8, 56 + i * 4)  # stretch up
    for p in (53, 65, 69, 72, 77): n('pizz', f2s(43), p, .3, 92)
    n('tub', f2s(43), 41, .25, 84); n('cel', f2s(43), 89, .6, 80); dr(f2s(43), 81, 62)
    for t, p in ((50, 72), (53, 74), (56, 69)): n('cla', f2s(t), p, .13, 66)
    for i, p in enumerate((60, 62, 64, 65, 67)): n('pizz', f2s(66) + i * .108, p, .1, 58 + i * 7)
    # walk: jaunty tune, tuba on the left foot, chords between steps
    B = lambda b: T0 + b * BEAT
    CH = [(41, (65, 69, 72)), (48, (64, 67, 70)), (41, (65, 69, 72)), (46, (65, 70, 74)), (48, (64, 67, 70)), (48, (64, 70, 72))]
    for b, (r, c) in enumerate(CH):
        n('tub', B(b), r, .2, 86); n('pizz', B(b), r + 12, .15, 84); [n('gtr', B(b + .5), p, .11, 62) for p in c]; [n('pizz', B(b + .5), p, .1, 52) for p in c]; dr(B(b), 36, 46); dr(B(b + .5), 38 if b % 2 else 37, 34); dr(B(b), 70, 34); dr(B(b + .5), 70, 46); dr(B(b + .33), 70, 22)
    sw = [(0, 77, .3), (.67, 76, .15), (1, 77, .3), (1.5, 79, .2), (2, 81, .45), (2.67, 77, .15), (3, 82, .3), (3.5, 81, .15), (4, 79, .3), (4.5, 76, .2), (4.83, 77, .1), (5, 79, .35)]
    for b, p, d in sw: n('cla', B(b), p, d * BEAT * 1.6, 88); n('xyl', B(b), p, .1, 60); n('flu', B(b), p + 12, d * BEAT * 1.4, 48)
    for b, p in ((0, 65), (2, 69), (4, 70)): n('str', B(b), p, BEAT * 1.9, 42); n('str', B(b), p - 5, BEAT * 1.9, 38)
    # surprise: held breath, then the hello
    for p in (59, 65, 68, 74): n('str', f2s(147), p, .42, 58); n('flu', f2s(151), 86, .16, 58)
    for i, p in enumerate((72, 74, 76, 79)): n('har', f2s(157) + i * .05, p, .5, 60 + 6 * i)
    A = f2s(165); 
    for p in (53, 60, 65, 69): n('str', A, p, .85, 62)
    n('hrn', A, 60, .35, 62); n('hrn', A + .4, 65, .5, 68); n('cla', A, 77, .2, 78); n('cla', A + .27, 81, .15, 78); n('cla', A + .4, 84, .4, 84)
    H = f2s(188)  # snap of the salute: final cadence to the wave
    for p in (48, 60, 64, 67, 70): n('str', H - .42, p, .4, 64); n('pizz', H - .42, p, .2, 74)
    W = f2s(194); [n('str', W, p, 1.45, 72) for p in (53, 60, 65, 69, 77)]; [n('hrn', W, p, 1.2, 66) for p in (53, 60, 65)]; n('tub', W, 41, .6, 88); dr(W, 49, 44); dr(W, 36, 62); [n('har', W + i * .03, p, 1.2, 70) for i, p in enumerate((65, 69, 72, 77, 81, 84, 89))]
    for t, p in ((0, 89), (.24, 88), (.48, 89), (.72, 93), (.96, 96)): n('glo', W + t, p, .6, 76); n('cel', W + t, p - 12, .5, 70)
    e = f2s(231)
    for p in (41, 53, 65, 69, 72): n('pizz', e, p, .3, 92)
    n('tub', e, 41, .2, 90); n('xyl', e, 89, .1, 78); n('cel', e, 89, .4, 82); dr(e, 81, 50)
    E.sort(key=lambda x: x[0]); last = 0
    for t, msg in E: k = int(round(t * 1920)); msg.time = k - last; last = k; tk.append(msg)
    m.save(S_ + 'm.mid'); subprocess.run(['fluidsynth', '-ni', '-g', '.8', '-R', '0', '-C', '0', '-r', str(SR), '-F', S_ + 'm.wav', '/usr/share/sounds/sf2/FluidR3_GM.sf2', S_ + 'm.mid'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); r, x = wavfile.read(S_ + 'm.wav'); x = x.astype(np.float32) / 32768; x = np.vstack([x, np.zeros((N, 2), np.float32)])[:N]; return x
def room(x, t60=.9, mix=.2, pre=.012, lo=300, hi=6500):
    n = int(SR * t60 * 1.2); t = np.arange(n) / SR; ir = np.random.default_rng(3).normal(size=(n, 2)) * np.exp(-6.9 * t / t60)[:, None]; b = sg.butter(2, [lo, hi], 'band', fs=SR, output='sos'); ir = sg.sosfilt(b, ir, axis=0); ir[:int(.004 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0)); w = np.stack([sg.fftconvolve(x[:, i], ir[:, i])[:len(x)] for i in (0, 1)], 1); p = int(pre * SR); w = np.vstack([np.zeros((p, 2)), w])[:len(x)]; return x + mix * w
# ---------- tovushlar ----------
def modes(fr, dec, amp, d=.6, hit=.0008):
    t = np.arange(int(SR * d)) / SR; x = sum(a * np.exp(-t / k) * np.sin(2 * np.pi * f * t + g.uniform(0, 6)) for f, k, a in zip(fr, dec, amp)); return x * np.clip(t / hit, 0, 1)
def nz(d, lo, hi, env): x = g.normal(size=int(SR * d)); x = sg.sosfilt(sg.butter(2, [lo, hi], 'band', fs=SR, output='sos'), x); t = np.linspace(0, 1, len(x)); return x / (np.abs(x).max() + 1e-9) * env(t)
def boot(v=1.):  # suede boot on a wooden desk with paper
    f = g.uniform(.94, 1.06); x = modes(np.array([92, 148, 236, 410, 690]) * f, [.05, .045, .03, .018, .010], [1, .8, .5, .25, .12], .3); y = nz(.09, 250, 2600, lambda t: np.exp(-t * 9)); x[:len(y)] += .35 * y; z = nz(.06, 2500, 8000, lambda t: np.exp(-t * 7)); x[600:600 + len(z)] += .06 * z; return x * v
def clank(v=1., b=1.):  # small loose metal parts
    k = g.uniform(.9, 1.1) * b; x = modes(np.array([1180, 1930, 2870, 4210, 6050]) * k, [.045, .035, .03, .02, .012], [.6, .5, .4, .3, .15], .25, .0004); y = np.zeros(len(x)); o = int(g.uniform(.018, .035) * SR); y[o:] = x[:-o] * .4; return (x + y) * v
def ting(f=2350, v=1., wob=5.5):  # antenna wire
    t = np.arange(int(SR * 1.1)) / SR; w = 1 + .018 * np.exp(-t * 4) * np.sin(2 * np.pi * wob * t); ph = 2 * np.pi * np.cumsum(f * w) / SR; return v * (np.sin(ph) * np.exp(-t / .22) + .5 * np.sin(ph * 2.76) * np.exp(-t / .09) + .25 * np.sin(ph * 5.4) * np.exp(-t / .04)) * np.clip(t / .001, 0, 1)
def boing(v=1., f0=190, d=.55):
    t = np.arange(int(SR * d)) / SR; f = f0 * (1 + .9 * np.exp(-t * 7)) * (1 + .10 * np.exp(-t * 3) * np.sin(2 * np.pi * 15 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; return v * np.exp(-t * 7) * (np.sin(ph) + .55 * np.sin(2.02 * ph) + .3 * np.sin(3.9 * ph)) * np.clip(t / .003, 0, 1)
def servo(d, f0, f1, v=1.):  # soft geared motor
    t = np.linspace(0, 1, int(SR * d)); f = f0 + (f1 - f0) * (t * t * (3 - 2 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sin(ph) + .5 * np.sin(2 * ph) + .28 * np.sin(3 * ph + .6 * np.sin(ph / 7)) + .12 * sg.sawtooth(ph * 4); x *= 1 + .35 * np.sin(ph / 9); return v * sg.sosfilt(sg.butter(2, 3800, fs=SR, output='sos'), x) * np.sin(np.pi * t) ** .5
def shutter(v=1.): x = np.zeros(int(.12 * SR)); a = modes([2600, 3900, 6100], [.012, .010, .006], [.6, .5, .3], .05, .0003); x[:len(a)] += a; o = int(.022 * SR); x[o:o + len(a)] += .7 * a; return x * v
def creak(d, f0, f1, v=1.):
    t = np.linspace(0, 1, int(SR * d)); r = f0 + (f1 - f0) * t; p = (np.cumsum(r) / SR) % 1; im = np.diff(p, prepend=p[0]) < 0; e = im * g.uniform(.5, 1, len(t)); k = modes([640, 1110, 1730, 2600], [.006, .005, .004, .003], [1, .7, .5, .3], .03, .0002); return v * sg.fftconvolve(e, k)[:len(t)] * np.sin(np.pi * t) ** .7
def voice(seq, v=1.):
    """little robot voice: sung syllables through mouth resonances. seq: (duration, pitch0, pitch1, F1, F2)"""
    out = []; ph0 = 0.
    P = np.concatenate([np.linspace(a, b, int(SR * d)) for d, a, b, _, _ in seq]); F1 = np.concatenate([np.full(int(SR * d), x) for d, _, _, x, _ in seq]); F2 = np.concatenate([np.full(int(SR * d), x) for d, _, _, _, x in seq]); E = np.concatenate([np.sin(np.pi * np.linspace(0, 1, int(SR * d))) ** .45 if a > 0 else np.zeros(int(SR * d)) for d, a, *_ in seq]); k = np.ones(900) / 900; F1, F2, P = (np.convolve(np.pad(x, 900, 'edge'), k, 'same')[900:-900] for x in (F1, F2, P)); t = np.arange(len(P)) / SR; P = P * (1 + .012 * np.sin(2 * np.pi * 6.2 * t)); ph = 2 * np.pi * np.cumsum(P) / SR; x = np.zeros(len(P))
    for h in range(1, 22): fh = P * h; A = (1 / (1 + ((fh - F1) / 130) ** 2) + .7 / (1 + ((fh - F2) / 190) ** 2) + .25 / (1 + ((fh - 3300) / 350) ** 2) + .03) / h ** .35 * (fh < 9000); x += A * np.sin(h * ph)
    x = x * E; x = .8 * x + .2 * x * np.sin(2 * np.pi * 70 * t); return v * x / np.abs(x).max()
def foley():
    X = np.zeros((N + SR * 2, 2))
    def put(fr, x, pan=0., v=1.): i = int(f2s(fr) * SR); a = (pan + 1) * np.pi / 4; X[i:i + len(x), 0] += x * v * np.cos(a) * 1.41; X[i:i + len(x), 1] += x * v * np.sin(a) * 1.41
    # morning room: birds behind the glass, clock
    amb = nz(DUR, 120, 900, lambda t: 1 + 0 * t); put(0, amb, -.3, .010)
    for fr, k in ((3, 0), (27, 1), (58, 2), (96, 0), (141, 1), (170, 2), (212, 0)):
        for j in range(3 + k): t = np.arange(int(.075 * SR)) / SR; f = 3600 + 500 * k + 900 * np.sin(2 * np.pi * (9 + 3 * k) * t + j); put(fr + j * 2.6, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / .075) ** 2, -.75, .011)
    for i, fr in enumerate(range(6, 66, 12)): put(fr, modes([1900 - 260 * (i % 2), 3300, 5200], [.012, .008, .005], [1, .5, .3], .06, .0003), .55, .028)
    # awakening
    put(14, ting(2350, 1.), .05, .15); put(24, ting(2620, .6, 8), .05, .10); put(20.5, shutter(), -.02, .16); put(33, shutter(), 0, .13); put(35, shutter(1.1), .03, .2); put(25, servo(.10, 520, 760), 0, .035); put(29.5, servo(.10, 760, 540), 0, .035)
    put(30, creak(.24, 34, 60), 0, .16); put(34.5, servo(.36, 170, 640), 0, .075); put(42.5, clank(1.), -.1, .15); put(43.5, clank(1., 1.2), .15, .10); put(41, boing(1., 250, .5), .05, .10); put(45, ting(2350, .8, 9), .05, .06); put(44, servo(.24, 330, 430), 0, .045); put(56, servo(.27, 430, 330), 0, .040); put(56.4, shutter(), 0, .07)
    put(45, voice([(.10, 420, 560, 480, 1500), (.17, 560, 520, 700, 1300)]), 0, .105)  # "o-ha?"
    # steps
    for i, fr in enumerate((79, 92, 105, 118, 131, 144)):
        s = -1 if i % 2 == 0 else 1; put(fr, boot(1.), s * .13, .40); put(fr + 2.6, boot(.45), s * .13, .30); put(fr + .5, clank(1., 1 + .1 * s), s * .2, .055); put(fr + 1.6, clank(.6, 1.35), .1, .035); put(fr - 8, servo(.27, 260 + 30 * s, 390 + 30 * s), s * .2, .030); put(fr - 5, creak(.15, 45, 70), .15, .035)
    put(93, voice([(.11, 520, 590, 420, 1700), (.05, 0, 0, 420, 1700), (.10, 590, 660, 420, 1700), (.05, 0, 0, 500, 1500), (.18, 700, 560, 600, 1400)]), 0, .060)  # humming along
    put(145, clank(1.2, .85), 0, .14); put(148, clank(.8, 1.1), .1, .07); put(155, boot(.8), -.1, .3); put(146, boing(1., 170, .45), 0, .085)
    # noticed you
    put(150, shutter(1.2), 0, .15); put(149, servo(.18, 350, 800), 0, .055); put(150.5, voice([(.22, 500, 820, 420, 950)]), 0, .13)  # "u-u!"
    put(162, voice([(.09, 520, 560, 350, 2000), (.16, 600, 760, 750, 1500), (.05, 0, 0, 750, 1500), (.24, 820, 640, 780, 1450)]), 0, .115)  # happy laugh
    put(160, servo(.58, 220, 560), -.25, .050); put(175, clank(1., 1.3), -.3, .12); put(175.4, modes([210, 340], [.03, .02], [1, .5], .12), -.3, .10); put(171, shutter(), 0, .07)
    sw = nz(.20, 700, 5200, lambda t: np.sin(np.pi * t) ** 2); put(186.5, sw, -.35, .10); put(188, servo(.22, 640, 380), -.35, .045); put(193, clank(.8, 1.2), -.4, .06)
    for i, fr in enumerate((197, 203, 208.6, 214.4, 220, 226)): put(fr, creak(.13, 60, 48), -.4, .045 * .88 ** i); put(fr, clank(.5, 1.5), -.4, .030 * .85 ** i)
    put(194, voice([(.12, 560, 640, 750, 1500), (.10, 640, 600, 450, 1100), (.05, 0, 0, 450, 1100), (.13, 720, 840, 700, 1500), (.26, 840, 660, 480, 1050)]), 0, .13)  # "sa-lom!"
    put(205, shutter(1.1), .1, .13); put(206, ting(3136, .7, 7), .1, .075); put(216, shutter(), .1, .09); put(230.4, shutter(), 0, .08); put(196, ting(2350, .5, 6), .05, .04)
    return X[:N]
def lim(x, c=.76):
    a = np.abs(x).max(1); w = int(.004 * SR); from_ = sg.fftconvolve(np.maximum.reduce([np.roll(a, k) for k in range(-w, w + 1, 16)]), np.hanning(w) / np.hanning(w).sum(), 'same'); gn = np.minimum(1, c / np.maximum(from_, 1e-6)); return x * gn[:, None]
if __name__ == '__main__':
    M = room(music(), 1.3, .30); F = room(foley(), .55, .13); M /= np.sqrt((M ** 2).mean()); M *= .075; e = np.sqrt(np.convolve((F ** 2).mean(1), np.ones(4800) / 4800, 'same')); dk = 1 - .28 * np.clip(e / .06, 0, 1); dk = np.convolve(dk, np.ones(7200) / 7200, 'same'); print('musiqa/tovush rms', np.sqrt((M ** 2).mean()), np.sqrt((F ** 2).mean())); X = M * dk[:, None] + F * 1.0
    X = sg.sosfilt(sg.butter(2, 35, 'high', fs=SR, output='sos'), X, axis=0); t = np.arange(N) / SR; X *= (np.clip(t / .05, 0, 1) * np.clip((DUR - t) / .25, 0, 1))[:, None]; import re
    for _ in range(3):
        wavfile.write(S_ + 'x.wav', SR, X.astype(np.float32)); o = subprocess.run(['ffmpeg', '-hide_banner', '-i', S_ + 'x.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]); X = lim(X * 10 ** ((-15.5 - I) / 20))
    print('LUFS', I, re.findall(r'Peak:\s+(-?[\d.]+)', o)); wavfile.write(sys.argv[1], SR, (X * 32767).astype(np.int16)); st = lambda y, n: wavfile.write(S_ + n, SR, (np.clip(y * 2.5, -1, 1) * 32767).astype(np.int16)); st(M, 'mus.wav'); st(F, 'fol.wav')
