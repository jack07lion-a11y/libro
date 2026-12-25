"""The ant and its grain, sculpted at 100:1 (1 unit = 1 cm of ant)."""
import numpy as np, bpy, rig, preview as pv, coat, tack
from sdf import Sculpt, SUB, RIDGE, norm
from nodes import G
from mathutils import Matrix
A = lambda *a: np.array(a, float)
def legs(ph=0.):
    """tripod gait: body axis +X, belly towards -Z, feet on z=0"""
    out = []
    for i, (bx, fx) in enumerate(((.18, .62), (.04, .05), (-.10, -.62))):
        for g in (1, -1):
            up = (i + (g > 0)) % 2; s = np.sin(ph + np.pi * up); x = fx + .10 * np.cos(ph + np.pi * up); lift = max(0, s) * .14; c = A(bx, .07 * g, .27); f = A(x, (.62 + .06 * (i == 1)) * g, lift); k = A(bx + (x - bx) * .42, .36 * g, .60 + .06 * (i == 2)); t = c + (k - c) * .16 + A(0, .02 * g, -.03); m = k + (f - k) * .62; out.append((c, t, k, m, f, g))
    return out
def body():
    s = Sculpt(); E = lambda *a, **k: s.ell(*a, mir=False, **k)
    E((.62, 0, .37), (.185, .175, .135), ((1, 0, -.35), (0, 0, 1)), k=.03); s.ell((.55, .085, .40), (.12, .10, .11), k=.04); s.tube([(.60, 0, .49), (.50, 0, .50)], .004, op=RIDGE, amp=-.010, k=.02)
    s.ell((.69, .125, .42), (.040, .028, .046), k=.006)                                             # eyes
    E((.36, 0, .36), (.05, .05, .05), k=.03); E((.22, 0, .38), (.155, .105, .115), ((1, 0, .1), (0, 0, 1)), k=.03); E((-.02, 0, .35), (.135, .090, .095), k=.03); s.tube([(.09, .1, .50), (.095, 0, .505), (.09, -.1, .50)], .004, op=RIDGE, amp=-.022, k=.018)
    E((-.19, 0, .33), (.040, .045, .050), k=.018); E((-.20, 0, .40), (.022, .05, .055), k=.012); E((-.27, 0, .32), (.045, .035, .035), k=.02)
    E((-.55, 0, .39), (.29, .205, .195), ((1, 0, .12), (0, 0, 1)), k=.03)
    for x, r in ((-.40, .19), (-.53, .206), (-.66, .185), (-.77, .12)): a = np.linspace(0, 2 * np.pi, 24); s.tube(np.c_[np.full(24, x) - .02 * np.sin(a), r * np.cos(a), .39 + (x + .55) * .12 + r * .96 * np.sin(a)], .003, op=RIDGE, amp=-.010, k=.013, lat=(1, 0, 0))
    s.tube([(.755, .075, .31), (.86, .105, .285), (.93, .055, .275), (.945, .012, .275)], [.036, .030, .020, .006], [.026, .022, .016, .006], k=.018, mir=True)                       # mandibles
    s.tube([(.74, .07, .43), (.80, .20, .58), (.83, .27, .66)], [.018, .013, .016], k=.01, mir=True); s.tube([(.83, .27, .66), (.95, .30, .66), (1.10, .30, .58), (1.20, .28, .49)], [.015, .018, .021, .012], k=.008, mir=True, n=40)
    return s
def limbs(ph):
    s = Sculpt()
    for c, t, k, m, f, g in legs(ph): s.tube([c, t], [.040, .026], k=.01, n=10); s.tube([t, (t + k) / 2 + [0, 0, .015], k], [.022, .034, .018], k=.012, n=16); s.tube([k, (k + m) / 2, m], [.017, .021, .013], k=.010, n=16); d = norm(f - m); s.tube([m, f], [.011, .008], k=.006, n=14); s.tube([f - d * .02, f + A(d[0], d[1], 0) * .05], [.008, .003], k=.004, n=6)
    return s
