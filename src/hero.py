"""Young Timur of the ruin: no crown, torn robe, bandaged leg, broken sword.  python3 hero.py  -> cache/x_T*.npz"""
import numpy as np, sys, extras, rider as R, rig
from sdf import Sculpt, norm, eval_pts
from rig import rot, ss
A = lambda *a: np.array(a, float); C = R.C
POSES = dict(
    Tsit=lambda: extras.Pose((0, 0, .150), -.20, .05, .04, lw=(.40, .23, .60), rw=(.40, -.36, .14), la=(.46, .17, .09), ra=(.93, -.17, .10), lk=(.35, .25, 1), rk=(.1, -.2, 1), rt=(.45, -.25, 1), le=(-.4, .8, -.5), re=(-.5, -.8, .1), hl=((.75, -.25, -.55), (.2, -.9, .3)), hr=((1, -.15, -.05), (0, .2, 1)), head=(.12, .22, .03)),
    Tup=lambda: extras.Pose((0, 0, .150), -.12, .0, .0, lw=(.40, .23, .60), rw=(.40, -.36, .14), la=(.46, .17, .09), ra=(.93, -.17, .10), lk=(.35, .25, 1), rk=(.1, -.2, 1), rt=(.45, -.25, 1), le=(-.4, .8, -.5), re=(-.5, -.8, .1), hl=((.75, -.25, -.55), (.2, -.9, .3)), hr=((1, -.15, -.05), (0, .2, 1)), head=(-.10, -.16, -.02)),
    Tstand=lambda: extras.Pose((0, 0, 1.05), .03, .12, .0, lw=(.16, .37, 1.08), rw=(.26, -.42, 1.12), la=(-.10, .18, .09), ra=(.22, -.17, .09), hr=((.80, -.10, -.35), (.35, .1, .9)), hl=((.35, -.1, -1), (1, 0, .3)), head=(-.06, .05, 0)),
    Tride=lambda: extras.Pose((.02, 0, 1.66), .30, -.02, .03, lw=(.50, .07, 1.86), rw=(.50, -.08, 1.83), la=(.19, .375, .905), ra=(.19, -.375, .905), lk=(1, .55, .25), rk=(1, -.55, .25), lt=(1, .12, -.05), rt=(1, -.12, -.05), le=(-.5, .8, -.5), re=(-.5, -.8, -.5), head=(.30, -.22, .0)))
def moving(kind, t):
    """wind gain and the inertia felt in the wearer's own frame"""
    s = np.sin; w = 2 * np.pi / .48; r = min(max(t + 1.2, 0) / .8, 1.)
    if kind == 'ride': return 1 + .30 * s(3.1 * t) + .18 * s(7.7 * t + 1), A(-3.0 * np.cos(w * t - 1.2), 1.6 * s(w * t / 2), .072 * w * w * np.cos(w * t - .25)) * r
    if kind == 'stand': return 1 + .65 * s(1.3 * t) + .35 * s(3.7 * t + 1), A(.8 * s(1.1 * t), .5 * s(.9 * t), 0) * r
    return 1 + 1.2 * s(1.1 * t) + .5 * s(2.9 * t), A(0, 0, .25 * s(2 * t)) * r
