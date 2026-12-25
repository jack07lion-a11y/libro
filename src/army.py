"""Equips and places the soldiers of extras.py in a Blender scene. Every man draws his own kit from a seeded generator."""
import bpy, numpy as np, os, rider as R, horse as H, rig, mats, tack, coat, preview as pv, face
from nodes import G
from mathutils import Matrix
from rig import ss, rot, about
from sdf import norm
C = R.C; A = lambda *a: np.array(a, float); ME = {}; MT = {}
def once(k, f):
    if k not in MT: MT[k] = f()
    return MT[k]
# ---- materials
def lamellar(name, col, lace, metal=1., w=.026, h=.046):
    g = G(name); uv = g.attr('uvm', 'Vector'); u, v, _ = g.n('SeparateXYZ', None, None, Vector=uv).outputs; q = g.math('DIVIDE', v, h); row = g.math('FLOOR', q); cv = g.math('FRACT', q); cu = g.math('SUBTRACT', g.math('FRACT', g.math('ADD', g.math('DIVIDE', u, w), g.math('MULTIPLY', row, .5))), .5); au = g.math('ABSOLUTE', cu)
    plate = g.math('MULTIPLY', g.ramp(au, .47, .40), g.ramp(cv, .02, .14)); dome = g.math('MULTIPLY', plate, g.math('SUBTRACT', 1., g.math('MULTIPLY', g.math('POWER', au, 2.), 2.2))); hole = g.math('MULTIPLY', g.ramp(au, .07, .13), g.ramp(g.math('ABSOLUTE', g.math('SUBTRACT', cv, .80)), .05, .10)); lc = g.math('SUBTRACT', 1., g.math('MAXIMUM', hole, g.ramp(cv, .9, .6, 0., 0.)))
    p = g.n('TexCoord', 3); n = g.noise(p, 7, 6, .65); n2 = g.noise(p, 60, 4); rust = g.math('MULTIPLY', g.ramp(n, .48, .70), g.ramp(n2, .35, .6)); c = g.mix(rust, col, (.10, .045, .022)); c = g.mix(plate, (.012, .010, .009), c); c = g.mix(lc, c, lace)
    g.bsdf(Base_Color=c, Metallic=g.math('MULTIPLY', g.math('MULTIPLY', plate, metal), g.math('SUBTRACT', 1., g.math('MAXIMUM', g.math('MULTIPLY', rust, .7), lc))), Roughness=g.math('ADD', .30, g.math('MULTIPLY', n, .28)), Normal=g.bump(g.math('ADD', g.math('ADD', dome, g.math('MULTIPLY', cv, -.55)), g.math('MULTIPLY', lc, .3)), 1., .006)); return g.m
def mail():
    g = G('mail'); uv = g.attr('uvm', 'Vector'); u, v, _ = g.n('SeparateXYZ', None, None, Vector=uv).outputs; a = g.math('SINE', g.math('MULTIPLY', u, 900.)); b = g.math('SINE', g.math('MULTIPLY', v, 900.)); h = g.math('ABSOLUTE', g.math('MULTIPLY', a, b)); n = g.noise(g.n('TexCoord', 3), 9, 5); g.bsdf(Base_Color=g.mix(g.ramp(h, .1, .5), (.012, .012, .013), g.mix(n, (.13, .125, .12), (.30, .29, .28))), Metallic=.9, Roughness=.36, Normal=g.bump(h, 1., .003)); return g.m
def horse_mat():
    g = G('xhorse'); oc = g.n('ObjectInfo', 1); p = g.attr('rest', 'Vector'); n = g.noise(p, 5, 5); c = g.mix(g.ramp(n, .3, .7), g.mix(.35, oc, (0, 0, 0)), oc); c = g.mix(g.attr('dk', 'Fac'), c, (.012, .008, .006)); c = g.mix(g.math('MULTIPLY', g.attr('wh', 'Fac'), g.n('ObjectInfo', 2)), c, (.55, .50, .44)); f = g.noise(g.n('Mapping', 0, None, Vector=p, Scale=(90., 500., 160.)), 1., 3); g.bsdf(Base_Color=c, Roughness=.50, Normal=g.bump(f, .35, .002), Coat_Weight=.14, Coat_Roughness=.35, Sheen_Weight=.2); return g.m
