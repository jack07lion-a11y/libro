"""Horse surface: skin, short coat, mane, forelock, tail, eyes. Curves are generated, never imported."""
import bpy, numpy as np, os, horse as H, rig, preview as pv
from nodes import G
from rig import ss
from scipy.ndimage import map_coordinates
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache')

_r = np.random.default_rng(5); _N = _r.random((32, 32, 32))
def noise3(p, s=1.): return map_coordinates(_N, (np.asarray(p) * s).T % 32, order=1, mode='grid-wrap') * 2 - 1
def fbm(p, s, o=3): return sum(noise3(p + 7.3 * i, s * 2 ** i) / 2 ** i for i in range(o))

def coat_color(v, hl, head):
    z = v[:, 2]; n = fbm(v, 5); n2 = fbm(v + 3, 26)
    c = np.array([.200, .082, .034]) * (1 + .22 * n + .12 * n2)[:, None]
    light = ss((1.02 - z) / .25) * ss((np.abs(v[:, 0]) < .45) * 1.) * .35; c = c * (1 + light[:, None] * [1, 1.25, 1.5])
    top = ss((z - 1.40) / .2) * (v[:, 0] < .45); c *= (1 - .28 * top)[:, None]
    dark = np.array([.030, .015, .010]); a = ss((.66 + .06 * n - z) / .24) * .93; c = c * (1 - a)[:, None] + dark * a[:, None]
    s, y, d = hl.T; muz = head * ss((s - .43 + .02 * n) / .13) * .93; c = c * (1 - muz)[:, None] + np.array([.022, .014, .012]) * muz[:, None]
    er = np.linalg.norm((hl - H.EYE * [1, 1, 1]) * [1, 0, 1], axis=1); er2 = np.linalg.norm(np.c_[s - H.EYE[0], np.abs(y) - H.EYE[1], d - H.EYE[2]], axis=1)
    a = head * ss((.052 - er2) / .022) * .85; c = c * (1 - a)[:, None] + dark * a[:, None]
    wd = np.interp(s, [.05, .10, .15, .20, .27, .36, .44], [0, .016, .030, .018, .009, .008, 0]) * (1 + .35 * n2)
    a = head * ss((wd - np.abs(y + .003 * n)) / .007 + .5) * (d > .03) * (s > .055) * (s < .435); c = c * (1 - a)[:, None] + np.array([.68, .62, .55]) * a[:, None]
    return np.clip(c, .004, 1)

def curves(name, n, k, mat):
    cu = bpy.data.hair_curves.new(name); cu.add_curves([k] * n); o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(mat); return o
def cset(o, name, a, dom='POINT'):
    a = np.asarray(a, np.float32); d = o.data; t = 'FLOAT' if a.ndim == 1 else 'FLOAT_VECTOR'
    A = d.attributes.get(name) or d.attributes.new(name, t, dom); A.data.foreach_set('value' if a.ndim == 1 else 'vector', a.ravel())
def hair_mat(name, rough=.32, rad=.45, coat=0.):
    g = G(name); c = g.attr('col', 'Vector')
    return g.surf(g.n('BsdfHairPrincipled', 0, dict(model='CHIANG', parametrization='COLOR'), Color=c, Roughness=rough, Radial_Roughness=rad, Coat=coat, Random_Roughness=.2))

def skin_mat():
    g = G('skin'); r = g.attr('rest', 'Vector'); hoof = g.attr('hoof', 'Fac'); wet = g.attr('wet', 'Fac')
    p = g.noise(r, 420, 3); rings = g.n('TexWave', 'Fac', dict(bands_direction='Z'), Vector=r, Scale=38., Distortion=5., Detail=3.); grain = g.noise(g.n('Mapping', 0, None, Vector=r, Scale=(220, 220, 9)), 1, 3)
    hc = g.mix(grain, (.012, .009, .007), (.10, .07, .05)); col = g.mix(hoof, g.attr('col', 'Vector'), hc)
    h = g.math('ADD', g.math('MULTIPLY', p, .25), g.math('MULTIPLY', hoof, g.math('ADD', g.math('MULTIPLY', rings, .22), grain)))
    rg = g.math('SUBTRACT', g.math('SUBTRACT', .58, g.math('MULTIPLY', hoof, .17)), g.math('MULTIPLY', wet, .42))
    g.bsdf(Base_Color=col, Roughness=rg, Normal=g.bump(h, .5, .0012), Sheen_Weight=.25, Sheen_Roughness=.4, Sheen_Tint=(1, .7, .5)); return g.m
