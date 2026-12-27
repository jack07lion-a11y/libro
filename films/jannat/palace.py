"""Qasr: g'ishti oltin va kumush, gumbazlari marvarid. O'lchov: metr."""
import numpy as np
from scipy.interpolate import CubicSpline
from lib import *
from jmats import I
def archz(q, s, p): return s + (p - s) * (.72 * np.sqrt(np.clip(1 - q * q, 0, 1)) + .28 * (1 - q))
def curve(a, s, p, n=30):
    t = np.linspace(0, 1, n); q = np.cos(t * np.pi / 2); L = np.stack([-a * q, archz(q, s, p)], -1); jl = np.stack([np.full(5, -a), np.linspace(0, s, 6)[:-1]], -1); A = np.concatenate([jl, L]); return np.concatenate([A, (A * [-1, 1])[:-1][::-1]])
def offs(C, d, foil=0, amp=0.):
    D = np.gradient(C, axis=0); N = np.stack([-D[:, 1], D[:, 0]], -1); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; N[0] = N[-1] * [-1, 1]; o = np.full(len(C), d)
    if foil: q = np.linspace(-1, 1, len(C)); o = o - amp * np.abs(np.sin(q * np.pi * foil / 2)) * (np.abs(q) < .8)
    return C + N * o[:, None]
def column(m, x, y, z0, h, r, mat='pearl', cap='gold', n=16):
    P = [(1.7, 0), (1.7, .02), (1.45, .03), (1.5, .045), (1.2, .06), (1.0, .075)]; Q = [(1., .8), (1.12, .81), (1.0, .825), (1.15, .85), (1.5, .90), (1.95, .95), (2.0, .965), (2.0, 1.)]
    m.lathe([(a * r, b * h) for a, b in P], n, I[cap], (x, y, z0)); m.lathe([(r * (1 - .1 * t), h * (.075 + .725 * t)) for t in np.linspace(0, 1, 14)], n * 2, I[mat], (x, y, z0), lobes=8, amp=.16, twist=2.6, ur=2, vr=6); m.lathe([(a * r, b * h) for a, b in Q], n, I[cap], (x, y, z0), lobes=8, amp=.10)
def cornice(m, x0, x1, y, z, h, corb=8, d=1.2):
    """Oltin toj: pog'onali karniz va muqarnas tishlari."""
    for k, (a, b, o, mt) in enumerate(((0, .16, .25, 'gold'), (.16, .24, .10, 'emer'), (.62, .74, .9, 'pearl'), (.74, .84, 1.05, 'gold'), (.84, 1., 1.25, 'pearlvine'))): m.box(x0, x1, y - o * d, y + .5, z + a * h, z + b * h, I[mt], 3.)
    w = (x1 - x0) / corb
    for i in range(corb):
        for lv, (a, b, o0, o1) in enumerate(((.24, .43, .1, .5), (.43, .62, .5, .9))):
            c = x0 + w * (i + .5 + .5 * lv) if lv == 0 else x0 + w * (i + .5); t = np.linspace(0, 1, 7); u = np.linspace(-.48, .48, 7); U, V = np.meshgrid(u, t); Y = y - d * (o0 + (o1 - o0) * V ** 1.6) + d * .45 * (1 - (2 * U) ** 2) * (1 - V) ** .7 * 0.9; P = np.stack([c + U * w * (.55 + .45 * V ** .5), Y, z + h * (a + (b - a) * V)], -1); m.grid(P, np.stack([U, V], -1), I['gold' if lv else 'pearl'], True)