def flame_mat(st=7.):
    g = G('fire_m'); h = g.attr('uvm', 'Vector'); z, r, _ = g.n('SeparateXYZ', None, None, Vector=h).outputs; fw = g.n('LayerWeight', 1, None, Blend=.35); p = g.n('TexCoord', 3); n = g.noise(p, 11, 4, .6, dist=1.2); core = g.math('SUBTRACT', 1., fw); k = g.math('MULTIPLY', g.ramp(core, .25, .8), g.ramp(g.math('ADD', z, g.math('MULTIPLY', n, .5)), 1.25, .55)); c = g.mix(g.ramp(z, .05, .8), *(((1., .62, .20), (1., .17, .015)) if st > 3 else ((1., .50, .035), (1., .30, .0)))); e = g.n('Emission', 0, None, Color=c, Strength=g.math('MULTIPLY', g.math('MULTIPLY', k, g.mix(g.ramp(g.noise(g.n('Mapping', 0, None, Vector=p, Scale=(26., 26., 5.)), 1., 4, .6, dist=.6), .38, .62), (.12,) * 3, (1.,) * 3)), st)); e.node.name = 'fire'; t = g.n('BsdfTransparent', 0, None); g.surf(g.n('AddShader', 0, None, i0=t, i1=e)); g.m.cycles.emission_sampling = 'NONE'; return g.m
def skin_dark():
    g = G('xskin'); p = g.n('TexCoord', 3); b = g.attr('dk', 'Fac'); c = g.mix(g.noise(p, 40, 5), (.22, .10, .055), (.36, .17, .095)); c = g.mix(b, c, (.012, .009, .008)); g.bsdf(Base_Color=c, Roughness=.5, Subsurface_Weight=.12, Subsurface_Scale=.006, Subsurface_Radius=(1., .3, .14), Normal=g.bump(g.noise(p, 260, 4), .4, .0012)); return g.m
def fur(): g = G('furm'); p = g.n('TexCoord', 3); n = g.noise(p, 160, 5, .7); g.bsdf(Base_Color=g.mix(n, (.012, .008, .005), (.10, .06, .035)), Roughness=.9, Sheen_Weight=.6, Normal=g.bump(n, 1., .008)); return g.m
def wood(): g = G('xwood'); p = g.n('TexCoord', 3); n = g.noise(g.n('Mapping', 0, None, Vector=p, Scale=(40., 40., 3.)), 1., 5); g.bsdf(Base_Color=g.mix(n, (.05, .025, .012), (.17, .09, .045)), Roughness=.65, Normal=g.bump(n, .5, .002)); return g.m
COATS = [(.115, .022, .018), (.030, .040, .060), (.055, .045, .030), (.080, .052, .026), (.022, .040, .028), (.050, .020, .030), (.028, .026, .025), (.095, .070, .042), (.040, .018, .012), (.030, .050, .055)]
STEEL = [((.36, .35, .34), (.10, .012, .010), 1.), ((.20, .15, .10), (.03, .02, .015), .0), ((.42, .30, .15), (.08, .05, .02), 1.), ((.13, .13, .14), (.12, .02, .015), 1.), ((.12, .055, .03), (.35, .25, .12), 0.)]
HORSES = [(.17, .062, .026), (.050, .024, .014), (.022, .015, .012), (.27, .14, .060), (.33, .30, .27), (.105, .045, .022), (.20, .105, .05), (.12, .11, .10)]
def M(k, i=0):
    f = dict(coat=lambda: mats.fabric(f'xcoat{i}', COATS[i % 10], ('sparse', 'vine')[i % 2], .22 + .03 * (i % 3), .35 * (i % 3 == 0), trim=.0, weave=900., rough=.85, sheen=.25, var=.35), arm=lambda: lamellar(f'lam{i}', *STEEL[i % 5]), mail=mail, fur=fur, wood=wood, flame=flame_mat, blaze=lambda: flame_mat(.62), skin=skin_dark, horse=horse_mat,
        steel=lambda: mats.metal('xsteel', (.42, .41, .40), .34, 60., .5), brass=lambda: mats.metal('xbrass', (.52, .33, .12), .36, 60., .5), leather=lambda: mats.fabric('xleather', (.060, .028, .014), 'vine', .2, .0, trim=0., leather=True, rough=.55, sheen=.05), hairt=lambda: coat.hair_mat('xhair', .4, .5), banner=lambda: banner_mat(i), cloth=lambda: mats.fabric(f'xsad{i}', COATS[(i * 3 + 2) % 10], 'vine', .16, .8, trim=.02, rough=.85))[k]
    return once((k, i), f)
