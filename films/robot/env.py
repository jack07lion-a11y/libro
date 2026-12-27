"""Muhit: ixtirochining ish stoli, tong quyoshi. Hammasi koddan; chizma qog'ozi robotning o'z tasviridan."""
import bpy, numpy as np, math, os
from geo import *
from mats import N, metal, leather, cloth, plain, glass
def wood(name, a, b, c, sc=1., rough=.4, planks=0., coat=.25, axis=0):
    """grain along the chosen axis"""
    s = N(name); P = s.sep(); o = [P[i] for i in range(3)]; u = o[axis]; v = o[1 if axis == 0 else 0]; w = o[2] if axis != 2 else o[1]
    if planks:
        pid = s.math('FLOOR', s.math('DIVIDE', v, planks)); off = s.math('MULTIPLY', s.n('ShaderNodeTexWhiteNoise', dict(noise_dimensions='1D'), W=pid).outputs[0], 37.); u2 = s.math('ADD', u, off); fr = s.math('PINGPONG', v, planks / 2); fr = s.math('FRACT', s.math('DIVIDE', v, planks)); gap = s.math('MINIMUM', fr, s.math('SUBTRACT', 1., fr)); gap = s.rng(gap, .0, .012 * 3 / planks)
        tone = s.n('ShaderNodeTexWhiteNoise', dict(noise_dimensions='1D'), W=s.math('ADD', pid, 7.3)).outputs[0]
    else: u2, gap, tone = u, None, .5
    co = s.n('ShaderNodeCombineXYZ', i0=s.math('MULTIPLY', u2, .10 * sc), i1=s.math('MULTIPLY', v, 1. * sc), i2=s.math('MULTIPLY', w, 1. * sc)).outputs[0]
    n = s.noise(.9, 4, .5, .6, co=co); ring = s.math('SINE', s.math('MULTIPLY', n, 58.)); fine = s.n('ShaderNodeTexNoise', Vector=s.n('ShaderNodeVectorMath', dict(operation='MULTIPLY'), i0=co, i1=(3., 34., 34.)).outputs[0], Scale=1.2, Detail=4., Roughness=.7).outputs[0]; big = s.noise(.5, 4, .6)
    col = s.mix(s.rng(ring, -1, 1), a, b); col = s.mix(s.math('MULTIPLY', s.rng(fine, .48, .68), .6), col, c); col = s.mix(s.math('MULTIPLY', s.rng(big, .4, .7), .4), col, c)
    if planks: col = s.mix(s.math('MULTIPLY', tone, .35), col, c); col = s.mix(gap, (.012, .007, .004), col)
    wear = s.noise(3.5, 6, .7); P_ = s.point(); col = s.mix(s.math('MULTIPLY', s.rng(P_, .51, .56), .5), col, tuple(min(1, x * 1.7) for x in b)); h = s.math('ADD', s.math('MULTIPLY', fine, -.35), s.math('MULTIPLY', ring, .05)); h = s.math('ADD', h, s.math('MULTIPLY', gap, 2.)) if planks else h
    s.bsdf(Base_Color=col, Roughness=s.rng(wear, .35, .7, rough - .08, rough + .2), Normal=s.bump(h, .25, .03), Coat_Weight=coat, Coat_Roughness=.22); return s.m
def wall(name):
    """teal wallpaper with small gears and stars"""
    s = N(name); x, y, z = s.sep()[:3]; P = 2.6; row = s.math('FLOOR', s.math('DIVIDE', z, P)); sh = s.math('MULTIPLY', s.math('MODULO', s.math('ABSOLUTE', row), 2.), P / 2); cx = s.math('SUBTRACT', s.math('MULTIPLY', s.math('FRACT', s.math('DIVIDE', s.math('ADD', x, sh), P)), P), P / 2); cz = s.math('SUBTRACT', s.math('MULTIPLY', s.math('FRACT', s.math('DIVIDE', z, P)), P), P / 2)
    r = s.math('SQRT', s.math('ADD', s.math('MULTIPLY', cx, cx), s.math('MULTIPLY', cz, cz))); th = s.math('ARCTAN2', cz, cx); tooth = s.math('MULTIPLY', s.rng(s.math('SINE', s.math('MULTIPLY', th, 10.)), -.25, .25), .10); g = s.math('SUBTRACT', 1., s.rng(s.math('SUBTRACT', r, tooth), .40, .42)); hole = s.rng(r, .19, .21); m = s.math('MULTIPLY', g, hole); n = s.noise(.35, 5, .6); f = s.noise(12, 4, .7)
    col = s.mix(s.rng(n, .3, .7), (.030, .105, .115), (.048, .150, .155)); col = s.mix(s.math('MULTIPLY', m, .75), col, (.24, .27, .16)); col = s.mix(s.math('MULTIPLY', f, .25), col, (.02, .07, .075)); s.bsdf(Base_Color=col, Roughness=.85, Normal=s.bump(f, .15, .02)); return s.m
