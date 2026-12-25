"""Rider: garments, boots, hands, head, hair, crown. Sculpted seated in the saddle (horse rest space)."""
import numpy as np, face, rig, os, sys
from sdf import Sculpt, SUB, RIDGE, INTER, norm
from rig import ss
from scipy.ndimage import map_coordinates, spline_filter
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache')
_n = spline_filter(np.random.default_rng(9).random((40, 40, 40)), order=3, mode='grid-wrap')
def sn(p): return map_coordinates(_n, np.asarray(p).T % 40, order=3, mode='grid-wrap', prefilter=False) * 2 - 1
HEAD0 = np.array([.022, 0, 2.378]); HSC = 1.06
HF = np.eye(4); HF[:3, :3] *= HSC; HF[:3, 3] = HEAD0
TP = np.array([(.05, 0, 1.58), (.045, 0, 1.72), (.03, 0, 1.86), (.01, 0, 2.02), (-.005, 0, 2.13), (-.02, 0, 2.20), (-.025, 0, 2.235)])
SH = np.array([-.005, .195, 2.125]); LE = np.array([.125, .325, 1.905]); LW = np.array([.355, .195, 1.885])
RS = SH * [1, -1, 1]; RE = np.array([.10, -.315, 1.885]); RW = np.array([.345, -.165, 1.835])
HIP, KNE, CAL = np.array([.07, .11, 1.60]), np.array([.43, .335, 1.37]), np.array([.318, .358, 1.12])
ANK = np.array([.235, .368, .87]); TOE = np.array([.475, .392, .800])

def torso(s, o, k=.02):
    s.tube(TP, np.array([.19, .165, .178, .200, .190, .125, .070]) + o, np.array([.15, .115, .12, .125, .112, .085, .060]) + o, np.array([.16, .125, .135, .142, .118, .078, .058]) + o, k=k, n=80, cap=(.03, .012))
    s.ell(SH + [0, -.012, -.01], np.array([.072, .070, .080]) + o, k=.05)
def limb(v, P):
    """cylindrical coordinates about a polyline: along (m), angle*r (m), radius"""
    P = np.asarray(P, float); best = np.full(len(v), 9.); al = np.zeros(len(v)); an = np.zeros(len(v)); L = 0
    for a, b in zip(P[:-1], P[1:]):
        e = b - a; l = np.linalg.norm(e); e /= l; t = np.clip((v - a) @ e, 0, l); q = v - a - t[:, None] * e; d = np.linalg.norm(q, axis=1)
        X = norm(np.cross(e, [.13, .97, .2])); Y = np.cross(e, X); m = d < best; best[m] = d[m]; al[m] = L + t[m]; an[m] = np.arctan2(q[m] @ Y, q[m] @ X); L += l
    return al, an, best
def folds(v, P, amp, f=22., seed=0, twist=.5, lo=.35):
    """cloth folds running across / obliquely round a limb"""
    al, an, r = limb(v, P); c = np.c_[al * f + twist * 2 * np.sin(an + seed), np.cos(an) * 1.1 + seed * 3.1, np.sin(an) * 1.1 + seed]
    c = c + .55 * np.c_[sn(c * .7 + 3), sn(c * .7 + 11), sn(c * .7 + 19)]
    h = 1 - np.abs(sn(c)) * 1.9; h2 = 1 - np.abs(sn(c * 2.1 + 5)) * 1.9; return amp * (h + .38 * h2 - .6)
def hand(s, wr, d, up, g):
    X = norm(d); Z = norm(up - X * (up @ X)); Y = np.cross(Z, X); M = np.eye(4); M[:3, 0] = X; M[:3, 1] = Y * g; M[:3, 2] = Z; M[:3, 3] = wr; s.frame(M)
    s.tube([(-.05, 0, 0), (.0, 0, 0), (.03, 0, .002)], [.022, .021, .024], [.028, .027, .036], k=.01, lat=(0, 1, 0))
    s.ell((.050, .002, .001), (.044, .0155, .042), k=.018, mir=False)
    for i in range(4):
        z = .031 - .0205 * i; q = 1 - .06 * abs(i - 1) - .05 * (i == 3); s.tube([(.066, .004, z), (.094 * q, .004, z * 1.02), (.114 * q, -.012, z), (.108 * q, -.036, z * .95), (.082, -.040, z * .92)], [.0102, .0108, .0098, .0094, .0082], k=.0055, lat=(0, 0, 1))
        s.ell((.094 * q, .010, z * 1.02), (.0085, .0075, .0085), k=.006, mir=False); s.ell((.114 * q, -.010, z), (.007, .007, .0080), k=.005, mir=False)
    s.tube([(.018, -.006, .028), (.048, -.014, .046), (.076, -.026, .046), (.098, -.034, .038)], [.0145, .0125, .0110, .0085], k=.012)
    s.frame(None)

