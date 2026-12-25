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
            for A in (LA, RA): al, an, r, l1, l2 = sleeve(v, *A); m = (r < .085) & (al > .12); u[m] = np.c_[an * .05, al, 0 * al][m]
            c = (np.abs(v[:, 1]) < .13) & (v[:, 0] > .05); u[c] = np.c_[v[:, 1] + .075, v[:, 2], 0 * v[:, 2]][c]; return u
        def rtd(v):
            w = np.interp(v[:, 2], [2.03, 2.17, 2.31], [.004, .046, .070]); d = np.where((v[:, 0] > .03) & (v[:, 2] > 2.0), np.maximum(np.abs(v[:, 1]) - w, 0) + np.maximum(2.035 - v[:, 2], 0), 1)
            for A in (LA, RA): al, an, r, l1, l2 = sleeve(v, *A); m = (r < .07) & (al > l1 * .9); d[m] = np.minimum(d[m], np.maximum(l1 + l2 - .004 - al[m], 0) * .5)
            return np.minimum(d, np.where(v[:, 2] > 2.2, np.maximum(2.258 - v[:, 2], 0), 1))
        piece('robe', mats.fabric('robe', (.27, .014, .020), 'vine', .150, .95, trim=.017, trimtile=.05), ruv, rtd, lambda v: ((np.abs(v[:, 1]) < .13) & (v[:, 0] > .05)) * 1. , chest)
        def ttd(v):
            w = np.interp(v[:, 2], [1.45, 1.72, 1.98, 2.18, 2.33], [.046, .050, .078, .098, .112]); d = np.where(v[:, 0] > .02, np.maximum(np.abs(v[:, 1]) - w, 0), 1); d = np.where(v[:, 2] < 1.62, np.minimum(d, np.maximum(v[:, 2] - 1.487, 0)), d)
            for A in (LA, RA): al, an, r, l1, l2 = sleeve(v, *A); m = (r < .14) & (np.abs(v[:, 1]) > .20); d[m] = np.minimum(d[m], np.maximum(l1 * .815 - al[m], 0))
            return d
        def tuv(v):
            u = cyl(v)
            for A in (LA, RA): al, an, r, l1, l2 = sleeve(v, *A); m = (r < .14) & (np.abs(v[:, 1]) > .21); u[m] = np.c_[an * .09, al, 0 * al][m]
            return u
        navy = (.018, .027, .055); piece('tunic', mats.fabric('tunic', navy, 'sparse', .30, .9, trim=.026, trimtile=.065), tuv, ttd, lambda v: ss((np.abs(v[:, 1]) - .04) / .03), chest)
        piece('sash', mats.fabric('sash', (.085, .012, .016), 'sparse', .1, .0, trim=0., weave=1200, rough=.5), cyl, one, zero, lambda v: ss((v[:, 2] - 1.68) / .25))
        LP = [R.HIP, R.KNE, R.CAL]; L1 = np.linalg.norm(R.KNE - R.HIP); ab = lambda v: np.c_[v[:, 0], np.abs(v[:, 1]), v[:, 2]]
        def puv(v): return np.c_[v[:, 0] * .9 + v[:, 2] * .3 + .05, v[:, 2] * .95 - v[:, 0] * .3 + .06, 0 * v[:, 0]]
        piece('pants', mats.fabric('pants', navy, 'vine', .34, 1., trim=0.), puv, one, lambda v: np.exp(-((Lm(ab(v), LP)[0] - L1 * .93) / .085) ** 4) * ss((np.abs(v[:, 1]) - .27) / .05), zero)
        BP = [R.CAL + [0, 0, .08], R.CAL, R.ANK, R.TOE]
        def buv(v): al, an, r = Lm(v, BP); return np.c_[an * .06, al, 0 * al]
        piece('boot', mats.fabric('boot', (.26, .115, .042), 'vine', .19, .55, trim=.016, trimtile=.04, leather=True, rough=.5, sheen=.05, gold=(.50, .27, .085)), buv, lambda v: np.where(v[:, 2] > 1.0, np.maximum(1.196 - v[:, 2], 0) , 1.), one, zero, mirror=True)
        # ---- skin
        sk = mats.skin(); v, f = load('hands'); o = pv.mesh('hands', v, f, sk); n = coat.fbm(v, 30); pv.attr(o, 'rest', v); pv.attr(o, 'col', np.array([.42, .195, .115]) * (1 + .12 * n[:, None])); pv.attr(o, 'rgh', .44 + 0 * n); s.parts.append((o, v, one(v)))
        v, f = load('head'); s.headv = v; x, y, z = v.T; ay = np.abs(y); bl = lambda c, r: np.exp(-(((np.c_[x, ay, z] - c) / r) ** 2).sum(1)); col = np.tile([.43, .205, .120], (len(v), 1)) * (1 + .10 * coat.fbm(v, 25)[:, None])
        mix = lambda c, a: col * (1 - a[:, None]) + np.array(c) * a[:, None]
        col = mix((.44, .135, .082), .55 * np.clip(bl((.07, .05, -.025), (.03, .025, .02)) + bl((.11, 0, -.025), (.015, .018, .015)) + bl((-.01, .09, .01), (.02, .02, .03)), 0, 1)); col = mix((.24, .095, .060), .5 * bl(face.EYE + [.01, 0, -.004], (.03, .019, .012)))
        lip = np.clip(bl((.095, .0, -.0515), (.02, .022, .0045)) + bl((.094, 0, -.0610), (.02, .020, .0052)), 0, 1); col = mix((.36, .115, .088), .75 * ss(lip * 1.4))
        line = np.interp(x, [-.02, -.002, .012, .035, .06, .080, .1], [.03, .015, -.022, -.040, -.052, -.060, -.064]); beard = ss((line - z) / .010) * ss((z + .135 + .35 * np.clip(.03 - x, 0, .1)) / .015) * (x > -.012) * ss((x + .012) / .008); lipx = (ay < .030 - .0) * (z > -.0685) * (x > .06); beard *= 1 - lipx * ss((.031 - ay) / .006); beard *= 1 - (ay > .011) * (ay < .024) * (z > -.077) * (x > .07) * .8; beard = np.maximum(beard, (ay < .009) * (z < -.067) * (z > -.09) * (x > .07) * 1.)
        mz = np.interp(ay, [0, .01, .02, .03, .038], [-.0375, -.0385, -.0420, -.050, -.058]); mus = ss((mz + .002 - z) / .003) * ss((z - (mz - .0115 - .12 * ay)) / .003) * (x > .062) * (ay < .040) * (1 - .6 * np.exp(-(ay / .003) ** 2)); bd = np.clip(np.maximum(beard, mus), 0, 1); col = mix((.075, .045, .035), .62 * bd)
        bz = np.interp(ay, [.006, .02, .036, .058], [.0225, .0290, .0375, .0300]); col = mix((.06, .035, .025), .75 * np.exp(-((z - bz) / .0042) ** 4) * (ay > .008) * (ay < .056) * (x > .05))
        scalp = ss((z - np.interp(x, [-.13, -.05, -.01, .02, .05], [-.05, -.045, .015, .03, .07])) / .008) * (x < .062) * (1 - bl((-.008, .088, .01), (.017, .016, .034)) > .55); col = mix((.05, .035, .03), .6 * scalp)
        o = pv.mesh('head', v, f, sk); pv.attr(o, 'rest', v); pv.attr(o, 'col', col); pv.attr(o, 'rgh', .40 + .06 * bd - .12 * ss(lip * 1.4) - .05 * bl((.1, 0, .0), (.03, .02, .04))); s.head = o; W = v @ R.HF[:3, :3].T + R.HF[:3, 3]; s.hw = W; s.hn = ss((W[:, 2] - 2.165) / .10)
        em = mats.eye(); s.eyes = [coat.ball('re' + str(i), face.ER * R.HSC, em) for i in range(2)]; s.hair = []
        hm = coat.hair_mat('beard', .28, .35)
        def grow(dens, n, lnf, dirf, K, curl, rad, nm, clump=.25, tone=(.012, .0075, .0055)):
            p, nn = scatter(v, f, dens, n, rng); L_ = lnf(p) * rng.uniform(.6, 1.1, n); d = norm(dirf(p, nn) + rng.normal(0, clump, (n, 3))); Q = np.empty((n, K, 3)); Q[:, 0] = p - nn * .0008; ph = rng.uniform(0, 6.28, n)
            for k in range(1, K): t = k / (K - 1); d2 = norm(d + curl * np.c_[np.sin(ph + 5 * t), np.cos(ph + 4 * t), np.sin(ph * 2 + 4 * t)] * .5 + [0, 0, -.35 * t]); Q[:, k] = Q[:, k - 1] + d2 * (L_ / (K - 1))[:, None]
            o = coat.curves(nm, n, K, hm); coat.cset(o, 'radius', (rad * np.clip(1.1 - np.linspace(0, 1, K) ** 2 * .9, .1, 1))[None].repeat(n, 0).ravel()); c = np.array(tone) * rng.lognormal(0, .4, n)[:, None]; g = rng.random(n) < .035; c[g] = [.22, .20, .18]; coat.cset(o, 'col', c, 'CURVE'); q = Q @ R.HF[:3, :3].T + R.HF[:3, 3]; s.hair.append((o, q))
        cen = np.array([.092, 0, -.150]); grow(beard, 16000, lambda p: .0075 + .019 * ss((-.055 - p[:, 2]) / .05) * ss((p[:, 0] - .01) / .06), lambda p, n: n * .55 + norm(cen - p) * .75 + [0, 0, -.25], 7, .32, .000062, 'beard')
        grow(mus, 4200, lambda p: .0085 + .010 * ss(np.abs(p[:, 1]) / .03), lambda p, n: n * .30 + np.c_[0 * p[:, 0] - .1, np.sign(p[:, 1]) * (.55 + 8 * np.abs(p[:, 1])), 0 * p[:, 0] - .62], 6, .15, .00006, 'mus', .12)
        by = np.interp(ay, [.006, .02, .036, .058], [.0225, .0290, .0375, .0300]); br = np.exp(-((z - by) / np.interp(ay, [.006, .035, .058], [.0042, .0036, .0016])) ** 4) * (ay > .0075) * (ay < .058) * (x > .05); grow(br, 4200, lambda p: .0085 + 0 * p[:, 0], lambda p, n: n * .22 + np.c_[0 * p[:, 0] - .2, np.sign(p[:, 1]), .55 - 13 * np.abs(p[:, 1])], 5, .08, .00006, 'brow', .10)
        grow(scalp, 9000, lambda p: .012 + 0 * p[:, 0], lambda p, n: n * .3 + [-.5, 0, -.8], 5, .1, .00006, 'scalp', .15)
        for g in (1, -1):                                                                      # lashes
            m = 110; t = np.linspace(-1, 1, m); up = np.arange(m) % 3 > 0; a = t * .82; base = face.EYE * [1, g, 1] + np.c_[.0142 * np.cos(a) - .0005, .0142 * np.sin(a) * g, np.where(up, .0050 * np.sqrt(1 - t ** 2 * .95), -.0060 * np.sqrt(1 - t ** 2 * .95))]; d = np.c_[np.ones(m), .55 * t * g, np.where(up, .25, -.5)]; q = base[:, None] + norm(d)[:, None] * (np.linspace(0, 1, 5) * .0062)[None, :, None]; q[..., 2] += np.where(up, 1, -.4)[:, None] * .0028 * np.linspace(0, 1, 5) ** 2; o = coat.curves('lash', m, 5, hm); coat.cset(o, 'radius', np.tile([5e-5, 5e-5, 4e-5, 3e-5, 1e-5], m)); coat.cset(o, 'col', np.full((m, 3), .006), 'CURVE'); s.hair.append((o, q @ R.HF[:3, :3].T + R.HF[:3, 3]))
        cr, tp = tack.crown(); s.crown = [(o, v @ R.HF[:3, :3].T + R.HF[:3, 3]) for o, v in cr]; s.plume(tp, rng)
        tk, s.bit = tack.horse_tack(horse.field.eval); s.tack = []
        for o, v in tk:
            if o.name.split('.')[0] in ('stirrup', 'stirleather', 'saddle', 'red'): w = np.zeros((len(v), s.hW.shape[1]), np.float32); w[:, 0] = 1; s.tack.append((o, v, w)); continue
            _, i = s.kd.query(v, k=4); s.tack.append((o, v, s.hW[i].mean(1)))
        s.rein = pv.mesh('reins', np.zeros((2 * 60 * 8, 3)), np.r_[tack.grid_faces(60, 8, False, True), tack.grid_faces(60, 8, False, True) + 480], mats.fabric('reinleather', (.075, .024, .012), 'vine', .1, 0, trim=0., leather=True, rough=.45, sheen=.05)); [pv.attr(s.rein, n, np.ones(960)) for n in ('trimd', 'amt')]; pv.attr(s.rein, 'uvm', np.c_[np.tile(np.repeat(np.linspace(0, 1.2, 60), 8), 2), np.tile(np.arange(8) * .004, 120), np.zeros(960)])
        s.ck = cloth.Cloak(); X = s.ck.r.reshape(-1, 2); s.cloak = pv.mesh('cloak', s.ck.x, s.ck.faces(), mats.silk()); wd = np.repeat(np.abs(s.ck.r[:, -1, 0] * 2), cloth.NU); td = np.minimum(np.minimum(wd / 2 - np.abs(X[:, 0]), X[:, 1].max() - X[:, 1]), 1); pv.attr(s.cloak, 'uvm', np.c_[X, 0 * X[:, 0]]); pv.attr(s.cloak, 'uv01', np.c_[X[:, 0] / 2. + .5, X[:, 1] / 2. + .03, 0 * X[:, 0]]); pv.attr(s.cloak, 'trimd', td)
        m = s.cloak.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = 1
        # brooches holding the cloak
        g = tack.Geo(); gm = tack.Geo()
        for sg in (1, -1): c = np.array([.107, .118 * sg, 2.150]); A = tack.frame(norm(np.array([1., .45 * sg, .25]))); t = np.linspace(0, 2 * np.pi, 40, endpoint=False); ring = lambda q, h: c + (np.cos(t)[:, None] * A[0] + np.sin(t)[:, None] * A[1]) * q + A[2] * h; g.add(np.stack([ring(q, h) for q, h in ((.001, .008), (.012, .009), (.017, .005), (.021, .009), (.026, .008), (.028, .002), (.028, -.006))]), tack.grid_faces(7, 40, False, True)); gm.ball(c + A[2] * .009, .011, 20, (1, 1, .6), A)
        [g.tube(np.array([(.107, .118 * q, 2.158), (.085, .150 * q, 2.192), (.050, .190 * q, 2.212), (.020, .215 * q, 2.196)]) , .0065, 10) for q in (1, -1)]
        s.br = [g.obj('brooch', mats.metal('gold3')), gm.obj('brooch_g', mats.gem('ruby3', (.45, .004, .012)))]
    def plume(s, tp, rng):
        """white egret plume: a curved rachis with fine barbs"""
        K = 9; n = 11000; u = rng.random(n) ** .85; q = np.linspace(0, 1, 60); th = 1.45 - .25 * q + 2.55 * q ** 3.2; T = np.stack([-np.cos(th) * .0 + -np.cos(th), 0 * q + .10 * q, np.sin(th)], 1); L = .205; C = tp + np.cumsum(T, 0) * L / 60; g = lambda a: np.stack([np.interp(u, q, a[:, i]) for i in range(3)], 1); c, t = g(C), g(norm(T)); sd = np.where(rng.random(n) < .5, 1, -1)[:, None]; A = norm(np.cross(t, [0, 1, 0])); d = norm(t * .9 + A * sd * .75 + rng.normal(0, .16, (n, 3)) + np.c_[0 * u, rng.normal(0, .28, n), 0 * u]); ln = .062 * np.sin(np.pi * np.clip(u * .86 + .10, 0, 1)) ** .7 * rng.uniform(.7, 1.1, n) + .006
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
        for o, q in s.hair: cur(o, A(hd, s.lids(q, st.get('blink', 0)) if o.name.startswith('lash') else q))
        for o, v in s.crown: put(o, A(hd, v))
        for o, v in s.br: put(o, A(ch, v))
        for o, v, W in s.tack: put(o, rig.skin(v.astype(np.float32), W, s.h.P))
        gz = st.get('gaze', (0., 0.))
        for e, c in zip(s.eyes, face.eyes()): Y = norm(np.array([1, gz[0], gz[1]])); X = norm(np.cross(Y, [0, 0, 1])); Q = np.eye(4); Q[:3, 0] = X; Q[:3, 1] = Y; Q[:3, 2] = np.cross(X, Y); Q[:3, 3] = R.HF[:3, :3] @ c + R.HF[:3, 3]; e.matrix_world = Matrix(hd @ Q)
        V = []
        for g, b, wr in ((1, s.bit[0], R.LW), (-1, s.bit[1], R.RW)):
            a = A(s.h.P[rig.IX['head']], b + [0, .012 * g, -.02]); e = A(ch, wr + [.075, -.018 * g, -.006]); q = np.linspace(0, 1, 60); C = a + (e - a) * q[:, None]; C[:, 2] -= .13 * np.sin(np.pi * q) * (1 + .10 * np.sin(t * 5.23599)); C[:, 1] += g * .13 * np.sin(np.pi * q ** .8); G = tack.Geo(); G.tube(C, .0055, 8); V.append(G.v[0])
        put(s.rein, np.concatenate(V)); put(s.cloak, s.ck.x if cloak is None else cloak)
