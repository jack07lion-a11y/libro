"""10 soniyalik sahna: uyg'onish, yurish, salom. 24 kadr/s, 240 kadr. Vaqt birligi: kadr."""
import numpy as np, math
from geo import T, R, S
import robot as rb, pose
N = 240; SHOTS = [(0, 66), (66, 137), (137, 240)]
P0 = np.array([2.2, 5.0]); YA = -24.8; DIR = np.array([math.sin(math.radians(YA)), -math.cos(math.radians(YA))]); LEN = 7.25; GZ = .032
def ease(x): x = np.clip(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10)
def K(t, *k):
    """keys (frame, value): smooth, flat at every key; value may be tuple"""
    if t <= k[0][0]: return np.array(k[0][1], float) if np.ndim(k[0][1]) else float(k[0][1])
    for (a, u), (b, v) in zip(k, k[1:]):
        if t <= b: e = ease((t - a) / (b - a)); return np.array(u, float) * (1 - e) + np.array(v, float) * e if np.ndim(u) else u * (1 - e) + v * e
    return np.array(k[-1][1], float) if np.ndim(k[-1][1]) else float(k[-1][1])
def pop(t, a, amp, f=.16, d=.12): x = t - a; return amp * math.exp(-d * x) * math.sin(2 * pi * f * x) if x > 0 else 0.
pi = math.pi
# ---- qadamlar: (oyoq, boshlanish, tushish, s dan, s ga)
STEPS = [('R', 66, 79, 0, .80), ('L', 78, 92, 0, 2.25), ('R', 91, 105, .80, 3.72), ('L', 104, 118, 2.25, 5.19), ('R', 117, 131, 3.72, 6.60), ('L', 130, 144, 5.19, LEN), ('R', 145, 155, 6.60, LEN)]
def yaw_at(s): return K(s, (4.6, YA), (LEN, -5.))
def spot(s): return P0 + DIR * s
def foot(sd, t):
    """ankle matrix (world), toe bend"""
    sg = rb.SIDE[sd]; s = 0.; ph = 0.; lift = 0.; bend = 0.
    for f, a, b, u, v in STEPS:
        if f != sd: continue
        big = min(1, (v - u) / 2.); pre = 6 * big + 2
        if t >= b: s = v; k = (t - b) / 4.; ph = -20 * big * (1 - ease(k)) if k < 1 else 0.; lift = bend = 0.
        elif t >= a: k = (t - a) / (b - a); e = k * k * (3 - 2 * k); s = u + (v - u) * (.35 * k + .65 * e) ; ph = K(k, (0, 34 * big), (.30, 40 * big), (.80, -22 * big), (1, -20 * big)); lift = .46 * (.45 + .55 * big) * math.sin(pi * k) ** 1.15; bend = K(k, (0, 34 * big), (.35, 4), (1, 0))
        elif t > a - pre: k = (t - a + pre) / pre; ph = 34 * big * ease(k * .5) * 2 if False else 34 * big * k * k; bend = ph
    y = yaw_at(s); p = spot(s); G = T(p[0], p[1], GZ + lift) @ R('Z', y) @ T(sg * (.47 + .03), 0, 0) @ R('Z', sg * 7); py = -.62 if ph > 0 else .42
    return G @ T(0, py, 0) @ R('X', ph) @ T(0, -py, 0) @ T(0, 0, rb.ANK), min(1, max(0, bend) / 38)
def body_s(t):
    k = [(62, 0.), (72, .16), (79, .55), (92, 1.62), (105, 3.05), (118, 4.50), (131, 5.90), (144, 6.95), (152, LEN + .06), (160, LEN)]; x = [a for a, _ in k]; y = [b for _, b in k]
    from scipy.interpolate import PchipInterpolator; return float(PchipInterpolator(x, y)(np.clip(t, 62, 160)))
CON = [79, 92, 105, 118, 131, 144]  # heel strikes
def walk(t):
    """phase 0..1 inside a step and which foot is in front"""
    w = float(ease((t - 66) / 10) * (1 - ease((t - 140) / 12))); i = np.searchsorted(CON, t, 'right') - 1; i0 = np.clip(i, 0, len(CON) - 2); ph = (t - CON[i0]) / 13. + i0; return w, ph
START = {}
def start():
    if not START:
        w = pose.solve(pose_at(155.999), *Rest); I = np.linalg.inv(w['root']); f = lambda v: I[:3, :3] @ v; S_, E_, H_ = (I @ np.append(w[k][:3, 3], 1) for k in ('armR', 'foreR', 'handR')); h = w['handR'][:3, :3] / np.linalg.norm(w['handR'][:3, 0]); START.update(p=H_[:3], pole=(E_ - (S_ + H_) / 2)[:3] / np.linalg.norm((E_ - (S_ + H_) / 2)[:3]), d=f(-h[:, 2]), pl=f(h[:, 0]))
    return START
