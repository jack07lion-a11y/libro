"""Everything that moves. Each mover is a pure function of film time, so any frame can be rendered on its own (restart-safe)."""
import numpy as np, bpy, rig, extras, army, tack, coat, preview as pv, rider as R, horse as H
from rig import ss, rot, about
from sdf import norm
from mathutils import Matrix
A = lambda *a: np.array(a, float); TAU = 2 * np.pi; FPS = 24
STRIDE, DUTY, AMP = .48, .22, .42; SPEED = 2 * AMP / (DUTY * STRIDE)          # ground speed that keeps a planted hoof planted
OFF = dict(HR=0., HL=.11 / STRIDE, FR=.19 / STRIDE, FL=.30 / STRIDE)             # the four beats heard on the sound track
sn1 = lambda t, s=0.: np.sin(1.7 * t + s) * .5 + np.sin(2.9 * t + 1.3 * s + 1) * .3 + np.sin(5.3 * t + 2.1 * s) * .2      # smooth noise
def putv(o, v): o.vertices.foreach_set('co', np.asarray(v, np.float32).ravel()); o.update()
def cur(o, q): o.attributes['position'].data.foreach_set('vector', np.asarray(q, np.float32).ravel()); o.update_tag()
def tr(M, v): return v @ M[:3, :3].T + M[:3, 3]
def mat(o, M): o.matrix_world = Matrix(np.asarray(M, float))
def align(a, b):
    """smallest rotation taking direction a to b"""
    a, b = norm(a), norm(b); v = np.cross(a, b); c = a @ b; K = A((0, -v[2], v[1]), (v[2], 0, -v[0]), (-v[1], v[0], 0)); return np.eye(3) + K + K @ K / (1 + c + 1e-9)
def spring(drive, T, w=9., z=.18, t0=-1.5, hz=240):
    """damped pendulum answering an acceleration signal drive(t)->(3,), returned as an interpolator"""
    n = int((T - t0) * hz) + 2; ts = t0 + np.arange(n) / hz; X = np.zeros((n, 3)); x = np.zeros(3); v = np.zeros(3); D = np.array([drive(t) for t in ts])
    for i in range(n): v += (-w * w * x - 2 * z * w * v - D[i]) / hz; x = x + v / hz; X[i] = x
    return lambda t: np.array([np.interp(t, ts, X[:, k]) for k in range(3)])
# ---------------------------------------------------------------- horses
def gallop_(ph, amp=AMP):
    c = lambda q: np.cos(TAU * q); st = rig.neutral(); B = about(A(-.1, 0, 1.2), rot('y', -.085 * c(ph - .06))); B[2, 3] += -.085 + .055 * c(ph - .93); B[0, 3] += .02 * c(ph - .2); st['body'] = B
    for k, x0, y, fr in (('HR', -.58, -.13, 0), ('HL', -.58, .13, 0), ('FR', .54, -.12, 1), ('FL', .54, .12, 1)):
        q = (ph - OFF[k]) % 1.
        if q < DUTY: u = q / DUTY; x = x0 + amp * (1 - 2 * u); z = 0.; pt = -.62 * ss((u - .55) / .45); up = (.30 if fr else .22) * (1 - 2 * u)
        else: u = (q - DUTY) / (1 - DUTY); x = x0 - amp + 2 * amp * ss(u) + (.10 if fr else .06) * np.sin(np.pi * u); z = (.42 if fr else .32) * np.sin(np.pi * u) ** 1.15; pt = -1.5 * np.sin(np.pi * u) ** 1.2 * (1 - .45 * u) - .62 * (1 - ss(u / .25)); up = (-.30 + .95 * ss(u / .75) - .35 * ss((u - .75) / .25)) if fr else (-.22 + .62 * ss(u / .8) - .18 * ss((u - .8) / .2))
        st['legs'][k] = [A(x, y, z), (pt, pt * .85), up]
    st['neck'] = -.20 + .13 * c(ph - .10); st['head'] = .30 + .10 * c(ph - .25); st['ears'] = (-.7 + .08 * c(ph), -.7 + .08 * c(ph + .1)); st['neck_yaw'] = 0.; return st