def image_mat(name, path, rough=.8):
    s = N(name); uv = s.n('ShaderNodeTexCoord').outputs['UV']; im = bpy.data.images.load(os.path.abspath(path)); im.pack(); t = s.n('ShaderNodeTexImage', dict(image=im), Vector=uv); f = s.noise(5, 5, .7); c = s.mix(s.math('MULTIPLY', f, .3), t.outputs[0], (.03, .06, .10)); s.bsdf(Base_Color=c, Roughness=rough, Normal=s.bump(s.noise(1.3, 4, .6), .25, .05)); return s.m
def gear(R0, t, n=16, hub=.3, spokes=5):
    """toothed wheel as rings of one closed profile"""
    k = n * 12; a = np.linspace(0, 2 * pi, k, endpoint=False); ph = (a * n / (2 * pi)) % 1; th = np.interp(ph, [0, .10, .22, .50, .62, 1], [0, 0, 1, 1, 0, 0]) * R0 * .15; ro = R0 * .86 + th; L = []
    for r, z in ((R0 * hub * .45, t / 2 * 1.2), (R0 * hub, t / 2 * 1.2), (R0 * hub * 1.05, t / 2 * .45), (R0 * .66, t / 2 * .45), (R0 * .70, t / 2), (None, t / 2), (None, t / 2 * .8), (None, -t / 2), (R0 * hub * .45, -t / 2)): rr = ro if r is None else np.full(k, r); rr = rr - .012 if r is None and z == t / 2 else rr; L.append(np.stack([rr * np.cos(a), rr * np.sin(a), np.full(k, z)], 1))
    return np.stack(L[::-1], 1).reshape(-1, 3), grid(k, len(L), True, True)
def book(K, M, w, d, h, cov, lab='gold'):
    """closed book lying flat: spine towards -Y"""
    K.add('o', cov, rbox(w, d, .09, .03), M @ T(0, 0, .045)); K.add('o', cov, rbox(w, d, .09, .03), M @ T(0, 0, h - .045)); a = np.linspace(-pi / 2, pi / 2, 14); P = np.stack([np.zeros(14), -d / 2 + .02 - .10 * np.cos(a), h / 2 + (h / 2 - .045) * np.sin(a)], 1); X = np.linspace(-w / 2, w / 2, 40); V = np.stack([P + [x, 0, 0] for x in X]); n = np.stack([0 * a, -np.cos(a), np.sin(a)], 1); V2 = V - n[None] * .07; Q = np.concatenate([V, V2[:, ::-1]], 1); K.add('o', cov, (Q.reshape(-1, 3), grid(40, 28, False, True) + [tuple(range(28))[::-1], tuple(39 * 28 + i for i in range(28))]), M)
    K.add('o', 'paper', rbox(w - .16, d - .14, h - .16, .015), M @ T(0, .02, h / 2))
    for x in (-w * .38, -w * .30, w * .30, w * .38): q = V[0] * [0, 1, 1] + [x, 0, 0] + n * .012; K.add('o', lab, ribbon(q[1:-1], n[1:-1], .05, .015), M)
    q = V[0] * [0, 1, 1] + n * .010; K.add('o', lab, ribbon(q[4:-4], n[4:-4], w * .32, .008), M)
def pencil(L, r, colr, body): 
    K = []; h = lambda R0, z0, z1: lathe([(R0, z0), (R0, z1)], 6, 0); K.append((body, h(r, 0, L))); K.append(('woodl', lathe([(r * 1.0, L), (r * .28, L + r * 3.6)], 24, 0))); K.append(('lead', lathe([(r * .28, L + r * 3.6), (0, L + r * 4.7)], 16, 0))); K.append(('copper', lathe([(r * 1.05, -.02), (r * 1.05, -r * 2.2)][::-1], 24, 0))); K.append((colr, lathe([(0, -r * 4.2), (r * .8, -r * 4.1), (r, -r * 3.6), (r, -r * 2.2)], 24, .03))); return K