def pose_at(t):
    w, ph = walk(t); s = body_s(t); p = spot(s); c = math.cos(pi * ph); c2 = math.cos(2 * pi * ph - .9); sn = math.sin(pi * ph)  # c=+1 at R strike
    wake = K(t, (30, 0.), (35, -.18), (43, 1.10), (50, .97), (56, 1.)); W1 = 1 - wake
    # nafas
    br = math.sin(t * 2 * pi / 50) * ease((t - 48) / 10)
    settle = pop(t, 145, -.10, .085, .14); ant = K(t, (60, 0), (66, -.10), (73, 0.)); hop = K(t, (147, 0), (151, -.10), (156, .06), (161, 0)); sal = K(t, (160, 0.), (166, -.07), (174, .02), (184, .02), (187, -.03), (193, .02), (200, 0))
    q = dict(root=(p[0], p[1], GZ), yaw=yaw_at(s)); q['pz'] = -.10 - .42 * max(0, W1) + .10 * max(0, -W1) + w * (-.075 * c2 - .05) + settle + ant + hop * .8 + sal + br * .012
    q['px'] = w * -.15 * sn * (1) + K(t, (56, 0), (65, .13), (74, 0)); q['py'] = -.05 * w
    q['prot'] = (4 * w + 7 * W1, w * 4.5 * sn + K(t, (166, 0), (178, 3.0), (200, 2.0)), w * -11 * c)
    q['trot'] = (W1 * 17 + w * (10 + 3 * c2) + settle * -60 + hop * -40 + K(t, (32, 0), (43, -9), (52, 0), (60, 0), (66, 8), (74, 0)) + br * .8 + K(t, (150, 0), (156, -5), (166, 2), (178, -3), (240, -1)), w * -5 * sn + K(t, (164, 0), (178, -5), (188, -5), (196, 4), (240, 3)), w * 15 * c + K(t, (160, 0), (170, 8), (178, -7), (240, -4)))
    q['nrot'] = (W1 * 14 - 2, 0, 0)
    look = K(t, (0, 0), (44, 0), (50, 26), (56, 26), (63, -6), (72, 0), (90, 14), (100, 16), (112, -8), (124, 2), (140, 8), (150, 5), (240, 5)); nod = K(t, (0, 13), (17, 13), (20, 9), (30, 10), (35, 20), (43, -14), (50, -9), (56, -6), (63, 4), (72, -8), (92, -13), (112, -10), (131, -6), (143, 6), (150, -9), (157, -13), (166, -2), (178, -5), (186, -3), (192, -9), (240, -7))
    q['hrot'] = (nod - 3.2 * w * math.cos(2 * pi * ph - 2.0) - (q['trot'][0] - W1 * 17) * .8 + br, K(t, (0, 9), (18, 9), (22, 4), (32, 8), (43, -5), (50, 3), (62, -3), (90, 5), (112, -6), (131, 3), (150, -4), (160, -4), (166, 3), (176, -11), (187, -10), (197, 5), (204, -4), (212, -11), (240, -7)) + w * 4 * math.sin(pi * ph - .6), look - w * 6 * c - q['trot'][2] * .7)
    q['hsq'] = 1 + K(t, (30, 0), (35, -.035), (41, .045), (47, 0)) + K(t, (146, 0), (150, -.04), (155, .05), (161, 0)) + settle * .25
    q['look'] = tuple(K(t, (0, (0, -8)), (23, (0, -8)), (25, (-13, 0)), (28, (-13, 0)), (30, (11, 0)), (34, (11, 0)), (38, (0, 5)), (44, (0, 6)), (47, (15, 4)), (55, (14, 2)), (59, (-4, -8)), (72, (-2, 0)), (88, (12, 8)), (102, (12, 7)), (110, (-9, 3)), (120, (-4, -2)), (138, (0, -9)), (147, (2, 2)), (240, (2, 1))))
    op = K(t, (0, 0), (20, 0), (24, .45), (31, .45), (33, .0), (38, 1.1), (44, 1.), (147, 1), (153, 1.14), (160, 1.0), (166, .84), (240, .86)); o1 = K(t, (0, 0), (30, 0), (33, 0), (38, 1.1), (44, 1), (147, 1), (153, 1.14), (160, 1), (166, .84), (240, .86)); bl = 0.
    for a in (57, 86, 124, 172, 231): x = abs(t - a); bl = max(bl, 1 - ease(max(0, x - .6) / 2.6))
    wk = K(t, (203, 0), (207, 1), (214, 1), (219, 0)); up = lambda o, b, ex=0: ((-29 + 95 * o) * (1 - b) + -29 * b, 30 + 36 * min(o, 1.1) * (1 - b) - ex, 0); ch = K(t, (156, 0), (166, 9), (240, 9)); L_, R_ = up(o1, max(bl, wk)), up(op, bl); q['lid'] = dict(L=(L_[0], L_[1] - ch - 4 * wk, -7 * wk), R=(R_[0] + 6 * wk, R_[1] - ch, 5 * wk))
    # qo'llar
    sw = lambda s_: w * 34 * s_ * math.cos(pi * ph - .25); lag = lambda s_: w * 16 * s_ * math.cos(pi * ph - 1.0); d = max(0, W1); fl = K(t, (34, 0), (41, 24), (50, 3), (56, 0)); af = pop(t, 145, 14, .07, .10)
    q['arm'] = dict(L=(sw(1) + 9 * d + af + K(t, (150, 0), (155, 10), (164, 0)), 7 + fl + 3 * w + K(t, (150, 0), (155, 16), (164, 3)), 0), R=(sw(-1) + 9 * d + af, 7 + fl + 3 * w, 0)); q['elb'] = dict(L=16 + w * 20 + lag(1) + fl * 1.2 + K(t, (150, 0), (155, 34), (165, 6)), R=16 + w * 20 + lag(-1) + fl * 1.2)
    q['hand'] = dict(L=(w * 8 * math.cos(pi * ph - 1.4), 0, -22), R=(-w * 8 * math.cos(pi * ph - 1.4), 0, -22)); fc = K(t, (0, 9), (34, 9), (40, 2), (52, 16), (150, 18), (155, 3), (166, 16)); q['fing'] = dict(L=(fc, fc + 3, fc + 6, 10), R=(fc, fc + 3, fc + 6, 10)); fs = K(t, (34, 0), (41, 9), (52, 1), (150, 1), (155, 10), (166, 2)); q['spread'] = dict(L=fs, R=fs)
    if t >= 156:  # salom: qo'l beretga, keyin silkitish
        s0 = start(); wv = math.sin((t - 194) * 2 * pi / 11.5) * ease((t - 192) / 6) * (1 - .55 * ease((t - 222) / 14)); q['ik'] = K(t, (157, 0), (166, 1)); dz = sal * .5
        q['tgt'] = dict(L=None, R=(K(t, (156, tuple(s0['p'])), (164, (-1.75, -.80, 2.75)), (175, (-2.42, -.78, 5.63)), (185, (-2.42, -.78, 5.61)), (188, (-2.36, -.78, 5.52)), (194, (-2.42, -.85, 5.42)), (240, (-2.40, -.85, 5.45))) + np.array([.17 * wv, 0, dz]), K(t, (156, tuple(s0['pole'])), (175, (-1, .2, -.5)), (240, (-1, .3, -.6)))))
        q['haim'] = dict(L=None, R=(K(t, (156, tuple(s0['d'])), (166, (-.25, -.75, -.6)), (175, (.42, .02, .90)), (185, (.42, .02, .90)), (188, (.38, .0, .9)), (194, (-.18, -.05, 1)), (240, (-.16, -.05, 1))) + np.array([.42 * math.sin((t - 195.6) * 2 * pi / 11.5) * ease((t - 192) / 6) * (1 - .55 * ease((t - 222) / 14)), 0, 0]), K(t, (156, tuple(s0['pl'])), (166, (.8, .3, -.5)), (175, (.2, -.75, -.4)), (185, (.2, -.75, -.4)), (194, (.1, -1, 0)), (240, (.1, -1, 0)))))
        g = K(t, (155, 3), (160, 14), (170, 5), (186, 5), (194, 3), (240, 6)); q['fing']['R'] = (g, g, g, K(t, (156, 10), (175, 20), (188, 22), (195, -4), (240, 0))); q['spread'] = dict(L=fs, R=K(t, (155, 10), (166, 1), (175, 0), (187, 0), (195, 9), (240, 8)))
    q['foot'] = {}; q['bend'] = {}
    for sd in 'LR': q['foot'][sd], q['bend'][sd] = foot(sd, t)
    q['mouth'] = dict(flat=K(t, (0, .9), (30, .9), (36, 0)), ooh=K(t, (34, 0), (39, .55), (45, .35), (50, 0), (147, 0), (152, .95), (158, .85), (163, 0)), smile=K(t, (44, 0), (54, .9), (66, 1), (84, .55), (96, .55), (112, 1), (146, .9), (151, 0), (240, 0)), grin=K(t, (84, 0), (91, .42), (102, .42), (110, 0), (158, 0), (165, 1), (182, .9), (190, 1.0), (240, .92)), talk=0.)
    q['tink'] = pop(t, 14, 1., .21, .10) + pop(t, 24, .4, .2, .15); return q