def need(st, k, lim=.985):
    """smallest extra shoulder / hip swing with which limb k reaches its hoof print"""
    f, p, u = st['legs'][k]; J = (rig.FJ if k[0] == 'F' else rig.HJ) * [1, 1 if k[1] == 'L' else -1, 1]; q = lambda d: rig.leg(J, st['body'], np.asarray(f, float), p, u + d, 1 if k[0] == 'F' else -1)[1]
    if q(0) <= lim: return 0.
    s = 1. if q(.02) < q(-.02) else -1.; D = np.linspace(0, .9, 31); R = [q(s * d) for d in D]; i = next((i for i, x in enumerate(R) if x <= lim), None)
    if i is None: return s * D[int(np.argmin(R))]
    lo, hi = D[i - 1], D[i]
    for _ in range(14): m = (lo + hi) / 2; lo, hi = (m, hi) if q(s * m) > lim else (lo, m)
    return s * hi
def solve(st, lim=.992):
    """swing grows from zero, so nothing pops"""
    P = rig.pose(st); st['legs'] = {k: list(v) for k, v in st['legs'].items()}
    for k, r in list(st['reach'].items()):
        if r > lim: st['legs'][k][2] += need(st, k, lim)
    return rig.pose(st), st
def eased(f, per, n=96, lim=.972, sg=3.):
    """a periodic gait whose shoulders and hips start moving early enough: the needed swing is known for the whole cycle and laid out as one soft wave"""
    T = None
    def g(t):
        nonlocal T
        if T is None:
            T = {}
            for i in range(n):
                st = f(i / n * per); st = st[0] if isinstance(st, tuple) else st
                for k in st['legs']: T.setdefault(k, []).append(need(st, k, lim))
            w = np.exp(-.5 * (np.arange(-12, 13) / sg) ** 2); w /= w.sum()
            for k, v in T.items():
                v = np.array(v); m = np.array([max((v[(i + j) % n] for j in range(-3, 4)), key=abs) for i in range(n)]); T[k] = sum(np.roll(m, j) * w[j + 12] for j in range(-12, 13))
        o = f(t); st = o[0] if isinstance(o, tuple) else o; x = (t / per % 1.) * n; i = int(x); u = x - i; st['legs'] = {k: [v[0], v[1], v[2] + T[k][i % n] * (1 - u) + T[k][(i + 1) % n] * u] for k, v in st['legs'].items()}; return o
    return g
gallop = eased(gallop_, 1.)
IMP = [(k, A(-.52, .17 * (1 if k[1] == 'L' else -1), 1.28) if k[0] == 'H' else A(.42, .17 * (1 if k[1] == 'L' else -1), 1.22)) for k in OFF]
def flesh(v, W, ph):
    """impact waves running through muscle and belly after each hoof strike, plus the belly's own lag"""
    o = np.zeros_like(v); soft = np.clip(W[:, 0] + .8 * W[:, 1] + .6 * W[:, 2] + sum(W[:, rig.IX[f'{a}{s}_up']] for a in 'FH' for s in 'LR'), 0, 1)
    for k, c in IMP:
        d = np.linalg.norm(v - c, axis=1); a = np.exp(-(d / .36) ** 2)
        for n in (0, 1): tau = ((ph - OFF[k]) % 1. + n) * STRIDE - d / 4.; w = np.where(tau > 0, np.exp(-np.maximum(tau, 0) / .085) * np.sin(TAU * 8.5 * np.maximum(tau, 0)), 0) * a; o[:, 2] -= .016 * w; o[:, 0] += .006 * w; o[:, 1] += .006 * w * np.sign(c[1])
    b = np.exp(-(((v - A(-.08, 0, .95)) / [.55, .4, .16]) ** 2).sum(1)); o[:, 2] -= .016 * b * np.cos(TAU * (ph - .52)); o[:, 0] += .008 * b * np.sin(TAU * (ph - .40)); return (o * soft[:, None]).astype(np.float32)