def banner_mat(i):
    g = G(f'banner{i}'); uv = g.attr('uvm', 'Vector'); x, y, _ = g.n('SeparateXYZ', None, None, Vector=uv).outputs; b = [(.09, .010, .010), (.012, .022, .045), (.02, .02, .02)][i % 3]; k = 0.
    for cx, cy in ((-.085, -.05), (.085, -.05), (0, .10)): d = g.math('SQRT', g.math('ADD', g.math('POWER', g.math('SUBTRACT', x, cx), 2.), g.math('POWER', g.math('SUBTRACT', y, cy), 2.))); k = g.math('MAXIMUM', k, g.math('MULTIPLY', g.ramp(d, .078, .074), g.ramp(d, .045, .049)))       # Timur's three rings
    n = g.noise(uv, 5, 6); c = g.mix(k, b, (.60, .38, .11)); c = g.mix(g.math('MULTIPLY', g.ramp(n, .5, .7), .5), c, (.02, .014, .01)); p = g.bsdf(False, Base_Color=c, Roughness=.8, Sheen_Weight=.3, Normal=g.bump(g.n('TexWave', 'Fac', None, Vector=uv, Scale=180.), .3, .002)); g.surf(g.n('MixShader', 0, None, i0=.25, i1=p, i2=g.n('BsdfTranslucent', 0, None, Color=c))); return g.m
# ---- instancing
def data(key, build):
    """mesh data shared between men; materials live on the object"""
    if key not in ME: o = build(); ME[key] = o.data; bpy.data.objects.remove(o)
    return ME[key]
def put(key, build, mat, X, col=None):
    d = data(key, build); 
    if not len(d.materials): d.materials.append(None)
    o = bpy.data.objects.new(str(key), d); bpy.context.scene.collection.objects.link(o); o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = mat; o.matrix_world = Matrix(np.asarray(X, float)); 
    if col is not None: o.color = (*col, 1)
    return o
def at(p, z, x=(1, 0, 0)):
    """frame at p whose Z looks along z"""
    Z = norm(z); X = norm(np.asarray(x, float) - Z * (Z @ np.asarray(x, float))); F = np.eye(4); F[:3, 0] = X; F[:3, 1] = np.cross(Z, X); F[:3, 2] = Z; F[:3, 3] = p; return F
def geo(f):
    def b(): g = tack.Geo(); f(g); return g.obj('x', None)[0]
    return b
def lathe(g, prof, n=48, wob=None):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); V = np.stack([np.c_[r * np.cos(a), r * np.sin(a), np.full(n, z)] for r, z in prof]); 
    if wob is not None: V = V * (1 + wob(a, np.array([p[1] for p in prof]))[..., None] * [1, 1, 0])
    l = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(prof), axis=0).T))]; g.add(V, tack.grid_faces(len(prof), n, False, True), np.stack([np.tile(a * max(p[0] for p in prof), (len(prof), 1)), np.repeat(l[:, None], n, 1), np.zeros((len(prof), n))], -1).reshape(-1, 3))
OV = A(1.18, 1., 1.)                                               # skulls are longer than wide
def helmet(kind):
    def f(g):
        t = np.linspace(0, 1, 26)
        if kind == 0: lathe(g, [(.100, -.012), (.103, -.012), (.103, .010), (.099, .012)] + [(.098 * (1 - q ** 1.7) * (1 - .28 * np.sin(np.pi * q)) + .004, .012 + .165 * q) for q in t] + [(.004, .20), (.0015, .27)], 64, lambda a, z: .025 * np.abs(np.sin(a * 8))[None] * ss((z - .02) / .03)[:, None] * ss((.16 - z) / .05)[:, None])       # fluted cone with a spike
        elif kind == 1: lathe(g, [(.103, -.010), (.107, -.008), (.107, .016), (.101, .020)] + [(.099 * np.sqrt(1 - q ** 2.4) + .003, .02 + .125 * q) for q in t] + [(.012, .150), (.014, .165), (.004, .185), (.001, .215)], 64); a = np.linspace(0, 2 * np.pi, 6, endpoint=False); [g.tube([np.r_[np.cos(b), np.sin(b), 0] * (.099 * np.sqrt(1 - q ** 2.4) + .005) + [0, 0, .02 + .125 * q] for q in np.linspace(0, .97, 14)], .0042, 6) for b in a]
        else: lathe(g, [(.103, -.012), (.104, .0), (.100, .03), (.088, .07), (.066, .105), (.035, .13), (.008, .142), (.006, .19), (.001, .20)], 48)
        g.v = [v * OV for v in g.v]
        if kind != 2: g.tube([(.119, 0, .012), (.128, 0, -.02), (.126, 0, -.055)], [.007, .008, .010], 8)
    return geo(f)
