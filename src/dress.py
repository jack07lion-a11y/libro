"""Assembles the dressed rider and the tack, and moves everything with the horse."""
import bpy, numpy as np, rider as R, face, mats, tack, coat, preview as pv, rig, cloth, horse as H
from mathutils import Matrix
from rig import ss, about, rot
from sdf import norm
from scipy.spatial import cKDTree
def load(n): d = np.load(f'{R.C}/r_{n}.npz'); return d['v'].astype(float), d['f']
def vnorm(v, f): n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); N = np.zeros_like(v); [np.add.at(N, f[:, k], n) for k in range(3)]; return norm(N), np.linalg.norm(n, axis=1)
def scatter(v, f, dens, n, rng):
    N, a = vnorm(v, f); w = a * dens[f].mean(1); t = rng.choice(len(f), n, p=w / w.sum()); b = rng.random((n, 2)); b = np.where(b.sum(1, keepdims=True) > 1, 1 - b, b); b = np.c_[1 - b.sum(1), b]; g = lambda x: np.einsum('nk,nk...->n...', b, x[f[t]]); return g(v), norm(g(N))
class Rider:
    def __init__(s, horse, hq=True):
        s.h = horse; s.parts = []; rng = np.random.default_rng(3); s.hv = horse.v; s.kd = cKDTree(horse.v[::3]); s.hW = horse.W[::3]
        P = lambda *a: np.array(a); Lm = R.limb
        def piece(n, mat, uv, td, amt, wfun, mirror=False):
            v, f = load(n); u = uv(v); a = (v, f, u, td(v), amt(v))
            if mirror: a = (np.r_[v, v * [1, -1, 1]], np.r_[f, f[:, ::-1] + len(v)], np.r_[u, u], np.r_[a[3], a[3]], np.r_[a[4], a[4]])
            o = pv.mesh(n, a[0], a[1], mat); pv.attr(o, 'uvm', a[2]); pv.attr(o, 'trimd', a[3]); pv.attr(o, 'amt', a[4]); s.parts.append((o, a[0], wfun(a[0])))
        chest = lambda v: ss((v[:, 2] - 1.68) / .25); zero = lambda v: 0 * v[:, 0]; one = lambda v: 0 * v[:, 0] + 1
        cyl = lambda v: np.c_[np.arctan2(v[:, 1], v[:, 0] - .02) * .17, v[:, 2], 0 * v[:, 0]]
        piece('shirt', mats.fabric('linen', (.72, .69, .62), 'sparse', .1, 0, trim=0., weave=1100), cyl, lambda v: one(v), zero, chest)
        def sleeve(v, S, E, W): al, an, r = Lm(v, [S, E, W]); return al, an, r, np.linalg.norm(E - S), np.linalg.norm(W - E)
        LA, RA = (R.SH, R.LE, R.LW), (R.RS, R.RE, R.RW)
        def ruv(v):
            u = cyl(v); 
            for A in (LA, RA): al, an, r, l1, l2 = sleeve(v, *A); m = (r < .095) & (al > .14); u[m] = np.c_[an * .05, al, 0 * al][m]
            c = (np.abs(v[:, 1]) < .13) & (v[:, 0] > .05); u[c] = np.c_[v[:, 1] + .075, v[:, 2], 0 * v[:, 2]][c]; return u
        def rtd(v):
            w = np.interp(v[:, 2], [2.03, 2.17, 2.31], [.004, .046, .070]); d = np.where((v[:, 0] > .03) & (v[:, 2] > 2.0), np.maximum(np.abs(v[:, 1]) - w, 0) + np.maximum(2.035 - v[:, 2], 0), 1)
            for A in (LA, RA): al, an, r, l1, l2 = sleeve(v, *A); m = (r < .08) & (al > l1 * .9); d[m] = np.minimum(d[m], np.maximum(l1 + l2 - .004 - al[m], 0) * .5)
            return np.minimum(d, np.where(v[:, 2] > 2.2, np.maximum(2.258 - v[:, 2], 0), 1))
        piece('robe', mats.fabric('robe', (.27, .014, .020), 'vine', .150, .95, trim=.017, trimtile=.05), ruv, rtd, lambda v: ((np.abs(v[:, 1]) < .13) & (v[:, 0] > .05)) * 1. , chest)
        def ttd(v):
            w = np.interp(v[:, 2], [1.45, 1.72, 1.98, 2.18, 2.33], [.046, .050, .078, .098, .112]); d = np.where(v[:, 0] > .02, np.maximum(np.abs(v[:, 1]) - w, 0), 1); d = np.where(v[:, 2] < 1.62, np.minimum(d, np.maximum(v[:, 2] - 1.487, 0)), d)
            for A in (LA, RA): al, an, r, l1, l2 = sleeve(v, *A); m = (r < .16) & (np.abs(v[:, 1]) > .245); d[m] = np.minimum(d[m], np.maximum(l1 * .815 - al[m], 0))
            return d
        def tuv(v):
            u = cyl(v)
            for A in (LA, RA): al, an, r, l1, l2 = sleeve(v, *A); m = (r < .16) & (np.abs(v[:, 1]) > .25); u[m] = np.c_[an * .09, al, 0 * al][m]
            return u
        navy = (.018, .027, .055); piece('tunic', mats.fabric('tunic', navy, 'sparse', .30, .9, trim=.026, trimtile=.065), tuv, ttd, lambda v: ss((np.abs(v[:, 1]) - .04) / .03), chest)
        piece('sash', mats.fabric('sash', (.085, .012, .016), 'sparse', .1, .0, trim=0., weave=1200, rough=.5), cyl, one, zero, lambda v: ss((v[:, 2] - 1.68) / .25))
        LP = [R.HIP, R.KNE, R.CAL]; L1 = np.linalg.norm(R.KNE - R.HIP); ab = lambda v: np.c_[v[:, 0], np.abs(v[:, 1]), v[:, 2]]
        def puv(v): return np.c_[v[:, 0] * .9 + v[:, 2] * .3 + .05, v[:, 2] * .95 - v[:, 0] * .3 + .06, 0 * v[:, 0]]
        piece('pants', mats.fabric('pants', navy, 'vine', .34, 1., trim=0.), puv, one, lambda v: np.exp(-((Lm(ab(v), LP)[0] - L1 * .93) / .085) ** 4) * ss((np.abs(v[:, 1]) - .27) / .05), zero)
        BP = [R.CAL + [0, 0, .08], R.CAL, R.ANK, R.TOE]
        def buv(v): al, an, r = Lm(v, BP); return np.c_[an * .06, al, 0 * al]
        piece('boot', mats.fabric('boot', (.26, .115, .042), 'vine', .19, .55, trim=.016, trimtile=.04, leather=True, rough=.5, sheen=.05, gold=(.50, .27, .085)), buv, lambda v: np.where(v[:, 2] > 1.0, np.maximum(1.196 - v[:, 2], 0) , 1.), one, zero, mirror=True)
        s._head(rng)
        cr, tp = tack.crown(); s.crown = [(o, v @ R.HF[:3, :3].T + R.HF[:3, 3]) for o, v in cr]; s.plume(tp, rng)
        tk, s.bit = tack.horse_tack(horse.field.eval); s.tack = []
        for o, v in tk:
            if o.name.split('.')[0] in ('stirrup', 'stirleather', 'saddle', 'red'): w = np.zeros((len(v), s.hW.shape[1]), np.float32); w[:, 0] = 1; s.tack.append((o, v, w)); continue
            _, i = s.kd.query(v, k=4); s.tack.append((o, v, s.hW[i].mean(1)))
        s.rein = pv.mesh('reins', np.zeros((4 * 480, 3)), np.concatenate([tack.grid_faces(60, 8, False, True) + 480 * k for k in range(4)]), mats.fabric('reinleather', (.075, .024, .012), 'vine', .1, 0, trim=0., leather=True, rough=.45, sheen=.05)); [pv.attr(s.rein, n, np.ones(1920)) for n in ('trimd', 'amt')]; pv.attr(s.rein, 'uvm', np.c_[np.tile(np.repeat(np.linspace(0, 1.2, 60), 8), 4), np.tile(np.arange(8) * .004, 240), np.zeros(1920)])
        s.ck = cloth.Cloak(); X = s.ck.r.reshape(-1, 2); s.cloak = pv.mesh('cloak', s.ck.x, s.ck.faces(), mats.silk()); wd = np.repeat(np.abs(s.ck.r[:, -1, 0] * 2), cloth.NU); td = np.minimum(np.minimum(wd / 2 - np.abs(X[:, 0]), X[:, 1].max() - X[:, 1]), 1); pv.attr(s.cloak, 'uvm', np.c_[X, 0 * X[:, 0]]); pv.attr(s.cloak, 'uv01', np.c_[X[:, 0] / 2. + .5, X[:, 1] / 2. + .03, 0 * X[:, 0]]); pv.attr(s.cloak, 'trimd', td)
        m = s.cloak.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = 1
        # brooches holding the cloak
        g = tack.Geo(); gm = tack.Geo()
        for sg in (1, -1):
            c = np.array([.098, .118 * sg, 2.168]); A = tack.frame(norm(np.array([1., .55 * sg, .55]))); q = np.linspace(0, 2 * np.pi, 40, endpoint=False); ring = lambda a, h: c + (np.cos(q)[:, None] * A[0] + np.sin(q)[:, None] * A[1]) * a + A[2] * h; g.add(np.stack([ring(a, h) for a, h in ((.001, .010), (.011, .011), (.015, .006), (.019, .010), (.023, .009), (.025, .002), (.025, -.012))]), tack.grid_faces(7, 40, False, True)); [g.ball(ring(.0285, .003)[k], .0036, 10) for k in range(0, 40, 4)]; gm.ball(c + A[2] * .010, .0095, 20, (1, 1, .6), A)
        q = np.linspace(-1, 1, 41); [g.ball((.115 + .072 * (1 - y * y) ** .5 * 1., .108 * y, 2.140 - .055 * (1 - y * y)), .0042, 10, (1, 1.5, 1)) for y in q]
        s.br = [g.obj('brooch', mats.metal('gold3')), gm.obj('brooch_g', mats.gem('ruby3', (.45, .004, .012)))]
    def _head(s, rng, hands=True, bald=False):
        """skin, eyes and every hair of the head"""
        one = lambda v: 0 * v[:, 0] + 1
        sk = mats.skin(); v, f = load('hands'); o = pv.mesh('hands', v, f, sk); n = coat.fbm(v, 30); pv.attr(o, 'rest', v); pv.attr(o, 'col', np.array([.385, .178, .100]) * (1 + .12 * n[:, None])); pv.attr(o, 'rgh', .44 + 0 * n); s.parts.append((o, v, one(v)))
        v, f = load('head'); s.headv = v; x, y, z = v.T; ay = np.abs(y); bl = lambda c, r: np.exp(-(((np.c_[x, ay, z] - c) / r) ** 2).sum(1)); col = np.tile([.40, .190, .108], (len(v), 1)) * (1 + .10 * coat.fbm(v, 25)[:, None])
        mix = lambda c, a: col * (1 - a[:, None]) + np.array(c) * a[:, None]
        col = mix((.44, .135, .082), .55 * np.clip(bl((.07, .05, -.025), (.03, .025, .02)) + bl((.11, 0, -.025), (.015, .018, .015)) + bl((-.01, .09, .01), (.02, .02, .03)), 0, 1)); col = mix((.24, .095, .060), .5 * bl(face.EYE + [.01, 0, -.004], (.03, .019, .012)))
        lip = np.clip(bl((.095, .0, -.0515), (.02, .022, .0045)) + bl((.094, 0, -.0610), (.02, .020, .0052)), 0, 1); col = mix((.36, .115, .088), .75 * ss(lip * 1.4))
        line = np.interp(x, [-.014, .000, .010, .024, .042, .060, .078, .092], [.016, .012, -.020, -.042, -.052, -.057, -.060, -.063]); beard = ss((line - z) / .0045) * ss((z + .140 + .35 * np.clip(.03 - x, 0, .1)) / .015) * (x > -.014) * ss((x + .014) / .005); lipx = (ay < .030 - .0) * (z > -.0685) * (x > .06); beard *= 1 - lipx * ss((.031 - ay) / .006); beard *= 1 - (ay > .011) * (ay < .024) * (z > -.077) * (x > .07) * .8; beard = np.maximum(beard, (ay < .009) * (z < -.067) * (z > -.09) * (x > .07) * 1.)
        mz = np.interp(ay, [0, .01, .02, .03, .038], [-.0385, -.0390, -.0420, -.0490, -.0575]); mus = ss((mz + .002 - z) / .003) * ss((z - (mz - .0115 - .12 * ay)) / .003) * (x > .062) * (ay < .040) * (1 - .6 * np.exp(-(ay / .003) ** 2)); bd = np.clip(np.maximum(beard, mus), 0, 1); col = mix((.018, .012, .010), .93 * bd)
        bz = np.interp(ay, [.007, .02, .036, .047, .060], [.0195, .0255, .0330, .0342, .0285]); col = mix((.06, .035, .025), .45 * np.exp(-((z - bz) / .0044) ** 2) * (ay > .008) * (ay < .056) * (x > .05))
        scalp = ss((z - np.interp(x, [-.13, -.05, -.01, .02, .05], [-.05, -.045, .015, .03, .07])) / .008) * (x < .062) * (1 - bl((-.008, .088, .01), (.017, .016, .034)) > .55)
        if not hands: scalp = ss((z - np.interp(x, [-.13, -.05, -.01, .012, .03, .055, .078, .1], [-.075, -.060, .010, .010, .045, .066, .074, .076])) / .006) * (1 - bl((-.008, .088, .01), (.017, .016, .034)) > .55)
        if not hands:                                              # rain-soaked hair roots, soot, a cut over the brow
            col = mix((.012, .009, .008), .92 * scalp); q = coat.fbm(v + 3.1, 55); q2 = coat.fbm(v + 7.7, 160); col = mix((.070, .042, .026), .42 * ss((q + .8 * q2 - .05) / .75) * (1 - scalp))
            cx = .034 + .010 * np.sin((z - .05) * 90); w = .0035 + .0025 * coat.fbm(v, 120); run = np.exp(-((y - cx - .25 * np.maximum(0, .02 - z)) / w) ** 2) * (x > .03) * (z < .058) * ss((z + .055) / .02) * ss((q2 + .75) / .3); cut = np.exp(-((z - .056 - .25 * (y - .034)) / .0022) ** 2 - ((y - .034) / .013) ** 2) * (x > .03); col = mix((.105, .006, .005), np.clip(.85 * run + cut, 0, 1)); chk = np.exp(-(((np.c_[x, y, z] - [.066, -.052, -.018]) / [.03, .013, .005]) ** 2).sum(1)); col = mix((.15, .012, .010), .8 * chk * ss((q2 + .4) / .4))
        col = mix((.05, .035, .03), .6 * scalp)
        o = pv.mesh('head', v, f, sk); pv.attr(o, 'rest', v); pv.attr(o, 'col', col); pv.attr(o, 'rgh', .48 + .04 * bd - .12 * ss(lip * 1.4) - .05 * bl((.1, 0, .0), (.03, .02, .04))); s.head = o; W = v @ R.HF[:3, :3].T + R.HF[:3, 3]; s.hw = W; s.hn = ss((W[:, 2] - 2.165) / .10)
        em = mats.eye(); s.eyes = [coat.ball('re' + str(i), face.ER * R.HSC, em) for i in range(2)]; s.hair = []
        hm = coat.hair_mat('beard', .36, .40)
        def grow(dens, n, lnf, dirf, K, curl, rad, nm, clump=.25, tone=(.0022, .0016, .0013)):
            p, nn = scatter(v, f, dens, n, rng); L_ = lnf(p) * rng.uniform(.6, 1.1, n); d = norm(dirf(p, nn) + rng.normal(0, clump, (n, 3))); Q = np.empty((n, K, 3)); Q[:, 0] = p - nn * .0008; ph = rng.uniform(0, 6.28, n)
            for k in range(1, K): t = k / (K - 1); d2 = norm(d + curl * np.c_[np.sin(ph + 5 * t), np.cos(ph + 4 * t), np.sin(ph * 2 + 4 * t)] * .5 + [0, 0, -.35 * t]); Q[:, k] = Q[:, k - 1] + d2 * (L_ / (K - 1))[:, None]
            o = coat.curves(nm, n, K, hm); coat.cset(o, 'radius', (rad * np.clip(1.1 - np.linspace(0, 1, K) ** 2 * .9, .1, 1))[None].repeat(n, 0).ravel()); c = np.array(tone) * rng.lognormal(0, .4, n)[:, None]; g = rng.random(n) < .018; c[g] = [.07, .062, .055]; coat.cset(o, 'col', c, 'CURVE'); q = Q @ R.HF[:3, :3].T + R.HF[:3, 3]; s.hair.append((o, q))
        cen = np.array([.092, 0, -.150]); grow(beard, 42000, lambda p: .0060 + .021 * ss((-.060 - p[:, 2]) / .045) * ss((p[:, 0] - .015) / .06), lambda p, n: n * .42 + norm(cen - p) * .85 + [0, 0, -.35], 7, .20, .00009, 'beard', .2)
        grow(mus, 9000, lambda p: .0062 + .0065 * ss(np.abs(p[:, 1]) / .03), lambda p, n: n * .16 + np.c_[0 * p[:, 0] - .25, np.sign(p[:, 1]) * (.55 + 8 * np.abs(p[:, 1])), 0 * p[:, 0] - .50], 6, .10, .000075, 'mus', .16)
        by = np.interp(ay, [.007, .02, .036, .047, .060], [.0195, .0255, .0330, .0342, .0285]); br = np.exp(-((z - by) / np.interp(ay, [.007, .035, .060], [.0046, .0044, .0018])) ** 2) * (ay > .0060) * (ay < .061) * (x > .045); grow(br, 5200, lambda p: .0080 + 0 * p[:, 0], lambda p, n: n * .22 + np.c_[0 * p[:, 0] - .2, np.sign(p[:, 1]), .60 - 14 * np.abs(p[:, 1])], 5, .08, .000075, 'brow', .10)
        grow(scalp, 16000, lambda p: .013 + 0 * p[:, 0], lambda p, n: n * .3 + [-.5, 0, -.8], 5, .1, .00006, 'scalp', .15) if hands else (grow(scalp, 105000, lambda p: .058 + 0 * p[:, 0], lambda p, n: n * .16 + np.c_[-.80 + 0 * p[:, 0], np.sign(p[:, 1]) * .30, -.30 - 3 * np.clip(.05 - p[:, 2], 0, .1)], 7, .26, .000085, 'scalp', .22), grow(scalp * (x > .015) * (z > .03), 900, lambda p: .070 + 0 * p[:, 0], lambda p, n: n * .75 + np.c_[.25 + 0 * p[:, 0], np.sign(p[:, 1]) * .55, -.55 + 0 * p[:, 0]], 9, .30, .000095, 'lock', .10))
        for g in (1, -1):                                                                      # lashes
            m = 110; t = np.linspace(-1, 1, m); up = np.arange(m) % 3 > 0; a = t * .82; base = face.EYE * [1, g, 1] + np.c_[.0134 * np.cos(a) + .0002, .0138 * np.sin(a) * g, np.where(up, .0022 * np.sqrt(1 - t ** 2 * .95), -.0064 * np.sqrt(1 - t ** 2 * .95))]; d = np.c_[np.ones(m), .55 * t * g, np.where(up, .25, -.5)]; q = base[:, None] + norm(d)[:, None] * (np.linspace(0, 1, 5) * .0062)[None, :, None]; q[..., 2] += np.where(up, 1, -.4)[:, None] * .0028 * np.linspace(0, 1, 5) ** 2; o = coat.curves('lash', m, 5, hm); coat.cset(o, 'radius', np.tile([5e-5, 5e-5, 4e-5, 3e-5, 1e-5], m)); coat.cset(o, 'col', np.full((m, 3), .006), 'CURVE'); s.hair.append((o, q @ R.HF[:3, :3].T + R.HF[:3, 3]))
    def plume(s, tp, rng):
        """white egret plume: a curved rachis with fine barbs"""
        K = 9; n = 9000; u = rng.random(n) ** .8; q = np.linspace(0, 1, 60); th = 1.75 - .35 * np.sin(np.pi * q) - 4.3 * q ** 2.0; T = np.stack([np.cos(th), .10 * q, np.sin(th)], 1); L = .150; C = tp + np.cumsum(T, 0) * L / 60; g = lambda a: np.stack([np.interp(u, q, a[:, i]) for i in range(3)], 1); c, t = g(C), g(norm(T)); sd = np.where(rng.random(n) < .5, 1, -1)[:, None]; A = norm(np.cross(t, [0, 1, 0])); d = norm(t * .9 + A * sd * .75 + rng.normal(0, .16, (n, 3)) + np.c_[0 * u, rng.normal(0, .28, n), 0 * u]); ln = .034 * np.sin(np.pi * np.clip(u * .86 + .10, 0, 1)) ** .7 * rng.uniform(.7, 1.1, n) + .006
        k = np.linspace(0, 1, K); P = c[:, None] + d[:, None] * (ln[:, None] * k)[..., None] + (t * .30 + np.array([0, 0, -.22]))[:, None] * (ln[:, None] * k ** 2)[..., None]; o = coat.curves('plume', n, K, coat.hair_mat('plume', .5, .6)); coat.cset(o, 'radius', np.tile(.00026 * np.clip(1.1 - k ** 2, .15, 1), n)); w = ss((u - .62) / .3)[:, None]; coat.cset(o, 'col', np.array([.93, .92, .90]) * (1 - w) + np.array([.36, .50, .62]) * w, 'CURVE'); s.hair.append((o, P @ R.HF[:3, :3].T + R.HF[:3, 3]))
        g_ = tack.Geo(); g_.tube(C, np.linspace(.0016, .0004, 60), 8); ob, v = g_.obj('rachis', pv.flat('rachis', (.8, .76, .68), .4)); s.crown.append((ob, v @ R.HF[:3, :3].T + R.HF[:3, 3]))
    def mats(s, st):
        B = s.h.P[0]; ch = B @ about(np.array([.04, 0, 1.70]), rot('z', st.get('chest_yaw', 0)) @ rot('x', st.get('chest_roll', 0)) @ rot('y', st.get('chest_pitch', 0))); y = st.get('rhead_yaw', 0); hd = ch @ about(np.array([-.01, 0, 2.22]), rot('z', y) @ rot('y', st.get('rhead_pitch', 0))); nk = ch @ about(np.array([-.02, 0, 2.20]), rot('z', y * .4)); return B, ch, hd, nk
    def lids(s, v, b):
        """rolls the upper eyelid (and its lashes) over the eyeball; v head-rest world space"""
        if b < 1e-3: return v
        l = (v - R.HF[:3, 3]) / R.HSC; out = l.copy()
        for c in face.eyes():
            p = l - c; r = np.linalg.norm(p, axis=-1); ph = np.arctan2(p[..., 2], p[..., 0]); w = ss((ph + .02) / .16) * ss((1.45 - ph) / .95) * ss((.0245 - r) / .007) * (p[..., 0] > 0); a = -b * .56 * w; x, z = p[..., 0], p[..., 2]; k = 1 + .035 * b * w
            q = np.stack([(x * np.cos(a) - z * np.sin(a)) * k, p[..., 1] * k, (x * np.sin(a) + z * np.cos(a)) * k], -1) + c; m = w > 0; out[m] = q[m]
        return out * R.HSC + R.HF[:3, 3]
    def update(s, st, t=0., cloak=None):
        B, ch, hd, nk = s.mats(st); hw = s.lids(s.hw, st.get('blink', 0)); A = lambda M, v: v @ M[:3, :3].T + M[:3, 3]
        def put(o, v): o.data.vertices.foreach_set('co', np.asarray(v, np.float32).ravel()); o.data.update()
        def cur(o, q): o.data.attributes['position'].data.foreach_set('vector', q.astype(np.float32).ravel()); o.data.update_tag()
        for o, v, w in s.parts: put(o, A(B, v) * (1 - w[:, None]) + A(ch, v) * w[:, None])
        w = s.hn[:, None]; put(s.head, np.where(w < .5, A(ch, hw) * (1 - 2 * w) + A(nk, hw) * 2 * w, A(nk, hw) * (2 - 2 * w) + A(hd, hw) * (2 * w - 1)))
        for o, q in s.hair: cur(o, A(hd, s.lids(q, st.get('blink', 0)) if not o.name.startswith(('scal', 'plum', 'Tfur')) else q))
        for o, v in s.crown: put(o, A(hd, v))
        for o, v in s.br: put(o, A(ch, v))
        for o, v, W in s.tack: put(o, rig.skin(v.astype(np.float32), W, s.h.P))
        gz = st.get('gaze', (0., 0.))
        for e, c in zip(s.eyes, face.eyes()): Y = norm(np.array([1, gz[0], gz[1]])); X = norm(np.cross(Y, [0, 0, 1])); Q = np.eye(4); Q[:3, 0] = X; Q[:3, 1] = Y; Q[:3, 2] = np.cross(X, Y); Q[:3, 3] = R.HF[:3, :3] @ c + R.HF[:3, 3]; e.matrix_world = Matrix(hd @ Q)
        V = []
        grip = [A(ch, HM[:3, :3] @ p + HM[:3, 3]) for HM, p in ((R.HL, np.array([.088, -.030, .020])), (R.HR, np.array([.088, -.030, .020])))]; low = [A(ch, HM[:3, :3] @ np.array([.074, -.030, -.040]) + HM[:3, 3]) for HM in (R.HL, R.HR)]; q = np.linspace(0, 1, 60)
        for g, b, e in ((1, s.bit[0], grip[0]), (-1, s.bit[1], grip[1])):
            a = A(s.h.P[rig.IX['head']], b + [0, .012 * g, -.02]); C = a + (e - a) * q[:, None]; C[:, 2] -= .10 * np.sin(np.pi * q ** 1.1) * (1 + .10 * np.sin(t * 5.23599)); C[:, 1] += g * .10 * np.sin(np.pi * q ** .75); G = tack.Geo(); G.tube(C, .0052, 8); V.append(G.v[0])
        for k in (0, 1): C = grip[k] + (low[k] - grip[k]) * q[:, None] if k == 0 else low[0] + (low[1] - low[0]) * q[:, None] - np.array([-.03, 0, .16]) * np.sin(np.pi * q)[:, None]; G = tack.Geo(); G.tube(C, .0052, 8); V.append(G.v[0])
        put(s.rein, np.concatenate(V)); X = np.asarray(s.ck.x if cloak is None else cloak, float); put(s.cloak, X); s.yield_tail(X); s.press(X, put)
    def press(s, X, put):
        """the cloak's weight flattens the garment folds beneath it"""
        G = X.reshape(cloth.NV, cloth.NU, 3); n = norm(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))).reshape(-1, 3); k = 40 * cloth.NU + cloth.NU // 2; n = n if n[k] @ np.array([-1, 0, .6]) > 0 else -n; T = cKDTree(X)
        for o, _, _ in s.parts:
            if o.name not in ('tunic', 'robe'): continue
            p = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', p); p = p.reshape(-1, 3).astype(float)
            for _ in range(2): d, i = T.query(p, distance_upper_bound=.04); ok = np.isfinite(d); i = np.where(ok, i, 0); q = p - X[i]; sd = (q * n[i]).sum(1); lat = np.linalg.norm(q - n[i] * sd[:, None], axis=1); a = np.where(ok & (sd > -.004), 1 - ss((lat - .010) / .008), 0); p -= n[i] * ((sd + .004) * a)[:, None]
            put(o, p)
    def yield_tail(s, X):
        a = s.h.tail.data.attributes['position']; p = np.empty(len(a.data) * 3, np.float32); a.data.foreach_get('vector', p); p = p.reshape(-1, 3).astype(float); G = X.reshape(cloth.NV, cloth.NU, 3); n = norm(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))).reshape(-1, 3); c = X.reshape(cloth.NV, cloth.NU, 3)[40, cloth.NU // 2]; m = n.reshape(cloth.NV, cloth.NU, 3)[40, cloth.NU // 2]; n = n if m @ np.array([-1, 0, .6]) > 0 else -n
        d, i = cKDTree(X).query(p, distance_upper_bound=.10); ok = np.isfinite(d); i = np.where(ok, i, 0); q = p - X[i]; sd = (q * n[i]).sum(1); lat = np.linalg.norm(q - n[i] * sd[:, None], axis=1); m = ok & (sd > -.008) & (lat < .02); s.poke = int((ok & (sd > 0) & (lat < .02)).sum()); p[m] -= n[i][m] * (sd[m] + .008)[:, None]; a.data.foreach_set('vector', p.astype(np.float32).ravel()); s.h.tail.data.update_tag()