def materials(bp):
    M = dict(table=wood('Stol', (.20, .092, .036), (.33, .165, .070), (.095, .038, .014), .9, .38, planks=4.6), woodl=wood('Yogoch_och', (.50, .30, .14), (.62, .40, .20), (.34, .18, .08), 1.5, .5, coat=.1), woodd=wood('Yogoch_toq', (.11, .047, .02), (.19, .085, .035), (.05, .02, .008), 1.2, .4), wall=wall('Devor'), paper=cloth('Qogoz', (.62, .52, .36), (.76, .67, .50), 2, .9, 0, .2), blue=image_mat('Chizma', bp),
             gold=metal('Oltin', (.78, .52, .16), (.42, .25, .07), (.95, .78, .4), .35, wear=.6), copper=metal('Mis2', (.55, .29, .15), (.24, .11, .06), (.9, .62, .42), .36), steel=metal('Polat2', (.36, .33, .29), (.15, .13, .11), (.7, .66, .6), .34), brass=metal('Jez2', (.70, .47, .16), (.36, .21, .06), (.95, .78, .42), .33), lead=plain('Grafit', (.03, .03, .035), .4), white=plain('Oq', (.75, .70, .60), .5),
             bred=leather('Kitob_qizil', (.16, .024, .018), (.26, .045, .03), (.45, .2, .12)), bblue=leather('Kitob_kok', (.018, .045, .10), (.03, .075, .15), (.2, .25, .3)), bgreen=leather('Kitob_yashil', (.022, .07, .035), (.04, .11, .055), (.22, .27, .15)), bbrown=leather('Kitob_jigar', (.13, .06, .025), (.22, .11, .05), (.42, .27, .15)), bmus=leather('Kitob_sariq', (.38, .20, .04), (.52, .30, .07), (.65, .45, .2)),
             pred=metal('Boyoq_qizil', (.5, .4, .3), (.3, .2, .1), (.8, .7, .5), .4, met=.6, paint=((.36, .035, .02), (.50, .065, .035)), chip=.4), pyel=metal('Boyoq_sariq', (.5, .4, .3), (.3, .2, .1), (.8, .7, .5), .4, met=.3, paint=((.62, .33, .03), (.78, .46, .06)), chip=.3), pblue=metal('Boyoq_kok', (.5, .4, .3), (.3, .2, .1), (.8, .7, .5), .4, met=.3, paint=((.03, .13, .22), (.05, .20, .30)), chip=.4), pcream=metal('Boyoq_oq', (.5, .4, .3), (.3, .2, .1), (.6, .5, .35), .4, met=.3, paint=((.58, .48, .33), (.72, .62, .45)), chip=.5),
             thread=cloth('Ip', (.42, .06, .035), (.55, .10, .05), 2), clay=cloth('Sopol', (.40, .17, .08), (.52, .25, .13), 1, .8, 0), leaf=cloth('Barg', (.05, .15, .03), (.10, .24, .05), 1, .6, .1), soil=cloth('Tuproq', (.03, .018, .01), (.06, .035, .02), 2), mug=metal('Krujka', (.5, .4, .3), (.12, .09, .07), (.5, .4, .3), .3, met=.4, paint=((.60, .54, .42), (.72, .66, .54)), chip=.25), glass=glass('Shisha2', (.9, .96, .94)))
    s = N('Osmon'); x, y, z = s.sep()[:3]; f = s.noise(.32, 5, .6); g = s.rng(s.math('ADD', z, s.math('MULTIPLY', f, 9.)), 13.5, 14.8); c = s.mix(s.rng(z, 8., 20.), (1., .72, .38), (.55, .78, 1.)); c = s.mix(g, s.mix(s.rng(s.noise(1.1, 4, .7), .35, .65), (.16, .22, .05), (.55, .50, .16)), c); e = s.n('ShaderNodeEmission', Color=c, Strength=2.6); s.t.links.new(e.outputs[0], s.out.inputs[0]); M['sky'] = s.m; s = N('Lampa_nur'); e = s.n('ShaderNodeEmission', Color=(1., .62, .25), Strength=5.); s.t.links.new(e.outputs[0], s.out.inputs[0]); M['bulb'] = s.m; return M