def cloak(P, kind, steps=70, rec=0):
    """a travelling cloak draped by position-based dynamics on the actual body, the ground and (sitting) the wall"""
    import cloth
    s = Sculpt(); extras.torso(s, P, .030)
    for S, E, W in ((P.SL, P.EL, P.WL), (P.SR, P.ER, P.WR)): s.tube([S, E, W], [.100, .092, .070], k=.04, n=16)
    for h, k, a in ((P.HL, P.KL, P.AL), (P.HR, P.KR, P.AR)): s.tube([h, k, a], [.165, .16, .10], k=.05, n=16)
    if kind == 'ride':
        x = [-.80, -.72, -.60, -.42, -.22, 0, .20, .38]; tp = A(1.36, 1.48, 1.55, 1.56, 1.55, 1.56, 1.56, 1.60); bt = A(1.14, 1.08, 1.0, .95, .875, .825, .80, .81); z = np.full(8, 1.2); s.tube(np.c_[x, np.zeros(8), z], A(.12, .21, .28, .30, .33, .34, .31, .25), tp - z + .03, z - bt, k=.02, n=16)
    col = s.arrays(); nu, nv = 71, 81; Lw, Ln = {'sit': (1.35, 1.30), 'stand': (1.45, 1.42), 'ride': (1.25, 1.35)}[kind]; I = np.arange(nu * nv).reshape(nv, nu)
    a = np.linspace(-1, 1, nu); top = np.stack([P.T((-.150 + .19 * np.abs(q) ** 2.5, .205 * q, 2.215 - .075 * np.abs(q) ** 1.6 + .02)) for q in a]); bk = -P.M[:3, 0]; dn = A(0, 0, -1); v = np.linspace(0, Ln, nv); wd = np.interp(v, [0, .35, Ln], [.42, .95, Lw]); D = norm(bk * (.7 if kind == 'ride' else .25) + dn * (.45 if kind == 'ride' else 1)); lat = P.M[:3, 1]
    x = top[None] + D * v[:, None, None] + lat * (a[None] * (wd[:, None] / 2 - .21))[..., None] + bk * .06 * np.minimum(v / .1, 1)[:, None, None]; X = x.reshape(-1, 3).copy(); w = np.ones(nu * nv); w[I[0]] = 0; E, L, cp = [], [], []
    def add(p, q, l, c): E.append(np.c_[p.ravel(), q.ravel()]); L.append(np.broadcast_to(l, p.shape).ravel()); cp.append(np.full(p.size, c))
    hu = (wd / (nu - 1))[:, None]; dv = v[1]; add(I[:, :-1], I[:, 1:], hu, 1e-9); add(I[:-1], I[1:], dv, 1e-9); add(I[:-1, :-1], I[1:, 1:], np.hypot(hu[1:], dv), 5e-7); add(I[1:, :-1], I[:-1, 1:], np.hypot(hu[1:], dv), 5e-7); add(I[:, :-2], I[:, 2:], hu * 2, 2e-5); add(I[:-2], I[2:], dv * 2, 2e-5); E, L, cp = np.concatenate(E), np.concatenate(L).astype(float), np.concatenate(cp); pm = np.random.default_rng(0).permutation(len(E)); E, L, cp = E[pm], L[pm], cp[pm]
    vel = np.zeros_like(X); g = lambda p: norm(np.stack([eval_pts(p + np.eye(3)[c] * .003, *col) - eval_pts(p, *col) for c in range(3)], 1)); wind = {'sit': A(.0, .3, 0), 'stand': A(-.9, .5, .1), 'ride': A(-5.0, .4, .4)}[kind]; h = 1 / 120.; OUT = []
    for i in range(steps * 4 + rec * 5):
        ts = (i - steps * 4) * h; wk, ac = moving(kind, ts) if rec else (1., 0.)
        G = X.reshape(nv, nu, 3); n = norm(np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0))).reshape(-1, 3); W = wind * wk * (1 + .4 * R.sn(X * 1.6 + [i * .03, 0, 0])[:, None]) + .5 * np.stack([R.sn(X * 2 + k + i * .02) for k in (0, 9, 21)], 1); rv = W - vel; f = n * ((rv * n).sum(1, keepdims=True)) * 2.4 + rv * .15; f[:, 2] -= 9.8; f += ac; vel = (vel + f * h) * (1 - 1.6 * h); vel *= np.minimum(1, 5 / (np.linalg.norm(vel, axis=1, keepdims=True) + 1e-9)); vel[w == 0] = 0; Y = X + vel * h
        for _ in range(3):
            for _ in range(5): cloth.solve(Y, w, E, L, cp, h)
            e = eval_pts(Y, *col); b = np.where((e < .008) & (w > 0))[0]; Y[b] += g(Y[b]) * (.008 - e[b])[:, None] if len(b) else 0; 
            if kind != 'ride': fl = Y[:, 2] < .012; Y[fl, 2] = .012; Y[fl, :2] = X[fl, :2] * .6 + Y[fl, :2] * .4
            if kind == 'sit': Y[:, 0] = np.maximum(Y[:, 0], -.335)
        vel = (Y - X) / h; X = Y
        if rec and i >= steps * 4 and (i - steps * 4) % 5 == 0: OUT.append(X.astype(np.float32).copy())
    if rec: return np.array(OUT)
    e = eval_pts(X, *col); print('cloak', kind, 'inside', int((e < -.002).sum())); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); U = np.stack([a[None] * wd[:, None] / 2, np.repeat(v[:, None], nu, 1), 0 * x[..., 0]], -1).reshape(-1, 3); return X, F, U, np.minimum(np.repeat(wd / 2, nu) - np.abs(U[:, 0]), Ln - U[:, 1])
if __name__ == '__main__' and sys.argv[1:2] == ['sim']:
    k = sys.argv[2]; X = cloak(POSES[k](), {'Tride': 'ride', 'Tstand': 'stand'}.get(k, 'sit'), 70, int(sys.argv[3])); np.save(f'{C}/clk_{k}.npy', X); print(k, X.shape, 'mean step', np.abs(np.diff(X, axis=0)).mean(), 'max', np.abs(np.diff(X, axis=0)).max()); sys.exit()