def aventail(g):
    a = np.linspace(np.radians(48), np.radians(312), 90); q = np.linspace(0, 1, 26); V = []
    for t in q: r = .100 + .030 * t + .060 * t ** 2.2 + .008 * np.sin(a * 11) * t; V.append(np.c_[r * np.cos(a) * 1.10 - .012 * t, r * np.sin(a), np.full(90, .005 - .215 * t)])
    V = np.stack(V); g.add(V, tack.grid_faces(26, 90), np.stack([np.tile(a * .12, (26, 1)), np.repeat(q[:, None] * .22, 90, 1), np.zeros((26, 90))], -1).reshape(-1, 3))
def scarf(g):
    for i in range(5): a = np.linspace(-1.75, 1.75, 40); z = -.055 - .021 * i + .006 * np.sin(a * 3 + i); r = .092 + .010 * np.sin(i * 1.7) - .004 * i; g.tube(np.c_[r * np.cos(a) * 1.12 + .004, r * np.sin(a) * .92, z + .02 * (1 - np.cos(a))], .0165, 10)
def furbrim(g): a = np.linspace(0, 2 * np.pi, 60, endpoint=False); g.tube(np.c_[.112 * np.cos(a) * 1.14, .112 * np.sin(a), .004 * np.sin(a * 5)], .026 + .004 * np.sin(a * 13), 14, True)
def spear(g): g.tube([(0, 0, -.9), (0, 0, 1.55)], .0125, 10)
def blade(g): lathe(g, [(.015, 1.50), (.017, 1.58), (.012, 1.62), (.030, 1.68), (.024, 1.78), (.001, 1.96)], 4); g.ball((0, 0, 1.60), .02, 10)
def sabre(g):
    t = np.linspace(0, 1, 40); x = .02 + .17 * t ** 2.1; z = .06 + .84 * t; w = .017 * (1 - .15 * t) * np.clip((1 - t) / .16, 0, 1) ** .6 + .0008; V = np.stack([np.c_[x - w, 0 * t, z], np.c_[x, .0030 + 0 * t, z], np.c_[x + w, 0 * t, z], np.c_[x, -.0030 + 0 * t, z]], 1); g.add(V, tack.grid_faces(40, 4, False, True)); g.tube([(-.075, 0, .055), (0, 0, .05), (.09, 0, .058)], [.009, .008, .009], 8); g.tube([(0, 0, .05), (.002, 0, -.05), (-.022, 0, -.085)], [.0125, .014, .013], 8)
def scabbard(g): t = np.linspace(0, 1, 30); g.tube(np.c_[-.62 * t - .05, 0 * t, -.62 * t + .10 * t ** 2], .020 - .006 * t, 10); [g.ball((-.62 * q - .05, 0, -.62 * q + .10 * q * q), .024, 10) for q in (.04, .3, .97)]
def shield(g):
    p = [(.002, .075), (.05, .072), (.052, .085), (.075, .078), (.12, .070)] + [(.12 + .20 * q, .070 - .062 * q ** 1.6 + .004 * np.cos(q * 40)) for q in np.linspace(.02, 1, 40)] + [(.325, .004), (.327, -.004), (.31, -.006)]; lathe(g, p, 72); [g.ball((.23 * np.cos(b), .23 * np.sin(b), .045), .015, 10, (1, 1, .6)) for b in np.arange(4) * np.pi / 2 + .78]
def torch(g): g.tube([(0, 0, -.30), (0, 0, .30)], [.013, .017], 10); r = np.random.default_rng(1); g.tube(np.c_[.026 * np.cos(np.linspace(0, 50, 220)), .026 * np.sin(np.linspace(0, 50, 220)), np.linspace(.27, .43, 220)] + r.normal(0, .002, (220, 3)), .011, 6)
def quiver(g): g.tube([(0, 0, -.30), (0, 0, .0), (.02, 0, .22)], [.045, .055, .065], 14); r = np.random.default_rng(3); [g.tube([(.02 + a, b, .15), (.03 + a * 1.4, b * 1.4, .40)], .0035, 5) for a, b in r.uniform(-.04, .04, (14, 2))]
def bow(g): t = np.linspace(-1, 1, 60); g.tube(np.c_[.17 * (1 - np.abs(t) ** 1.6) - .10 * np.exp(-(t / .12) ** 2) + .10 * np.clip(np.abs(t) - .82, 0, 1) / .18, 0 * t, .60 * t], .014 - .006 * np.abs(t), 8); g.tube([(.10, 0, .6), (-.16, 0, 0), (.10, 0, -.6)], .0015, 4)
def flame(seed, wind):
    def b():
        g = tack.Geo(); r = np.random.default_rng(seed); n = 34; a = np.linspace(0, 2 * np.pi, n, endpoint=False)
        for q in range(4):
            L = r.uniform(.26, .46) * (1 - .12 * q); w = r.uniform(.045, .070); t = np.linspace(0, 1, 30); ph = r.uniform(0, 6, 3); rr = w * np.sin(np.pi * np.clip(t * .86 + .12, 0, 1)) ** 1.1 * (1 - t) ** .35; x = -wind * L * t ** 1.4 + .030 * np.sin(7 * t + ph[0]) * t + r.uniform(-.02, .02); y = .030 * np.sin(6 * t + ph[1]) * t + r.uniform(-.02, .02)
            V = np.stack([np.c_[x[i] + rr[i] * np.cos(a) * (1 + .25 * np.sin(3 * a + ph[2] + 6 * t[i])), y[i] + rr[i] * np.sin(a), np.full(n, .27 + L * t[i])] for i in range(30)]); g.add(V, tack.grid_faces(30, n, False, True), np.repeat(np.c_[t, t, t], n, 0))
        return g.obj('x', None)[0]
    return b
