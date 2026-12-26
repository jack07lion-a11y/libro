"""The film in motion.  python3 render.py <shot> <w> <spp> <outdir> <first> <last> [step]     frames are numbered inside the shot, 24 fps
Every shot = the approved storyboard set (board.py) + movers + a camera move. State depends on time only, so rendering can stop and go on anywhere."""
import count, sys, os, time, json, numpy as np, bpy
import board, army, hero, sets, ant, coat, tack, rig, extras, faces, face, motion as mo, preview as pv, dress, rider as R, sky
from board import P, cam, az
from motion import A, TAU, FPS, ss, rot, about, putv, cur, mat, sn1, tr
from mathutils import Matrix, Vector
D = os.path.dirname(os.path.abspath(__file__)); CUE = json.load(open(D + '/../audio/cues.json')); T0 = CUE['shots']; ids = list(T0); LEN = {k: (T0[ids[i + 1]] if i + 1 < len(ids) else CUE['end']) - T0[k] for i, k in enumerate(ids)}; LEN['s29'] = CUE['title']
class World: pass
W = World()
def reset(shot):
    pv.reset(); army.ME.clear(); army.MT.clear(); army.TK.clear(); mo.Nag.TK = []; W.__dict__.clear(); W.shot = shot; W.T = LEN[shot]; W.nags = {}; W.horses = []; W.men = []; W.hero = None; W.king = None; W.steps = []; W.shared = {}; W.path = 0.; W.H = None; W.v = mo.SPEED; W.tm = 0.; W.ride = None; W.lampf = []; W.rec = None; W.cam = None; W.track = 0; W.gust = 1.; W.fl = 0; W.lamps = []; W.fogs = []; W.trees = []; W.king = None; W.ant = None; W.ride_l = 0.; W.flash = None; W.bolts = []; W.bans = []; W.salute = None; W.splash = []; W.seed = 0
# ---- recording builders: the storyboard code runs unchanged, the pieces it places are caught and made to move
_put, _soldier, _heroadd, _tufts, _field, _night, _banner = army.put, army.soldier, hero.add, sets.tufts, sets.field, sets.night, army.banner
def put(key, build, m, X, col=None):
    o = _put(key, build, m, X, col)
    if W.rec is not None: W.rec.append((o, key))
    return o
army.put = put
def soldier(k, X, seed, light=True, face_open=None, wind=.9, lod=0, horse=None):
    old, W.rec = W.rec, []; L = _soldier(k, X, seed, light, face_open, wind); objs, W.rec = W.rec, old; m = mo.Man(k, objs, X, L, share=horse is not None, seed=seed); m.X0 = np.asarray(X, float); m.horse = horse; m.act = idle; m.k = k; W.men.append(m); return L
army.soldier = soldier
def heroadd(k, X, gaze=(0, 0), blink=0., blade=True):
    old = set(bpy.data.objects); r = _heroadd(k, X, gaze, blink, blade); W.hero = Hero(k, [o for o in bpy.data.objects if o not in old], X, hero.LAST['N'], gaze); return r
hero.add = heroadd
def nag(i):
    if i not in W.nags: W.nags[i] = mo.Nag(i, (lambda t, i=i: (mo.gallop(t / mo.STRIDE + (i / 8 * 1.37 if i < 8 else 0)), t / mo.STRIDE + (i / 8 * 1.37 if i < 8 else 0))) if (i < 8 or i == 12) else (W.gait or mo.standing(i)))
    return W.nags[i]
_lamp, _fog, _tree, _bolt = sets.lamp, sets.fog, sets.tree, sets.bolt
def lamp(*a, **k): o = _lamp(*a, **k); W.lamps.append((o, np.array(o.location), o.data.energy, tuple(o.data.color))); return o
def fog(*a, **k): o = _fog(*a, **k); W.fogs.append((o, np.array(o.location))); return o
def tree(*a, **k): o = _tree(*a, **k); v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); W.trees.append((o, v.reshape(-1, 3), np.array(a[:3], float))); return o
def bolt(*a, **k): o = _bolt(*a, **k); W.bolts.append((o, o.data.materials[0], a[4] if len(a) > 4 else 260.)); return o
sets.lamp = board.lamp = lamp; sets.fog, sets.tree, sets.bolt = fog, tree, bolt
def strike(t):
    """brightness of a lightning stroke: leader, return strokes, afterglow"""
    if W.flash is None: return 0.
    q = t - W.flash; return sum(a * np.exp(-(q - d) / w) for a, d, w in ((.35, -.06, .03), (1., 0, .05), (.75, .12, .05), (.9, .21, .10), (.30, .24, .35)) if q >= d) if q > -.07 else 0.
