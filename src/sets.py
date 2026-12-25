"""Locations of the film: night steppe, ruined madrasa (outside / inside), the ant's wall. All generated."""
import bpy, numpy as np, preview as pv, coat, sky, tack, rider as R, env
from nodes import G
from sdf import norm
from rig import ss, rot
from mathutils import Matrix, Vector
A = lambda *a: np.array(a, float)
def link(o): bpy.context.scene.collection.objects.link(o); return o
def lamp(kind, loc, to, e, col, size=1., spot=None):
    l = bpy.data.lights.new('L', kind); l.energy = e; l.color = col
    if kind == 'SUN': l.angle = size
    elif kind == 'AREA': l.size = size
    else: l.shadow_soft_size = size
    if spot: l.spot_size, l.spot_blend = spot, .7
    o = bpy.data.objects.new('L', l); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return link(o)
COLD = (.48, .66, 1.); FIRE = (1., .50, .19)
def night(az, amb=.018, sky_=.055, glow=0., gcol=(1.2, .26, .04), back=True, tint=(.30, .48, 1.)):
    """dark clouded sky; az = direction the camera looks at (rad); glow = fire on the horizon"""
    w = bpy.data.worlds.new('n'); s = bpy.context.scene; s.world = w; w.use_nodes = True; t = w.node_tree; bg = t.nodes['Background']; e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(f'{sky.C}/sky.hdr'); m = t.nodes.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1, -1, 1); c = t.nodes.new('ShaderNodeTexCoord'); h = t.nodes.new('ShaderNodeMix'); h.data_type = 'RGBA'; h.blend_type = 'MULTIPLY'; h.inputs[0].default_value = 1; h.inputs[7].default_value = (*tint, 1); L = t.links.new; L(c.outputs['Generated'], m.inputs[0]); L(m.outputs[0], e.inputs[0]); L(e.outputs[0], h.inputs[6]); L(h.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = amb
    if back:
        a0, a1, e0, e1 = sky.BD; a = np.linspace(a0, a1, 90); el = np.linspace(e0, e1, 60); Q, E = np.meshgrid(a, el, indexing='ij'); P = np.stack([np.cos(E) * np.cos(Q), np.cos(E) * np.sin(Q), np.sin(E)], -1) * 5000.; g = G('back'); x = g.t.nodes.new('ShaderNodeTexImage'); x.image = bpy.data.images.load(f'{sky.C}/back.hdr'); x.extension = 'EXTEND'; uv = g.attr('uvw', 'Vector'); g.set(x.inputs[0], uv); v = g.n('SeparateXYZ', 1, None, Vector=uv); u = g.n('SeparateXYZ', 0, None, Vector=uv); y = g.mix(1., g.n('Gamma', 0, None, Color=x.outputs[0], Gamma=2.4), (tint[0], tint[1], tint[2] * .85), 'MULTIPLY'); y = g.mix(g.math('MULTIPLY', g.ramp(v, .22, .0), g.math('MULTIPLY', g.ramp(g.math('ABSOLUTE', g.math('SUBTRACT', u, .5)), .42, .05), glow)), y, gcol, 'ADD'); g.surf(g.n('Emission', 0, None, Color=y, Strength=sky_))
        o = pv.mesh('back', P.reshape(-1, 3), tack.grid_faces(90, 60), g.m); pv.attr(o, 'uvw', np.stack([(Q - a0) / (a1 - a0), (E - e0) / (e1 - e0), 0 * Q], -1).reshape(-1, 3)); o.visible_diffuse = o.visible_glossy = o.visible_shadow = o.visible_transmission = o.visible_volume_scatter = False; g.m.cycles.emission_sampling = 'NONE'; o.rotation_euler[2] = az - (a0 + a1) / 2
def fog(c, size, dens, aniso=.4, col=(.8, .86, 1.)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c); o = bpy.context.object; o.scale = size; g = G('fog'); v = g.t.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value = dens; v.inputs['Color'].default_value = (*col, 1); v.inputs['Anisotropy'].default_value = aniso; g.t.links.new(v.outputs[0], g.out.inputs['Volume']); o.data.materials.append(g.m); return o
def look(exp=.55):
    env.look(); s = bpy.context.scene; s.view_settings.exposure = exp; s.cycles.use_light_tree = True; s.cycles.volume_bounces = 0; s.cycles.transparent_max_bounces = 12
WIDE = [12.9, 420]                     # half-size and resolution of the finely modelled ground
AIR = [(.030, .045, .078), .10]
def air(g, b, D):
    d = g.n('CameraData', 2); f = g.math('SUBTRACT', 1., g.math('EXPONENT', g.math('DIVIDE', d, -D))); return g.surf(g.n('MixShader', 0, None, i0=f, i1=b, i2=g.n('Emission', 0, None, Color=AIR[0], Strength=AIR[1])))
def clock(g):
    n = g.t.nodes.get('clock')
    if n is None: n = g.t.nodes.new('ShaderNodeValue'); n.name = 'clock'
    return n.outputs[0]
RAIN = [1.]
def rings(g, p):
    """circles spreading from raindrops, plus wind shiver on standing water"""
    t = clock(g); h = g.math('MULTIPLY', g.n('TexNoise', 0, dict(noise_dimensions='4D'), Vector=p, W=g.math('MULTIPLY', t, 1.6), Scale=9., Detail=2.), .10)
    for sc, sp, o in ((5.5, 1.7, 0.), (8., 2.3, 3.7)):
        v = g.n('TexVoronoi', None, None, Vector=g.n('VectorMath', 0, dict(operation='ADD'), i0=p, i1=(o, o * 2, 0)), Scale=sc, Randomness=.8); d, r = v.outputs[0], g.n('SeparateXYZ', 0, None, Vector=v.outputs[1]); f = g.math('FRACT', g.math('ADD', g.math('MULTIPLY', t, sp), g.math('MULTIPLY', r, 7.3))); q = g.math('DIVIDE', g.math('SUBTRACT', d, g.math('MULTIPLY', f, .55)), .045); h = g.math('ADD', h, g.math('MULTIPLY', g.math('MULTIPLY', g.math('SINE', g.math('MULTIPLY', q, 2.)), g.math('EXPONENT', g.math('MULTIPLY', g.math('MULTIPLY', q, q), -.5))), g.math('MULTIPLY', g.math('SUBTRACT', 1., f), .16 * RAIN[0])))
    return h
# ---- ground
def height(x, y, hills=1., path=None):
    p = np.stack([x, y, 0 * x], -1).reshape(-1, 3); r = np.hypot(x, y); f = lambda s, o: coat.fbm(p + .37, s, o).reshape(np.shape(x)); z = .16 * f(.11, 3) + .040 * f(.9, 3) + .010 * f(5., 2); z = z + hills * (ss((r - 28) / 120) * (7 * f(.012, 4) + 3.0) + ss((r - 260) / 700) * (110 * np.abs(f(.0022, 5)) + 14))
    if path is not None: d = np.abs(y - path * np.sin(x * .10)); w = ss((2.6 - d) / 1.4); z = z * (1 - .55 * w * (r < 70)) - .09 * w + .055 * w * R.sn(p * [2.1, 2.9, 1]).reshape(np.shape(x)) + .030 * w * R.sn(p * [6.5, 7.5, 1]).reshape(np.shape(x))
    return z
def land(hills=1., path=None, wet=.6, flat=None):
    w0, n0 = WIDE; q = np.concatenate([-np.geomspace(1800, w0 + .1, 110), np.linspace(-w0, w0, n0), np.geomspace(w0 + .1, 1800, 110)]); X, Y = np.meshgrid(q, q, indexing='ij'); Z = height(X, Y, hills, path)
    if flat: Z = Z * ss((np.hypot(X, Y) - flat) / 5)
    P = np.stack([X, Y, Z], -1); g = G('mud'); p = g.n('NewGeometry', 0); n = g.noise(p, 1.7, 9, .64); n2 = g.noise(p, 11, 8, .68); n3 = g.noise(p, .06, 5); tr = g.attr('path', 'Fac'); c = g.mix(n, (.030, .019, .011), (.105, .066, .038)); c = g.mix(g.ramp(n3, .4, .62), c, (.052, .047, .022)); c = g.mix(tr, c, g.mix(n2, (.016, .011, .008), (.060, .038, .023))); pud = g.math('MULTIPLY', g.ramp(g.math('ADD', n, g.math('MULTIPLY', tr, .16)), .60, .66), wet); c = g.mix(pud, c, (.012, .010, .009)); h = g.math('MULTIPLY', g.math('ADD', g.math('MULTIPLY', n2, .8), g.math('MULTIPLY', g.noise(p, 60, 4), .25)), g.math('SUBTRACT', 1., pud)); h = g.math('ADD', h, g.math('MULTIPLY', rings(g, p), pud)); b = g.bsdf(False, Base_Color=c, Roughness=g.mix(pud, (.78, .78, .78), (.05, .05, .05)), Normal=g.bump(h, .8, .035), Specular_IOR_Level=.5)
    o = pv.mesh('land', P.reshape(-1, 3), tack.grid_faces(len(q), len(q))[:, ::-1], air(g, b, 420.)); pv.attr(o, 'path', (ss((2.4 - np.abs(Y - path * np.sin(X * .10))) / 1.2) * (np.hypot(X, Y) < 80)).ravel() if path is not None else np.zeros(X.size)); return lambda x, y: height(np.asarray(x, float), np.asarray(y, float), hills, path) * (ss((np.hypot(x, y) - flat) / 5) if flat else 1)
def tufts(H, spots, seed=1, hgt=.42, col=((.050, .034, .014), (.115, .078, .032))):
    """dry steppe grass; spots = (n, 2) positions"""
    r = np.random.default_rng(seed); hm = coat.hair_mat(f'grass{seed}', .5, .6); T = []
    for q in range(5): n = 420; K = 6; root = np.c_[r.normal(0, .12, (n, 2)), np.full(n, -.03)]; L = r.lognormal(np.log(hgt), .35, n); k = np.linspace(0, 1, K); a = r.uniform(0, 6.28, n); ln = np.abs(r.normal(.25, .2, n)); d = np.c_[np.cos(a) * ln - .30, np.sin(a) * ln, np.ones(n)]; P = root[:, None] + d[:, None] * (L[:, None] * k)[..., None]; P[..., 0] -= .28 * L[:, None] * k ** 3; P[..., 2] -= .28 * L[:, None] * k ** 3; o = coat.curves(f'tf{seed}{q}', n, K, hm); coat.cset(o, 'position', P.reshape(-1, 3)); coat.cset(o, 'radius', np.tile(np.array([1, .95, .85, .7, .5, .15]) * .0014, n)); u = r.random(n)[:, None]; coat.cset(o, 'col', (np.array(col[0]) * (1 - u) + np.array(col[1]) * u) * r.lognormal(0, .25, n)[:, None], 'CURVE'); T.append(o.data); bpy.data.objects.remove(o)
    z = H(spots[:, 0], spots[:, 1])
    for (x, y), h in zip(spots, z): o = link(bpy.data.objects.new('g', T[r.integers(5)])); s = r.uniform(.6, 1.35); o.location = (x, y, h); o.rotation_euler = (0, 0, r.normal(0, .5)); o.scale = (s, s, s * r.uniform(.7, 1.2))
def field(H, c, rad, n, seed=1, path=None, clear=None, **k):
    r = np.random.default_rng(seed); a = r.uniform(0, 6.28, n); d = rad * r.random(n) ** .62; P = np.c_[c[0] + d * np.cos(a), c[1] + d * np.sin(a)]; keep = np.ones(n, bool)
    if path is not None: keep &= np.abs(P[:, 1] - path * np.sin(P[:, 0] * .1)) > 2.0 + r.random(n)
    if clear is not None: keep &= ~clear(P)
    tufts(H, P[keep], seed, **k)
_cube = {}
def cube(m):
    if m not in _cube:
        L = np.linspace(-1, 1, m); P, Q = np.meshgrid(L, L, indexing='ij'); q, f, off = [], [], 0
        for d in range(3):
            for s in (-1, 1): p = np.empty((m * m, 3)); p[:, d] = s; p[:, (d + 1) % 3] = P.ravel(); p[:, (d + 2) % 3] = Q.ravel(); g = tack.grid_faces(m, m); q.append(p); f.append((g if s > 0 else g[:, ::-1]) + off); off += m * m
        _cube[m] = np.concatenate(q), np.concatenate(f)
    return _cube[m]
def stone_mat(name='stone', wet=.35):
    g = G(name); p = g.n('NewGeometry', 0); n = g.noise(p, 1.6, 9, .66); n2 = g.noise(p, 19, 7, .7); nz = g.n('SeparateXYZ', 2, None, Vector=g.n('NewGeometry', 1)); c = g.mix(g.ramp(n, .3, .7), (.045, .040, .036), (.16, .14, .12)); c = g.mix(g.math('MULTIPLY', g.ramp(nz, .5, .9), g.ramp(n2, .42, .6)), c, (.045, .055, .020)); g.bsdf(Base_Color=c, Roughness=.62 - wet * .5, Normal=g.bump(g.math('ADD', n2, g.math('MULTIPLY', g.noise(p, 90, 4), .3)), .9, .03)); return g.m
def rocks(H, spots, smin=.15, smax=1.1, seed=3, mat=None):
    r = np.random.default_rng(seed); cv, cf = cube(26); u = cv / (np.abs(cv) ** 3.4).sum(1, keepdims=True) ** (1 / 3.4); D = []; mat = mat or stone_mat()
    for q in range(7): o_ = r.random(3) * 30; v = u * [1.2, .9, .68]; n = 1 + .22 * R.sn(u * 1.1 + o_) + .10 * R.sn(u * 2.6 + o_) + .05 * R.sn(u * 6 + o_); cut = np.min([np.maximum(0, (v @ norm(r.normal(size=3))) - .55) * -0.8 for _ in range(6)], 0); v = v * n[:, None] * (1 + cut)[:, None]; o = pv.mesh('rk', v, cf, mat); D.append(o.data); bpy.data.objects.remove(o)
    for x, y in spots: o = link(bpy.data.objects.new('rock', D[r.integers(7)])); s = smin * (smax / smin) ** (r.random() ** 1.8); o.location = (x, y, float(H(x, y)) + s * .15); o.rotation_euler = tuple(r.uniform(-.4, .4, 2)) + (r.uniform(0, 6.28),); o.scale = (s,) * 3
def tree(x, y, z, seed=1, H=6.):
    """storm-stripped tree: recursive limbs with taper, crook and twigs"""
    r = np.random.default_rng(seed); g = tack.Geo()
    def grow(p, d, L, rad, lev):
        n = 14 if lev < 2 else 8; P = [p]; e = norm(d)
        for i in range(n): e = norm(e + r.normal(0, .13 + .05 * lev, 3) + [-.030, 0, .035]); P.append(P[-1] + e * L / n)
        P = np.array(P); g.tube(P, rad * (1 - .55 * np.linspace(0, 1, n + 1)) * (1 + .08 * np.sin(np.arange(n + 1) * 2.1)), 12 if lev < 2 else 6)
        if lev < 5:
            for q in range((4, 4, 4, 3, 2)[lev]): i = int(r.uniform(.35, 1) * n); a = norm(P[min(i + 1, n)] - P[i - 1]); s = norm(np.cross(a, r.normal(size=3))); grow(P[i], a * .62 + s * .80, L * r.uniform(.48, .74), rad * (1 - .55 * i / n) * .62, lev + 1)
    grow(A(x, y, z - .1), A(-.05, 0, 1), H * .42, H * .036, 0); m = G('bark'); p = m.n('NewGeometry', 0); n = m.noise(m.n('Mapping', 0, None, Vector=p, Scale=(16., 16., 3.)), 1., 7, .7); m.bsdf(Base_Color=m.mix(n, (.018, .013, .010), (.10, .078, .058)), Roughness=.75, Normal=m.bump(n, 1., .03)); return g.obj('tree', m.m)[0]
# ---- masonry: every brick is its own body
def brick_mat(wet=.3):
    g = G('brick'); p = g.n('NewGeometry', 0); k = g.attr('blk', 'Fac'); tl = g.attr('tile', 'Fac'); n = g.noise(p, 2.2, 8, .64); n2 = g.noise(p, 34, 7, .7); nz = g.n('SeparateXYZ', 2, None, Vector=g.n('NewGeometry', 1)); c = g.mix(k, (.120, .066, .038), (.30, .195, .115)); c = g.mix(g.math('MULTIPLY', g.ramp(n, .42, .68), .75), c, (.050, .036, .027)); c = g.mix(g.math('MULTIPLY', g.ramp(n2, .55, .7), .4), c, (.34, .27, .19)); c = g.mix(g.math('MULTIPLY', g.ramp(nz, .4, .9), g.ramp(n, .40, .56)), c, (.040, .052, .018))
    ch = g.ramp(g.math('ADD', n2, g.math('MULTIPLY', n, .5)), .92, .84); q = g.math('MULTIPLY', g.math('MINIMUM', tl, 1.), ch); tc = g.mix(g.ramp(tl, .9, 1.6), (.012, .16, .20), (.010, .025, .14)); c = g.mix(q, c, tc)
    g.bsdf(Base_Color=c, Roughness=g.mix(q, (.80 - wet * .55,) * 3, (.12,) * 3), Normal=g.bump(g.math('ADD', n2, g.math('MULTIPLY', g.noise(p, 130, 4), .4)), g.math('SUBTRACT', .85, g.math('MULTIPLY', q, .6)), .012), Coat_Weight=g.math('MULTIPLY', q, .8), Coat_Roughness=.05); return g.m
class Masonry:
    def __init__(s, seed=1, m=5):
        s.r = np.random.default_rng(seed); cv, cf = cube(m); s.f = cf; s.var = []; s.V, s.F, s.K, s.T, s.n = [], [], [], [], 0; u = cv / (np.abs(cv) ** 9).sum(1, keepdims=True) ** (1 / 9)
        for _ in range(40): o = s.r.random(3) * 40; s.var.append(u * (1 + .05 * R.sn(cv * 1.3 + o) + .035 * R.sn(cv * 3.1 + o))[:, None])
    def add(s, c, half, Q=None, tile=None):
        """c (n,3) centres, half (3,) or (n,3), Q (n,3,3) orientation"""
        c = np.atleast_2d(c); n = len(c); half = np.broadcast_to(half, (n, 3)); U = np.stack(s.var)[s.r.integers(0, 40, n)] * half[:, None]; Q = np.broadcast_to(np.eye(3), (n, 3, 3)) if Q is None else Q; s.V.append((np.einsum('nkj,nij->nki', U, Q) + c[:, None]).reshape(-1, 3)); m = U.shape[1]; s.F.append((s.f[None] + (np.arange(n) * m)[:, None, None]).reshape(-1, 4) + s.n); s.n += n * m; s.K.append(np.repeat(s.r.random(n), m)); s.T.append(np.repeat(np.zeros(n) if tile is None else tile, m))
    def wall(s, p, ax, L, H, keep, th=.55, bl=.29, bh=.082, jit=.006, tile=None, inner=True):
        """running-bond wall from p along ax; keep(x, z) -> bool mask; two leaves so broken edges look thick"""
        ax = norm(ax); up = A(0, 0, 1); nn = np.cross(ax, up); Q0 = np.stack([ax, nn, up], 1); d = .135; rows = int(H / bh)
        for lay, off in enumerate(np.arange(-th / 2 + d / 2, th / 2, d * 1.02) if inner else (-th / 2 + d / 2, th / 2 - d / 2)):
            i, j = np.meshgrid(np.arange(int(L / bl) + 1), np.arange(rows), indexing='ij'); x = (i + .5 * (j % 2)) * bl; z = (j + .5) * bh; x, z = x.ravel(), z.ravel(); e = s.r.normal(0, .035, len(x)); k = keep(x + e * .6, z + e) & (x < L); x, z = x[k], z[k]; n = len(x)
            if not n: continue
            c = p + ax * x[:, None] + up * z[:, None] + nn * off + s.r.normal(0, jit, (n, 3)); a = s.r.normal(0, .016, n); Q = np.einsum('nij,jk->nik', np.stack([np.stack([np.cos(a), -np.sin(a), 0 * a], 1), np.stack([np.sin(a), np.cos(a), 0 * a], 1), np.stack([0 * a, 0 * a, 1 + 0 * a], 1)], 1), Q0); s.add(c, (bl / 2 - .006, d / 2 - .003, bh / 2 - .006), Q, tile(x, z) if tile is not None and (lay == 0 or off == th / 2 - d / 2) else None)
        # mortar core
    def arch(s, c, ax, w, spring, rise, th=.60, bw=.30, k=0, tile=False):
        """pointed arch ring of voussoirs; c = floor centre"""
        ax = norm(ax); up = A(0, 0, 1); nn = np.cross(ax, up); t = np.linspace(0, 1, 60); X = w / 2 * (1 - t ** 1.75); Z = spring + rise * np.sin(np.pi / 2 * t) ** .92; l = np.r_[0, np.cumsum(np.hypot(np.diff(X), np.diff(Z)))]; q = np.arange(.05, l[-1], .098); x, z = np.interp(q, l, X), np.interp(q, l, Z); dx, dz = np.gradient(x), np.gradient(z); 
        for g in (1, -1):
            for i in range(len(q)): e = norm(ax * dx[i] * g + up * dz[i]); o = np.cross(nn, e) * -g; o = o if o @ (ax * g + up) > 0 else -o; [s.add(c + ax * x[i] * g + up * z[i] + o * bw * .5 + nn * off, (.044, bw / 2, .145), np.stack([e, o, nn], 1)[None], np.array([1. if tile and i % 2 else (2. if tile else 0.)])) for off in np.arange(-th / 2 + .15, th / 2, .30)]
    def rubble(s, H, c, rad, n, half=(.14, .067, .036)):
        a = s.r.uniform(0, 6.28, n); d = rad * s.r.random(n) ** .8; x, y = c[0] + d * np.cos(a), c[1] + d * np.sin(a); z = H(x, y) + np.maximum(0, min(.5, .0034 * n / rad ** 2) * (1 - d / rad)) * s.r.random(n) + .02; q = norm(s.r.normal(0, 1, (n, 4)) * [1.6, .35, .35, 1.2]); w, X, Y, Z = q.T; Q = np.stack([np.stack([1 - 2 * (Y * Y + Z * Z), 2 * (X * Y - Z * w), 2 * (X * Z + Y * w)], 1), np.stack([2 * (X * Y + Z * w), 1 - 2 * (X * X + Z * Z), 2 * (Y * Z - X * w)], 1), np.stack([2 * (X * Z - Y * w), 2 * (Y * Z + X * w), 1 - 2 * (X * X + Y * Y)], 1)], 1); s.add(np.c_[x, y, z], np.array(half) * s.r.uniform(.45, 1.05, (n, 1)), Q, (s.r.random(n) < .10) * 1.)
    def done(s, mat): o = pv.mesh('masonry', np.concatenate(s.V), np.concatenate(s.F), mat); pv.attr(o, 'blk', np.concatenate(s.K)); pv.attr(o, 'tile', np.concatenate(s.T)); return o
def broken(seed, base, amp, lx=1.):
    """jagged broken skyline"""
    return lambda x: base(x) + amp * (R.sn(np.c_[x * .55 * lx, 0 * x + seed, 0 * x]) + .5 * R.sn(np.c_[x * 1.7 * lx, 0 * x + seed + 9, 0 * x]))
def inarch(x, z, c, w, spring, rise): u = np.abs(x - c) / (w / 2); return (u < 1) & (z < np.where(z < spring, 9, spring) + 0) & (z < spring) | (u < 1) & (z >= spring) & (z < spring + rise * np.sin(np.pi / 2 * np.clip(1 - u, 0, 1) ** (1 / 1.75)) ** .92)
def ruin(H=lambda x, y: 0 * np.asarray(x, float), c=(0, 0), yaw=0., seed=5):
    """broken portal with wings, drum and minaret stump, facing +Y before the yaw"""
    M = Masonry(seed, 3); mat = brick_mat(.45); W, sp, rs = 4.2, 3.6, 2.6; top = broken(3, lambda x: np.interp(x, [0, 2, 4.0, 8, 10.5, 12], [8.6, 9.6, 9.3, 8.6, 6.4, 5.0]), .75)
    band = lambda x, z: ((np.abs(np.abs(x - 6) - 2.75) < .22) | (np.abs(z - 7.1) < .28)) * (1 + (np.floor(x / .29 + z / .082) % 3 == 0)); M.wall(A(-6, 0, -.3), (1, 0, 0), 12, 11, lambda x, z: (z < top(x)) & ~inarch(x, z - .3, 6, W + .55, sp, rs + .3), th=.95, tile=band, inner=False); M.arch(A(0, 0, 0), (1, 0, 0), W, sp, rs, th=1.0, tile=True)
    for g, sd in ((1, 11), (-1, 23)):
        tp = broken(sd, lambda x: np.interp(x, [0, 3, 7, 11], [5.2, 4.1, 2.6, .5]), .8); M.wall(A(6 * g, -.4, -.3), (g, -.12, 0), 11, 7, lambda x, z, tp=tp: (z < tp(x)) & ~inarch(x, z - .3, 3.4, 1.7, 1.7, 1.1) & ~inarch(x, z - .3, 7.2, 1.7, 1.3, 1.1), th=.62, inner=False)
        M.wall(A(5.6 * g, -.4, -.3), (0, -1, 0), 9, 7, lambda x, z, tp=tp: z < tp(x * 1.1 + 1), th=.6, inner=False)
    for q in range(74):                                                # drum and half-fallen dome behind the portal
        z = 4.8 + q * .085; R0 = 3.3 if q < 26 else 3.3 * np.sqrt(max(0, 1 - ((q - 26) / 58) ** 2.1)); n = int(2 * np.pi * R0 / .30); a = (np.arange(n) + .5 * (q % 2)) * 2 * np.pi / max(n, 1); k = z < 7.6 + 3.2 * np.sin(a + .6) + .6 * R.sn(np.c_[a * 3, 0 * a, 0 * a]) if n else a; a = a[k]; 
        if len(a): Q = np.stack([np.stack([-np.sin(a), np.cos(a), 0 * a], 1), np.stack([np.cos(a), np.sin(a), 0 * a], 1), np.stack([0 * a, 0 * a, 1 + 0 * a], 1)], 2); M.add(np.c_[R0 * np.cos(a), -5.4 + R0 * np.sin(a), np.full(len(a), z)], (.142, .10, .037), Q, np.full(len(a), 1. if q > 26 and q % 3 else 0.))
    for q in range(150):                                               # leaning minaret stump
        z = q * .085; R0 = 1.0 - .0016 * q; n = int(2 * np.pi * R0 / .29); a = (np.arange(n) + .5 * (q % 2)) * 2 * np.pi / n; k = z < 10.6 + 1.6 * np.sin(a * 1 + 2) + .5 * R.sn(np.c_[a * 2, 0 * a, 0 * a]); a = a[k]
        if len(a): Q = np.stack([np.stack([-np.sin(a), np.cos(a), 0 * a], 1), np.stack([np.cos(a), np.sin(a), 0 * a], 1), np.stack([0 * a, 0 * a, 1 + 0 * a], 1)], 2); M.add(np.c_[-9.6 + R0 * np.cos(a) - z * .035, 1.0 + R0 * np.sin(a), np.full(len(a), z)], (.138, .09, .037), Q, (((np.floor(a * 6 / 6.283 + q / 9) % 2) * (q % 40 < 30))))
    G0 = lambda x, y: 0 * np.asarray(x, float); M.rubble(G0, (3.6, 1.8), 2.4, 420); M.rubble(G0, (-4.4, 1.6), 2.6, 460); M.rubble(G0, (0, -3), 3.4, 420); M.rubble(G0, (9, 1.4), 2.8, 260); o = M.done(mat); o.matrix_world = Matrix.Translation((*c, 0)) @ Matrix.Rotation(yaw, 4, 'Z'); return o
def interior(seed=8):
    """inside: Timur's wall at x=-.36 (faces +X), doorway at +X side, window left, floor z=0"""
    M = Masonry(seed, 5); mat = brick_mat(.30); tp = broken(5, lambda x: np.interp(x, [0, 3, 5, 9, 12], [5.2, 4.6, 4.8, 3.9, 5.0]), .5)
    M.wall(A(-.36 - .30, -5.2, 0), (0, 1, 0), 11.2, 6, lambda x, z: (z < tp(x)) & ~inarch(x, z - 1.15, 7.1, 1.6, 1.0, .9), th=.6, tile=lambda x, z: (np.abs(z - 2.62) < .20) * (1 + (np.floor(x / .29 + z / .082) % 3 == 0)) * (R.sn(np.c_[x * .8, z * .8, 0 * x]) > -.25)); M.arch(A(-.36 - .30, 1.9, 1.15), (0, 1, 0), 1.6, 1.0, .9, th=.6)
    t2 = broken(15, lambda x: np.interp(x, [0, 4, 8, 11], [5.0, 4.4, 5.2, 4.2]), .6); M.wall(A(-.6, -5.0, 0), (1, 0, 0), 10.5, 6, lambda x, z: (z < t2(x)) & ~inarch(x, z, 6.0, 1.9, 1.75, 1.15), th=.6); M.arch(A(-.6 + 6.0, -5.0, 0), (1, 0, 0), 1.9, 1.75, 1.15, th=.7, tile=True)
    t3 = broken(25, lambda x: np.interp(x, [0, 3, 6, 11], [4.8, 2.6, 2.2, 4.8]), .5); M.wall(A(9.0, -5.0, 0), (0, 1, 0), 11, 6, lambda x, z: (z < t3(x)) & ~inarch(x, z, 4.6, 2.2, 1.8, 1.3), th=.6, inner=False); M.arch(A(9.0, -.4, 0), (0, 1, 0), 2.2, 1.8, 1.3, th=.7, tile=True)
    M.rubble(lambda x, y: 0 * x, (1.0, -3.2), 1.5, 300); M.rubble(lambda x, y: 0 * x, (.4, 3.0), 1.2, 190); M.rubble(lambda x, y: 0 * x, (4.6, -3.7), 1.2, 130); M.rubble(lambda x, y: 0 * x, (2.8, .6), 3.6, 130); o = M.done(mat)
    q = np.linspace(-3, 12, 420); X, Y = np.meshgrid(q, q - 6, indexing='ij'); p = np.stack([X, Y, 0 * X], -1).reshape(-1, 3); Z = .016 * R.sn(p * 1.2) + .007 * R.sn(p * 5) + .003 * R.sn(p * 14); g = G('floor'); P = g.n('NewGeometry', 0); n = g.noise(P, 1.1, 9, .62); n2 = g.noise(P, 24, 8, .7); pud = g.ramp(n, .56, .60); c = g.mix(n2, (.030, .021, .014), (.115, .080, .054)); c = g.mix(pud, c, (.010, .009, .008)); h = g.math('MULTIPLY', n2, g.math('SUBTRACT', 1., pud)); g.bsdf(Base_Color=c, Roughness=g.mix(pud, (.75,) * 3, (.04,) * 3), Normal=g.bump(h, .8, .02)); pv.mesh('floor', np.c_[p[:, :2], Z], tack.grid_faces(420, 420)[:, ::-1], g.m); r = np.random.default_rng(2); S = np.r_[np.c_[r.normal(.0, .18, 40), r.uniform(-4.6, 5, 40)], np.c_[r.uniform(0, 8, 60), r.normal(-4.55, .15, 60)], np.c_[r.uniform(1.5, 8, 40), r.uniform(-4, 4, 40)]]; S = S[~((np.abs(S[:, 1]) < .75) & (S[:, 0] < 1.6))]; tufts(lambda x, y: 0 * x, S, 7, .16, ((.05, .05, .02), (.14, .115, .05))); return mat
def macro(n=1000):
    """the ant's world: weathered brick at 100:1, climbing direction +Z, surface near x=0 facing +X, a crack-and-ledge at the top z~9"""
    y = np.linspace(-11, 11, n); z = np.linspace(-9, 14, n); Y, Z = np.meshgrid(y, z, indexing='ij'); p = np.stack([0 * Y, Y, Z], -1).reshape(-1, 3); f = lambda s, o, k=0: coat.fbm(p + k, s, o).reshape(Y.shape); b = .55 * f(.16, 3) + .20 * f(.6, 3, 5) + .085 * f(2.2, 3, 9) + .035 * f(7, 3, 2) + .012 * f(23, 2, 4)
    for s, d, k in ((.55, .30, 3), (1.6, .10, 8)): q = R.sn(p * s + k).reshape(Y.shape); b -= d * np.exp(-(q / .07) ** 2)
    jr = np.minimum(np.abs(Z - 3.2 + .3 * R.sn(p * .5).reshape(Y.shape)), 9); b -= .75 * np.exp(-(jr / .55) ** 4) * (1 + .3 * f(1.5, 3)); X = b - np.where(Z > 9, (Z - 9) ** 2 * .9, 0) ; pit = np.clip(R.sn(p * 3.3 + 20).reshape(Y.shape) - .55, 0, 1); X -= pit * .45
    g = G('macro'); P = g.n('NewGeometry', 0); n1 = g.noise(P, .5, 8, .62); n2 = g.noise(P, 6, 8, .7); cr = g.n('TexVoronoi', 0, None, Vector=P, Scale=9.); c = g.mix(g.ramp(n1, .3, .7), (.085, .050, .034), (.27, .185, .125)); c = g.mix(g.math('MULTIPLY', g.ramp(n2, .50, .68), .6), c, (.45, .34, .23)); c = g.mix(g.math('MULTIPLY', g.ramp(g.noise(P, 14, 6, .7), .60, .68), .8), c, (.030, .020, .014)); g.bsdf(Base_Color=c, Roughness=g.mix(g.ramp(n1, .45, .65), (.62,) * 3, (.22,) * 3), Normal=g.bump(g.math('ADD', n2, g.math('MULTIPLY', cr, .35)), .9, .07), Subsurface_Weight=.05, Subsurface_Scale=.05)
    pv.mesh('macro', np.stack([X, Y, Z], -1).reshape(-1, 3), tack.grid_faces(n, n), g.m); r = np.random.default_rng(6); from scipy.interpolate import RegularGridInterpolator as I_; h = I_((y, z), X, bounds_error=False, fill_value=0.); cv, cf = cube(12); u = cv / (np.abs(cv) ** 2.6).sum(1, keepdims=True) ** (1 / 2.6); Vs, Fs, Ks, k = [], [], [], 0
    for _ in range(620): c_ = r.uniform([-10, -8], [10, 9.2]); s = .035 * (12 ** r.random()) ; v = u * r.uniform(.6, 1.1, 3) * s; v = v * (1 + .25 * R.sn(v / s * 1.3 + r.random(3) * 30))[:, None] + [h(c_)[0] + s * .3, *c_]; Vs.append(v); Fs.append(cf + k); Ks.append(np.full(len(v), r.random())); k += len(v)
    g = G('grit'); t = g.attr('k', 'Fac'); g.bsdf(Base_Color=g.mix(t, (.07, .04, .025), (.52, .42, .30)), Roughness=.45, Subsurface_Weight=.1, Subsurface_Scale=.05, Normal=g.bump(g.noise(g.n('NewGeometry', 0), 14, 5), .6, .04)); o = pv.mesh('grit', np.concatenate(Vs), np.concatenate(Fs), g.m); pv.attr(o, 'k', np.concatenate(Ks))
    g = G('drop'); g.bsdf(Base_Color=(1, 1, 1), Roughness=.0, IOR=1.33, Transmission_Weight=1.)
    for _ in range(75): c_ = r.uniform([-9, -7], [9, 8.5]); s = .06 * (7 ** r.random() ** 1.4); bpy.ops.mesh.primitive_uv_sphere_add(radius=s, location=(h(c_)[0] + s * .35, *c_), segments=32, ring_count=16); o = bpy.context.object; o.scale = (.62, 1, 1.12); o.data.materials.append(g.m); o.data.polygons.foreach_set('use_smooth', np.ones(len(o.data.polygons), bool))
    # moss: tufted green filaments in the damp joint
    m = 26000; q = np.c_[r.uniform(-10, 10, m), r.normal(3.2, .60, m) + .0]; dn = R.sn(np.c_[q * .7, 0 * q[:, 0]]) > -.05; q = q[dn]; m = len(q); K = 5; t = np.linspace(0, 1, K); L = r.uniform(.10, .42, m); d = norm(np.c_[np.ones(m), r.normal(0, .45, m), .55 + r.normal(0, .35, m)]); S = np.c_[h(q) - .02, q][:, None] + d[:, None] * (L[:, None] * t)[..., None]; o = coat.curves('moss', m, K, coat.hair_mat('mossm', .5, .5)); coat.cset(o, 'position', S.reshape(-1, 3)); coat.cset(o, 'radius', np.tile(.013 * np.clip(1.15 - t, .1, 1), m)); coat.cset(o, 'col', np.array([.040, .055, .016]) * r.lognormal(0, .35, m)[:, None], 'CURVE'); return h
def bolt(p0, p1, seed=1, rad=.6, e=260.):
    """forked lightning by midpoint displacement"""
    r = np.random.default_rng(seed); g = tack.Geo()
    def fork(a, b, d, rr, lev):
        P = np.array([a, b]); q = d
        for _ in range(7): M = (P[1:] + P[:-1]) / 2 + r.normal(0, q, (len(P) - 1, 3)) * [1, 1, .4]; Z = np.empty((len(P) * 2 - 1, 3)); Z[::2] = P; Z[1::2] = M; P = Z; q *= .57
        g.tube(P, rr * np.linspace(1, .35, len(P)), 6)
        if lev < 2:
            for _ in range(3 - lev): i = int(r.uniform(.2, .8) * len(P)); e_ = P[i] + (b - a) * r.uniform(.2, .45) + r.normal(0, d * 1.5, 3) * [1, 1, .3]; fork(P[i], e_, d * .45, rr * .40, lev + 1)
    a, b = A(*p0), A(*p1); fork(a, b, np.linalg.norm(b - a) * .065, rad, 0); m = G('bolt'); m.surf(m.n('Emission', 0, None, Color=(.72, .82, 1.), Strength=e)); m.m.cycles.emission_sampling = 'NONE'; o, _ = g.obj('bolt', m.m); o.visible_shadow = False; return o