def banner(seed, wind=1.):
    def b():
        n, m = 60, 40; u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing='ij'); r = np.random.default_rng(seed); p = r.uniform(0, 6, 3); w = 1.25; h = .82 * (1 - .22 * u); X = -w * u * .93; Y = .10 * np.sin(8 * u - 2 * v + p[0]) * u ** .7 + .04 * np.sin(17 * u + 3 * v + p[1]) * u; Z = 1.02 + (v - .5) * h - .22 * u ** 1.6 + .03 * np.sin(9 * u + p[2]) * u; o = pv.mesh('x', np.stack([X, Y, Z], -1).reshape(-1, 3), tack.grid_faces(n, m)); pv.attr(o, 'uvm', np.stack([(u - .42) * 1.0, (v - .5) * h, 0 * u], -1).reshape(-1, 3)); return o
    return b
HD = {}
def person_parts(k):
    if k not in HD: HD[k] = np.load(f'{C}/x_{k}.npz')
    return HD[k]
def part(k, n):
    def b(): d = person_parts(k); o = pv.mesh('x', d[n + '_v'], d[n + '_f']); u = d[n + '_u']; pv.attr(o, 'uvm', u); pv.attr(o, 'trimd', np.ones(len(u))); pv.attr(o, 'amt', np.ones(len(u))); return o
    return b
def headmesh():
    d = np.load(f'{C}/x_head.npz'); o = pv.mesh('x', d['v'], d['f']); x, y, z = d['v'].T; line = np.interp(x, [-.014, .0, .01, .024, .042, .06, .078, .092], [.016, .012, -.02, -.042, -.052, -.057, -.06, -.063]); b = ss((line - z) / .006) * (x > -.014) * ss((z + .135) / .02); b *= 1 - (np.abs(y) < .025) * (z > -.067) * (x > .075); ay = np.abs(y); br = np.exp(-((z - np.interp(ay, [.007, .036, .06], [.0195, .033, .0285])) / .0045) ** 2) * (ay > .006) * (ay < .06) * (x > .045); ey = np.exp(-(((np.c_[x, ay, z] - face.EYE) / [.02, .014, .006]) ** 2).sum(1)); mu = np.exp(-((z + .046 + .25 * ay) / .006) ** 2) * (ay < .04) * (x > .065); pv.attr(o, 'dk', np.clip(b + br + ey * .8 + mu, 0, 1)); return o