# ---- pieces: name -> (sculpt, lo, hi, voxel, half, displacement fn)
def pieces():
    out = {}
    wedge = lambda s, wt, zt, wb, zb, k=.004: s.tube([(.02, 0, zt + .06), (.12, 0, zt), (.20, 0, zb)], [wt, wt * .88, wb], .30, k=k, op=SUB, lat=(0, 1, 0), cap=(.01, .01))
    s = Sculpt(); torso(s, -.016); s.tube([(-.022, 0, 2.17), (-.026, 0, 2.262)], .070, .063, .066, k=.02, cap=(.004, .003)); s.tube([(-.026, 0, 2.20), (-.030, 0, 2.30)], .060, .053, .056, k=.002, op=SUB, cap=(.02, .02))
    out['shirt'] = (s, (-.16, 0, 1.75), (.2, .30, 2.30), .003, True, lambda v: folds(v, TP, .0016, 16, 2))
    s = Sculpt(); torso(s, -.004); s.tube([(-.02, 0, 2.17), (-.030, 0, 2.262)], .082, .074, .078, k=.02, cap=(.004, .003))
    s.tube([(-.026, 0, 2.18), (-.032, 0, 2.30)], .074, .066, .070, k=.002, op=SUB, cap=(.02, .02))
    s.tube([(.02, 0, 2.31), (.10, 0, 2.17), (.175, 0, 2.03)], [.070, .046, .004], .20, k=.003, op=SUB, cap=(.02, .004))
    s.tube([RS, RE, RW], [.062, .061, .039], k=.03, n=50, cap=(.02, .004)); s.tube([SH, LE, LW], [.062, .061, .039], k=.03, n=50, cap=(.02, .004))
    for a, b in ((LE, LW), (RE, RW)): s.tube([b - norm(b - a) * .012, b + norm(b - a) * .03], .031, k=.003, op=SUB, cap=(.01, .01))
    def fr(v):
        d = np.zeros(len(v))
        for S, E, W, sd in ((SH, LE, LW, 1), (RS, RE, RW, 5)):
            al, an, r = limb(v, [S, E, W]); el = np.linalg.norm(E - S); tot = el + np.linalg.norm(W - E); m = (r < .10) * ss((al - el * .66) / .07) * ss((tot - .015 - al) / .04); d += m * folds(v, [S, E, W], .0052, 27, sd, .9) * (1 + .8 * np.exp(-((al - el) / .07) ** 2))
        return d + (np.abs(v[:, 1]) < .15) * folds(v, TP, .0012, 9, 4)
    out['robe'] = (s, (-.17, -.42, 1.55), (.42, .42, 2.30), .0032, False, fr)
    s = Sculpt(); torso(s, .010); s.tube([(.05, 0, 1.63), (.055, 0, 1.50)], [.200, .235], [.17, .20], [.18, .22], k=.03, cap=(.02, .01))
    for S, E in ((SH, LE), (RS, RE)):
        e = S + (E - S) * .80; s.tube([S, S + (E - S) * .4, e], [.086, .098, .108], k=.045, cap=(.02, .003)); s.tube([S + (E - S) * .58, e + (E - S) * .1], [.080, .102], k=.003, op=SUB, cap=(.01, .01))
    s.tube([(-.02, 0, 2.33), (.10, 0, 2.18), (.19, 0, 1.98), (.21, 0, 1.72), (.24, 0, 1.45)], [.112, .098, .078, .050, .046], .20, k=.004, op=SUB, n=70)
    s.tube([(-.026, 0, 2.17), (-.032, 0, 2.33)], .088, .080, .082, k=.004, op=SUB, cap=(.02, .02))
    def ft(v):
        z = v[:, 2]; a = np.arctan2(v[:, 1], v[:, 0] - .04); up = folds(v, TP, .0026, 9, 1, .8) * ss((z - 1.80) / .1)
        dr = np.sin(a * 13 + 2.2 * np.sin(a * 3 + 1) + sn(np.c_[a, z * 3, z * 0]) * 2) * .010 * ss((1.70 - z) / .12); cinch = np.sin(a * 21 + 3 * np.sin(a * 2)) * .0045 * np.exp(-((z - 1.84) / .045) ** 2)
        sl = sum((limb(v, [S, E])[2] < .12) * (np.abs(v[:, 1]) > .2) * folds(v, [S, E], .004, 17, q, .8) for S, E, q in ((SH, LE, 3), (RS, RE, 6))); return up + dr + cinch + sl
    out['tunic'] = (s, (-.24, -.42, 1.44), (.30, .42, 2.27), .0032, False, ft)
    s = Sculpt(); s.tube([(.047, 0, 1.690), (.042, 0, 1.735), (.037, 0, 1.785)], [.196, .192, .191], [.146, .143, .142], [.158, .153, .152], k=.01, cap=(.010, .010))
    s.tube([(.045, 0, 1.60), (.037, 0, 1.87)], .165, .115, .125, op=SUB, k=.003, cap=(.01, .01)); s.ell((.185, .055, 1.735), (.022, .035, .036), k=.015, mir=False)
    for dy, dz in ((.02, -.20), (-.015, -.17)): s.tube([(.195, .055, 1.72), (.215, .055 + dy, 1.63), (.215, .06 + dy * 1.8, 1.735 + dz)], [.012, .024, .030], [.010, .007, .006], k=.008, cap=(.005, .003))
    out['sash'] = (s, (-.16, -.24, 1.50), (.27, .24, 1.83), .0025, False, lambda v: .0034 * np.sin(v[:, 2] * 330 + 5 * sn(np.c_[np.arctan2(v[:, 1], v[:, 0]) * 2.2, v[:, 2] * 5, v[:, 0] * 0])) * (v[:, 0] < .205) + .0010 * sn(v * 60))
    s = Sculpt(); s.tube([HIP - [.06, .05, 0], HIP, (HIP + KNE) / 2 + [0, .02, .015], KNE, (KNE + CAL) / 2 + [.012, .012, -.01], CAL + [.01, 0, .035], CAL + [0, 0, -.005]], [.12, .130, .128, .108, .106, .104, .074], [.12, .13, .13, .112, .110, .108, .076], k=.03, mir=True, n=80, cap=(.05, .02))
    s.ell((.03, 0, 1.60), (.17, .17, .10), k=.05, mir=False)
    LP = [HIP, KNE, CAL]
    def fp(v):
        w = v * [1, 1, 1]; w = np.c_[v[:, 0], np.abs(v[:, 1]), v[:, 2]]; al, an, r = limb(w, LP); L1 = np.linalg.norm(KNE - HIP); g = (v[:, 1] > 0) * 1.
        return folds(w + g[:, None] * [0, 0, .013], LP, .0068, 13, 2, 1.0) * ss(al / .06) * (1 + .7 * np.exp(-((al - L1) / .06) ** 2)) + .0045 * ss((al - L1 - .15) / .05) * np.sin(an * 14 + 2 * np.sin(an * 2))
    out['pants'] = (s, (-.20, -.50, 1.00), (.58, .50, 1.80), .0035, False, fp)
    s = Sculpt(); d = norm(TOE - ANK)
    s.tube([CAL + [.006, 0, .075], CAL + [0, 0, .0], (CAL + ANK) / 2 + [-.012, .003, .01], ANK + [-.004, 0, .02], ANK + [.0, 0, -.02]], [.074, .072, .064, .046, .045], [.080, .078, .070, .052, .050], k=.02, n=60, cap=(.004, .02))
    s.tube([CAL + [.006, 0, .10], CAL + [.002, 0, .03]], .066, .072, k=.004, op=SUB, cap=(.01, .01))
    s.tube([ANK + [-.030, 0, -.040], ANK + [.04, .003, -.040], ANK + [.12, .010, -.062], ANK + [.19, .016, -.082], TOE + [0, 0, -.006], TOE + [.034, .003, .012]], [.036, .040, .046, .041, .021, .004], [.040, .052, .036, .026, .016, .004], [.034, .034, .024, .020, .013, .004], k=.030, n=60, lat=(-.07, 1, 0))
    s.tube([ANK + [-.045, 0, -.080], ANK + [.02, .003, -.080], ANK + [.085, .008, -.092], ANK + [.15, .014, -.110], TOE + [.0, 0, -.024], TOE + [.036, .003, -.002]], [.034, .037, .040, .042, .022, .004], .0055, k=.003, n=50, lat=(-.07, 1, 0), cap=(.01, .004))
    s.tube([ANK + [-.030, 0, -.080], ANK + [-.026, .0, -.112]], [.034, .031], [.030, .027], k=.004, lat=(0, 1, 0), cap=(.004, .003))
    out['boot'] = (s, (.14, .28, .70), (.55, .47, 1.24), .0022, False, lambda v: folds(v, [CAL, ANK, TOE], .0038, 30, 4, .5) * np.exp(-((v[:, 2] - .93) / .055) ** 2) + .0012 * folds(v, [CAL, ANK, TOE], 1, 24, 7, .5) * (v[:, 2] > .9))
    s = Sculpt(); hand(s, LW, LW - LE + [.05, -.02, -.02], np.array([-.05, .35, 1.]), 1); hand(s, RW, RW - RE + [.05, .02, 0], np.array([-.05, -.35, 1.]), -1)
    out['hands'] = (s, (.27, -.26, 1.74), (.53, .30, 1.98), .0013, False, None)
    out['head'] = (face.build(), face.LO, face.HI, .00095, True, None)
    return out
def build(name, tag=''):
    s, lo, hi, h, half, disp = pieces()[name]; v, f = s.mesh(lo, hi, h, half=half); L = rig.laplacian(len(v), f)
    for _ in range(5): v = v + .5 * (L @ v - v); v = v - .46 * (L @ v - v)
    if disp:
        n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); N = np.zeros_like(v); [np.add.at(N, f[:, k], n) for k in range(3)]; d = disp(v)
        for _ in range(4): d = L @ d
        N = norm(N)
        for _ in range(6): N = L @ N
        v = v + norm(N) * d[:, None]
    np.savez(f'{C}/r_{name}.npz', v=v.astype(np.float32), f=f.astype(np.int32)); print(name, len(v))
if __name__ == '__main__':
    for n in sys.argv[1:]: build(n)
