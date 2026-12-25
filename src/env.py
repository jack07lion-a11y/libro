"""World: cloud sky, sun, wheat steppe, stone plinth, distant domed city with aerial haze."""
import bpy, numpy as np, preview as pv, coat, sky, tack, rider as R
from nodes import G
from sdf import norm
from mathutils import Vector
GZ = -.62                                                        # steppe level; plinth top is z = 0
HAZE = (.80, .70, .54)
def world(strength=1.):
    w = bpy.data.worlds.new('sky'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; bg = t.nodes['Background']; e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(f'{sky.C}/sky.hdr'); m = t.nodes.new('ShaderNodeMapping'); c = t.nodes.new('ShaderNodeTexCoord'); m.inputs['Scale'].default_value = (1, -1, 1)
    # Blender's lat-long: u = atan2(y, -x)/2pi + .5 -> our columns run with azimuth from +X
    m.inputs['Rotation'].default_value = (0, 0, 0); m.inputs['Scale'].default_value = (1, -1, 1); t.links.new(c.outputs['Generated'], m.inputs[0]); t.links.new(m.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = strength
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = 5.6; l.angle = .012; l.color = (1, .83, .60); o = bpy.data.objects.new('sun', l); o.rotation_euler = Vector(-sky.SUN).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o); return e
def backdrop():
    a0, a1, e0, e1 = sky.BD; a = np.linspace(a0, a1, 90); e = np.linspace(e0, e1, 60); A, E = np.meshgrid(a, e, indexing='ij'); D = 5000.; P = np.stack([np.cos(E) * np.cos(A), np.cos(E) * np.sin(A), np.sin(E)], -1) * D; g = G('back'); x = g.t.nodes.new('ShaderNodeTexImage'); x.image = bpy.data.images.load(f'{sky.C}/back.hdr'); x.extension = 'EXTEND'; g.set(x.inputs[0], g.attr('uvw', 'Vector')); m = g.surf(g.n('Emission', 0, None, Color=x.outputs[0], Strength=1.))
    o = pv.mesh('back', P.reshape(-1, 3), tack.grid_faces(90, 60), m); pv.attr(o, 'uvw', np.stack([(A - a0) / (a1 - a0), (E - e0) / (e1 - e0), 0 * A], -1).reshape(-1, 3)); o.visible_diffuse = o.visible_glossy = o.visible_shadow = o.visible_transmission = False; m.cycles.emission_sampling = 'NONE'
def haze(g, bsdf, D):
    d = g.n('CameraData', 2); f = g.math('SUBTRACT', 1., g.math('EXPONENT', g.math('DIVIDE', d, -D))); e = g.n('Emission', 0, None, Color=HAZE, Strength=.86); return g.surf(g.n('MixShader', 0, None, i0=f, i1=bsdf, i2=e))
def ground():
    x = np.concatenate([-np.geomspace(1500, 8, 60), np.linspace(-7.9, 7.9, 160), np.geomspace(8, 1500, 60)]); y = np.concatenate([-np.geomspace(3000, 8, 90), np.linspace(-7.9, 9, 170)]); X, Y = np.meshgrid(x, y, indexing='ij'); P = np.stack([X, Y, 0 * X], -1); r = np.hypot(X, Y)
    Z = GZ + .05 * coat.fbm(P.reshape(-1, 3) + .37, .45, 3).reshape(X.shape) * np.clip(1 - r / 60, 0, 1) + .012 * coat.fbm(P.reshape(-1, 3), 4, 2).reshape(X.shape) * (r < 14); P[..., 2] = Z
    g = G('earth'); p = g.n('NewGeometry', 0); n = g.noise(p, 3.2, 8, .62); n2 = g.noise(p, .035, 5); n3 = g.noise(g.n('Mapping', 0, None, Vector=p, Scale=(.02, .16, 1.)), 1., 5); near = g.mix(n, (.17, .105, .055), (.36, .245, .125)); far = g.mix(g.math('ADD', g.math('MULTIPLY', n2, .5), g.math('MULTIPLY', n3, .5)), (.34, .19, .050), (.56, .35, .115)); d = g.n('CameraData', 2); c = g.mix(g.ramp(d, 22, 42), near, far)
    b = g.bsdf(False, Base_Color=c, Roughness=.95, Normal=g.bump(g.noise(p, 14, 8, .7), .7, .03)); return pv.mesh('ground', P.reshape(-1, 3), tack.grid_faces(len(x), len(y))[:, ::-1], haze(g, b, 900.))
def wheat(seed=2, near=True):
    rng = np.random.default_rng(seed); hm = coat.hair_mat('straw', .42, .6); T = []
    for q in range(6):
        n = 900; K = 7; root = np.c_[rng.uniform(-.36, .36, (n, 2)), np.full(n, -.03)]; L = rng.normal(.46, .07, n) * (1 if q < 5 else .5); k = np.linspace(0, 1, K); a = rng.uniform(0, 6.28, n); lean = np.abs(rng.normal(.16, .12, n)); d = np.c_[np.cos(a) * lean - .16, np.sin(a) * lean, np.ones(n)]; P = root[:, None] + d[:, None] * (L[:, None] * k)[..., None]; P[..., 0] -= (.13 * L[:, None] * k ** 3); P[..., 2] -= (.16 * L[:, None] * k ** 4)
        o = coat.curves(f'tuft{q}', n, K, hm); rr = np.array([1, .95, .9, .85, 2.6, 3.0, .5]) * .0011; coat.cset(o, 'position', P.reshape(-1, 3)); coat.cset(o, 'radius', np.tile(rr, n)); u = rng.random(n)[:, None]; coat.cset(o, 'col', np.clip((np.array([.40, .20, .045]) * (1 - u) + np.array([.60, .36, .105]) * u) * rng.lognormal(0, .18, n)[:, None], 0, .95), 'CURVE'); o.hide_render = True; o.location = (0, 60, -50); T.append(o)
    c = bpy.data.collections.new('wheat'); bpy.context.scene.collection.children.link(c); k = 0
    y = 1.0
    while y > -46:
        st = .50 if y > -14 else .50 + (-14 - y) * .022; w = 5.5 + (6.8 - y) * .52
        for x in np.arange(-w, w, st):
            px, py = x + rng.uniform(-.25, .25) * st, y + rng.uniform(-.25, .25) * st; r = np.hypot(px / 2.55, py / 1.75)
            if r < 1.0 + .12 * rng.random() or py > -.4 + .8 * rng.random() and abs(px) < 3.2: continue
            o = bpy.data.objects.new('w', T[rng.integers(0, 5)].data); s = rng.uniform(.8, 1.15) * (1 if st < .51 else st / .5 * .82); s2 = s if s < 1.2 else 1.05; o.location = (px, py, GZ); o.rotation_euler = (0, 0, rng.normal(0, .5)); o.scale = (s, s, s2 * np.clip((r - .9) / .5, .45, 1)); c.objects.link(o); k += 1
        y -= st
    for _ in range(170):                                       # short dry grass around the plinth
        a = rng.uniform(0, 6.28); r = rng.uniform(1.0, 2.2); o = bpy.data.objects.new('g', T[5].data); s = rng.uniform(.35, .9); o.location = (2.15 * r * np.cos(a), 1.35 * r * np.sin(a), GZ); o.rotation_euler = (0, 0, rng.uniform(0, 6.28)); o.scale = (s, s, s * rng.uniform(.5, .9)); c.objects.link(o)
    return k
def sway(t):
    for i in range(6):
        o = bpy.data.objects[f'tuft{i}']; a = o.data.attributes['position']; n = len(a.data); P = SW.setdefault(i, None)
        if P is None: P = np.empty(n * 3, np.float32); a.data.foreach_get('vector', P); P = SW[i] = P.reshape(-1, 7, 3)
        k = np.linspace(0, 1, 7) ** 1.8; q = P.copy(); r = P[:, :1]; w = 2 * np.pi / 2.; f = np.sin(w * t - 5 * r[..., 0] + i * 1.05) * .035 + np.sin(2 * w * t + 9 * r[..., 1] + i) * .010; q[..., 0] += k * (f - .03); q[..., 2] -= k * np.abs(f) * .2; a.data.foreach_set('vector', q.ravel()); o.data.update_tag()
SW = {}
def rock_mat():
    g = G('rock'); p = g.n('NewGeometry', 0); nz = g.n('SeparateXYZ', 2, None, Vector=g.n('NewGeometry', 1)); idc = g.attr('blk', 'Fac'); n = g.noise(p, 2.6, 10, .65); n2 = g.noise(p, 22, 8, .7); st = g.noise(g.n('Mapping', 0, None, Vector=p, Scale=(2., 2., 26.)), 1., 6, .6); sp = g.noise(p, 160, 3)
    c = g.mix(g.ramp(n, .3, .72), (.115, .062, .034), (.33, .205, .115)); c = g.mix(g.math('MULTIPLY', g.ramp(st, .45, .7), .5), c, (.42, .28, .165)); c = g.mix(g.math('MULTIPLY', idc, .35), c, (.20, .12, .075)); c = g.mix(g.math('MULTIPLY', g.ramp(sp, .56, .72), .35), c, (.05, .03, .02)); c = g.mix(g.math('MULTIPLY', g.ramp(nz, .55, .95), g.ramp(n2, .32, .62, .2, .75)), c, (.50, .36, .215))
    h = g.math('ADD', g.math('MULTIPLY', n2, .7), g.math('ADD', g.math('MULTIPLY', st, .35), g.math('MULTIPLY', sp, .18))); cr = g.n('TexVoronoi', 0, dict(feature='DISTANCE_TO_EDGE'), Vector=g.n('VectorMath', 0, dict(operation='ADD'), i0=p, i1=g.n('VectorMath', 0, dict(operation='SCALE'), i0=g.noise(p, 5, 5, .6, 'Color'), Scale=.22)), Scale=3.4); h = g.math('ADD', h, g.math('MULTIPLY', g.ramp(cr, 0., .03), g.math('MULTIPLY', g.ramp(n, .45, .62), .30))); g.bsdf(Base_Color=c, Roughness=.9, Normal=g.bump(h, .85, .013)); return g.m
def plinth(ax=1.95, ay=1.0, seed=8):
    rng = np.random.default_rng(seed); V, F, B = [], [], []; n0 = 0
    def cube(m):
        L = np.linspace(-1, 1, m); f = []; q = []; off = 0; A, Bb = np.meshgrid(L, L, indexing='ij')
        for d in range(3):
            for s in (-1, 1): p = np.empty((m * m, 3)); p[:, d] = s; p[:, (d + 1) % 3] = A.ravel(); p[:, (d + 2) % 3] = Bb.ravel(); g = tack.grid_faces(m, m); q.append(p); f.append((g if s > 0 else g[:, ::-1]) + off); off += m * m
        return np.concatenate(q), np.concatenate(f)
    cv, cf = cube(44); r8 = (np.abs(cv) ** 7).sum(1) ** (1 / 7); cr = cv / r8[:, None]
    def block(a0, a1, r0, r1, z0, z1, seed, flat):
        nonlocal n0
        a = (a0 + a1) / 2 + cr[:, 0] * (a1 - a0) / 2; r = (r0 + r1) / 2 + cr[:, 1] * (r1 - r0) / 2; z = (z0 + z1) / 2 + cr[:, 2] * (z1 - z0) / 2; P = np.stack([ax * r * np.cos(a), ay * r * np.sin(a), z], 1); C0 = P.mean(0); q = P + seed * 1.37; d = .040 * R.sn(q * 2.6) + .022 * R.sn(q * 7) + .009 * R.sn(q * 19) + .004 * R.sn(q * 46); str_ = .013 * R.sn(np.c_[q[:, :2] * 1.5, q[:, 2] * 24]); side = 1 - np.clip((cr[:, 2] - .55) / .35, 0, 1) * flat
        n = norm((P - C0) * [1, 1, 2.]); P = P + n * ((d + str_) * (.12 + .88 * side))[:, None]
        if flat: P[:, 2] = np.minimum(P[:, 2], .004 * R.sn(P * 5)-.002)
        V.append(P); F.append(cf + n0); B.append(np.full(len(P), rng.random())); n0 += len(P)
    def ring(nb, r0, r1, z0, z1, flat, ph):
        w = rng.uniform(.75, 1.25, nb); e = ph + np.r_[0, np.cumsum(w)] / w.sum() * 2 * np.pi
        for i in range(nb): block(e[i] + .012, e[i + 1] - .012, r0, r1 + rng.uniform(-.05, .06), z0 + (0 if flat else rng.uniform(-.02, .02)), z1, rng.random() * 50, flat)
    ring(6, .06, .62, -.26, .004, 1, .2); ring(15, .60, 1.0, -.25, .004, 1, .5); ring(13, .55, 1.10, -.47, -.23, 0, .1); ring(12, .60, 1.17, -.72, -.45, 0, .9)
    for _ in range(46): a = rng.uniform(0, 6.28); r = rng.uniform(1.16, 1.7); s = rng.uniform(.02, .085); th = s / ax; block(a, a + th * 2, r, r + s * 1.7, GZ - .03, GZ + s * 1.1, rng.random() * 50, 0)
    o = pv.mesh('plinth', np.concatenate(V), np.concatenate(F), rock_mat()); pv.attr(o, 'blk', np.concatenate(B)); return o
def city(D=1.):
    sand, gold, dark = tack.Geo(), tack.Geo(), tack.Geo(); rng = np.random.default_rng(4)
    def box(c, s, geo=sand): x = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (0, 1)], float) * [s[0] / 2, s[1] / 2, s[2]] + c; geo.add(x, [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [1, 5, 7, 3], [0, 2, 6, 4]])
    def lathe(c, prof, geo, n=48): a = np.linspace(0, 2 * np.pi, n, endpoint=False); geo.add(np.stack([np.c_[c[0] + r * np.cos(a), c[1] + r * np.sin(a), np.full(n, c[2] + z)] for r, z in prof]), tack.grid_faces(len(prof), n, False, True))
    def dome(c, r, geo=gold, k=1.25): t = np.linspace(0, 1, 26); lathe(c, [(r * (1.05 + .06 * np.sin(np.pi * min(1, q * 3))) * np.sqrt(max(0, 1 - q ** 1.9)) * (1 - .10 * q) + .001, r * k * q) for q in t], geo); lathe([c[0], c[1], c[2] + r * k * .97], [(r * .05, 0), (r * .02, r * .15), (r * .055, r * .2), (r * .01, r * .28), (.001, r * .42)], geo, 12)
    def arch(c, w, h, geo=dark): t = np.linspace(0, 1, 16); x = np.r_[-w/2, -w/2 * (1 - t ** 1.6), (w/2 * (1 - t[::-1] ** 1.6)), w/2]; z = np.r_[0, h * .6 + h * .4 * t ** .8, (h * .6 + h * .4 * t[::-1] ** .8), 0]; P = np.c_[c[0] + x, np.full(len(x), c[1]), c[2] + z]; P = np.r_[P, [[c[0], c[1], c[2] + h * .3]]]; n = len(x); geo.add(P, [[n, i, i + 1, n] for i in range(n - 1)])
    def mosque(x, y, s):
        z = GZ; box((x, y, z), (22 * s, 18 * s, 15 * s)); box((x, y + 9.3 * s, z), (9.5 * s, 2 * s, 18.5 * s)); arch((x, y + 10.4 * s, z), 6 * s, 14 * s)
        for i in (-8, 8): arch((x + i * s, y + 9.1 * s, z + 1 * s), 3.2 * s, 6 * s); arch((x + i * s, y + 9.1 * s, z + 8.2 * s), 3.2 * s, 5 * s)
        lathe((x, y, z + 15 * s), [(7.6 * s, 0), (7.6 * s, 1 * s), (7 * s, 1.2 * s), (7 * s, 5.5 * s), (7.5 * s, 5.8 * s), (7.5 * s, 6.6 * s)], sand); dome((x, y, z + 21.5 * s), 7.2 * s)
        for a in np.linspace(0, 2 * np.pi, 14, endpoint=False): c = (x + 7.05 * s * np.cos(a), y + 7.05 * s * np.sin(a), z + 17 * s); arch((c[0], c[1] + .12, c[2]), 1.1 * s, 3 * s) if np.sin(a) > .2 else 0
        for i in (-12.5, 12.5): lathe((x + i * s, y + 7 * s, z), [(1.9 * s, 0), (1.5 * s, 19 * s), (2.1 * s, 19.6 * s), (2.1 * s, 20.6 * s), (1.2 * s, 20.7 * s), (1.2 * s, 23 * s)], sand, 20); dome((x + i * s, y + 7 * s, z + 23 * s), 1.6 * s)
    mosque(58, -235, .92); mosque(-34, -330, .72); mosque(12, -420, .8)
    for i in range(150):
        x = rng.normal(0, 1) * 95; y = rng.uniform(-430, -250); s = rng.uniform(5, 15); h = rng.uniform(4, 10); box((x, y, GZ), (s, s * .8, h))
        for q in range(rng.integers(1, 4)): arch((x + rng.uniform(-.35, .35) * s, y + s * .41, GZ + rng.uniform(0, h * .5)), 1.1, 2.1)
        if rng.random() < .22: dome((x, y, GZ + h), s * .33, gold if rng.random() < .5 else sand, 1.1)
    for x in range(-260, 260, 14): box((x, -245 + 12 * np.sin(x * .02), GZ), (14.2, 2, 5.2)); (lathe((x, -245 + 12 * np.sin(x * .02), GZ), [(2.6, 0), (2.3, 8), (2.7, 8.2), (2.7, 9.2), (.01, 9.3)], sand, 16) if x % 42 == 0 else 0)
    def m(name, c, rough, met=0.): g = G(name); p = g.n('NewGeometry', 0); n = g.noise(p, .35, 7, .65); col = g.mix(n, tuple(x * .72 for x in c), tuple(min(1, x * 1.2) for x in c)); return haze(g, g.bsdf(False, Base_Color=col, Roughness=rough, Metallic=met, Normal=g.bump(g.noise(p, 1.4, 5), .4, .2)), 1150.)
    for q, n, mt in ((sand, 'city', m('citysand', (.52, .37, .215), .92)), (gold, 'domes', m('citygold', (.80, .46, .10), .30, .85)), (dark, 'arches', m('citydark', (.06, .04, .03), 1.))): o, _ = q.obj(n, mt); o.location.y = -330; o.scale = (1.35, 1, .82); o.data.polygons.foreach_set('use_smooth', np.full(len(o.data.polygons), n == 'domes'))
    # low hills on the horizon
    x = np.linspace(-1400, 1400, 260); h = 9 + 22 * (coat.fbm(np.c_[x * .006, 0 * x, 0 * x], 1., 4) + .5).clip(0, 2); pv.mesh('hills', np.r_[np.c_[x, np.full(260, -1300), np.full(260, GZ - 2)], np.c_[x, np.full(260, -1380), h]], tack.grid_faces(2, 260)[:, ::-1], m('hill', (.36, .26, .16), 1.))
def build(grass=True): world(.8); backdrop(); ground(); plinth(); city(); return wheat() if grass else 0
def look():
    s = bpy.context.scene; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .25; s.cycles_curves.shape = 'RIBBONS'; c = s.cycles; c.max_bounces = 7; c.diffuse_bounces = 3; c.transparent_max_bounces = 8; c.sample_clamp_indirect = 6; c.use_light_tree = False