def soldier(k, X, seed, light=True, face_open=None, wind=.9, lod=0):
    """k = pose, X = 4x4 placement of the figure's own frame; returns the torch light if he carries one"""
    r = np.random.default_rng(seed); d = person_parts(k); J = lambda n: d['J_' + n]; X = np.asarray(X, float); P = lambda F: X @ F
    ci, ai, hk = int(r.integers(10)), int(r.integers(5)), int(r.integers(4)); armour = r.random() < .72 or k == 'c0'; I = np.eye(4)
    if k == 'c0': ci, ai, hk = 8, 3, 0
    put((k, 'coat'), part(k, 'coat'), M('coat', ci), X); put((k, 'boot'), part(k, 'boot'), M('leather'), X); put((k, 'belt'), part(k, 'belt'), M('leather'), X); put((k, 'hands'), part(k, 'hands'), M('skin'), X)
    if armour: put((k, 'cuirass'), part(k, 'cuirass'), M('arm', ai), X); put((k, 'pauldron'), part(k, 'pauldron'), M('arm', ai), X)
    hd = J('hd').copy(); s = r.uniform(.96, 1.03); hd[:3, :3] = hd[:3, :3] @ np.diag([1, s, 2 - s]); put('head', headmesh, M('skin'), P(hd)); hh = hd @ about(A(0, 0, 0), rot('y', -.06), (-.012, 0, .058))
    if hk < 3: put(('helm', hk), helmet(hk), M('brass' if hk == 1 and r.random() < .5 else 'steel'), P(hh))
    if hk in (0, 1): put('avent', geo(aventail), M('mail'), P(hh))
    if hk >= 2: put('furb', geo(furbrim), M('fur'), P(hh))
    if hk == 3: put(('cap',), geo(lambda g: lathe(g, [(.105, -.01), (.104, .03), (.09, .08), (.065, .125), (.03, .15), (.002, .157)], 40, lambda a, z: .04 * np.sin(a * 4)[None] * ss(z / .1)[:, None])), M('coat', (ci + 3) % 10), P(hh))
    if (r.random() < .55 if face_open is None else not face_open): put('scarf', geo(scarf), M('coat', (ci + 5) % 10), P(hd))
    fr, fl = J('fr'), J('fl'); g = lambda F, o=(.078, -.030, .0): F[:3, :3] @ A(*o) + F[:3, 3]; w = 'x'; L = None
    kind = dict(r0='t', r1='t', r2='t', r3='t', r4='s', r5='s', r6='b', r7='a', f0='t', f1='b', f2='t', f3='s', f4='-', f5='b', c0='b', u1='s', u3='s').get(k, '-'); Z = fr[:3, 2]
    if kind == 't':
        T = P(at(g(fr), norm(Z * .6 + [0, 0, .7]), fr[:3, 0])); put('torch', geo(torch), M('wood'), T); T2 = np.eye(4); T2[:3, :3] = X[:3, :3] @ np.eye(3); T2[:3, 3] = T[:3, 3] + T[:3, 2] * .36 - A(0, 0, .30); q = int(r.integers(5)); o = put(('fl', q, wind), flame(q, wind), M('flame'), T2); o.visible_shadow = False
        if light: l = bpy.data.lights.new('torch', 'POINT'); l.energy = 26; l.color = (1, .47, .15); l.shadow_soft_size = .07; o = bpy.data.objects.new('torch', l); o.location = T[:3, 3] + T[:3, 2] * .52; bpy.context.scene.collection.objects.link(o); L = o
    if kind == 's':
        T = P(at(g(fr), Z, fr[:3, 0])); put('spear', geo(spear), M('wood'), T); put('spearb', geo(blade), M('steel'), T); 
    if kind == 'b': put('sabre', geo(sabre), M('steel'), P(at(g(fr), Z, fr[:3, 0])))
    if kind == 'a': put('bow', geo(bow), M('wood'), P(at(g(fl), (0, 0, 1), (1, .2, 0))))
    W = J('M'); wl = lambda q: W[:3, :3] @ A(*q) + W[:3, 3]; F = np.eye(4); F[:3, :3] = W[:3, :3]
    if kind != 'b' or 1: F1 = F.copy(); F1[:3, 3] = wl((.03, .235, 1.68)); put('scab', geo(scabbard), M('leather'), P(F1))
    if r.random() < .6 or kind == 'a': F2 = F.copy(); F2[:3, :3] = F[:3, :3] @ rot('y', -.35); F2[:3, 3] = wl((-.02, -.27, 1.66)); put('quiver', geo(quiver), M('leather'), P(F2))
    if r.random() < .5 and kind in 'sbt': put('shield', geo(shield), M(('brass', 'leather', 'steel')[int(r.integers(3))]), P(at(wl((-.215, .02, 1.98)), W[:3, :3] @ A(-1, 0, .15))))
    if r.random() < .5: a = np.linspace(-1.9, 1.9, 40); put('collar', geo(lambda g: g.tube(np.c_[-.02 - .115 * np.cos(a), .125 * np.sin(a), 2.225 - .05 * (1 - np.cos(a - 0)) * 0 - .03 * (np.abs(a) / 1.9) ** 2], .038 + .004 * np.sin(a * 9), 12)), M('fur'), P(W))
    return L
# ---- horses
HX = {}
def hd_(): 
    if not HX: HX.update(np.load(f'{C}/x_horse.npz'))
    return HX
def horse_body(i):
    def b(): d = hd_(); o = pv.mesh('x', d['Q'][i], d['f']); [pv.attr(o, n, a) for n, a in (('rest', d['v']), ('dk', d['dk']), ('wh', d['wh']))]; return o
    return b
