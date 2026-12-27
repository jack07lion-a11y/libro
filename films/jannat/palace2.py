"""Ulug' qasr (2-ko'rinish): osma bog'li, ~1500 m, suv eng tepadan pastgacha oqib tushadi."""
import numpy as np
from lib import *
from jmats import I, ORDER
import palace as pa, garden as ga
RT = [760, 676, 580, 484, 394, 314, 244, 188]; HT = [58, 84, 104, 118, 128, 130, 124, 110]; NT = [32, 32, 28, 24, 20, 16, 16, 12]
ZT = np.concatenate([[0], np.cumsum(HT)])
def citadel(R, seed, k=5, mats=None):
    """Qubba-shahar: ustma-ust ko'shklardan minora."""
    m = M(); z = 0.; r = R; W = [('pearlvine', 'pearlstar'), ('pearlstar', 'enamel'), ('pearlvine', 'pearlvine')][seed % 3]
    for i in range(k):
        n = 12; h = R * (1.25 + .12 * i) * (.90 ** i); w = 2 * r * np.tan(np.pi / n); b = pa.bay(w, h * .64, w * .30, h * .30, h * .50, dep=r * .06, foil=(0, 7)[i % 2], corb=5, det=18, wall=W[i % 2]); c = pa.bay(w / 2, h * .36, w * .14, h * .16, h * .25, dep=r * .04, corb=3, det=10, cols=False, crest_h=h * .05, wall=W[(i + 1) % 2])
        for t in pa.ringT(n, r, z):
            m.add(b, t)
            for q in (-1, 1): m.add(c, t @ T(q * w / 4, 0, h * .64))
        z += h; pa.slab(m, r / np.cos(np.pi / n), z - 1, z, n, 'pearlstar', 0); s = pa.pav(r * .13, r * .26, 8, ('gold', 'pearlvine', 'enamel')[(i + seed) % 3], 1.9, seed=i)
        if i < k - 1:
            for t in pa.ringT(n // 2, r * .90, z, .5): m.add(s, t)
        r *= .80
    d = pa.pav(r * 1.18, r * 1.25, 12, ('pearlvine', 'gold', 'enamel')[seed % 3], 1.75, 24, .05, seed=seed); m.add(d, T(0, 0, z)); return m, z
def sheet(w, h, out, seed, nu=46, nv=60):
    U, V = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nv)); o = out * (.10 + V ** .6) * (1 + .13 * ga.wav(U * w, 0 * V, w * .3, seed)) + .02 * h * ga.wav(U * w, V * h * .3, h * .1, seed + 1) * V; e = 1 + .16 * V * np.sign(U) * U ** 4; return np.stack([U * w / 2 * e, -o, h * (1 - V ** 1.35)], -1), np.stack([U * w / 2, V * h], -1)