def crest(m, x0, x1, y, z, h, n=6):
    """Tom chetidagi gulsimon tojlar va to'siq."""
    w = (x1 - x0) / n; m.box(x0, x1, y - .3, y + .3, z, z + h * .18, I['gold'])
    t = np.linspace(0, 1, 15); half = np.interp(t, [0, .12, .3, .5, .62, .8, 1.], [.30, .30, .46, .36, .20, .13, .0])
    for i in range(n):
        c = x0 + w * (i + .5); P = np.stack([np.stack([c + sx * half * w * .95, np.full(15, y) - .28 * (1 - abs(sx)), z + h * (.18 + .82 * t)], -1) for sx in (-1, -.5, 0, .5, 1)], 1); m.grid(P, P[..., [0, 2]] / 3, I['pearl' if i % 2 else 'gold'], True)
def bay(w, h, a, s, p, dep=3., back='glow', wall='pearlvine', pier='pearlvine', foil=0, cols=True, crest_h=0., corb=8, det=30, seed=0, sc=None, pt=None):
    """Bitta ravoq: burama ustun, pog'onali yoy, naqshli devor, karniz."""
    m = M(); ch = h * .15; H = h - ch; C = curve(a, s, p, det); u = min(w * .05, 1.2)
    prof = [(0, dep, 'pearl'), (0, dep * .45, 'gold'), (.7 * u, dep * .45, 'emer'), (.7 * u, dep * .25, 'gold'), (1.4 * u, dep * .25, 'pearlstar'), (1.4 * u, .0, 'gold'), (1.8 * u, -.35 * u, 'gold'), (2.2 * u, 0., None)]
    ring = [offs(C, o, foil if o == 0 else 0, a * .10) for o, _, _ in prof]
    for k in range(len(prof) - 1):
        A, B = ring[k], ring[k + 1]; P = np.stack([np.stack([A[:, 0], np.full(len(A), prof[k][1]), A[:, 1]], -1), np.stack([B[:, 0], np.full(len(A), prof[k + 1][1]), B[:, 1]], -1)]); L = np.linspace(0, (2 * p + a) / 4, len(A)); m.grid(P, np.stack([np.stack([L, 0 * L], -1), np.stack([L, 0 * L + (.6 if prof[k][2] == 'pearlstar' else .3)], -1)]), I[prof[k][2]], False)
    E = ring[-1]; O = E.copy(); hw = w / 2
    for i, (x, z) in enumerate(E):
        if z < s or abs(x) >= hw: O[i] = (np.sign(x) * hw, z)
        else:
            d = np.array([x, z - s]); k = min(hw / max(abs(d[0]), 1e-6), (H - s) / max(d[1], 1e-6)); O[i] = d * k + [0, s]
    for sg in (-1, 1): j = np.argmin(np.hypot(O[:, 0] - sg * hw, O[:, 1] - H)); O[j] = (sg * hw, H)
    sc = sc or max(w / 2.2, 3.); P = np.stack([np.stack([E[:, 0], 0 * E[:, 0], E[:, 1]], -1), np.stack([O[:, 0], 0 * E[:, 0], O[:, 1]], -1)]); m.grid(P, P[..., [0, 2]] / sc, I[wall], False)
    if back: 
        q = ring[0]; P = np.stack([np.stack([q[:, 0], np.full(len(q), dep), 0 * q[:, 0]], -1), np.stack([q[:, 0], np.full(len(q), dep), q[:, 1]], -1)]); m.grid(P, P[..., [0, 2]] / (a * 1.3), I[back], False)
    pw = max(hw - a - 2.4 * u, .1) 
    for sg in (-1, 1):
        x = sg * (hw - pw * .5); m.box(x - pw * .42, x + pw * .42, -.9 * u, .2, 0, H * .98, I[pier], pt or w * .28); m.box(x - pw * .5, x + pw * .5, -1.4 * u, .2, 0, h * .05, I['gold'])
        if cols: column(m, sg * (a + 1.0 * u), -.9 * u, 0, s, .62 * u)
    m.box(-hw, hw, -.5 * u, .2, H * .955, H, I['gold']); cornice(m, -hw, hw, 0, H, ch, corb, max(u, .5) * 1.5)
    if crest_h: crest(m, -hw, hw, -u, h, crest_h, max(4, corb // 2))
    return m
DP = CubicSpline(np.linspace(0, 1, 9), [(1., 0), (1.09, .10), (1.13, .24), (1.07, .42), (.86, .60), (.54, .755), (.25, .87), (.085, .945), (.035, 1.)])
def dome(m, R, H, z, mat='pearlvine', lobes=0, amp=0., n=96, rep=8, band=True, c=(0, 0)):
    t = np.linspace(0, 1, 60); m.lathe(DP(t) * [R, H], n, I[mat], (*c, z), ur=rep, vr=rep * .5, lobes=lobes, amp=amp)
    if band:
        m.lathe([(R * a, H * b) for a, b in ((1.0, -.06), (1.10, -.055), (1.12, -.03), (1.06, -.02), (1.08, 0.), (1.13, .008), (1.13, .025), (1.05, .03))], n, I['gold'], (*c, z)); k = max(16, int(R * 1.6)); 
        for i in range(k): a = TAU * i / k; r = R * 1.13; g = R * .035; m.lathe([(g * np.sin(x), g * -np.cos(x)) for x in np.linspace(0, np.pi, 6)], 8, I[('emer', 'ruby')[i % 2]], (c[0] + r * np.cos(a), c[1] + r * np.sin(a), z - H * .042))
    top = z + H; r = R * .05 # uchidagi nurli gavhar
    m.lathe([(r * a, R * b) for a, b in ((.7, -.03), (1.6, 0), (2.2, .05), (1.6, .10), (.6, .13), (.5, .17), (1.3, .21), (1.6, .25), (1.2, .29), (.45, .32), (.35, .37), (.8, .40), (.9, .43), (.5, .46), (.2, .5), (.12, .62), (0, .72))], 16, I['gold'], (*c, top)); m.lathe([(r * .95 * np.sin(x), -r * 1.3 * np.cos(x)) for x in np.linspace(0, np.pi, 9)], 12, I['light'], (*c, top + R * .76))
def ringT(n, R, z, off=0.): return [T(R * np.cos(a), R * np.sin(a), z, a + np.pi / 2) for a in (np.arange(n) + off) * TAU / n]
def slab(m, R, z0, z1, n, mat='pearlstar', rot=0.):
    m.lathe([(0, z1), (R, z1), (R, z0)], n, I[mat], ur=R, vr=R / 6, smooth=False)
def pav(R, h, n=8, dm='pearlvine', DH=1.5, lob=0, amp=0., steps=1, seed=0):
    """Gumbazli ko'shk."""
    m = M(); w = 2 * R * np.tan(np.pi / n); b = bay(w, h, w * .30, h * .42, h * .74, dep=max(.8, R * .09), back='glow', foil=(0, 7, 5)[seed % 3], corb=5, det=18, crest_h=h * .10)
    for t in ringT(n, R, 0): m.add(b, t)
    z = h; m.lathe([(R * 1.02, z), (R * .9, z + .01)], n * 4, I['pearl']); r = R * .84; hd = h * .30
    k = 2 * n; ww = 2 * r * np.tan(np.pi / k); b = bay(ww, hd, ww * .28, hd * .4, hd * .72, dep=.5, wall='enamel', corb=3, det=10, cols=False)
    for t in ringT(k, r, z, .5): m.add(b, t)
    dome(m, r * .97, r * DH, z + hd * 1.06, dm, lob, amp, 72, 8 + 4 * (seed % 2)); return m
def spire(R, H, seed=0):
    """Baland minorasimon qubba."""
    m = M(); n = 8; z = 0.; r = R; k = 4
    for i in range(k):
        h = H * (.30, .25, .20, .15)[i]; w = 2 * r * np.tan(np.pi / n); nb = max(1, int(round(h / (w * 2.4)))); b = bay(w, h / nb, w * .27, h / nb * .5, h / nb * .76, dep=.8, corb=4, det=14, wall=('pearlvine', 'pearlstar', 'enamel')[(i + seed) % 3])
        for j in range(nb):
            for t in ringT(n, r, z + j * h / nb): m.add(b, t)
        z += h; m.lathe([(r * a, H * b) for a, b in ((1.0, -.016), (1.15, -.012), (1.3, -.003), (1.42, .0), (1.42, .004), (1.0, .0045))], 48, I['gold'], (0, 0, z)); w2 = 2 * r * 1.36 * np.tan(np.pi / 16); c = M(); crest(c, -w2 / 2, w2 / 2, 0, 0, r * .28, 3)
        for t in ringT(16, r * 1.36, z + H * .004): m.add(c, t)
        r *= .80
    dome(m, r * 1.1, r * 2.6, z + r * .2, ('gold', 'pearlvine', 'goldvine')[seed % 3], 12, .08, 64, 6); return m
def muq(R, h, L=9, n=16):
    """Muqarnasli yarim gumbaz: bosh ravoq ichi."""
    m = M()
    for k in range(L):
        q0, q1 = k / L, (k + 1) / L; r0, r1 = R * np.sqrt(1 - q0 ** 2.2), R * np.sqrt(max(0, 1 - q1 ** 2.2)); nn = max(4, int(n * (1 - .55 * q0))); 
        for i in range(-(k % 2), nn):
            a0 = np.pi * (i + .5 * (k % 2)) / nn; a1 = a0 + np.pi / nn
            if a0 < -.01 or a1 > np.pi + .01: continue
            U, V = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 1, 9)); A = a0 + (a1 - a0) * U; arch = np.clip(1 - np.abs(2 * U - 1) ** 1.6 - V * .75, 0, 1) ** .5; r = r0 + (r1 - r0) * V ** 2 + arch * R * .075; m.grid(np.stack([r * np.cos(A), r * np.sin(A), h * (q0 + (q1 - q0) * V)], -1), np.stack([U, V], -1), I[('pearl', 'gold', 'pearlvine', 'enamel')[(k + i) % 4 if k % 3 == 1 else (0 if k % 2 else 1)]], True, True)
    return m