TK = []
def tackset():
    if not TK:
        from scipy.spatial import cKDTree
        F = coat.Fast(); old = set(bpy.data.objects); tk, bit = tack.horse_tack(F.eval); d = hd_(); kd = cKDTree(d['v']); rm = []
        for o, v in tk:
            n = o.name.split('.')[0]
            if n in ('stirrup', 'stirleather', 'saddle', 'red'): W = np.zeros((len(v), d['W'].shape[1]), np.float32); W[:, 0] = 1
            else: W = d['W'][kd.query(v, k=4)[1]].mean(1)
            f = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', f); uv = np.empty(len(v) * 3, np.float32); o.data.attributes['uvm'].data.foreach_get('vector', uv); td = np.empty(len(v), np.float32); o.data.attributes['trimd'].data.foreach_get('value', td); TK.append((n, v.astype(np.float32), f.reshape(-1, 4) if len(f) % 4 == 0 and len(f) == 4 * len(o.data.polygons) else f.reshape(len(o.data.polygons), -1), W, uv.reshape(-1, 3), td))
        for o in set(bpy.data.objects) - old: bpy.data.objects.remove(o)
    return TK
KD = {}
def body(i):
    if i not in KD:
        from scipy.spatial import cKDTree
        Q, f = hd_()['Q'][i], hd_()['f']; n = np.zeros_like(Q); c = np.cross(Q[f[:, 1]] - Q[f[:, 0]], Q[f[:, 2]] - Q[f[:, 0]]); [np.add.at(n, f[:, k], c) for k in range(3)]; KD[i] = cKDTree(Q), Q, n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
    return KD[i]
def clear(q, i, gap=.001, reach=.03, sel=lambda q: q[:, 0] > .45):
    """lift neck and head straps that sank into the hide, moving whole cross-sections together"""
    from scipy.spatial import cKDTree
    k = np.where(sel(q))[0]
    if not len(k): return q
    T, Q, N = body(i); ix = T.query(q[k])[1]; d = ((q[k] - Q[ix]) * N[ix]).sum(1); up = np.where(d > -.22, np.maximum(0, gap - d), 0); nb = cKDTree(q[k]).query(q[k], 24, distance_upper_bound=reach)[1]; up = np.r_[up, 0][nb].max(1); up = np.r_[up, 0][nb]; m = nb < len(k); up = (up * m).sum(1) / m.sum(1); q = q.copy(); q[k] += N[ix] * up[:, None]; return q
def tack_mesh(i, j):
    def b(): n, v, f, W, uv, td = tackset()[j]; q = rig.skin(v, W, hd_()['P'][i]); q = clear(q, i) if n != 'red' else q; o = pv.mesh('x', q, f); pv.attr(o, 'uvm', uv); pv.attr(o, 'trimd', td); pv.attr(o, 'amt', np.ones(len(v))); return o
    return b
def mane_mesh(i):
    """mane, forelock and tail as curves, streaming back at the gallop, hanging when the horse stands"""
    key = ('mane', i)
    if key in ME: return ME[key]
    from scipy.interpolate import CubicSpline; from scipy.spatial import cKDTree
    d = hd_(); r = np.random.default_rng(i); go = i < 8; P = d['P'][i]; n, m = 5200, 3400; K = 9; c = CubicSpline(np.linspace(0, 1, 6), [(.43, 0, 1.64), (.48, 0, 1.73), (.565, 0, 1.88), (.655, 0, 2.04), (.78, 0, 2.145), (.945, 0, 2.15)]); u = r.random(n); q = c(u); q[:, 1] += r.normal(0, .010, n); kd = cKDTree(d['v']); ix = kd.query(q)[1]; W = d['W'][ix]; root = rig.skin(d['v'][ix], W, P); t = np.linspace(0, 1, K); cl = np.floor(u * 90); cr = np.random.default_rng(i + 50); a1, a2, a3 = cr.normal(0, 1, (3, 91)); ln = r.uniform(.14, .27, n) * (1 + .15 * a1[cl.astype(int)]); s = cl.astype(int)
    dv = np.c_[-.55 + .15 * a2[s], .28 * a3[s] + r.normal(0, .12, n), .85 + .15 * a1[s]] if go else np.c_[-.15 + r.normal(0, .1, n), np.where(r.random(n) < .7, 1, -1) * .55 + r.normal(0, .1, n), .7 + 0 * u]; dv = norm(dv); g = np.array([-.75, 0, -.12]) if go else np.array([0, 0, -1.3]); Q1 = root[:, None] + (dv[:, None] * t[None, :, None] + g * (t ** 2)[None, :, None] * .8 + (np.c_[a2[s], a3[s], a1[s]] * .06)[:, None] * np.sin(4 * t)[None, :, None]) * ln[:, None, None]
    T = rig.skin(np.array([(-.79, 0, 1.40), (-.84, 0, 1.385)], np.float32), np.repeat(np.eye(len(rig.BONES), dtype=np.float32)[:1], 2, 0), P); o = T[0]; uu = np.linspace(0, 1, 40); th = (.35 - 1.0 * uu + .25 * np.sin(3 * uu + i)) if go else (.1 - 1.55 * ss(uu / .3)); C_ = o + np.cumsum(np.stack([-np.cos(th), .10 * np.sin(4 * uu + i * 1.3) * uu, np.sin(th)], 1), 0) * .85 / 40; e = r.random(m) ** .7 * .55; an = r.uniform(0, 6.28, m); rd = np.sqrt(r.random(m)); L2 = r.uniform(.4, .62, m); S = np.clip(e[:, None] + L2[:, None] * t, 0, 1.0); wd = np.interp(S, [0, .1, .4, .8, 1], [.018, .03, .075, .10, .06]) * (1.3 if go else .9); B = np.stack([np.interp(S, uu, C_[:, k]) for k in range(3)], -1); Q2 = B + (wd * rd[:, None])[..., None] * np.stack([0 * an, np.cos(an), np.sin(an)], 1)[:, None] + (r.normal(0, .025, (m, 1, 3)) * t[None, :, None])
    N = n + m; ob = coat.curves('x', N, K, M('hairt')); coat.cset(ob, 'position', np.r_[Q1, Q2].reshape(-1, 3)); coat.cset(ob, 'radius', np.tile(.00105 * np.clip(1.1 - t ** 2, .15, 1), N)); coat.cset(ob, 'col', np.clip(np.array([.012, .008, .006]) * r.lognormal(0, .35, N)[:, None], 0, 1), 'CURVE'); ME[key] = ob.data; bpy.data.objects.remove(ob); return ME[key]