class Mane:
    def __init__(s, i, N=5200, M=3400):
        from scipy.interpolate import CubicSpline; from scipy.spatial import cKDTree
        d = army.hd_(); r = np.random.default_rng(i); s.go = i < 8 or i >= 12; s.i = i; n, m, K = N, M, 11; c = CubicSpline(np.linspace(0, 1, 6), [(.43, 0, 1.64), (.48, 0, 1.73), (.565, 0, 1.88), (.655, 0, 2.04), (.78, 0, 2.145), (.945, 0, 2.15)]); s.u = u = r.random(n); q = c(u); q[:, 1] += r.normal(0, .010, n); ix = cKDTree(d['v']).query(q)[1]; s.W, s.r0 = d['W'][ix], d['v'][ix]; s.t = np.linspace(0, 1, K); cl = np.floor(u * 90).astype(int); cr = np.random.default_rng(i + 50); a = cr.normal(0, 1, (4, 91)); s.a = a[:, cl]; s.ln = r.uniform(.14, .27, n) * (1 + .15 * s.a[0])
        s.jy = r.normal(0, .12, n); s.sd = np.where(r.random(n) < .7, 1, -1); s.e = r.random(m) ** .7 * .55; an = r.uniform(0, TAU, m); s.rd = np.sqrt(r.random(m)); s.ca = np.c_[0 * an, np.cos(an), np.sin(an)]; s.L2 = r.uniform(.4, .62, m); s.jt = r.normal(0, .025, (m, 1, 3)); s.tp = 1 - np.random.default_rng(i + 9).random(m) ** 2.2 * .55; s.pt = r.uniform(0, TAU, m); s.n, s.m, s.K = n, m, K; ob = coat.curves('x', n + m, K, army.M('hairt')); coat.cset(ob, 'position', np.zeros(((n + m) * K, 3))); coat.cset(ob, 'radius', np.tile(.00105 * np.clip(1.1 - s.t ** 2, .15, 1), n + m)); coat.cset(ob, 'col', np.clip(np.array([.012, .008, .006]) * r.lognormal(0, .35, n + m)[:, None], 0, 1), 'CURVE'); s.o = ob.data; bpy.data.objects.remove(ob)
    def step(s, P, ph, t):
        root = rig.skin(s.r0, s.W, P); a0, a1, a2, a3 = s.a; k = s.t; wv = lambda f, q: np.sin(TAU * f * t + q)
        if s.go: lift = .30 * np.cos(TAU * (ph - .35 - .10 * s.u)); dv = np.c_[-.55 + .15 * a1, .28 * a2 + s.jy + .16 * wv(3.1, a3 * 3), .85 + .15 * a0 + lift]; g = np.array([-.78, 0, -.12]) + np.c_[0 * a0, .22 * wv(4.3, a1 * 4 + s.u * 5), .42 * np.sin(TAU * (ph - .55 - .15 * s.u)) + .12 * a3]
        else: dv = np.c_[-.15 + .1 * a1 + .05 * wv(.5, a2), s.sd * .55 + s.jy, .7 + 0 * a0]; g = np.array([0, 0, -1.3]) + np.c_[-.16 + .16 * wv(.45, s.u * 3) + .06 * wv(1.7, a1 * 3), .10 * wv(.6, a2 * 2 + s.u * 4), 0 * a0]
        dv = norm(dv); Q1 = root[:, None] + (dv[:, None] * k[None, :, None] + g[:, None] * (k ** 2)[None, :, None] * .8 + (np.c_[a1, a2, a0] * .06)[:, None] * np.sin(4 * k - (7 * t if s.go else .8 * t))[None, :, None]) * s.ln[:, None, None]
        o = tr(P[0], A((-.79, 0, 1.40)))[0]; uu = np.linspace(0, 1, 40); i = s.i
        if s.go: th = .35 - 1.0 * uu + .25 * np.sin(3 * uu + i) + .34 * uu * np.sin(TAU * (ph - .30) - 3.6 * uu); lat = .10 * np.sin(4 * uu + i * 1.3) * uu + .20 * uu * np.sin(TAU * .9 * t + i - 3 * uu)
        else: th = .1 - 1.55 * ss(uu / .3); lat = .05 * np.sin(4 * uu + i * 1.3) * uu + .22 * uu * np.sin(TAU * .42 * t + i * 2.1 - 2 * uu)
        C = o + np.cumsum(np.stack([-np.cos(th), lat, np.sin(th)], 1), 0) * .85 / 40; S = s.e[:, None] + (np.minimum(1.02, s.e + s.L2) * s.tp - s.e)[:, None] * k; S = np.maximum(S, 0); wd = np.interp(S, [0, .1, .4, .8, 1], [.018, .035, .075, .085, .13]) * (1.3 if s.go else .9); B = np.stack([np.interp(S, uu, C[:, q]) for q in range(3)], -1); Q2 = B + (wd * s.rd[:, None])[..., None] * s.ca[:, None] + s.jt * k[None, :, None]; Q2[..., 1] += .018 * S * np.sin(TAU * 2.6 * t + s.pt[:, None] - 5 * S); Q2[..., 2] += .014 * S * np.sin(TAU * 3.3 * t + 1.7 * s.pt[:, None] - 5 * S); cur(s.o, np.r_[Q1, Q2].reshape(-1, 3))