def build(R, base, trees, r):
    mats = [R[k] for k in ORDER]; out = []; A = lambda me, t: out.append(put(me, t)); fm = M(); green = []; W = ['pearlvine', 'pearl', 'pearlstar', 'pearlvine']
    for i, (rr, h, n) in enumerate(zip(RT, HT, NT)):
        z = base + ZT[i]; w = 2 * rr * np.tan(np.pi / n); k = (5, 4, 4, 3, 3, 3, 2, 2)[i]; bw = w / k; lo = h * .66
        L = [pa.bay(bw, lo, bw * .33, lo * .46, lo * .78, dep=bw * .16, foil=(0, 9)[j], corb=6, det=26, wall=W[(i + j) % 4]).data(f'u{i}{j}', mats) for j in (0, 1)]; Uq = pa.bay(bw / 2, h - lo, bw * .165, (h - lo) * .42, (h - lo) * .72, dep=bw * .07, corb=4, det=14, wall=W[(i + 2) % 4], crest_h=h * .055, cols=True).data(f'v{i}', mats)
        for t in pa.ringT(n, rr, z):
            for q in range(k):
                x = (q - (k - 1) / 2) * bw; A(L[q % 2], t @ T(x, 0, 0)); [A(Uq, t @ T(x + s * bw / 4, 0, lo)) for s in (-1, 1)]
        tw = pa.spire(rr * .013 + 2.2, h * 1.62, i).data(f'mt{i}', mats)
        for j, t in enumerate(pa.ringT(n, rr / np.cos(np.pi / n), z, .5)):
            if not (t[1, 3] < 0 and abs(t[0, 3]) < 75): A(tw, t)
        m = M(); pa.slab(m, rr / np.cos(np.pi / n), h - 1.5, h, n, 'pearlstar'); A(m.data(f'tx{i}', mats), T(0, 0, z, np.pi / n))
        nr = RT[i + 1] if i < 7 else 128; g = rr - nr; zt = z + h
        P = [pa.pav(g * (.27, .19)[j], g * (.42, .32)[j], 8, ('pearlvine', 'gold', 'enamel', 'goldvine')[(i + j) % 4], (1.6, 1.9)[j], (0, 16)[j], (0, .09)[j], seed=i + j).data(f'ks{i}{j}', mats) for j in (0, 1)]; np_ = max(8, int(TAU * nr / (g * 1.9)))
        for j, t in enumerate(pa.ringT(np_, nr + g * .5, zt, .5)):
            if not (t[1, 3] < 0 and abs(t[0, 3]) < 70): A(P[j % 2], t)
        # osma bog'
        nt = int(TAU * rr / 8.5); a = r.uniform(0, TAU, nt); q = nr + g * r.uniform(.62, .93, nt); x, y = q * np.cos(a), q * np.sin(a); ok = ~((y < 0) & (np.abs(x) < 62)); green.append(np.stack([x, y, 0 * x + zt - .3], -1)[ok])
        # suv: markaziy ulkan sharshara va yonlari
        cw = 104 - 8 * i
        Pq, uv = sheet(cw, h + 1, g * .13 + 4, i); Pq[..., 1] -= rr / np.cos(np.pi / n) + 1.; Pq[..., 2] += z - .5; fm.grid(Pq, uv, 0, True)
        yy = np.array([-(nr + 2), -(rr / np.cos(np.pi / n) + 1.)]); X, Y = np.meshgrid(np.linspace(-cw / 2, cw / 2, 12), np.linspace(*yy, 10)); fm.grid(np.stack([X, Y, 0 * X + zt + .6], -1), np.stack([X, Y], -1), 0, True)
        for j, d in enumerate((24, 47, 71, 98)): 
            for sg in (-1, 1):
                if (i + j) % 2 == 0 and i < 7:
                    an = np.radians(-90 + sg * (d + 3 * (i % 3))); Pq, uv = sheet(w * .20, h + 1, g * .12 + 3, 20 + i * 9 + j); t = T((rr + 1.5) * np.cos(an), (rr + 1.5) * np.sin(an), z - .5, an + np.pi / 2); fm.grid(Pq @ t[:3, :3].T + t[:3, 3], uv, 0, True)
    z = base + ZT[-1]; n = 24; rr = 128; w = 2 * rr * np.tan(np.pi / n); b = pa.bay(w, 104, w * .31, 50, 80, dep=5, foil=7, corb=8, crest_h=6).data('baraban', mats); [A(b, t) for t in pa.ringT(n, rr, z)]
    m = M(); m.lathe([(rr * 1.02, 0), (rr * .9, 4), (rr * .88, 20), (rr * .94, 22)], 128, I['enamel'], ur=36, vr=2); pa.dome(m, rr * .94, 262, 32, 'pearlvine', 36, .035, 288, 18); A(m.data('ulug', mats), T(0, 0, z + 104))
    # to'rtta qubba-shahar va ko'priklar
    C = [citadel(72, 0, 5), citadel(50, 1, 4)]; Cm = [c.data(f'qubba{i}', mats) for i, (c, _) in enumerate(C)]
    for i, (d, q, zz, me) in enumerate(((-50, 535, 246, 0), (50, 535, 246, 0), (-130, 535, 246, 0), (130, 535, 246, 0), (-90, 640, 142, 1), (90, 640, 142, 1))): a = np.radians(d - 90); A(Cm[me], T(q * np.cos(a), q * np.sin(a), base + zz - 2, a, 1.))
    # ulkan peshtoq, suv shu yerdan boshlanadi
    pm = pa.portal(150, 226, 3); pm.box(-75, 75, 9, 110, 183, 224, I['pearlstar'], 12.); [pm.box(a, b, 9, 110, 0, 184, I['pearlstar'], 12.) for a, b in ((-75, -51), (51, 75))]; A(pm.data('peshtoq2', mats), T(0, -440, base + ZT[3] - 2)); pm = pa.portal(92, 150, 1).data('peshtoq3', mats)
    for a in (-35, 35): q = np.radians(a - 90); A(pm, T(590 * np.cos(q), 590 * np.sin(q), base + ZT[2], q + np.pi / 2))
    G_ = np.concatenate(green); k = r.integers(0, len(trees), len(G_))
    for i, me in enumerate(trees): q = G_[k == i]; out.append(scatter(me, q, r.uniform(1.0, 2.3, len(q)), r.uniform(0, TAU, len(q)), f'osma{i}'))
    return out, fm