def build_(X, ph=0., grain=True, detail=1.):
    """X: 4x4 (may scale); returns nothing"""
    r = np.random.default_rng(3); T = lambda p: p @ X[:3, :3].T + X[:3, 3]; sc = np.linalg.norm(X[:3, 0]); g = G('chitin'); p = g.attr('rest', 'Vector'); n = g.noise(p, 9, 6); f = g.noise(p, 90, 4); ce = g.n('TexVoronoi', 0, None, Vector=p, Scale=70.)
    g.bsdf(Base_Color=g.mix(n, (.012, .004, .003), (.075, .018, .008)), Roughness=g.math('ADD', .20, g.math('MULTIPLY', f, .22)), Coat_Weight=.6, Coat_Roughness=.12, Subsurface_Weight=.08, Subsurface_Scale=.05, Normal=g.bump(g.math('ADD', g.math('MULTIPLY', f, .6), g.math('MULTIPLY', ce, .6)), .45, .006 * sc)); V = []
    for s, lo, hi, h in ((body(), (-.95, -.4, .10), (1.30, .4, .75), .0085), (limbs(ph), (-.9, -.85, -.06), (.9, .85, .75), .0075)):
        v, fc = s.mesh(lo, hi, h); L = rig.laplacian(len(v), fc)
        for _ in range(3): v = v + .5 * (L @ v - v); v = v - .46 * (L @ v - v)
        o = pv.mesh('ant', T(v), fc, g.m); pv.attr(o, 'rest', v); n_ = np.zeros_like(v); fn = np.cross(v[fc[:, 1]] - v[fc[:, 0]], v[fc[:, 2]] - v[fc[:, 0]]); [np.add.at(n_, fc[:, k], fn) for k in range(3)]; V.append((v, norm(n_)))
    v = np.concatenate([a[0] for a in V]); nn = np.concatenate([a[1] for a in V]); n = int(5200 * detail); i = r.choice(len(v), n); K = 5; q = np.linspace(0, 1, K); ln = r.uniform(.018, .062, n); d = norm(nn[i] + r.normal(0, .3, (n, 3)) + [-.5, 0, 0]); P = v[i][:, None] + d[:, None] * (ln[:, None] * q)[..., None]; P[..., 0] -= .3 * ln[:, None] * q ** 2; o = coat.curves('setae', n, K, coat.hair_mat('setae', .35, .4)); coat.cset(o, 'position', T(P.reshape(-1, 3))); coat.cset(o, 'radius', np.tile(.0016 * sc * np.clip(1.1 - q, .1, 1), n)); coat.cset(o, 'col', np.tile([.30, .16, .07], (n, 1)), 'CURVE')
    if grain:                                                         # barley grain, larger than the head
        s = Sculpt(); R_ = ((.35, .25, .90), (1, 0, -.3)); c = A(1.10, .0, .42); s.ell(c, (.47, .185, .165), R_, k=.01, mir=False); a = norm(R_[0]); s.tube([c - a * .40 + A(.16, 0, 0), c + A(.175, 0, 0), c + a * .40 + A(.14, 0, 0)], .006, op=RIDGE, amp=-.045, k=.045); s.ell(c - a * .46, (.05, .04, .04), k=.03, mir=False)
        v, fc = s.mesh((.6, -.45, -.2), (1.6, .5, 1.05), .009); v = v + .0035 * np.sin(np.arctan2(v[:, 1], v[:, 0] - 1.1) * 22)[:, None] * norm(v - c); w = G('grain'); p = w.attr('rest', 'Vector'); n = w.noise(w.n('Mapping', 0, None, Vector=p, Scale=(26., 26., 5.)), 1., 6); w.bsdf(Base_Color=w.mix(n, (.42, .22, .06), (.82, .56, .24)), Roughness=.42, Subsurface_Weight=.35, Subsurface_Scale=.10 * sc, Subsurface_Radius=(1., .6, .25), Coat_Weight=.25, Coat_Roughness=.3, Normal=w.bump(n, .4, .012 * sc)); o = pv.mesh('grain', T(v), fc, w.m); pv.attr(o, 'rest', v)
build = build_
if __name__ == '__main__':
    import cv2; O = '/tmp/claude-0/s/256761200258/scratchpad/w/'; pv.reset(); pv.studio(); build(np.eye(4), .8); bpy.context.scene.cycles_curves.shape = 'RIBBONS'
    pv.cam((3.2, 3.6, 1.7), (.15, 0, .38), 62, 16); pv.render(O + 'ant.jpg', 900, 480, 20, 5)