def simulate():
    """follow-through: springs driven by the real head / torso motion"""
    from scipy.spatial.transform import Rotation as Ro
    import bpy; J = Rest; Q = [pose_at(t) for t in range(-2, N + 2)]; W = [pose.solve(q, *J) for q in Q]
    def acc(n, off=(0, 0, 0)): X = np.array([(w[n] @ np.array([*off, 1.]))[:3] for w in W]); A = np.gradient(np.gradient(X, axis=0), axis=0); return np.array([(w[n][:3, :3] / np.linalg.norm(w[n][:3, 0])).T @ a for w, a in zip(W, A)])
    def spring(F, f, z, g=1.):
        w = 2 * pi * f / 24; x = v = 0.; o = []
        for a in F:
            for _ in range(8): v += (-w * w * x - 2 * z * w * v - g * a) / 8; x += v / 8
            o.append(x)
        return np.array(o)
    H = acc('head', (0, 0, 2.6)); B = acc('torso', (0, .8, .9)); Pp = acc('pelvis', (0, -.5, 0)); tk = np.array([q['tink'] for q in Q]); D = 57.3
    a1x, a1y = spring(H[:, 1], 3.1, .07, .55) * D, spring(H[:, 0], 3.1, .07, .55) * D; a2x, a2y = spring(H[:, 1], 4.6, .06, .8) * D, spring(H[:, 0], 4.6, .06, .8) * D; bz = spring(H[:, 2], 5., .16, .75); by, bx = spring(H[:, 0], 4.2, .2, .28) * D, spring(H[:, 1], 4.2, .2, .28) * D; g1, g2 = spring(B[:, 2], 3.4, .2, .22) * D, spring(B[:, 0], 3.2, .2, .22) * D; pu = spring(Pp[:, 1], 2.4, .12, .6) * D; lm = lambda x, m: m * np.tanh(x / m)
    for i, q in enumerate(Q): q['a1'] = (-lm(a1x[i], 26) + 9 * tk[i], lm(a1y[i], 26) + 16 * tk[i]); q['a2'] = (-lm(a2x[i], 30) + 8 * tk[i], lm(a2y[i], 30) - 22 * tk[i]); z = lm(bz[i], .10); q['bz'] = max(z, -.02) if z < 0 else z; q['bsq'] = 1 + lm(bz[i], .10) * 1.1; q['brot'] = (max(-lm(bx[i], 5), -2), lm(by[i], 5), 0); q['bag'] = (lm(g1[i], 7), lm(g2[i], 5)); q['pouch'] = max(-14, min(30, lm(pu[i], 30)))
    return Q[1:-1]