class Splash:
    """water and mud leaving the ground at every hoof strike: ballistic, so each drop has its own arc"""
    def __init__(s, h, n=420, big=1.):
        s.h, s.n, s.big = h, n, big; u = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float); e = [(a, b) for a in range(6) for b in range(a) if abs(u[a] @ u[b]) < .5]; m = mo.norm(np.array([u[a] + u[b] for a, b in e])); s.u = np.r_[u, m]; from scipy.spatial import ConvexHull; f = ConvexHull(s.u).simplices.copy(); c = np.cross(s.u[f[:, 1]] - s.u[f[:, 0]], s.u[f[:, 2]] - s.u[f[:, 0]]); fl = (c * s.u[f].mean(1)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; N = n * 8; s.o = pv.mesh('splash', np.zeros((N * 18, 3)), (f[None] + np.arange(N)[:, None, None] * 18).reshape(-1, 3), sets.stone_mat('splm', 1.))
    def step(s, t):
        V = []; b = {k: q for k, q in zip(mo.OFF, ((-.58, -.13), (-.58, .13), (.54, -.12), (.54, .12)))} ; base = s.h.n.ph - t / mo.STRIDE; land = mo.AMP
        for k, (x0, y) in b.items() if 0 else [(k, dict(HR=(-.58, -.13), HL=(-.58, .13), FR=(.54, -.12), FL=(.54, .12))[k]) for k in mo.OFF]:
            c = np.floor(t / mo.STRIDE + base - mo.OFF[k])
            for j in (0, 1):
                tc = (c - j + mo.OFF[k] - base) * mo.STRIDE; r = np.random.default_rng(int(abs(c - j) * 7 + ord(k[0]) * 3 + ord(k[1]) + s.h.q * 100)); X = s.h.place(tc); p = X[:3, :3] @ A(x0 + land - .03, y, .02) + X[:3, 3]; fx = X[:3, 0] / np.linalg.norm(X[:3, 0]); n = s.n; a = r.uniform(0, TAU, n); late = r.random(n) < .35; t0 = tc + np.where(late, mo.DUTY * mo.STRIDE * .95, 0) + r.random(n) * .025; sp = r.gamma(2.2, .62, n) * s.big; el = r.uniform(.35, 1.25, n); v = np.c_[np.cos(a) * np.cos(el), np.sin(a) * np.cos(el), np.sin(el)] * sp[:, None]; v += fx * np.where(late, -r.uniform(.4, 2.6, n), .5)[:, None]; v[:, 2] += late * r.uniform(.6, 2.6, n); d = t - t0; g = .5 * 9.8 * d ** 2; q = p + np.c_[np.cos(a), np.sin(a), 0 * a] * .06 + v * d[:, None]; q[:, 2] -= g; vel = v - np.c_[0 * d, 0 * d, 9.8 * d]; ok = (d > 0) & (q[:, 2] > p[2] - .05); rad = .0030 * 5 ** r.random(n) ** 2.4 * np.where(ok, 1, 0); sv = np.linalg.norm(vel, axis=1); st = 1 + np.clip(sv * .30, 0, 2.2); e = vel / (sv[:, None] + 1e-9); U = s.u[None] * rad[:, None, None]; U = U + (U @ e[:, :, None]) * e[:, None] * (st - 1)[:, None, None]; V.append(np.where(ok[:, None, None], q[:, None] + U, p - [0, 0, 3.]))
        putv(s.o.data, np.concatenate(V).reshape(-1, 3))
class King:
    """the approved portrait horse and rider, alive: walking or standing, its cloak simulated for this very shot"""
    def __init__(s, state, x):
        from coat import Horse as Ho; from dress import Rider; import anim
        old = set(bpy.data.objects); s.st, s.x = state, x; s.h = Ho('lo', 260000); s.h.update(state(0.), 0.); s.r = Rider(s.h); s.mouth = faces.Mouth(); s.free = [*s.h.eyes, *s.r.eyes, *s.mouth.objs]; s.E = bpy.data.objects.new('kingE', None); bpy.context.scene.collection.objects.link(s.E); s.cl = s.cloth()
        for o in bpy.data.objects:
            if o not in old and o is not s.E and o.parent is None and o not in s.free: o.parent = s.E
        s.prm = lambda t: {}; s.blink = lambda t: blinks(t, 2., 3.4)
    def cloth(s):
        f = f'{hero.C}/king_{W.shot}.npy'
        if os.path.exists(f): return np.load(f, mmap_mode='r')
        X = []; r = s.r; n = int(W.T * 24) + 3
        for i in range(-60, n):
            t = i / 24; st = s.st(t); s.h.P = rig.pose(st); B, ch, _, _ = r.mats(st); x = r.ck.step((ch, B), 1 / 24, np.array([-1.7 - .8 * sn1(1.1 * t), .15 + .35 * sn1(.8 * t, 2), .12 * sn1(1.5 * t, 4)]), t, s.h.tail_col(s.h.P[0], t))
            if i >= 0: X.append(x.astype(np.float32).copy())
        np.save(f + '.tmp.npy', np.array(X)); os.replace(f + '.tmp.npy', f); return np.array(X)
    def step(s, t):
        st = s.st(t); p = dict(s.prm(t)); st['blink'] = 0.; p['blink'] = p.get('blink', 0) + s.blink(t); s.r.prm = p; s.h.update(st, t); u = min(max(t * 24, 0), len(s.cl) - 1.001); i = int(u); s.r.update(st, t, s.cl[i] * (1 - u + i) + s.cl[i + 1] * (u - i)); hd = s.r.mats(st)[2]; x = s.x(t); F = np.eye(4); F[:3, 3] = (x, 0, float(W.H(x, 0.)) if W.H else 0.); mat(s.E, F); s.mouth.step(p, hd @ faces.MOUTHM); s.F = F
        for o in s.free: o.matrix_world = Matrix(F) @ o.matrix_basis
def _king(*a, **k): W.king = King(W.kstate, W.kx); return W.king.h, W.king.r
board.king = _king
def riderlids(s, v, b): p = getattr(s, 'prm', None); return faces.toworld(p)(v) if p is not None else v
dress.Rider.lids = riderlids
_banner = army.banner
class Voice:
    def __init__(s, line, txt, cut=0., gain=1.):
        s.gain = gain; c = next(c for c in CUE['cues'] if c['sound'] == line); s.t0 = c['t'] - T0[W.shot]; s.f, s.len = faces.speech(line, txt, cut)
    def __call__(s, t): p = s.f(t - s.t0); return dict(p, jaw=p['jaw'] * s.gain)
W.gait = None
class Horse:
    def __init__(s, i, X, seed, rider=None, **kw):
        r = np.random.default_rng(seed + 900); X = np.asarray(X, float); s.sc = r.uniform(.94, 1.03); s.n = nag(i); s.X0 = X @ np.diag([s.sc] * 3 + [1]); s.x0, s.y0, s.z0 = X[:3, 3]; s.yaw = np.arctan2(X[1, 0], X[0, 0]); c = (*np.array(army.HORSES[int(r.integers(8))]) * r.uniform(.8, 1.15), 1); s.objs = []; ci = int(r.integers(10)); s.q = seed * 1.37 % 20
        def add(d, m, col=None):
            o = bpy.data.objects.new('hs', d); bpy.context.scene.collection.objects.link(o); s.objs.append(o)
            if not len(o.data.materials): o.data.materials.append(None)
            if m: o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
            if col: o.color = col
        add(s.n.o, army.M('horse'), c); add(s.n.mane.o, None if len(s.n.mane.o.materials) else army.M('hairt'))
        for n, v, W_, d in s.n.tk: add(d, army.M('cloth', ci) if n == 'red' else army.M('brass') if n in ('gld', 'stl', 'stirrup', 'gems') else army.M('leather'))
        s.n.step(0.); s.rider = None; s.reins = None; s.go = i < 8 or i == 12; s.i = i
        if rider: soldier(rider, s.X0 @ s.n.P[0], seed, horse=s, **kw); s.rider = W.men[-1]; s.mk_reins(1)
    def mk_reins(s, hands): g = tack.Geo(); q = np.zeros((24, 3)); q[:, 0] = np.linspace(0, 1, 24); [g.tube(q, .0065, 7) for _ in range(2)]; s.reins = g.obj('reins', army.M('leather'))[0]; s.nh = hands
    def place(s, t):
        """ground track: the body rides on the ground under its own hooves"""
        if not s.go and W.walk == 0: return s.X0
        v = (mo.SPEED if s.go else W.walk) * (1 if s.go and s.i == 12 else s.sc); x = s.x0 + np.cos(s.yaw) * v * (t - W.tm); p = W.path; y = s.y0 + (p * (np.sin(.1 * x) - np.sin(.1 * s.x0)) if s.go else np.sin(s.yaw) * v * (t - W.tm)); ya = np.arctan(p * .1 * np.cos(.1 * x)) if s.go else s.yaw; c, n = np.cos(ya), np.sin(ya); h = lambda d: float(W.H(x + c * d, y + n * d)); a, b = np.mean([h(.95), h(.55), h(.15)]), np.mean([h(-.95), h(-.55), h(-.15)]); F = np.eye(4); F[:3, :3] = rot('z', ya) @ rot('y', np.arctan2(b - a, 1.1)) * s.sc; F[:3, 3] = (x, y, (a + b) / 2 - .012); return F
    def step(s, t):
        s.n.step(t); s.X = X = s.place(t); [mat(o, X) for o in s.objs]; s.seat = X @ s.n.P[0]
        if s.reins is not None and s.hand is not None:
            Xi = np.linalg.inv(X); Hd = s.n.P[rig.IX['head']]; q = np.linspace(0, 1, 24); V = []
            for k, g in enumerate((1, -1)): b = tr(Hd, H_.HM[:3, :3] @ A(.500, .056 * g, -.046) + H_.POLL + [0, .012 * g, -.02]); e = tr(Xi, s.hand[min(k, len(s.hand) - 1)]); C = b + (e - b) * q[:, None]; sg = .09 * (1 + .5 * np.sin(TAU * s.n.ph - .6) + .25 * sn1(5 * t, s.q)) if s.go else .11 + .02 * sn1(t, s.q); C[:, 2] -= sg * np.sin(np.pi * q ** 1.1); C[:, 1] += g * (.13 + .02 * np.sin(TAU * s.n.ph)) * np.sin(np.pi * q) ** .8; G = tack.Geo(); G.tube(C, .0065, 7); V.append(G.v[0])
            putv(s.reins.data, np.concatenate(V)); mat(s.reins, X)
    hand = None
import horse as H_
def mount(i, X, seed, rider=None, **kw):
    i = 12 if (rider is None and i < 8) else int(rider[1]) if (rider and rider[0] == 'r') else i; h = Horse(i, X, seed, rider, **kw); W.horses.append(h); army.LAST[:] = [h.X0, i]; return h.rider.L if h.rider else None
army.mount = mount
army.hd_()
class _PM(dict): pass
def reins(Xr, *hands): h = W.horses[-1]; h.mk_reins(len(hands)); return h.reins
army.reins = reins
def gallop(H, x, y, i, seed, k, path=1.2, **kw): W.H, W.path = H, path or 0.; return army.mount(i, P(x, y, float(H(x, y)) - .02, np.arctan(W.path * .1 * np.cos(x * .1))), seed, k, **kw)
def timur_rides(H, x, y, i=1, yaw=0.): W.H = H; army.mount(1, P(x, y, float(H(x, y)) - .02, yaw), 5); h = W.horses[-1]; h.mk_reins(2); heroadd('Tride', h.X0 @ h.n.P[0], blade=False); W.hero.horse = h; return None
board.gallop, board.timur_rides, board.splash = gallop, timur_rides, lambda *a, **k: None
_land = sets.land
def land(hills=1., path=None, wet=.6, flat=None): H = _land(hills, path, wet, flat); W.H = H; W.path = path or 0.; return H
sets.land = land
# ---- grass: every tuft leans in a gust that travels over the steppe
def tufts(H, spots, *a, **k):
    old = set(bpy.data.objects); _tufts(H, spots, *a, **k); g = [o for o in bpy.data.objects if o not in old]; W.grass = getattr(W, 'grass', []) + [(o, o.location.x, o.location.y, o.rotation_euler[2], i * 1.7 % 6.28) for i, o in enumerate(g)]; ds = {o.data.name: o.data for o in g}
    for d in ds.values(): n = len(d.attributes['position'].data); q = np.empty(n * 3, np.float32); d.attributes['position'].data.foreach_get('vector', q); W.gdat = getattr(W, 'gdat', []) + [(d, q.reshape(-1, 6, 3))]
sets.tufts = tufts
def grass_step(t):
    g = W.gust; k = np.linspace(0, 1, 6)
    for j, (d, q) in enumerate(getattr(W, 'gdat', [])):
        n = len(q); ph = np.arange(n) * 2.399; w = (k ** 2)[None]; h = q[:, -1:, 2] - q[:, :1, 2] * 0; o = q.copy(); o[..., 0] -= g * w * h * (.10 + .13 * np.sin(5.1 * t + ph * .13 + j)[:, None] + .05 * np.sin(11 * t + ph)[:, None]); o[..., 1] += g * w * h * .09 * np.sin(6.3 * t + ph * .4 + 2 * j)[:, None]; cur(d, o)
    for o, x, y, z, p in getattr(W, 'grass', []): a = np.sin(.55 * x - .25 * y + 4.2 * t) + .5 * np.sin(.21 * x + .33 * y + 2.3 * t + 1); o.rotation_euler = (.05 * g * np.sin(3.7 * t + p), -g * (.07 + .085 * a), z)
def field(H, c, rad, n, seed=1, path=None, clear=None, **k):
    if not W.track: return _field(H, c, rad, n, seed, path, clear, **k)
    r = np.random.default_rng(seed); L = W.track / 2 + rad * .7; n = int(n * (1 + W.track / rad * .6)); Q = np.c_[c[0] + r.uniform(-L, L, n), c[1] + rad * r.choice([-1, 1], n) * r.random(n) ** 1.5]; keep = np.abs(Q[:, 1] - (path or 0) * np.sin(Q[:, 0] * .1)) > 2. + r.random(n); sets.tufts(H, Q[keep], seed, **k)
sets.field = field
def night(*a, **k): _night(*a, **k); W.back = bpy.data.objects.get('back')
sets.night = night
# ---- behaviours of men: (man, t) -> frame, pose, head
def idle(m, t):
    q = m.q; pel = np.eye(4); pel[:3, 3] = (.012 * sn1(.6 * t, q), .020 * sn1(.45 * t, q + 2), .004 * np.sin(TAU * .3 * t + q)); c = m.R.pel; T = pel @ about(c, rot('y', .020 * np.sin(TAU * .3 * t + q) + .02 * sn1(.5 * t, q + 1)) @ rot('z', .07 * sn1(.4 * t, q + 4)) @ rot('x', .02 * sn1(.5 * t, q + 3))); J = m.R.J; wl, wr = tr(T, J['WL'])[0] if 0 else T[:3, :3] @ J['WL'] + T[:3, 3], T[:3, :3] @ J['WR'] + T[:3, 3]; wl = wl + .018 * A(sn1(.9 * t, q + 5), sn1(.8 * t, q + 6), sn1(.7 * t, q + 7)); wr = wr + .022 * A(sn1(1.1 * t, q + 8), sn1(.9 * t, q + 9), sn1(1.2 * t, q + 10)); return m.X0, dict(pel=pel, tor=T, wl=wl, wr=wr), (.22 * sn1(.6 * t, q + 11), .05 * sn1(.7 * t, q + 12), .03 * sn1(.5 * t, q))
def walker(sp=1.05, per=1.08, yaw=0., crouch=.03, t0=-9, t1=99, look=0., mid=0.):
    """walks along his own +x (turned by yaw); planted feet stay put on the ground"""
    D_ = .62; am = sp * per * D_ / 2
    def dist(t): return sp * (np.clip(t, t0, t1) - np.clip(mid, t0, t1))
    def f(m, t):
        J = m.R.J; q = m.q; mv = ss((t - t0) / .4) * ss((t1 - t) / .4) if t1 < 90 or t0 > -5 else 1.; tt = np.clip(t, t0, t1); ph = tt / per + (q if t1 > 90 else .31 - t1 / per); F = m.X0 @ about(A(0, 0, 0), rot('z', yaw)); F = F.copy(); F[:3, 3] += F[:3, 0] * dist(t)
        if W.H is not None and W.ground: F[2, 3] = float(W.H(F[0, 3], F[1, 3]))
        pel = np.eye(4); cx = (J['AL'][0] + J['AR'][0]) / 2; pel[:3, 3] = (cx - m.R.pel[0] + .03, .025 * np.sin(TAU * ph) * mv - m.R.pel[1] * .5, 1.0 - m.R.pel[2] - crouch + .022 * np.cos(2 * TAU * ph + .4) * mv); an = {}; ro = {}
        for g, o, s in (('L', 0., 1), ('R', .5, -1)):
            u = (ph + o) % 1.
            if u < D_: k = u / D_; x = am * (1 - 2 * k); z = 0.; pt = -.12 * (1 - ss(k / .15)) + .65 * ss((k - .72) / .28); z += .10 * ss((k - .72) / .28)
            else: k = (u - D_) / (1 - D_); x = -am + 2 * am * ss(k); z = .10 * (1 - ss(k / .5)) + .11 * np.sin(np.pi * k) ** 1.2; pt = .65 * (1 - ss(k / .55)) - .12 * ss((k - .6) / .4)
            an[g] = A(cx + x * mv, s * .105, .095 + z * mv); ro[g] = align_foot(m, g) @ rot('y', pt * mv)
        T = pel @ about(m.R.pel, rot('z', .09 * np.sin(TAU * ph - .3) * mv) @ rot('y', .05 + .015 * np.cos(2 * TAU * ph)) @ rot('x', -.025 * np.sin(TAU * ph) * mv)); p1 = lambda j: T[:3, :3] @ J[j] + T[:3, 3]; sw = .13 * np.sin(TAU * ph + np.pi / 2) * mv; wl = p1('WL') + A(-sw, 0, .03 * abs(sw)); wr = p1('WR') + A(sw * (.25 if m.fl is not None or m.k in ('f3',) else .7), 0, .015 * np.cos(2 * TAU * ph)); return F, dict(pel=pel, tor=T, wl=wl, wr=wr, al=an['L'], ar=an['R'], fl=ro['L'], fr=ro['R']), (look + .30 * sn1(.7 * t, q + 11), .05 + .05 * sn1(.9 * t, q + 12), 0)
    return f
def align_foot(m, g): J = m.R.J; return np.eye(3)
W.ground = True; W.walk = 0.
def speaker(m, voice, mood=lambda t: {}):
    """give this man his own face with a real mouth"""
    i = next(i for i, p in enumerate(m.rig_) if p[3] == 'head'); o, b, M0, key = m.rig_[i]; d = np.load(f'{hero.C}/x_head.npz'); v, fc = faces.slit(d['v'], d['f']); n = pv.mesh('xh', v, fc); a = np.empty(len(v), np.float32); o.data.attributes['dk'].data.foreach_get('value', a); pv.attr(n, 'dk', a); nd = n.data; bpy.data.objects.remove(n); nd.materials.append(o.material_slots[0].material); o.data = nd; m.mouth = faces.Mouth(); m.mv = v; m.voice, m.mood, m.ho = voice, mood, o; import coat, mats; em = mats.eye(); m.eyes = [coat.ball(f'se{m.q:.2f}{j}', face.ER, em) for j in range(2)]
def speak(m, t):
    p = faces.merge(m.voice(t), m.mood(t)); p['blink'] = p.get('blink', 0) + blinks(t, m.q); putv(m.ho.data, faces.deform(m.mv, p)); m.mouth.step(p, np.array(m.ho.matrix_world))
    for e, c in zip(m.eyes, face.eyes()): Y = mo.norm(A(1, .010 * sacc(t, 1), -.05 + .008 * sacc(t, 2))); Xx = mo.norm(np.cross(Y, [0, 0, 1])); Q = np.eye(4); Q[:3, 0] = Xx; Q[:3, 1] = Y; Q[:3, 2] = np.cross(Xx, Y); Q[:3, 3] = c; mat(e, np.array(m.ho.matrix_world) @ Q)
def rider_step(m, t):
    h = m.horse; J = m.R.J; q = m.q
    if h.go:
        ph = h.n.ph; pel, pi, bow, si = mo.ride(ph, t, h.i * 2.1); T = pel @ about(m.R.pel, rot('y', pi) @ rot('x', si * .5)); T[0, 3] += bow; wl = J['WL'] + A(.03 * np.cos(TAU * (ph - .1)), 0, .03 * np.cos(TAU * (ph - .15))); wr = T[:3, :3] @ J['WR'] + T[:3, 3] + A(.03 * np.sin(TAU * (ph - .2)), .02 * sn1(3 * t, h.i), .045 * np.cos(TAU * (ph - .22))); hd = (.10 * sn1(1.1 * t, q), -pi * .8, .03 * sn1(2 * t, q))
    else: T = about(m.R.pel, rot('y', .012 * np.sin(TAU * .3 * t + h.i) + .035 * sn1(.5 * t, h.i)) @ rot('z', .06 * sn1(.4 * t, h.i + 3)) @ rot('x', .02 * sn1(.6 * t, h.i))); pel = np.eye(4); wl = T[:3, :3] @ J['WL'] + T[:3, 3]; wr = T[:3, :3] @ J['WR'] + T[:3, 3] + .012 * A(sn1(t, h.i), sn1(t, h.i + 2), 0); hd = (.25 * sn1(.55 * t, q), .05 * sn1(.7 * t, q), 0)
    if W.salute and not h.go and m.k in ('u1', 'u3'): a = W.salute(t - .05 * (h.i - 8)); wr = wr + a * A(.02, -.05, .42)
    B = m.step(t, h.seat, dict(pel=pel, tor=T, wl=wl, wr=wr, al=J['AL'], ar=J['AR']), hd, W.shared); g = lambda b, F: (h.seat @ B[mo.BI[b]] @ np.r_[F[:3, :3] @ A(.078, -.030, 0) + F[:3, 3], 1])[:3]; h.hand = [g('haL', J['fl'])]
RIDE_SW = lambda i: (lambda t: A(-.05 * np.cos(TAU * (t / mo.STRIDE + i / 8 * 1.37) - 1.4) - .03, .02 * np.sin(3 * t + i), .09 * np.cos(TAU * (t / mo.STRIDE + i / 8 * 1.37) - 1.1)))
# ---- Timur
class Hero:
    def __init__(s, k, objs, X, N, gaze):
        s.k, s.X0, s.N, s.gaze0 = k, np.asarray(X, float), N, gaze; s.d = np.load(f'{hero.C}/x_{k}.npz'); s.R = mo.Rig(s.d); n = lambda o: o.name.split('.')[0]; hs = {id(N.head)} | {id(o) for o, _ in N.hair} | {id(e) for e in N.eyes}; s.o = {n(o): o for o in objs if id(o) not in hs}; s.rest = {k_: np.array(o.matrix_world) for k_, o in s.o.items()}; s.horse = None; s.cl = np.load(f'{hero.C}/clk_{k}.npy', mmap_mode='r') if os.path.exists(f'{hero.C}/clk_{k}.npy') else None; s.act = hero_idle; s.mood = lambda t: {}; s.mouth = faces.Mouth(); s.gaze = lambda t: gaze; s.co = 0.; s.Fi = np.linalg.inv(s.X0); s.pf = None; s.blink = lambda t: blinks(t, 1.)
        q = N.hw; s.HZ = s.R.J['hd'] @ np.linalg.inv(R.HF); s.face_hair = [(o, q) for o, q in N.hair if not o.name.startswith(('scal', 'plum'))]
        for o, q in N.hair: cur(o.data, q)
        putv(N.head.data, N.hw)
    def step(s, t):
        F, pose, hd = s.act(s, t); B = s.R.solve(**pose); J = s.R.J; T = B[1]; s.F = F
        for n in ('coat', 'boot', 'belt', 'hands'):
            v = s.d[n + '_v']; q = mo.lbs(v, s.R.W[n], B)
            if n == 'hands' and pose.get('grip'): q = v0grip(s, v, q, B, pose['grip'])
            if n == 'coat' and s.k in ('Tstand', 'Tride'): q = q + mo.Man.skirt(s, v, s.sw(t), t) * (.6 if s.k == 'Tstand' else .5)
            putv(s.o['T' + n].data, q); mat(s.o['T' + n], F)
        if s.cl is not None:
            u = np.clip((t + s.co) * 24, 0, len(s.cl) - 1.001); i = int(u); c = s.cl[i] * (1 - (u - i)) + s.cl[i + 1] * (u - i); c = mo.lbs(c, clw(s), B); 
            if s.k != 'Tride': c[:, 2] = np.maximum(c[:, 2], .012)
            putv(s.o['Tcloak'].data, c); mat(s.o['Tcloak'], F)
        for n, b in (('Tfur', T), ('band', B[mo.BI['thR']]), ('stub', B[mo.BI['haR']]), ('hilt', B[mo.BI['haR']])):
            if n in s.o: mat(s.o[n], F @ b @ s.Fi @ s.rest[n])
        c = tr(J['M'], A((-.02, 0, 2.24)))[0]; Mr = J['M'][:3, :3]; HB = T @ about(c, Mr @ rot('z', hd[0]) @ rot('y', hd[1]) @ rot('x', hd[2]) @ Mr.T); Z = F @ HB @ s.HZ; s.Z = Z; p = dict(s.mood(t)); p['blink'] = p.get('blink', 0) + s.blink(t); key = tuple(sorted((k_, round(float(v), 4)) for k_, v in p.items())); s.prm = p
        if key != s.pf:
            s.pf = key; f = faces.toworld(p); putv(s.N.head.data, f(s.N.hw)); [cur(o.data, f(q)) for o, q in s.face_hair]
        for o in [s.N.head] + [o for o, _ in s.N.hair]: mat(o, Z)
        g = s.gaze(t); g = (g[0] + .012 * sacc(t, 1), g[1] + .008 * sacc(t, 2))
        for e, c in zip(s.N.eyes, face.eyes()): Y = mo.norm(A(1, g[0], g[1])); Xx = mo.norm(np.cross(Y, [0, 0, 1])); Q = np.eye(4); Q[:3, 0] = Xx; Q[:3, 1] = Y; Q[:3, 2] = np.cross(Xx, Y); Q[:3, 3] = R.HF[:3, :3] @ c + R.HF[:3, 3]; mat(e, Z @ Q)
        s.mouth.step(p, Z @ faces.MOUTHM); s.B = B
        if s.horse is not None: g = lambda b, Fr: (F @ B[mo.BI[b]] @ np.r_[Fr[:3, :3] @ A(.078, -.030, 0) + Fr[:3, 3], 1])[:3]; s.horse.hand = [g('haL', J['fl']), g('haR', J['fr'])]
    q = 3.
    sw = lambda s, t: A(-.05 * np.cos(TAU * t / mo.STRIDE - 1.4) - .03, .02 * np.sin(3 * t), .08 * np.cos(TAU * t / mo.STRIDE - 1.1)) if s.horse is not None else .02 * A(sn1(1.3 * t), sn1(1.1 * t, 2), 0)
def clw(s):
    if getattr(s, '_cw', None) is None: W_ = np.zeros((s.d['cl_v'].shape[0], len(mo.BN)), np.float32); z = tr(s.R.Mi, s.d['cl_v'].astype(float))[:, 2]; w = ss((z - 1.35) / .6) if s.k != 'Tride' else 1 + 0 * z; W_[:, 1] = w; W_[:, 0] = 1 - w; s._cw = W_
    return s._cw
def wrap(d):
    """close-up: every finger lies on the hilt and its last joint carries on round it"""
    r = np.hypot(d[:, 0], d[:, 1]); th = np.arctan2(d[:, 1], d[:, 0]); ri = np.interp(d[:, 2], [-.038, -.012, .012, .038], [.014, .020, .026, .032]); fg = (r > ri * .82) * (th > -1.75) * (th < 1.6)
    u = fg * ss((1.1 - th) / 1.5); r2 = r - u * (ri - .0145); th2 = np.where(th < .1, .1 + (th - .1) * (1 + .95 * fg), th); o = d.copy(); o[:, 0] = r2 * np.cos(th2); o[:, 1] = r2 * np.sin(th2); return o
def v0grip(s, v, q, B, g):
    """fingers of the right hand close round the hilt"""
    F = s.R.J['fr']; l = (v - F[:3, 3]) @ F[:3, :3]; c = A(.078, -.030, 0); m = ss((l[:, 0] - .055) / .03) * (np.linalg.norm(v - F[:3, 3], axis=1) < .25) * (np.linalg.norm(v - s.R.J['WL'], axis=1) > .14); d = l - c; d = wrap(d) if getattr(W, 'wrap', 0) else d; k = 1 - .10 * g * m[:, None] * A(1, 1, 0); l2 = c + d * k; l2[:, 2] += .003 * g * m * np.sin(9 * l[:, 2] * 30); w = (l2 @ F[:3, :3].T + F[:3, 3]).astype(np.float32); M = B[mo.BI['haR']]; o = tr(M, w); return np.where(m[:, None] > 0, o, q)
def sacc(t, s):
    """tiny jumps of a living gaze: hold, dart, hold"""
    i = np.floor(t * 2.3 + s * .37); r = lambda n: np.modf(np.sin(n * 127.1 + s * 311.7) * 43758.5453)[0] % 1. * 2 - 1; u = ss(((t * 2.3 + s * .37) - i) / .10); return r(i - 1) * (1 - u) + r(i) * u
def blinks(t, s, per=3.1):
    i = np.floor(t / per + s * .31); c = (i - s * .31 + .45 + .3 * np.modf(abs(np.sin(i * 12.9 + s)) * 437.)[0]) * per; d = t - c; return float(np.clip(1 - abs(d) / .085, 0, 1) ** .6 if d < 0 else np.clip(1 - d / .16, 0, 1) ** .8)
def hero_idle(h, t):
    """slow painful breath of a sitting man"""
    c = h.R.pel; b = np.sin(TAU * .33 * t); T = about(c, rot('y', .016 * b + .008 * sn1(.7 * t)) @ rot('x', .008 * sn1(.5 * t, 2))); T[2, 3] += .004 * b; J = h.R.J; wl = T[:3, :3] @ J['WL'] + T[:3, 3] + .004 * A(sn1(t, 3), sn1(t, 4), sn1(t, 5)); wr = J['WR'] + .003 * A(sn1(1.2 * t, 6), sn1(t, 7), sn1(t, 8)); return h.X0, dict(pel=np.eye(4), tor=T, wl=wl, wr=wr), (.02 * sn1(.6 * t, 9), .02 * sn1(.5 * t, 10) + .012 * b, .01 * sn1(.4 * t, 11))
def hero_ride(h, t):
    hs = h.horse; ph = hs.n.ph; J = h.R.J; pel, pi, bow, si = mo.ride(ph, t, 1.); T = pel @ about(h.R.pel, rot('y', pi) @ rot('x', si * .6)); T[0, 3] += bow; o = .03 * A(np.cos(TAU * (ph - .1)), 0, np.cos(TAU * (ph - .15))); y = W.ride(t) if W.ride else 0.; T = T @ about(tr(J['M'], A((0, 0, 1.8)))[0], rot('z', .30 * y)); return hs.seat, dict(pel=pel, tor=T, wl=J['WL'] + o, wr=J['WR'] + o, al=J['AL'], ar=J['AR']), (.10 * sn1(1.2 * t) + 1.05 * y, -pi * .7 - .10 * y, .03 * sn1(2 * t))
BAN0 = {}
def step(t):
    sh = W.shared
    for h in W.horses: h.step(t)
    for m in W.men:
        if m.horse is not None: rider_step(m, t)
        else:
            F, p, hd = m.act(m, t); m.step(t, F, p, hd)
            if getattr(m, 'mouth', None): speak(m, t)
    if W.hero: W.hero.act = hero_ride if W.hero.horse is not None else W.hero.act; W.hero.step(t)
    for h in W.horses:
        if h.reins is not None: h.step(t)
    mo.flames(t, 1.); grass_step(t)
    if getattr(W, 'back', None): W.back.rotation_euler[2] = W.back0 + np.radians(.22) * t
    d = W.ride_l * W.v * (t - W.tm); fl = strike(t)
    for o, l, e, c in W.lamps:
        o.location = l + A(d, 0, 0); lit = W.flash is not None and c[2] > .9
        if c[0] == 1. and c[1] < .7: o.data.energy = e * (1 + .13 * sn1(8 * t, l[0]) + .07 * sn1(21 * t, l[1]))
        elif lit: o.data.energy = e * (W.dim + (1.35 - W.dim * .3) * fl)
    for o, l in W.fogs: o.location = l + A(d, 0, 0)
    for o, m, e in W.bolts:
        o.hide_render = bool(fl < .24)
        for n in m.node_tree.nodes:
            if n.type == 'EMISSION': n.inputs['Strength'].default_value = e * min(fl, 1.3)
    if W.flash is not None and getattr(W, 'back', None):
        for n in W.back.data.materials[0].node_tree.nodes:
            if n.type == 'EMISSION': n.inputs['Strength'].default_value = W.sky0 * (.55 + 1.1 * fl)
    for o, v, b in W.trees: h = np.clip((v[:, 2] - b[2]) / 8, 0, 2); r = np.linalg.norm(v[:, :2] - b[:2], axis=1); q = v.copy(); a = h ** 2 * .22 + h * r * .05; q[:, 0] -= a * (1 + .55 * sn1(1.9 * t)) + .012 * r * h * np.sin(7 * t + 2.1 * v[:, 1] + v[:, 2]); q[:, 1] += a * .5 * sn1(1.4 * t, 3) + .012 * r * h * np.sin(8.3 * t + 1.7 * v[:, 0]); putv(o.data, q)
    for key, me in army.ME.items():
        if isinstance(key, tuple) and key[0] == 'ban':
            if key not in BAN0 or len(BAN0[key]) != len(me.vertices) or not getattr(W, 'ban0', 0): v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); BAN0[key] = v.reshape(-1, 3)
            v = BAN0[key]; u = np.abs(v[:, 0]); q = v.copy(); k = key[1] * 1.7; g = 1 + .3 * sn1(1.3 * t, k); q[:, 1] += u * g * (.16 * np.sin(5.2 * u - 6.1 * t + k + 1.2 * v[:, 2]) + .07 * np.sin(11 * u - 10.7 * t + 2 * k - 2 * v[:, 2])); q[:, 2] -= u ** 2 * (.05 + .06 * sn1(1.7 * t, k + 2)); q[:, 0] *= 1 - .05 * (1 + np.sin(5.2 * u - 6.1 * t + k)); putv(me, q)
    W.ban0 = 1
    for m in bpy.data.materials:
        n = m.node_tree.nodes.get('clock') if m.use_nodes and m.node_tree else None
        if n: n.outputs[0].default_value = t
    for s in W.splash: s.step(t)
    if W.king: W.king.step(t)
    if W.ant: W.ant.step(t)
    for f in W.steps: f(t)
    if W.cam:
        c = bpy.context.scene.camera; l, tg, lens, roll, foc = W.cam(t); c.location = l; c.rotation_euler = ((Vector(tg) - Vector(l)).to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(roll, 3, 'Z')).to_euler(); c.data.lens = lens; c.data.dof.focus_distance = float(np.linalg.norm(np.asarray(l, float) - np.asarray(foc, float)))