def build(bp):
    M = materials(bp); col = bpy.data.collections.new('Ish_stoli'); bpy.context.scene.collection.children.link(col); O = {}
    def put(name, K, loc=(0, 0, 0), rz=0., rot=None):
        ob = obj('E_' + name, to_mesh('E_' + name, K.p['o'], M), None, col); ob.location = loc; ob.rotation_euler = rot or (0, 0, math.radians(rz)); O[name] = ob; return ob
    def one(name, parts, *a, **k): K = Kit(); [K.add('o', *p) for p in parts]; return put(name, K, *a, **k)
    one('stol', [('table', rbox(64, 34, 1.2, .12, 4, 24), T(0, 4, -.6)), ('table', rbox(64, .5, 1.9, .12, 4, 24), T(0, -13.2, -1.0))]); one('devor', [('wall', rbox(120, .5, 60, .05, 1, 4), T(0, 30, 12))])
    # window on the left of the wall
    wx, wz, ww, wh = -15, 13, 13, 17; parts = [('sky', rbox(ww, .1, wh, .02, 1, 1), T(wx, 29.7, wz))]
    for x in (-ww / 2, 0, ww / 2): parts.append(('white', rbox(.9 if x else .5, .9, wh + .9, .1), T(wx + x, 29.4, wz)))
    for z in (-wh / 2, -wh / 6, wh / 6, wh / 2): parts.append(('white', rbox(ww + .82, .78, .9 if abs(z) > 5 else .5, .1), T(wx, 29.4, wz + z)))
    parts.append(('white', rbox(ww + 3, 2.4, .6, .1), T(wx, 28.6, wz - wh / 2 - .5))); one('oyna', parts)
    # wall shelf with toys
    K = Kit(); K.add('o', 'woodd', rbox(26, 4, .7, .1), T(12, 27.8, 13)); g = np.random.default_rng(3); x = 1.
    for c, w, h in zip(['bred', 'bmus', 'bblue', 'bgreen', 'bbrown', 'bred', 'bblue'], [1.1, .8, 1.3, .9, 1.2, .7, 1.], [5, 4.4, 5.4, 4.7, 5.1, 4.2, 4.9]): K.add('o', c, rbox(w, 3, h, .12), T(x + w / 2, 27.6, 13.35 + h / 2)); K.add('o', 'gold', rbox(w * 1.01, .1, .3, .02), T(x + w / 2, 26.08, 13.35 + h * .75)); x += w + .06
    for i, (cx, c, r) in enumerate(((12.5, 'pred', 1.5), (16.2, 'pyel', 1.2), (19.5, 'pblue', 1.7))): K.add('o', c, ball(r, 32), T(cx, 27.4, 13.35 + r)) if i != 1 else K.add('o', c, rbox(2.4, 2.4, 2.4, .2), T(cx, 27.4, 13.35 + 1.2) @ R('Z', 25))
    put('tokcha', K)
    # books
    K = Kit(); z = 0
    for c, w, d, h, r in (('bblue', 7.4, 5.2, 1.15, 4), ('bmus', 6.6, 4.8, .85, -7), ('bred', 6.9, 4.9, 1.25, 9), ('bgreen', 5.6, 4.2, .8, -3)): book(K, T(0, 0, z) @ R('Z', r), w, d, h, c); z += h
    K.add('o', 'brass', lathe([(0, 0), (.95, 0), (1.0, .08), (.95, .2), (.35, .32), (.15, .5), (.13, 1.0), (0, 1.0)], 48, .05), T(.2, 0, z)); K.add('o', 'brass', tube([(np.cos(a) * 1.42 + .2, 0, z + 2.35 + 1.42 * np.sin(a)) for a in np.linspace(-1.75, 1.75, 40)], .06, 10)); K.add('o', 'pblue', ball(1.25, 64), T(.2, 0, z + 2.35)); K.add('o', 'gold', torus(1.265, .02, 72, 8), T(.2, 0, z + 2.35) @ R('Y', 23)); rg = np.random.default_rng(8)
    for i in range(9):  # raised golden lands
        d = rg.normal(size=3); d /= np.linalg.norm(d); m = 40; t = np.linspace(0, 2 * pi, m, endpoint=False); rr = rg.uniform(.22, .48) * (1 + .25 * np.sin(2 * t + rg.uniform(0, 6)) + .18 * np.sin(5 * t + rg.uniform(0, 6)) + .08 * np.sin(11 * t)); B = aim((0, 0, 0), d); L = []
        for k in np.linspace(1, 0, 6): q = np.stack([k * rr * np.cos(t), k * rr * np.sin(t), np.ones(m)], 1); q /= np.linalg.norm(q, axis=1, keepdims=True); L.append(ap(B, q * (1.25 + .018 * min(1, (1 - k) * 6 + .02))))
        K.add('o', 'gold', (np.stack(L, 1).reshape(-1, 3), grid(m, 6, True)), T(.2, 0, z + 2.35))
    put('kitoblar', K, (-10.9, 9.8, 0), 4)
    # pencil jar
    K = Kit(); K.add('o', 'mug', lathe([(0, 0), (1.35, 0), (1.45, .15), (1.45, 3.4), (1.5, 3.5), (1.4, 3.55), (1.33, 3.4), (1.3, .3), (0, .25)], 72, .06)); K.add('o', 'pblue', lathe([(1.462, 2.6), (1.47, 2.62), (1.47, 3.0), (1.462, 3.02)], 72, 0)); K.add('o', 'mug', tube(fillet([(1.4, 0, 2.8), (2.3, 0, 2.8), (2.3, 0, 1.0), (1.4, 0, .8)], .7, 10), .17, 16)); rg = np.random.default_rng(5)
    for i, (c, b) in enumerate((('pred', 'pyel'), ('white', 'pred'), ('pred', 'pblue'), ('white', 'bgreen'), ('pred', 'woodl'), ('white', 'pyel'))):
        a = i * 1.05; M0 = aim((.55 * math.cos(a + 2.5), .55 * math.sin(a + 2.5), .4), (math.cos(a) * .24, math.sin(a) * .24, 1)); [K.add('o', m, g_, M0) for m, g_ in pencil(4.6 + .5 * math.sin(i * 2.3), .17, c, b)]
    put('qalamdon', K, (7.6, 8.4, 0), 35)
    # brass desk lamp
    K = Kit(); K.add('o', 'brass', lathe([(0, 0), (1.9, 0), (2.0, .12), (1.9, .35), (.6, .6), (.3, .9), (.22, 1.2)], 72, .08)); K.add('o', 'brass', tube(fillet([(0, 0, 1), (0, 0, 7.6), (-.4, 0, 9.4), (-2.6, 0, 10.0), (-3.4, 0, 9.2)], 1.6, 12), .16, 16)); X = aim((-3.4, 0, 9.3), (-.25, -.12, -1)); K.add('o', 'bgreen', lathe([(.3, -.3), (.55, 0), (1.2, .5), (2.1, 1.8), (2.18, 1.86), (2.05, 1.84), (1.1, .6), (.4, .1)], 72, .08), X); K.add('o', 'brass', torus(2.12, .06, 72, 10), X @ T(0, 0, 1.84)); K.add('o', 'bulb', ball(.55, 32), X @ T(0, 0, 1.1)); put('lampa', K, (14.2, 12.5, 0), 10)
    # building blocks and tin rocket
    K = Kit()
    for (x, y, z, r, c) in ((0, 0, 0, 12, 'pred'), (2.25, .3, 0, -9, 'pyel'), (1.05, .15, 1.9, 24, 'pblue')): X = T(x, y, z + .95) @ R('Z', r); K.add('o', 'woodl', rbox(1.9, 1.9, 1.9, .10, 4), X); K.add('o', c, rbox(1.45, 1.93, 1.45, .05), X); K.add('o', c, rbox(1.93, 1.45, 1.45, .05), X); K.add('o', 'woodl', gear(.58, .10, 10), X @ T(0, -.975, 0) @ R('X', 90))
    put('kubiklar', K, (-5.6, 12.4, 0), -6)
    K = Kit(); K.add('o', 'pcream', lathe([(.45, .7), (.85, 1.3), (1.05, 2.6), (.92, 4.2), (.6, 5.3)], 72, .5, 10)); K.add('o', 'pred', lathe([(.63, 5.2), (.62, 5.3), (.34, 6.1), (.05, 6.6), (0, 6.65)], 56, .1)); K.add('o', 'brass', torus(.62, .05, 56), T(0, 0, 5.24)); K.add('o', 'brass', torus(1.05, .045, 64), T(0, 0, 2.6)); K.add('o', 'copper', lathe([(.3, .75), (.55, .2), (.6, .18), (.48, .7)], 40, .02)); K.add('o', 'brass', torus(.36, .07, 40), T(0, -.98, 3.7) @ R('X', 86)); K.add('o', 'pblue', ball(.34, 32, sz=.4), T(0, -.95, 3.7) @ R('X', 86))
    for i in range(3):
        a = i * 120 + 30; q = fillet([(.75, 2.2), (1.9, .9), (1.95, 0), (1.55, .0), (.7, 1.0)], .25, 6); V = np.concatenate([np.c_[q[:, 0], np.full(len(q), s * .07), q[:, 1]] for s in (-1, 1)]); n = len(q); F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [((i_ + 1) % n, i_, n + i_, n + (i_ + 1) % n) for i_ in range(n)]; K.add('o', 'pred', (V, F), R('Z', a))
    put('raketa', K, (1.7, 13.6, 0), 0)
    # plant in clay pot
    K = Kit(); K.add('o', 'clay', lathe([(0, 0), (1.2, 0), (1.6, 2.2), (1.8, 2.25), (1.85, 2.9), (1.65, 2.95), (1.6, 2.5), (0, 2.45)], 64, .08)); K.add('o', 'soil', lathe([(0, 2.62), (1.6, 2.55)], 40, 0)); rg = np.random.default_rng(2)
    for i in range(26):
        a = rg.uniform(0, 2 * pi); l = rg.uniform(2.2, 4.6); e = rg.uniform(.35, 1.25); t = np.linspace(0, 1, 22); h = np.array([math.cos(a), math.sin(a), 0]); P = np.array([0, 0, 2.5]) + h * (l * math.cos(e) * t)[:, None] + np.array([0, 0, 1.]) * (l * math.sin(e) * t - l * .55 * t ** 2.4)[:, None]; w = .42 * np.sin(pi * np.clip(t, .02, .98)) ** .6 + .03; tg = np.gradient(P, axis=0); nn = np.cross(np.cross(tg, (0, 0, 1)), tg); K.add('o', 'leaf', ribbon(P, nn, w, .025))
    put('gul', K, (-17.4, 12.5, 0))
    # small things on the desk
    one('gildirak1', [('brass', gear(1.5, .26, 18), T(0, 0, .13))], (-4.6, 3.6, 0), 10); one('gildirak2', [('copper', gear(.95, .22, 14), T(0, 0, .11))], (-3.9, 4.6, .26), 33); one('gildirak3', [('steel', gear(2.3, .3, 24), T(0, 0, 2.2) @ R('X', 78))], (10.6, 9.9, .15), -28); one('gildirak4', [('brass', gear(.62, .16, 12), T(0, 0, .08))], (5.4, .3, 0), 10)
    K = Kit(); [K.add('o', m, g_, T(0, 0, .19) @ R('Y', 90)) for m, g_ in pencil(5.4, .19, 'pred', 'pyel')]; put('qalam', K, (5.0, 4.0, 0), 14)
    K = Kit(); K.add('o', 'woodl', lathe([(0, 0), (.85, 0), (.88, .1), (.55, .32), (.55, 1.7), (.88, 1.92), (.85, 2.02), (0, 2.02)], 56, .04)); hl = np.linspace(0, 1, 1500); K.add('o', 'thread', tube(np.stack([(.70 + .07 * np.sin(hl * pi)) * np.cos(hl * 2 * pi * 26), (.70 + .07 * np.sin(hl * pi)) * np.sin(hl * 2 * pi * 26), .36 + 1.3 * hl], 1), .032, 6)); K.add('o', 'thread', lathe([(.55, .34), (.69, .36), (.75, 1.0), (.69, 1.66), (.55, 1.68)], 40, 0)); put('galtak', K, (6.4, 4.7, 0))
    rg = np.random.default_rng(11)
    for i, (x, y) in enumerate(((-4.3, -2.7), (4.3, -1.6), (-6.4, .4), (7.4, 1.6), (-1.7, 5.7), (4.6, 7.4))):
        if i % 2: one(f'gayka{i}', [('steel', lathe([(.15, .02), (.17, .0), (.30, .0), (.32, .02), (.32, .20), (.30, .22), (.17, .22), (.15, .20), (.15, .02)], 6 * 1, 0) if False else gear(.32, .2, 6, .55), T(0, 0, .1))], (x, y, 0), 40 * i)
        else: hx = np.linspace(0, 1, 260); one(f'vint{i}', [('steel', lathe([(0, -.16), (.2, -.15), (.24, -.05), (.24, .0), (.10, .02), (.10, .95), (.02, 1.12), (0, 1.13)], 28, .02), T(0, 0, .22) @ R('Y', 96)), ('steel', tube(np.stack([.105 * np.cos(hx * 60), .105 * np.sin(hx * 60), .15 + .85 * hx], 1), .02, 5), T(0, 0, .22) @ R('Y', 96))], (x, y, 0), 70 * i + 20)
    # blueprint under the robot
    nx, ny = 90, 64; W_, H_ = 13.5, 9.5; u, v = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny), indexing='ij'); X = (u - .5) * W_; Y = (v - .5) * H_; e = np.clip((u - .86) / .14, 0, 1); Z = .018 + e ** 2 * .75 + .010 * np.sin(X * 1.7 + Y) + np.clip((.10 - v) / .10, 0, 1) ** 2 * .04 + .006; X = X - e ** 2 * .35
    me = bpy.data.meshes.new('chizma'); me.from_pydata(np.stack([X, Y, Z], -1).reshape(-1, 3).tolist(), [], grid(nx, ny)); uv = me.uv_layers.new(name='UVMap'); li = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', li); uv.data.foreach_set('uv', np.stack([u, v], -1).reshape(-1, 2)[li].ravel()); me.materials.append(M['blue']); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); ob = obj('E_chizma', me, None, col); ob.location = (.4, 3.4, 0); ob.rotation_euler = (0, 0, math.radians(-9)); O['chizma'] = ob
    return O, M, col