class Nag:
    """one horse shape in motion; many horses may wear it"""
    def __init__(s, i, pose):
        d = army.hd_(); s.i, s.pose = i, pose; s.v, s.W = d['v'], d['W']; s.go = i < 8 or i >= 12; o = pv.mesh('x', d['v'], d['f']); [pv.attr(o, n, a) for n, a in (('rest', d['v']), ('dk', d['dk']), ('wh', d['wh']))]; s.o = o.data; bpy.data.objects.remove(o); s.mane = Mane(i); s.tk = []
        for n, v, f, W, uv, td in Nag.fit(): o = pv.mesh('x', v, f); pv.attr(o, 'uvm', uv); pv.attr(o, 'trimd', td); pv.attr(o, 'amt', np.ones(len(v))); s.tk.append((n, v, W, o.data)); bpy.data.objects.remove(o)
        s.t = None
    TK = []
    @staticmethod
    def fit():
        """tack lifted clear of the resting hide once; afterwards it rides on the same bones as the skin under it"""
        if not Nag.TK:
            from scipy.spatial import cKDTree
            d = army.hd_(); v, f = d['v'], d['f']; N = np.zeros_like(v); c = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); [np.add.at(N, f[:, k], c) for k in range(3)]; N = norm(N); T = cKDTree(v)
            for n, q, fc, W, uv, td in army.tackset():
                if n != 'red' and len(q): ix = T.query(q)[1]; e = ((q - v[ix]) * N[ix]).sum(1); q = (q + N[ix] * np.where(e > -.06, np.maximum(0, .0035 - e), 0)[:, None]).astype(np.float32)
                Nag.TK.append((n, q, fc, W, uv, td))
        return Nag.TK
    def step(s, t):
        if s.t == t: return
        s.t = t; st, ph = s.pose(t); s.P, s.st = solve(st); s.ph = ph; v = s.v + flesh(s.v, s.W, ph) if s.go else s.v + breath(s.v, t + s.i); putv(s.o, rig.skin(v, s.W, s.P)); s.mane.step(s.P, ph, t)
        for n, q, W, o in s.tk: putv(o, rig.skin(q, W, s.P))