if __name__ == '__main__':
    for k in sys.argv[1:] or POSES:
        P = POSES[k](); g = extras.person(P, .0048, seated=k in ('Tsit', 'Tup', 'Tride'), skirt=1.); q = {}
        for n, (v, f) in g.items():
            q[n + '_v'] = v.astype(np.float32); q[n + '_f'] = f.astype(np.int32); q[n + '_u'] = extras.uvs(P, v).astype(np.float32)
        l = (g['coat'][0] - P.M[:3, 3]) @ P.M[:3, :3]; q['front'] = np.where((l[:, 0] > .02) & (l[:, 2] > 1.68), np.maximum(np.abs(l[:, 1] - .10 * (l[:, 2] - 1.95)) - np.interp(l[:, 2], [1.7, 2.0, 2.2, 2.26], [.0, .012, .055, .075]), 0), 1).astype(np.float32); q['vneck'] = np.where((l[:, 0] > .02) & (l[:, 2] > 1.85), ss((np.interp(l[:, 2], [1.86, 2.0, 2.2, 2.26], [-.01, .012, .055, .075]) - np.abs(l[:, 1] - .10 * (l[:, 2] - 1.95))) / .004), 0).astype(np.float32)
        v, f, u, td = cloak(P, {'Tsit': 'sit', 'Tup': 'sit', 'Tstand': 'stand', 'Tride': 'ride'}[k]); q.update(cl_v=v, cl_f=f, cl_u=u, cl_t=td)
        for a in ('M', 'hd', 'fl', 'fr', 'SL', 'SR', 'EL', 'ER', 'WL', 'WR', 'HL', 'HR', 'KL', 'KR', 'AL', 'AR'): q['J_' + a] = getattr(P, a)
        np.savez(f'{C}/x_{k}.npz', **q); print(k, {n: len(v) for n, (v, f) in g.items()}, flush=True)