def hand(t, a=1., s=0.): return a * A(sn1(1.9 * t, s), sn1(1.6 * t, s + 4), sn1(2.3 * t, s + 8))       # operator's hands
import antrig
EYED = .3389
def corridor(y0, z0, roll, half=.95):
    """stones and drops too big to step over do not lie on the ant's way"""
    dst = lambda y, z: np.abs((y - y0) * np.cos(roll) - (z - z0) * np.sin(roll)); o = bpy.data.objects['grit']; n = len(sets.cube(12)[0]); v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, n, 3); c = v.mean(1); r = np.ptp(v, axis=1).max(1) / 2; b = dst(c[:, 1], c[:, 2]) < half * .72 + r; b &= r > .07; v[b] = c[b][:, None] - [3., 0, 0]; putv(o.data, v.reshape(-1, 3))
    for o in list(bpy.data.objects):
        if o.name.startswith('Sphere') and o.scale[0] < .9 and dst(o.location.y, o.location.z) < half * .8 + .25: bpy.data.objects.remove(o)
def wall_ant(z=0., y=0., roll=0., x=None, tilt=0., ph=.8, fall=False):
    global LASTX; h = sets.macro(); W.wall = h; corridor(y, z, roll); W.ant = antrig.Ant(antrig.wall(h, y, z, roll)); q = np.array([[y + a, z + b] for a in (-.7, 0, .7) for b in (-.7, 0, .7)]); LASTX = float(np.percentile(h(q), 70)); return LASTX