def eye_mat():
    g = G('eye'); l = g.attr('loc', 'Vector'); s = g.n('SeparateXYZ', None, None, Vector=l); x, y, z = s.outputs
    # horizontal pupil, amber-brown iris
    e = g.math('SQRT', g.math('ADD', g.math('POWER', g.math('MULTIPLY', x, 1.35), 2), g.math('POWER', g.math('MULTIPLY', z, 2.6), 2)))
    q = g.math('SQRT', g.math('ADD', g.math('POWER', x, 2), g.math('POWER', z, 2)))
    n = g.noise(l, 9, 4); iris = g.mix(n, (.006, .0025, .0012), (.024, .009, .003)); c = g.mix(g.ramp(e, .66, .74), (.0015, .0012, .002), iris); c = g.mix(g.ramp(q, .80, .93), c, (.10, .07, .055))
    g.bsdf(Base_Color=c, Roughness=.35, Coat_Weight=1., Coat_Roughness=.012, Coat_IOR=1.36); return g.m

def ball(name, r, mat, seg=64):
    a = np.linspace(0, np.pi, seg // 2 + 1); b = np.linspace(0, 2 * np.pi, seg, endpoint=False)
    p = np.array([(np.sin(i) * np.cos(j), np.cos(i), np.sin(i) * np.sin(j)) for i in a for j in b]); n = seg
    q = [[i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n] for i in range(seg // 2) for j in range(n)]
    o = pv.mesh(name, p * r, q, mat); pv.attr(o, 'loc', p); return o

class Fast:
    """trilinear cache of the horse field near its surface (makes strap / mane projection instant)"""
    def __init__(s, h=.005):
        import sdf; p = f'{C}/field.npy'; s.h = h; s.lo = np.array([H.LO[0] - .05, 0, -.05]); n = np.array([46, 9, 42])
        if not os.path.exists(p): np.save(p, sdf.volume(s.lo, h, n, 12, *H.build().arrays()))
        s.V = np.load(p)
    def eval(s, p): q = np.asarray(p, float).reshape(-1, 3); q = (np.c_[q[:, 0], np.abs(q[:, 1]), q[:, 2]] - s.lo) / s.h; return map_coordinates(s.V, q.T, order=1, mode='nearest').reshape(np.shape(p)[:-1])
class Horse:
    def __init__(s, tag, nhair=500000, mane=30000, tail=14000, seed=1):
        d = np.load(f'{C}/horse_{tag}.npz'); s.v, s.f, s.W = d['v'], d['f'], d['W']; v, f = s.v, s.f; rng = np.random.default_rng(seed); s.rng = rng
        s.field = Fast(); fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); ar = np.linalg.norm(fn, axis=1) / 2
        vn = np.zeros_like(v); [np.add.at(vn, f[:, k], fn) for k in range(3)]; vn = H.norm(vn)
        hl = (v - H.POLL) @ np.linalg.inv(H.HM[:3, :3]).T; head = s.W[:, rig.IX['head']]; col = coat_color(v, hl, head)
        ears = s.W[:, rig.IX['earL']] + s.W[:, rig.IX['earR']]
        hoof = ss((.110 - .35 * (v[:, 0] - np.where(v[:, 0] > 0, H.F['coronet'][0], H.H['coronet'][0])) - v[:, 2]) / .006)
        yy = np.abs(hl[:, 1]); nos = np.linalg.norm((np.c_[hl[:, 0], yy, hl[:, 2]] - [.560, .052, .008]) / [.032, .022, .024], axis=1); er = np.linalg.norm(np.c_[hl[:, 0], yy, hl[:, 2]] - H.EYE, axis=1)
        wet = np.clip(ss((1.05 - nos) / .3) * .7 + ss((.030 - er) / .006) * .8, 0, 1) * (head > .5)
        col = col * (1 - .75 * wet)[:, None]
        s.o = pv.mesh('horse', v, f, skin_mat()); [pv.attr(s.o, n, a) for n, a in (('rest', v), ('col', col * .8), ('hoof', hoof), ('wet', wet))]
        # ---- short coat
        fl = np.zeros_like(v); IX = rig.IX; fl += s.W[:, :1] * [-1, 0, -.6]
        for i in range(rig.NK): fl += s.W[:, IX[f'neck{i}']][:, None] * np.array([-.55, 0, -.85])
        fl += head[:, None] * (H.HA + 0 * H.HD); fl += ears[:, None] * (H.HD - .9 * H.HA)
        leg = s.W[:, IX['FL_up']:].sum(1); fl += leg[:, None] * [-.25, 0, -1]; fl -= (fl * vn).sum(1, keepdims=True) * vn; fl = H.norm(fl)
        L = rig.laplacian(len(v), f)
        for _ in range(20): fl = L @ fl
        fl -= (fl * vn).sum(1, keepdims=True) * vn; fl = H.norm(fl)
        dens = (1 - ss(hoof * 2)) * (1 - ss(wet * 1.6)) * (1 + 1.5 * head + .8 * (v[:, 2] < .7)); w = ar * dens[f].mean(1)
        t = rng.choice(len(f), nhair, p=w / w.sum()); b = rng.random((nhair, 2)); b = np.where(b.sum(1, keepdims=True) > 1, 1 - b, b); b = np.c_[1 - b.sum(1), b].astype(np.float32)
        g = lambda a: np.einsum('nk,nk...->n...', b, a[f[t]])
        p, n, u = g(v), H.norm(g(vn)), H.norm(g(fl)); hd, ea, z = g(head), g(ears), p[:, 2]
        ln = .0125 * (1 - .52 * hd) * (1 - .45 * ea) * (1 - .3 * ss((.7 - z) / .2)) + .010 * ss((.14 - z) / .03) + .012 * ss((.27 - z) / .03) * ss((z - .20) / .03); ln *= rng.uniform(.65, 1.2, nhair)
        side = np.cross(n, u); j = fbm(p, 11, 2) * .16 + rng.normal(0, .10, nhair); u = H.norm(u + side * j[:, None]); lift = .20 + .07 * fbm(p + 9, 60, 1) + rng.normal(0, .05, nhair); lift = np.clip(lift, .08, .5)[:, None]
        K = np.array([0, .5, 1.]); pts = np.stack([p + ln[:, None] * (u * k * .97 + n * (lift * (k - .55 * k * k)) - n * .02) for k in K], 1)
        s.cr = pts.astype(np.float32); s.cW = g(s.W); s.coat = curves('coat', nhair, 3, hair_mat('coat', .30, .5))
        rad = (.00016 + .00007 * (1 - hd)) * np.sqrt(6e5 / nhair) ** .8; cset(s.coat, 'radius', (rad[:, None] * [1, .8, .15]).ravel())
        cc = g(coat_color(v, hl, head) * (1 - .6 * wet)[:, None]) * rng.lognormal(0, .16, nhair)[:, None]; cset(s.coat, 'col', np.clip(cc * 1.15, .003, .95), 'CURVE')
        s._mane(mane, rng); s._tail(tail, rng); em = eye_mat(); s.eyes = [ball('heye' + str(i), H.EYE_R, em) for i in range(2)]
    # ---- mane + forelock, grown in rest pose against the implicit surface
    def _grow(s, root, d0, ln, K, side, stiff, rng, wind=(-.25, 0, 0)):
        N = len(root); P = np.empty((N, K, 3)); P[:, 0] = root; d = H.norm(d0); st = ln[:, None] / (K - 1)
        for k in range(1, K):
            d = H.norm(d * stiff + (1 - stiff) * (np.array([0, 0, -1.]) + np.asarray(wind) + side * .30)); q = P[:, k - 1] + d * st
            e = s.field.eval(q); bad = e < .010
            if bad.any():
                qb = q[bad]; h = 2e-3; gr = np.stack([s.field.eval(qb + np.eye(3)[a] * h) - s.field.eval(qb - np.eye(3)[a] * h) for a in range(3)], 1); gr = H.norm(gr); q[bad] = qb + gr * (.010 - e[bad])[:, None]
                d[bad] = H.norm(q[bad] - P[:, k - 1][bad])
            P[:, k] = q
        return P
    def _mane(s, N, rng):
        nc = 420; K = 14; u = np.sort(rng.random(nc)) ** .95; crest = np.array([(.43, 0, 1.66), (.48, 0, 1.75), (.565, 0, 1.90), (.655, 0, 2.06), (.78, 0, 2.165), (.915, 0, 2.17)]); T = np.linspace(0, 1, 6)
        cr = lambda a: np.stack([np.interp(a, T, crest[:, i]) for i in range(3)], -1)
        def proj(q):
            for _ in range(5):
                e = s.field.eval(q); h = 2e-3; gr = np.stack([s.field.eval(q + np.eye(3)[a] * h) - s.field.eval(q - np.eye(3)[a] * h) for a in range(3)], 1); q = q - H.norm(gr) * (e + .002)[:, None]
            return q
        sd = np.where(rng.random(nc) < .62, 1., -1.); ln = .175 * (.65 + .5 * np.sin(np.pi * np.clip(u * .9 + .12, 0, 1))) * rng.uniform(.8, 1.15, nc)
        root = proj(cr(u) + np.c_[np.zeros(nc), sd * rng.uniform(.0, .012, nc), np.zeros(nc)])
        gd = s._grow(root, np.c_[np.full(nc, -.14) + rng.normal(0, .22, nc), sd * rng.uniform(.15, .75, nc), np.full(nc, .85)], ln, K, np.c_[np.zeros(nc), sd * 1.2, np.zeros(nc)], rng.uniform(.74, .90, nc)[:, None], rng, (-.10, 0, 0))
        # forelock
        nf = 34; fr = proj(H.POLL + np.einsum('ij,nj->ni', H.HM[:3, :3], np.c_[rng.uniform(-.01, .03, nf), rng.uniform(-.018, .018, nf), np.full(nf, .06)])); sf = rng.normal(0, .5, nf)
        gf = s._grow(fr, np.c_[np.full(nf, .8), sf * .5, np.full(nf, .55)], rng.uniform(.17, .27, nf), K, np.c_[np.zeros(nf), sf, np.zeros(nf)], .72, rng, (.1, 0, 0))
        gd = np.r_[gd, gf]; W0 = np.r_[u, np.full(nf, 2.)]; pick = rng.integers(0, len(gd), N); k = np.linspace(0, 1, K)
        wid = np.where(pick < nc, .0085, .0065)[:, None] * rng.normal(0, 1, (N, 3)) * [1, .55, 1]; tip = .55 + .7 * rng.random(N)
        P = gd[pick]; tl = rng.uniform(.72, 1.04, N); idx = k[None] * tl[:, None] * (K - 1); i0 = np.minimum(idx.astype(int), K - 2); fr_ = (idx - i0)[..., None]; r_ = np.arange(N)[:, None]
        P = P[r_, i0] * (1 - fr_) + P[r_, i0 + 1] * fr_; sh = (.75 + .5 * np.sin(np.pi * k) - .72 * k ** 3 * tip[:, None])[..., None]
        P = P + wid[:, None] * sh; ph = (pick * 1.7)[:, None] + k * 9; P[..., 0] += np.sin(ph) * .006 * k; P[..., 1] += np.cos(ph * .8 + rng.random(N)[:, None]) * .006 * k; P += rng.normal(0, .0035, (N, 1, 3)) * k[None, :, None] ** 2 * 2
        s.mr = P.astype(np.float32); s.mk = k; s.mp = pick * 2.4 % 6.28
        q = P[:, 0]; W = rig.weights(q.astype(np.float32)); s.mW = W; s.mW[pick >= nc] = 0; s.mW[pick >= nc, rig.IX['head']] = 1; er = s.mW[:, [rig.IX['earL'], rig.IX['earR']]].sum(1); s.mW[:, rig.IX['head']] += er; s.mW[:, [rig.IX['earL'], rig.IX['earR']]] = 0
        s.mane = curves('mane', N, K, hair_mat('mane', .26, .35)); cset(s.mane, 'radius', (.00015 * np.clip(1.15 - k ** 4, .15, 1))[None].repeat(N, 0).ravel())
        cset(s.mane, 'col', np.array([.016, .0085, .0058]) * rng.lognormal(0, .35, N)[:, None], 'CURVE')
    def _tail(s, N, rng):
        nc = 90; s.tk = np.linspace(0, 1, 30); s.tp = rng.integers(0, nc, N); a = rng.uniform(0, 6.28, nc); r = np.sqrt(rng.random(nc)); s.tc = np.c_[np.cos(a) * r, np.sin(a) * r]; s.tph = rng.uniform(0, 6.28, nc); s.tl = rng.uniform(.62, 1.05, N); s.tj = rng.normal(0, 1, (N, 2)); s.tam = rng.uniform(.5, 1.3, nc)
        s.tst = rng.random(N) * .34 * (rng.random(N) < .7)
        s.tail = curves('tail', N, 30, hair_mat('tail', .26, .35)); cset(s.tail, 'radius', (.00019 * np.clip(1.1 - s.tk ** 3, .12, 1))[None].repeat(N, 0).ravel())
        cset(s.tail, 'col', np.array([.021, .0105, .0068]) * rng.lognormal(0, .35, N)[:, None], 'CURVE')
    TWD = ([0, .08, .3, .6, .85, 1.05], [.024, .034, .062, .084, .070, .030])
    def spine(s, t):
        w = np.pi; M = 80; q = np.linspace(0, 1.06, M); th = .10 - 1.52 * np.minimum(q / .26, 1) ** .8 + .10 * np.sin(np.pi * q) + .06 * np.sin(w * t - 3.2 * q) * q + .04 * np.sin(2 * w * t - 5 * q) * q
        sw = .22 * q ** .8 * np.sin(w * t - 3.0 * q) + .06 * np.sin(2 * w * t - 6 * q + 1) * q; T = np.stack([-np.cos(th) * np.cos(sw), np.sin(sw), np.sin(th) * np.cos(sw)], 1); C = np.cumsum(T, 0) * .98 * (q[1] - q[0]); C += [-.772, 0, 1.385]; A = H.norm(np.cross(T, [0, 1, 0])); A = A * np.where(A[:, :1] * -1 + A[:, 2:] > 0, 1, -1); return q, C, T, A, np.cross(A, T)
    def tail_col(s, B, t):
        q, C, T, A, E = s.spine(t); k = slice(2, 78, 3); return C[k] @ B[:3, :3].T + B[:3, 3], A[k] @ B[:3, :3].T, np.interp(q, *s.TWD)[k] * 1.12 + .036
    def tail_pts(s, B, t):
        """spine integrates a direction that leaves the dock, falls, and carries travelling waves"""
        q, C, T, A, E = s.spine(t); u = s.tst[:, None] + (1 - s.tst[:, None]) * s.tk[None] * s.tl[:, None]; w = np.pi; g = lambda a: np.stack([np.interp(u, q, a[:, i]) for i in range(3)], -1)
        c, A, E = g(C), g(A), g(E); wd = np.interp(u, *s.TWD)
        ph = s.tph[s.tp][:, None]; a1 = s.tc[s.tp]; am = s.tam[s.tp][:, None]; wv = u * .026 * am
        x = wd * a1[:, :1] + s.tj[:, :1] * (.012 - .007 * u) + wv * np.sin(ph + 7 * u - w * t); y = wd * 1.15 * a1[:, 1:] + s.tj[:, 1:] * (.012 - .007 * u) + wv * np.cos(ph * 1.3 + 6 * u - w * t)
        P = c + A * x[..., None] + E * y[..., None]; return P @ B[:3, :3].T + B[:3, 3]
    def update(s, st, t=0.):
        P = rig.pose(st); s.P = P; co = rig.skin(s.v, s.W, P); s.o.data.vertices.foreach_set('co', co.astype(np.float32).ravel()); s.o.data.update()
        def cur(o, r, W, off=None):
            T = np.tensordot(W, P[:, :3].astype(np.float32), (1, 0)); q = np.einsum('nij,nkj->nki', T[:, :, :3], r if off is None else r + off) + T[:, None, :, 3]; o.data.attributes['position'].data.foreach_set('vector', q.astype(np.float32).ravel()); o.data.update_tag()
        cur(s.coat, s.cr, s.cW); w = 2 * np.pi / 1.2; a = s.mk[None] ** 1.6; ph = s.mp[:, None]
        o = np.stack([-.006 * a + .006 * a * np.sin(w * t - 2.5 * s.mk + ph * .3), .007 * a * np.sin(w * t - 2 * s.mk + ph), .005 * a * np.sin(w * t - 1.2 * s.mk) + 0 * ph], -1); cur(s.mane, s.mr, s.mW, o)
        s.tail.data.attributes['position'].data.foreach_set('vector', s.tail_pts(P[0], t).astype(np.float32).ravel()); s.tail.data.update_tag()
        M = P[rig.IX['head']]
        for e, c, g in zip(s.eyes, H.eye_centers(), (1, -1)):
            from mathutils import Matrix
            # local eye frame: x along lid, y outward
            X = H.norm(H.HA + .30 * H.HD); Y = H.norm(np.array([.25, g, .05]) - X * (np.array([.25, g, .05]) @ X)); Z = np.cross(X, Y); Q = np.eye(4); Q[:3, 0] = X; Q[:3, 1] = Y; Q[:3, 2] = Z; Q[:3, 3] = c; e.matrix_world = Matrix(M @ Q)
        return P