Rest = None
def cam(t, sh):
    """position, target, lens, focus point, f-stop"""
    hh = np.array([.012 * math.sin(t * .11) + .008 * math.sin(t * .23 + 1), 0, .010 * math.sin(t * .13 + 2)])
    if sh == 0: e = ease(t / 66 * .9 + .05); p = np.array([-4.2, -9.6, 2.3]) * (1 - e) + np.array([-2.2, -7.6, 3.1]) * e; g = np.array([.3, 5.2, 4.0]) * (1 - e) + np.array([1.2, 5.0, 4.15]) * e; return p + hh, g + hh, 28., (2.0, 3.9, 5.6), 5.0
    if sh == 1: s = body_s(t); q = spot(s); u = (t - 66) / 71; p = np.array([q[0] * .85 - 2.0 + 1.6 * u, q[1] - 13.2 + 1.7 * u, 2.7]); return p + hh, np.array([q[0] * .9 - .1, q[1], 3.85]) + hh, 25.5, (q[0], q[1] - .9, 5.4), 4.2
    e = ease((t - 137) / 70); p = np.array([.3, -13.4, 4.9]) * (1 - e) + np.array([.1, -11.6, 5.2]) * e; g = np.array([-1.05, -1.5, 4.9]) * (1 - e) + np.array([-1.30, -1.5, 5.55]) * e; return p + hh, g + hh, 36., (-.9, -2.6, 5.9), 3.2