def portal(w, h, seed=0):
    """Bosh darvoza: ulkan ravoq, chuqur nurli ichki zal."""
    m = M(); a, s, p = w * .315, h * .46, h * .80; m.add(bay(w, h, a, s, p, dep=w * .05, back=None, wall='enamel', pier='pearlstar', corb=40, det=60, crest_h=h * .06, cols=True, sc=w * .13, pt=w * .078))
    t = np.linspace(0, np.pi, 41); D = a * 1.02
    zz = np.linspace(0, s, 4); th, Z = np.meshgrid(t, zz); m.grid(np.stack([D * np.cos(th), D * np.sin(th) * .8 + w * .05, Z], -1), np.stack([th * 4, Z / 14], -1), I['pearlstar'], True, True)
    q = muq(D, (p - s) * 1.1, 10, 18); m.add(q, T(0, w * .05, s) @ np.diag([1, .8, 1, 1]))
    k = 5
    for i in range(k):
        an = np.pi * (i + .5) / k; ww = D * .5; hh = s * .8; b = bay(ww, hh, ww * .32, hh * .5, hh * .78, dep=1.5, corb=6, det=20, foil=7); m.add(b, T(D * .93 * np.cos(an), D * .75 * np.sin(an) + w * .05, s * .02, an - np.pi / 2))
    for sg in (-1, 1): m.add(spire(w * .055, h * 1.42, seed), T(sg * w * .56, w * .02, 0))
    return m