# ---- scene side
def add(k, X, gaze=(0., 0.), blink=0., blade=True):
    """the finished Timur in pose k at placement X; returns head matrix"""
    import bpy, army, mats, tack, preview as pv, dress, coat
    from mathutils import Matrix; from nodes import G
    d = np.load(f'{C}/x_{k}.npz'); X = np.asarray(X, float); J = lambda n: d['J_' + n]; T = lambda M: X @ M
    def ob(n, mat, td=None, amt=1.): o = pv.mesh('T' + n, d[n + '_v'], d[n + '_f'], mat); u = d[n + '_u']; pv.attr(o, 'uvm', u); pv.attr(o, 'trimd', np.ones(len(u)) if td is None else td); pv.attr(o, 'amt', np.full(len(u), amt)); o.matrix_world = Matrix(X); return o
    m = mats.fabric('tcoat', (.014, .020, .040), 'sparse', .30, .55, trim=.030, trimtile=.07, rough=.80, var=.45); o = ob('coat', m, d['front']); pv.attr(o, 'vn', d['vneck']); t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); g = G.__new__(G); g.m, g.t = m, t; src = b.inputs['Base Color'].links[0].from_socket; p = g.n('NewGeometry', 0); mud = g.noise(p, 6, 7, .68); a = g.math('MULTIPLY', g.ramp(mud, .50, .72), .55); src = g.mix(a, src, (.055, .035, .022)); src = g.mix(g.attr('vn', 'Fac'), src, (.40, .36, .30)); g.set(b.inputs['Base Color'], src)
    o = ob('boot', mats.warboot()); sh, ca = mats.legcoord(d['boot_v'], J); pv.attr(o, 'sh', sh.astype(np.float32)); pv.attr(o, 'ca', ca.astype(np.float32)); pv.attr(o, 'rp', d['boot_v'].astype(np.float32)); ob('belt', mats.fabric('tbelt', (.10, .014, .016), 'vine', .10, .7, trim=0.)); ob('hands', army.M('skin'))
    o = pv.mesh('Tcloak', d['cl_v'], d['cl_f'], mats.fabric('tcloak', (.050, .010, .012), 'sparse', .42, .30, trim=.035, trimtile=.09, rough=.85, sheen=.5, var=.4)); pv.attr(o, 'uvm', d['cl_u']); pv.attr(o, 'trimd', d['cl_t']); pv.attr(o, 'amt', np.ones(len(d['cl_u']))); o.matrix_world = Matrix(X); z = o.modifiers.new('s', 'SOLIDIFY'); z.thickness = .006; z = o.modifiers.new('u', 'SUBSURF'); z.levels = z.render_levels = 1
    # fur collar in real hair, bandage, blood
    r = np.random.default_rng(4); M = T(J('M')); n = 42000; a = r.uniform(-2.15, 2.15, n); q = r.uniform(0, 6.28, n); c = np.c_[-.030 - .128 * np.cos(a), .140 * np.sin(a), 2.225 - .055 * (np.abs(a) / 2.1) ** 2]; rad = np.c_[-np.cos(a), np.sin(a), 0 * a]; nn = rad * np.cos(q)[:, None] + np.array([0, 0, 1]) * np.sin(q)[:, None]; root = c + nn * [.030, .030, .032]; dr = norm(nn + np.c_[0 * a, 0 * a, -.6 + 0 * a] + r.normal(0, .25, (n, 3))); K = 5; k_ = np.linspace(0, 1, K); S = root[:, None] + dr[:, None] * (k_ * .030)[None, :, None]; S[..., 2] -= .012 * k_ ** 2; o = coat.curves('Tfur', n, K, coat.hair_mat('furh', .5, .6)); coat.cset(o, 'position', (S @ M[:3, :3].T + M[:3, 3]).reshape(-1, 3)); coat.cset(o, 'radius', np.tile(.00022 * np.clip(1.1 - k_ ** 2, .1, 1), n)); coat.cset(o, 'col', np.array([.045, .028, .018]) * r.lognormal(0, .5, n)[:, None], 'CURVE')
    g = tack.Geo(); H_, Kn = J('HR'), J('KR'); e = norm(Kn - H_); s_ = np.linspace(0, 1, 300); ax = norm(np.cross(e, [0, 1, .2])); by = np.cross(e, ax); an = s_ * 2 * np.pi * 6; rr = .160 + .003 * np.sin(an * 5); g.tube(H_ + (Kn - H_) * (.42 + .32 * s_)[:, None] + (np.cos(an) * rr)[:, None] * ax + (np.sin(an) * rr)[:, None] * by, .017, 8); o, _ = g.obj('band', None); w = G('bandm'); p = w.n('NewGeometry', 0); w.bsdf(Base_Color=w.mix(w.ramp(w.noise(p, 9, 5), .46, .60), (.34, .30, .24), (.10, .006, .005)), Roughness=.85, Normal=w.bump(w.noise(p, 200, 3), .5, .002)); o.data.materials.append(w.m) if not len(o.data.materials) else o.data.materials.__setitem__(0, w.m); o.matrix_world = Matrix(X)
    if blade:                                                     # sabre snapped at two fifths of its length
        g = tack.Geo(); t = np.linspace(0, .40, 26); x = .02 + .17 * t ** 2.1; z = .06 + .84 * t; w_ = .019 * (1 - .15 * t); z1 = z + (t > .39) * .028; V = np.stack([np.c_[x - w_, 0 * t, z1], np.c_[x, .0032 + 0 * t, z], np.c_[x + w_, 0 * t, z - (t > .39) * .02], np.c_[x, -.0032 + 0 * t, z]], 1); g.add(V, tack.grid_faces(26, 4, False, True)); g.f.append(np.array([[0, 1, 2, 3]]) + g.n - 4); o, _ = g.obj('stub', mats.metal('tsteel', (.55, .55, .54), .22, 40., .4)); h = tack.Geo(); h.tube([(-.075, 0, .055), (0, 0, .05), (.09, 0, .058)], [.009, .008, .009], 10); h.ball((-.078, 0, .055), .012); h.ball((.093, 0, .058), .012); h.tube([(0, 0, .05), (.002, 0, -.05), (-.022, 0, -.085)], [.0125, .014, .013], 10); h.ball((-.024, 0, -.09), .017); o2, _ = h.obj('hilt', mats.metal('tgold', (.62, .38, .12), .30, 60., .5)); F = J('fr'); Q = T(army.at(F[:3, :3] @ A(.078, -.030, 0) + F[:3, 3], F[:3, 2], F[:3, 0])); o.matrix_world = o2.matrix_world = Matrix(Q)
    # head with the full groom
    N = dress.Rider.__new__(dress.Rider); N.parts = []; old = set(bpy.data.objects); N._head(r, hands=False); [bpy.data.objects.remove(o) for o, _, _ in N.parts]; Z = T(J('hd')) @ np.linalg.inv(R.HF); f = lambda q: q @ Z[:3, :3].T + Z[:3, 3]; import face
    N.head.data.vertices.foreach_set('co', f(N.lids(N.hw, blink)).astype(np.float32).ravel())
    for o, q in N.hair: o.data.attributes['position'].data.foreach_set('vector', f(N.lids(q, blink) if o.name.startswith('lash') else q).astype(np.float32).ravel())
    for e, c in zip(N.eyes, face.eyes()): Y = norm(np.array([1, gaze[0], gaze[1]])); Xx = norm(np.cross(Y, [0, 0, 1])); Q = np.eye(4); Q[:3, 0] = Xx; Q[:3, 1] = Y; Q[:3, 2] = np.cross(Xx, Y); Q[:3, 3] = R.HF[:3, :3] @ c + R.HF[:3, 3]; e.matrix_world = Matrix(Z @ Q)
    LAST.update(N=N, k=k, X=X); return T(J('hd'))
LAST = {}