def lights(col):
    from mathutils import Vector
    def L(name, ty, p, t, e, c, **k):
        l = bpy.data.lights.new(name, ty); l.energy = e; l.color = c; [setattr(l, a, b) for a, b in k.items()]; o = bpy.data.objects.new(name, l); col.objects.link(o); o.location = p; o.rotation_euler = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); return o
    S_ = dict(quyosh=L('Quyosh', 'SUN', (-22, -13, 20), (0, 0, 2.5), 6.4, (1., .74, .44), angle=math.radians(2.2)), osmon=L('Osmon_nuri', 'AREA', (-13, -13, 13), (0, 0, 4), 1500, (.62, .82, 1.), shape='DISK', size=10), kontur=L('Kontur', 'AREA', (9, 15, 13), (0, 1, 5), 4600, (1., .70, .40), shape='DISK', size=5), tolgin=L('Toldiruvchi', 'AREA', (14, -10, 6), (0, 0, 4), 1000, (.70, .88, 1.), shape='DISK', size=9))
    # window cross between the sun and the desk: soft muntin shadows
    d = np.array([-22, -13, 17.5]); d = d / np.linalg.norm(d); K = Kit(); X = aim(np.array([0, 2, 2.]) + d * 34, d, (0, 0, 1))
    for x in (-13, -4.4, 4.4, 13): K.add('o', 'x', rbox(.6, 40, .3, .05), X @ T(x, 0, 0))
    for y in (-15, -5, 5, 15): K.add('o', 'x', rbox(44, .6, .3, .05), X @ T(0, y, 0))
    for sx in (-1, 1): K.add('o', 'x', rbox(30, 60, .3, .05), X @ T(sx * 28.5, 0, 0)); 
    ob = obj('E_deraza_soya', to_mesh('soya', K.p['o'], dict(x=plain('soya', (.02,) * 3, 1.))), None, col); ob.visible_camera = False; ob.visible_glossy = False; ob.visible_diffuse = False
    w = bpy.data.worlds.new('Dunyo'); bpy.context.scene.world = w; w.node_tree.nodes['Background'].inputs[0].default_value = (.30, .42, .50, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .34; return S_