def mount(i, X, seed, rider=None, **kw):
    """horse in pose i placed by X (z up, facing +x) with its tack and rider"""
    r = np.random.default_rng(seed + 900); X = np.asarray(X, float); s = r.uniform(.94, 1.03); X = X @ np.diag([s, s, s, 1]); c = np.array(HORSES[int(r.integers(8))]) * r.uniform(.8, 1.15); put(('horse', i), horse_body(i), M('horse'), X, c); m = bpy.data.objects.new('mane', mane_mesh(i)); bpy.context.scene.collection.objects.link(m); m.matrix_world = Matrix(X); ci = int(r.integers(10))
    for j, t in enumerate(tackset()): n = t[0]; put(('tack', i, j), tack_mesh(i, j), M('cloth', ci) if n == 'red' else M('brass') if n in ('gld', 'stl', 'stirrup', 'gems') else M('leather'), X)
    LAST[:] = [X, i]
    if rider: d = person_parts(rider); reins(X @ hd_()['P'][i][0], d['J_fl']); return soldier(rider, X @ hd_()['P'][i][0], seed, **kw)
LAST = []
def reins(Xr, *hands):
    """slack leather from both bit rings into the rein hand(s); hands = wrist frames in the rider's space Xr"""
    X, i = LAST; H = X @ hd_()['P'][i][rig.IX['head']]; q = np.linspace(0, 1, 40); g = tack.Geo(); E = [(Xr @ np.r_[F[:3, :3] @ A(.078, -.030, 0) + F[:3, 3], 1])[:3] for F in hands]
    for k, s in enumerate((1, -1)):
        b = (H @ np.r_[globals()['H'].HM[:3, :3] @ A(.500, .056 * s, -.046) + globals()['H'].POLL + [0, .012 * s, -.02], 1])[:3]; e = E[min(k, len(E) - 1)]; C = b + (e - b) * q[:, None]; C[:, 2] -= .09 * np.sin(np.pi * q ** 1.1); C += X[:3, 1] * (s * .12 * np.sin(np.pi * q))[:, None]; Xi = np.linalg.inv(X); C = C @ Xi[:3, :3].T + Xi[:3, 3]; T, Q, N = body(i)
        for _ in range(30):
            ix = T.query(C)[1]; d = ((C - Q[ix]) * N[ix]).sum(1); w = np.maximum(0, .012 - d) * (d > -.25); w[:2] = 0; C += (N[ix] * [.25, 1, .25] * w[:, None]); C[1:-1] = .5 * C[1:-1] + .25 * (C[2:] + C[:-2])
        C = C @ X[:3, :3].T + X[:3, 3]; g.tube(C, .0065, 8)
    if len(E) > 1: C = E[0] + (E[1] - E[0]) * q[:, None]; C[:, 2] -= .14 * np.sin(np.pi * q); g.tube(C, .0065, 8)
    o, _ = g.obj('reins', M('leather')); return o
def place(x, y, z=0., yaw=0., s=1.): F = np.eye(4); F[:3, :3] = rot('z', yaw) * s; F[:3, 3] = (x, y, z); return F