TIERS = [(262, 46, 24, 5), (208, 50, 24, 4), (158, 54, 16, 4), (112, 58, 16, 3)]
def build(R, base=0.):
    """R: materiallar. Butun qasrni sahnaga qo'yadi, balandligi ~470 m."""
    mats = [R[k] for k in __import__("jmats").ORDER]; z = base; out = []; A = out.append
    dset = [('pearlvine', 0, 0), ('gold', 16, .10), ('enamel', 0, 0), ('goldvine', 0, 0)]
    for i, (r, h, n, k) in enumerate(TIERS):
        w = 2 * r * np.tan(np.pi / n) / k; b = [bay(w, h, w * .31, h * .45, h * .73, dep=3.5, foil=(0, 9)[j], corb=8, crest_h=h * .09, wall=('pearlvine', 'pearlstar', 'enamel', 'pearlvine')[(i + 2 * j) % 4]).data(f'bay{i}{j}', mats) for j in (0, 1)]
        for t in ringT(n, r, z):
            for q in range(k): A(put(b[(q + i) % 2], t @ T((q - (k - 1) / 2) * w, 0, 0)))
        tw = spire(r * .021, h * 1.5, i).data(f'tw{i}', mats)
        for j, t in enumerate(ringT(n, r / np.cos(np.pi / n), z, .5)):
            if not (i == 0 and t[1, 3] < 0 and abs(t[0, 3]) < 75): A(put(tw, t))
        m = M(); slab(m, r / np.cos(np.pi / n), h - 1.5, h, n, 'pearlstar'); A(put(m.data(f'sl{i}', mats), T(0, 0, z, np.pi / n)))
        z += h; nr = TIERS[i + 1][0] if i < 3 else 74; g = r - nr; ps = g * .30
        P = [pav(ps * (1.12, .8)[j], ps * (1.5, 1.2)[j], 8, dset[(i + j) % 4][0], (1.5, 1.7)[j], dset[(i + j) % 4][1], dset[(i + j) % 4][2], seed=i + j).data(f'pav{i}{j}', mats) for j in (0, 1)]
        for j, t in enumerate(ringT((16, 12, 12, 8)[i], nr + g * .52, z, .5)): A(put(P[j % 2], t))
    # katta minoralar
    sp = [spire(8.5, 285, 1).data('sp0', mats), spire(6.5, 235, 2).data('sp1', mats)]
    kat = [pav(33, 52, 12, 'pearlvine', 1.65, 24, .05, seed=1).data('kat0', mats), pav(25, 44, 12, 'gold', 1.7, 20, .08, seed=2).data('kat1', mats)]
    for t in ringT(4, 158, base + 150, .5): A(put(kat[0], t))
    for t in ringT(4, 214, base + 96, .5): A(put(kat[1], t))
    for t in ringT(8, 190, base + 96, .5): A(put(sp[0], t))
    for t in ringT(8, 122, base + 208, .5): A(put(sp[1], t))
    # bosh gumbaz
    n = 24; r = 74; h = 62; w = 2 * r * np.tan(np.pi / n); b = bay(w, h, w * .30, h * .5, h * .74, dep=4, foil=7, corb=8, crest_h=5).data('drum', mats)
    for t in ringT(n, r, z): A(put(b, t))
    m = M(); m.lathe([(r * 1.02, 0), (r * .9, 3), (r * .88, 14), (r * .92, 16)], 96, I['enamel'], ur=30, vr=2); dome(m, r * .92, 128, 24, 'pearlvine', 32, .035, 256, 16); A(put(m.data('bosh', mats), T(0, 0, z + h)))
    # bosh darvoza (old tomon = -y)
    pm = portal(118, 168); pm.box(-59, 59, 7, 60, 137, 166, I['pearlstar'], 9.); [pm.box(a, b, 7, 60, 0, 138, I['pearlstar'], 9.) for a, b in ((-59, -40), (40, 59))]; A(put(pm.data('portal', mats), T(0, -308, base - 6)))
    sidep = portal(64, 96, 2).data('portal2', mats)
    for a in (-52, 52, -90, 90): t = np.radians(a - 90); A(put(sidep, T(258 * np.cos(t), 258 * np.sin(t), base - 2, t + np.pi / 2)))
    return out