def breath(v, t): b = np.exp(-(((v - A(-.05, 0, 1.12)) / [.50, 1, .30]) ** 2).sum(1)) * (.5 + .5 * np.sin(TAU * .32 * t)); o = np.zeros_like(v); o[:, 1] = np.sign(v[:, 1]) * .010 * b; o[:, 2] = -.004 * b; return o.astype(np.float32)
def standing(i):
    b = extras.stand(i)
    def f(t):
        st = dict(b); st['legs'] = dict(b['legs']); q = i * 2.3; st['neck'] = b['neck'] + .10 * sn1(.55 * t, q); st['head'] = b['head'] + .10 * sn1(.8 * t, q + 2) + .12 * np.exp(-((((t + q) % 5.) - 2.5) / .18) ** 2); st['neck_yaw'] = b['neck_yaw'] + .12 * sn1(.4 * t, q + 4); st['head_yaw'] = b['head_yaw'] + .10 * sn1(.5 * t, q + 5); fl = lambda k: .6 * np.exp(-((((t * 1.1 + q + k) % 3.3) - 1.) / .13) ** 2); st['ears'] = (.1 - fl(0), .1 - fl(1.7)); B = b['body'].copy(); B[1, 3] += .012 * sn1(.5 * t, q); B[2, 3] += .003 * np.sin(TAU * .32 * t + i); st['body'] = B; return st, 0.
    return f
def walking(per=1.16, sp=1.12, neck=0.):
    """four-beat walk; 62 % of the time a hoof is down"""
    D = .62; am = sp * per * D / 2
    def f(t):
        ph = t / per; st = rig.neutral(); B = about(A(-.1, 0, 1.2), rot('y', .012 * np.cos(2 * TAU * ph)) @ rot('x', .016 * np.sin(TAU * ph))); B[2, 3] += -.050 + .010 * np.cos(2 * TAU * ph + .6); st['body'] = B
        for k, o, x0, y, fr in (('HL', 0, -.60, .13, 0), ('FL', .25, .53, .13, 1), ('HR', .5, -.60, -.13, 0), ('FR', .75, .53, -.13, 1)):
            q = (ph - o) % 1.
            if q < D: u = q / D; x = x0 + am * (1 - 2 * u); z = 0.; pt = -.45 * ss((u - .82) / .18); up = .16 * (1 - 2 * u)
            else: u = (q - D) / (1 - D); x = x0 - am + 2 * am * ss(u); z = (.13 if fr else .10) * np.sin(np.pi * u); pt = -.95 * np.sin(np.pi * u) * (1 - .5 * u) - .45 * (1 - ss(u / .3)); up = -.16 + .32 * ss(u) + .18 * np.sin(np.pi * u)
            st['legs'][k] = [A(x, y, z), (pt, pt * .8), up]
        st['neck'] = neck + .045 * np.cos(2 * TAU * ph); st['head'] = .05 + .04 * np.cos(2 * TAU * ph - .5); st['ears'] = (.1 + .1 * sn1(t), .1 + .1 * sn1(t, 3)); return st, ph
    return eased(f, per)