board.wall_ant = wall_ant
def ant_build(X, ph=0., *a, detail=1., **k): W.ant = antrig.Ant(lambda d, l: A(d, l, .012 * np.sin(9 * d) * np.cos(7 * l)), detail=detail); W.ant.base = np.array(X, float); return None
ant.build = ant_build
def setup(shot):
    import scenes; reset(shot); W.walk, W.gait, W.ground = 0., None, True; pre = getattr(scenes, shot + '_pre', None); pre and pre(W); W.post = board.S[shot]() or {}; c = bpy.context.scene.camera; W.back0 = W.back.rotation_euler[2] if getattr(W, 'back', None) else 0.; W.dim = .30
    if getattr(W, 'back', None): W.sky0 = next(n for n in W.back.data.materials[0].node_tree.nodes if n.type == 'EMISSION').inputs['Strength'].default_value
    for m in bpy.data.materials:
        if m.name.startswith('fire_m'):
            g = sets.G.__new__(sets.G); g.m, g.t = m, m.node_tree
            for n in list(g.t.nodes):
                if n.type == 'TEX_NOISE': n.noise_dimensions = '4D'; g.t.links.new(g.math('MULTIPLY', sets.clock(g), 5.), n.inputs['W'])
    for m in W.men:
        if m.horse is not None: m.sw = RIDE_SW(m.horse.i) if m.horse.go else (lambda t, q=m.q: .02 * A(sn1(t, q), sn1(t, q + 2), 0))
        else: m.sw = lambda t, q=m.q: .035 * A(sn1(1.7 * t, q) - .4, sn1(1.4 * t, q + 2), 0)
    getattr(scenes, shot)(W); return c
pv.DEEP = True
def render(path, w, spp):
    bpy.context.scene.cycles.seed = int(abs(hash(path)) % 100000); pv.render(path, w, int(w * 9 / 16 / 2) * 2, spp, 5)
def main():
    k, w, spp, out, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6]); st = int(sys.argv[7]) if len(sys.argv) > 7 else 1; os.makedirs(f'{out}/{k}', exist_ok=True); n = count.N[k]; todo = [f for f in range(a, min(b, n), st) if not os.path.exists(f'{out}/{k}/{f:04d}.png')]
    if todo:
        t0 = time.time(); setup(k); print('T', k, 'build', round(time.time() - t0, 1), 'frames', len(todo), flush=True); bpy.context.scene.render.use_persistent_data = True; json.dump(W.post, open(f'{out}/{k}/post.json', 'w'))
        for f in todo: t1 = time.time(); step(f / FPS); t2 = time.time(); p = f'{out}/{k}/{f:04d}'; render(p + '.tmp.png', w, spp); os.replace(p + '.tmp.png', p + '.png'); print('T', k, f, round(t2 - t1, 2), round(time.time() - t2, 1), flush=True)