# ---------------------------------------------------------------- people
BN = ('pel', 'tor', 'uaL', 'uaR', 'faL', 'faR', 'haL', 'haR', 'thL', 'thR', 'shL', 'shR', 'ftL', 'ftR'); BI = {b: i for i, b in enumerate(BN)}
def capd(v, a, b): d = b - a; k = np.clip(((v - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(v - a - k[:, None] * d, axis=1), k
class Rig:
    """bones of a sculpted figure (its rest is the sculpted pose), smooth weights, inverse kinematics"""
    def __init__(s, d):
        s.J = {k[2:]: d[k].astype(float) for k in d.files if k.startswith('J_')}; J = s.J; s.pel = (J['HL'] + J['HR']) / 2; s.Mi = np.linalg.inv(J['M']); s.W = {}
        for n in ('coat', 'cuirass', 'pauldron', 'boot', 'belt', 'hands'): s.W[n] = s.weights(n, d[n + '_v'].astype(float))
    def weights(s, n, v):
        J = s.J; W = np.zeros((len(v), len(BN)), np.float32); lz = tr(s.Mi, v)[:, 2]
        if n == 'hands': c = np.linalg.norm(v - J['WL'], axis=1) < np.linalg.norm(v - J['WR'], axis=1); W[c, BI['haL']] = 1; W[~c, BI['haR']] = 1; return W
        if n == 'belt': W[:, BI['tor']] = .5; W[:, BI['pel']] = .5; return W
        if n == 'cuirass': w = ss((lz - 1.60) / .30); W[:, BI['tor']] = w; W[:, BI['pel']] = 1 - w; return W
        if n == 'pauldron':
            for g in 'LR': dd, k = capd(v, J['S' + g], J['E' + g]); m = np.linalg.norm(v - J['S' + g], axis=1) < np.linalg.norm(v - J['S' + ('R' if g == 'L' else 'L')], axis=1); W[m, BI['ua' + g]] = .35 + .5 * ss(k[m] / .4); 
            W[:, BI['tor']] = 1 - W.sum(1); return W
        if n == 'boot':
            for g in 'LR':
                dd, k = capd(v, J['K' + g], J['A' + g]); o = 'R' if g == 'L' else 'L'; m = np.minimum(dd, np.linalg.norm(v - J['A' + g], axis=1)) < np.minimum(capd(v, J['K' + o], J['A' + o])[0], np.linalg.norm(v - J['A' + o], axis=1)); e = norm(J['A' + g] - J['K' + g]); w = ss(((v - J['A' + g]) @ e + .075) / .07); W[m, BI['ft' + g]] = w[m]; W[m, BI['sh' + g]] = 1 - w[m]
            return W
        T = J['M']; D = np.full((len(v), len(BN)), 9.); top = tr(T, A((.0, 0, 2.05)))[0]; dd, k = capd(v, s.pel, top); D[:, 1] = dd - .165
        for g in 'LR': a, ka = capd(v, J['S' + g], J['E' + g]); b, kb = capd(v, J['E' + g], J['W' + g]); D[:, BI['ua' + g]] = a - .078 + .10 * (1 - ss(ka / .22)); D[:, BI['fa' + g]] = b - .062 + .04 * (1 - ss(kb / .12)); a, ka = capd(v, J['H' + g], J['K' + g]); b, kb = capd(v, J['K' + g], J['A' + g]); D[:, BI['th' + g]] = a - .135 + .10 * (1 - ss(ka / .35)); D[:, BI['sh' + g]] = b - .10 + .05 * (1 - ss(kb / .2))
        E = np.exp(-np.clip(D - D.min(1, keepdims=True), 0, 1) / .018); E /= E.sum(1, keepdims=True); w = ss((lz - 1.58) / .34); W[:] = E; W[:, 0] = E[:, 1] * (1 - w); W[:, 1] = E[:, 1] * w; return W
    def solve(s, pel=None, tor=None, wl=None, wr=None, al=None, ar=None, hl=None, hr=None, fl=None, fr=None, el=(0, 0, 0), er=(0, 0, 0), grip=0):
        """pel, tor: 4x4 moves in the figure's frame; w*: wrist, a*: ankle targets; h*, f*: extra hand / foot rotations"""
        J = s.J; pel = np.eye(4) if pel is None else pel; T = pel if tor is None else tor; B = np.tile(np.eye(4), (len(BN), 1, 1)); B[0], B[1] = pel, T; N = {}; p1 = lambda M, q: M[:3, :3] @ q + M[:3, 3]
        def seg(R_, a, b, a2, b2): Q = align(R_ @ (b - a), b2 - a2) @ R_; M = np.eye(4); M[:3, :3] = Q; M[:3, 3] = a2 - Q @ a; return M
        for g, W_, H_, e_ in (('L', wl, hl, el), ('R', wr, hr, er)):
            S0, E0, W0 = J['S' + g], J['E' + g], J['W' + g]; S1 = p1(T, S0); W1 = p1(T, W0) if W_ is None else np.asarray(W_, float); pole = T[:3, :3] @ (E0 - (S0 + W0) / 2) + e_; E1, W1 = extras.ik(S1, W1, np.linalg.norm(E0 - S0), np.linalg.norm(W0 - E0), pole); U = seg(T[:3, :3], S0, E0, S1, E1); F = seg(U[:3, :3], E0, W0, E1, W1); B[BI['ua' + g]], B[BI['fa' + g]] = U, F; Hm = F.copy(); Hm[:3, :3] = F[:3, :3] if H_ is None else H_; Hm[:3, 3] = W1 - Hm[:3, :3] @ W0; B[BI['ha' + g]] = Hm
        for g, A_, F_ in (('L', al, fl), ('R', ar, fr)):
            H0, K0, A0 = J['H' + g], J['K' + g], J['A' + g]; H1 = p1(pel, H0); A1 = A0 if A_ is None else np.asarray(A_, float); d0 = K0 - (H0 + A0) / 2; pole = pel[:3, :3] @ d0 + A(.05, 0, 0); K1, A1 = extras.ik(H1, A1, np.linalg.norm(K0 - H0), np.linalg.norm(A0 - K0), pole); U = seg(pel[:3, :3], H0, K0, H1, K1); F = seg(U[:3, :3], K0, A0, K1, A1); B[BI['th' + g]], B[BI['sh' + g]] = U, F; Q = np.eye(3) if F_ is None else F_; M = np.eye(4); M[:3, :3] = Q; M[:3, 3] = A1 - Q @ A0; B[BI['ft' + g]] = M
        s.B = B; return B
RIGS = {}
def rigof(k):
    if k not in RIGS: RIGS[k] = Rig(army.person_parts(k))
    return RIGS[k]
def lbs(v, W, B): return rig.skin(v, W, B)
HAND = {'torch': 'haR', 'spear': 'haR', 'spearb': 'haR', 'sabre': 'haR', 'bow': 'haL'}
class Man:
    """a dressed, armed figure: skinned clothes, rigid gear on its bone, skirt and gear lagging behind the body"""
    def __init__(s, k, objs, F0, light=None, share=False, seed=0):
        s.k, s.R, s.F0, s.L, s.seed = k, rigof(k), np.asarray(F0, float), light, seed; s.parts, s.rig_, s.fl = [], [], None; Fi = np.linalg.inv(s.F0); d = army.person_parts(k); s.hd = None
        for o, key in objs:
            n = key[1] if isinstance(key, tuple) and key[0] == k else None
            if n: 
                if not share: o.data = o.data.copy(); o.material_slots[0].link = 'OBJECT' if o.material_slots[0].link != 'OBJECT' else 'OBJECT'
                s.parts.append((o, n, d[n + '_v'].astype(np.float32)))
            elif isinstance(key, tuple) and key[0] == 'fl': s.fl = o; s.fq = key[1]; s.flr = Fi @ np.array(o.matrix_world)
            else: b = HAND.get(key, 'head' if key in ('head', 'avent', 'furb', 'scarf') or (isinstance(key, tuple) and key[0] in ('helm', 'cap')) else 'tor'); s.rig_.append((o, b, Fi @ np.array(o.matrix_world), key))
        s.lr = (Fi @ np.r_[np.array(light.location), 1])[:3] if light else None; s.le = light.data.energy if light else 0; s.sw = lambda t: np.zeros(3); r = np.random.default_rng(seed); s.q = r.uniform(0, 30); s.last = None
    def step(s, t, F, pose, head=(0, 0, 0), shared=None):
        F = np.asarray(F, float); B = s.R.solve(**pose); J = s.R.J; sw = s.sw(t); s.F = F
        if shared is None or shared.get(s.k) != t:
            for o, n, v in s.parts:
                q = lbs(v, s.R.W[n], B)
                if n == 'coat': q = q + s.skirt(v, sw, t)
                putv(o.data, q)
            if shared is not None: shared[s.k] = t
        for o, n, v in s.parts: mat(o, F)
        T = B[1]; c = tr(J['M'], A((-.02, 0, 2.24)))[0]; Mr = J['M'][:3, :3]; HB = T @ about(c, Mr @ rot('z', head[0]) @ rot('y', head[1]) @ rot('x', head[2]) @ Mr.T); s.HB = HB
        for o, b, M0, key in s.rig_:
            Bn = HB if b == 'head' else B[BI[b]]
            if key in ('scab', 'quiver', 'shield'): c = M0[:3, 3]; a = 1.6 if key == 'scab' else .7; Bn = Bn @ about(c, rot('y', np.clip(-a * sw[0] - .5 * a * sw[2], -.5, .5)) @ rot('x', np.clip(a * sw[1], -.4, .4)))
            mat(o, F @ Bn @ M0)
        if s.fl is not None:
            p = F @ B[BI['haR']] @ np.r_[(np.linalg.inv(np.eye(4)) @ np.r_[s.flr[:3, 3], 1])[:3], 1]; M = np.array(s.fl.matrix_world); M[:3, 3] = p[:3]; mat(s.fl, M)
        if s.L: p = F @ B[BI['haR']] @ np.r_[s.lr, 1]; s.L.location = p[:3]; s.L.data.energy = s.le * (1 + .22 * sn1(9 * t, s.q) + .12 * sn1(23 * t, s.q))
        return B
    def skirt(s, v, sw, t):
        """cloth below the belt swings from the hips; a slow ripple walks round the hem and sleeves tremble"""
        z = s.R.pel[2] - v[:, 2]; g = ss(z / .55) ** 1.3 * (z > 0); th = np.arctan2(v[:, 1] - s.R.pel[1], v[:, 0] - s.R.pel[0]); o = np.outer(g, np.clip(sw, -.16, .16) * [1, 1, .35]); a = .010 * g * np.sin(5 * th + 7 * v[:, 2] * 3 - 6.5 * t + s.q) + .006 * g * np.sin(9 * th - 9 * t + 2 * s.q); o[:, 0] += a * np.cos(th); o[:, 1] += a * np.sin(th); return o.astype(np.float32)
def flames(t, wind):
    """living tongues of torch fire for the shared flame shapes"""
    for (key, d) in list(army.ME.items()):
        if isinstance(key, tuple) and key[0] == 'fl': putv(d, flame_pts(key[1], key[2], t))
def flame_pts(seed, wind, t):
    r = np.random.default_rng(seed); n = 34; a = np.linspace(0, TAU, n, endpoint=False); V = []; wind = wind * (1 + .18 * sn1(3 * t, seed))
    for q in range(4):
        L = r.uniform(.26, .46) * (1 - .12 * q); w = r.uniform(.045, .070); k = np.linspace(0, 1, 30); ph = r.uniform(0, 6, 3); x0, y0 = r.uniform(-.02, .02), r.uniform(-.02, .02); cyc = (t * (2.1 + .35 * q) + ph[0]) % 1.; L = L * (.72 + .55 * np.sin(np.pi * cyc) ** .7); run = 11. * t; rr = w * np.sin(np.pi * np.clip(k * .86 + .12, 0, 1)) ** 1.1 * (1 - k) ** .35 * (1 + .22 * np.sin(9 * k - run + ph[1])); x = -wind * L * k ** 1.4 + .034 * np.sin(7 * k + ph[0] - run) * k + x0; y = .034 * np.sin(6 * k + ph[1] - run * .83) * k + y0
        V.append(np.stack([np.c_[x[i] + rr[i] * np.cos(a) * (1 + .25 * np.sin(3 * a + ph[2] + 6 * k[i] - run * .7)), y[i] + rr[i] * np.sin(a), np.full(n, .27 + L * k[i])] for i in range(30)]).reshape(-1, 3))
    return np.concatenate(V)
def ride(ph, t, q, kind=0):
    """a rider soaking up the gallop: seat floats, back folds, hands follow the horse's mouth"""
    c = lambda a: np.cos(TAU * (ph - a)); pel = np.eye(4); pel[2, 3] = .030 + .030 * c(.02); pel[0, 3] = .012 * c(.3); return pel, .075 * c(.12) + .02 * sn1(t, q), .022 * c(.02), .03 * sn1(1.3 * t, q + 3)
