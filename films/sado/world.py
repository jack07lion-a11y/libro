"""The mountain pass: flagstone ledge, bronze gong, karst pillars, sea of cloud, sky. Child stands on z=0, abyss is +x."""
from core import *
GX, GZ, GR = -2.6, 2.20, 1.98            # gong: plane, centre height, radius (front face looks +x)
HANG = 4.72
def edge(a):  # ledge outline radius by angle
    p = np.stack([np.cos(a) * 1.3, np.sin(a) * 1.3, 0 * a], -1); r = 1 / (np.abs(np.cos(a) / np.where(np.cos(a) > 0, 3.3, 7.5)) ** 3 + np.abs(np.sin(a) / 5.2) ** 3) ** (1 / 3); return r + .30 * noise3(p, 1.) + .16 * noise3(p, 3.1)
def rockmat(name, a, b, snow=.5, sc=1.):
    g = G(name); p = g.attr('rest', 'Vector'); n = g.noise(p, 1.1 * sc, 7, .62); m = g.noise(p, 6 * sc, 6, .65); st = g.noise(g.n('Mapping', 0, None, Vector=p, Scale=(.5 * sc, .5 * sc, 5 * sc)), 1., 5); c = g.mix(g.ramp(n, .35, .65), a, b); c = g.mix(.45, c, g.mix(st, (.45, .45, .5), (1.5, 1.4, 1.3)), 'MULTIPLY')
    nz = g.n('SeparateXYZ', 2, None, Vector=g.n('NewGeometry', 'Normal', None)); s = g.ramp(g.math('ADD', nz, g.math('MULTIPLY', g.math('SUBTRACT', n, .5), .9)), 1 - snow * .55, 1 - snow * .35); c = g.mix(s, c, (.80, .84, .90))
    g.bsdf(Base_Color=c, Roughness=.9, Specular_IOR_Level=.25, Normal=g.bump(g.math('ADD', m, g.math('MULTIPLY', st, .5)), .7, .10 / sc)); return g.m
def paving():
    g = G('paving'); p = g.attr('rest', 'Vector'); w = g.n('VectorMath', 0, dict(operation='ADD'), i0=p, i1=g.n('VectorMath', 0, dict(operation='SCALE'), i0=g.noise(p, 1.6, 3, what='Color'), Scale=.35))
    e = g.n('TexVoronoi', 0, dict(feature='DISTANCE_TO_EDGE', voronoi_dimensions='2D'), Vector=w, Scale=1.15, Randomness=.8); cell = g.n('TexVoronoi', 1, dict(voronoi_dimensions='2D'), Vector=w, Scale=1.15, Randomness=.8)
    gap = g.ramp(e, .012, .045); n = g.noise(p, 4, 7, .6); f = g.noise(p, 34, 5, .6); v = g.n('SeparateColor', 0, None, i0=cell); c = g.mix(v, (.115, .108, .108), (.235, .205, .180)); c = g.mix(.6, c, g.mix(n, (.45, .45, .48), (1.55, 1.5, 1.45)), 'MULTIPLY'); c = g.mix(g.ramp(g.noise(p, 2.3, 5), .56, .72, 0, .6), c, (.085, .095, .045)); c = g.mix(gap, (.03, .028, .026), c)
    # wind-blown snow: gathers in gaps and away from the worn path
    x, y, z = g.n('SeparateXYZ', None, None, Vector=p).outputs; path = g.ramp(g.math('ABSOLUTE', y), .5, 2.8); sn = g.math('ADD', g.math('ADD', g.math('MULTIPLY', path, .20), g.noise(p, 1.3, 6, .6)), g.math('MULTIPLY', g.math('SUBTRACT', 1., gap), .10)); s = g.ramp(sn, .60, .70); c = g.mix(s, c, (.80, .85, .92))
    h = g.math('ADD', g.math('ADD', g.math('MULTIPLY', gap, 1.), g.math('MULTIPLY', n, .5)), g.math('ADD', g.math('MULTIPLY', f, .13), g.math('MULTIPLY', s, .8))); rg = g.math('SUBTRACT', .80, g.math('MULTIPLY', g.ramp(n, .45, .7), .32))
    g.bsdf(Base_Color=c, Roughness=g.mix(s, rg, .7), Normal=g.bump(h, .8, .022)); return g.m
def bronze():
    g = G('bronze'); p = g.attr('rest', 'Vector'); x, y, z = g.n('SeparateXYZ', None, None, Vector=p).outputs; r = g.math('SQRT', g.math('ADD', g.math('POWER', y, 2.), g.math('POWER', z, 2.))); a = g.math('ARCTAN2', z, y)
    ham = g.n('TexVoronoi', 0, dict(feature='SMOOTH_F1'), Vector=p, Scale=9.); n = g.noise(p, 2.2, 7, .62); fine = g.noise(p, 40, 4)
    # engraved band: eight-fold interlace between two rings
    M = g.math; band = M('MULTIPLY', g.ramp(r, 1.06, 1.08), g.ramp(r, 1.46, 1.44)); u = M('MULTIPLY', a, 12.); q = M('MULTIPLY', M('SUBTRACT', r, 1.26), 15.); w1 = M('ABSOLUTE', M('SUBTRACT', q, M('MULTIPLY', M('SINE', u), 2.0))); w2 = M('ABSOLUTE', M('ADD', q, M('MULTIPLY', M('SINE', u), 2.0))); w3 = M('ABSOLUTE', M('SUBTRACT', M('ABSOLUTE', q), 2.6)); d = M('MINIMUM', M('MINIMUM', w1, w2), w3); orn = M('MULTIPLY', band, g.ramp(d, .50, .28))
    pat = g.ramp(M('ADD', n, M('MULTIPLY', M('SUBTRACT', 1., orn), M('MULTIPLY', band, .16))), .50, .74); c = g.mix(g.noise(p, 5, 5), (.60, .30, .105), (.86, .52, .20)); c = g.mix(pat, c, (.10, .085, .055)); c = g.mix(M('MULTIPLY', g.ramp(g.noise(p, 3.1, 6), .58, .74), .5), c, (.10, .20, .16))
    h = M('ADD', M('ADD', M('MULTIPLY', ham, 1.1), M('MULTIPLY', orn, .8)), M('MULTIPLY', fine, .08)); g.bsdf(Base_Color=c, Metallic=g.math('SUBTRACT', 1., g.math('MULTIPLY', pat, .45)), Roughness=M('ADD', .27, M('MULTIPLY', pat, .35)), Normal=g.bump(h, .55, .020)); return g.m
def wood():
    g = G('wood'); p = g.attr('rest', 'Vector'); q = g.n('Mapping', 0, None, Vector=p, Scale=(9, 9, .9)); n = g.noise(q, 1., 6, .65, dist=.6); cr = g.noise(g.n('Mapping', 0, None, Vector=p, Scale=(26, 26, 1.)), 1., 3); c = g.mix(n, (.050, .020, .012), (.215, .085, .040)); c = g.mix(g.ramp(cr, .60, .68), c, (.018, .010, .008)); worn = g.ramp(g.noise(p, 3, 6), .56, .66, 0, .5); c = g.mix(worn, c, (.15, .10, .07))
    nz = g.n('SeparateXYZ', 2, None, Vector=g.n('NewGeometry', 'Normal', None)); s = g.ramp(g.math('ADD', nz, g.math('MULTIPLY', g.noise(p, 3, 4), .4)), .95, 1.1); c = g.mix(s, c, (.80, .85, .92)); g.bsdf(Base_Color=c, Roughness=.68, Normal=g.bump(g.math('SUBTRACT', n, g.math('MULTIPLY', g.ramp(cr, .58, .68), .8)), .6, .012)); return g.m
def cloth_mat(name, col, trim=(.75, .52, .22), sc=120.):
    g = G(name); p = g.attr('uvw', 'Vector'); x, y, z = g.n('SeparateXYZ', None, None, Vector=p).outputs; M = g.math; w1 = M('SINE', M('MULTIPLY', M('ADD', x, M('ABSOLUTE', M('SUBTRACT', M('FRACT', M('MULTIPLY', y, sc * .16)), .5))), sc * 6.283 * .16)); w = M('MULTIPLY', M('ADD', w1, 1.), .5); n = g.noise(p, 14, 5); c = g.mix(n, [a * .75 for a in col], [min(a * 1.3, 1) for a in col]); c = g.mix(M('MULTIPLY', g.ramp(w, .55, 0.), .5), c, [a * .35 for a in col]); st = g.attr('trim', 'Fac'); c = g.mix(st, c, trim)
    b = g.bsdf(False, Base_Color=c, Roughness=.85, Sheen_Weight=.6, Sheen_Roughness=.35, Sheen_Tint=(1, .8, .7), Normal=g.bump(M('ADD', w, M('MULTIPLY', g.noise(p, 90, 3), .5)), .7, .004)); t = g.n('BsdfTranslucent', 0, None, Color=c); return g.surf(g.n('MixShader', 0, None, i0=.16, i1=b, i2=t))
def rest(o, v=None): attr(o, 'rest', np.array([a.co for a in o.data.vertices]) if v is None else v)
def cxyz(g, s): s.wc = g.n('CombineXYZ', None, None); return s.wc.outputs[0]
class World:
    def __init__(s):
        s.obj = {}; put = lambda n, vf, m, r=None: (lambda o: (rest(o, vf[0] if r is None else r), s.obj.__setitem__(n, o), o)[2])(mesh(n, *vf, m)); rng = np.random.default_rng(2)
        rock = rockmat('rock', (.105, .100, .105), (.27, .24, .215), .55); pil = rockmat('pillar', (.10, .11, .115), (.30, .27, .25), .62, .16); wd = wood(); br = bronze()
        # ledge: polar sheet, flat top rolling over into a cliff
        a = np.linspace(-np.pi, np.pi, 420, endpoint=False); k = np.r_[np.linspace(.004, .93, 70), np.linspace(.94, 1.06, 22), 1.06 + np.linspace(.02, 1, 40) ** 1.3 * .5]; R = edge(a); A, K = np.meshgrid(a, k); r = K * R; x, y = r * np.cos(A), r * np.sin(A); p = np.stack([x, y, 0 * x], -1); dn = np.clip(K - .965, 0, None); z = -.35 * ss(dn / .05) - 26 * np.clip(dn - .03, 0, None) ** 1.05; q = np.stack([x, y, z], -1); rough = ss((K - .93) / .08); walk = 1 - ss((np.abs(y) - 1.6) / .8) * 1.; q[..., 2] += (.035 * fbm(p + 3, .9, 3) * (1 - walk) + .10 * rough * fbm(q, 2.2, 4)); q[..., :2] *= (1 + .10 * rough * fbm(q * [1, 1, .35] + 9, 1.1, 5))[..., None]
        put('ledge', (q.reshape(-1, 3), tube_faces(len(k), len(a))[:, ::-1]), paving()); o = s.obj['ledge']; o.data.materials.append(rock); mi = np.zeros(len(o.data.polygons), np.int32); mi[(len(a) * 72):] = 1; o.data.polygons.foreach_set('material_index', mi)
        # stones along the rim
        B = []; V, F = sphere(20)
        for i in range(70):
            t = rng.uniform(-np.pi, np.pi); rr = edge(np.array([t]))[0] * rng.uniform(.86, .985); c = np.array([rr * np.cos(t), rr * np.sin(t), 0]); 
            if (c[0] > 1.2 and abs(c[1] - .2) < 1.9) or abs(c[0] - GX) < .9: continue
            sz = rng.gamma(2.2, .075) + .04; w = V * (1 + .30 * fbm(V + i * 3.1, 1.1, 3))[:, None] * sz * rng.uniform(.7, 1.25, 3) * [1, 1, .72]; B.append((w @ euler(rng.uniform(0, 6)).T + c + [0, 0, sz * .22], F))
        put('stones', join(B), rock)
        # gong: rim, flat, raised boss; stored about its centre with x as axis
        pf = np.array([(1e-4, .20), (.10, .197), (.22, .180), (.32, .145), (.39, .095), (.43, .062), (.48, .052)] + [(x, .050) for x in np.linspace(.54, 1.00, 16)] + [(1.03, .062), (1.05, .062), (1.08, .050)] + [(x, .050) for x in np.linspace(1.12, 1.42, 10)] + [(1.45, .062), (1.475, .062), (1.50, .050)] + [(x, .048) for x in np.linspace(1.54, 1.80, 10)] + [(1.86, .042), (1.92, .020), (1.96, -.02), (1.98, -.07), (1.98, -.20), (1.95, -.215), (1.93, -.20), (1.92, -.08), (1.86, -.02), (1.6, .0), (.5, .0), (1e-4, .0)]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pf, axis=0), axis=1))]; g = PchipInterpolator(d, pf)(np.unique(np.r_[d, np.linspace(0, d[-1], 200)])); vf = lathe(g, 200, 'x'); s.gv = vf[0]; s.gong = put('gong', vf, br)
        # frame
        def post(y, h, w): v, f = rbox((w, w, h), .035, 12); v = v * (1 - .10 * (v[:, 2:] / h + .5) * [1, 1, 0]) + [GX, y, h / 2]; return v, f
        def beam(z, l, w, hh, bend): v, f = rbox((w, l, hh), .035, 24); u = v[:, 1] / (l / 2); v[:, 2] += z + bend * np.abs(u) ** 3.2; return v + [GX, 0, 0], f
        grain = lambda v, f, ax: (v, f)
        W = [post(-2.45, 5.0, .36), post(2.45, 5.0, .36)]; v, f = join(W); put('posts', (v, f), wd)
        W = [beam(HANG + .22, 6.7, .36, .34, .42), beam(HANG + .48, 7.3, .62, .12, .52)] + [(lambda q: (q[0] @ rot((1, 0, 0), y * .78).T + [GX, y * 2.02, HANG - .28], q[1]))(rbox((.16, .16, .95), .02, 5)) for y in (-1, 1)]; v, f = join(W); put('beams', (v, f), wd, v[:, [0, 2, 1]])
        st = [(lambda q: (q[0] * (1 + .05 * fbm(q[0] + y, 2, 3))[:, None] + [GX, y, .10], q[1]))(rbox((.66, .66, .36), .06, 12)) for y in (-2.45, 2.45)]; put('bases', join(st), rock)
        rp = G('rope'); p = rp.attr('rest', 'Vector'); xx, yy, zz = rp.n('SeparateXYZ', None, None, Vector=p).outputs; tw = rp.math('SINE', rp.math('MULTIPLY', rp.math('ADD', zz, rp.math('MULTIPLY', rp.math('ADD', xx, yy), .7)), 110.)); rp.bsdf(Base_Color=rp.mix(rp.ramp(tw, -1, 1), (.10, .065, .035), (.42, .31, .19)), Roughness=.9, Normal=rp.bump(tw, .8, .01)); s.rope = rp.m
        T = []
        for y in (-.72, .72):
            zt = np.sqrt(1.90 ** 2 - y * y); T.append(tube([[-.06, y, zt - .03], [-.05, y, zt + .2], [0, y * 1.02, HANG - GZ + .05]], .034, 10)); 
            for dz in (-.02, .045, .11): c = np.linspace(0, 6.4, 40); T.append(tube(np.stack([.215 * np.cos(c), y * 1.02 + dz * 1.0 + 0 * c, HANG - GZ + .22 + .205 * np.sin(c)], 1), .036, 8))
        s.rv = join(T); s.ropes = put('ropes', s.rv, rp.m); s.rv = s.rv[0]
        rg = []                                          # bronze caps
        for y in (-2.45, 2.45): v, f = rbox((.42, .42, .16), .03, 5); rg.append((v + [GX, y, .62], f)); rg.append((v * [.96, .96, 1] + [GX, y, 4.35], f))
        v, f = join(rg); put('caps', (v, f), br, v * [0, 1, 1])
        # bunting
        s.fl = []; P0, P1 = np.array([GX, -2.45, 4.9]), np.array([2.0, -4.3, 3.1]); s.bP = (P0, P1); v, f = rbox((.12, .12, 3.4), .03, 6); put('pole', (v + [2.0, -4.3, 1.55], f), wd); s.brope = put('brope', tube(s.bline(np.linspace(0, 1, 40), 0), .011, 6), rp.m); n = 13; cols = [(.52, .045, .03), (.62, .36, .05), (.05, .20, .22), (.60, .52, .42)]; cm = [cloth_mat('fl%d' % i, c, c, 60) for i, c in enumerate(cols)]
        s.fu = np.stack(np.meshgrid(np.linspace(0, 1, 12), np.linspace(-1, 1, 7), indexing='ij'), -1).reshape(-1, 2)
        for i in range(n): o = mesh('flag%d' % i, np.random.rand(84, 3), tube_faces(12, 7, False), cm[i % 4]); attr(o, 'uvw', np.c_[s.fu * [.5, .2], 0 * s.fu[:, 0]] + i); attr(o, 'trim', 0 * s.fu[:, 0]); s.fl.append(o)
        # karst pillars rising from the cloud
        P = []; pr = [(48, 6, 4.2, 1.5), (52, -26, 5, 9), (66, 52, 6, 11), (74, 9, 5, 5), (88, 72, 8, 21), (104, -14, 8, 17), (112, 46, 7, 12), (120, 98, 11, 30), (130, -66, 13, 34), (150, 78, 9, 23), (178, 22, 12, 21), (190, -40, 16, 40), (40, 62, 4, 4)]
        for i, (x, y, r, h) in enumerate(pr):
            a = np.linspace(0, 2 * np.pi, 110, endpoint=False); t = np.linspace(0, 1, 130); A, T = np.meshgrid(a, t); H = h + 45; z = -45 + H * (1 - (1 - T) ** 1.); ra = r * np.clip(1.0 - T ** 9, 0, 1) ** .55 * (1.12 - .35 * T); u = np.stack([np.cos(A), np.sin(A), T * H / r / 1.3], -1); n = fbm(u + i * 5.3, 1.1, 5); rid = 1 - np.abs(fbm(u * [1.6, 1.6, .22] + i * 3.7, 1.7, 4)); ra = ra * (1 + .30 * n + .22 * (rid - .7)); q = np.stack([x + ra * np.cos(A), y + ra * np.sin(A), z + .8 * n * T * r * .2], -1); P.append((q.reshape(-1, 3), tube_faces(130, 110)[:, ::-1] if False else tube_faces(130, 110)))
        put('pillars', join(P), pil)
        # far range
        u = np.linspace(0, 1, 330); X = 190 + 620 * u ** 1.3; Y = np.linspace(-1, 1, 900); X, Yn = np.meshgrid(X, Y, indexing='ij'); y = Yn * (X * 2.0 + 260); p = np.stack([X, y, 0 * X], -1); rg = 0; amp = 1.; w = 1.
        for o in range(7): n = 1 - np.abs(noise3(p + [31. * o, 17 * o, 5 * o], .0075 * 2 ** o)) * 1.6; n = np.clip(n, 0, 1) ** 2; rg = rg + n * amp * w; w = np.clip(n * 1.3, 0, 1); amp *= .5
        z = -70 + 118 * (rg / 1.35) * (.45 + .75 * ss((X - 190) / 330)); put('range', (np.stack([X, y, z], -1).reshape(-1, 3), tube_faces(330, 900, False)), rockmat('far', (.10, .115, .14), (.24, .23, .24), .85, .03))
        # sea of cloud
        a = np.linspace(-1.75, 1.75, 520); r = 7 * (900 / 7) ** np.linspace(0, 1, 420); Rr, A = np.meshgrid(r, a, indexing='ij'); s.cx = np.stack([Rr * np.cos(A), Rr * np.sin(A), 0 * A], -1).reshape(-1, 3); s.cr = Rr.ravel(); g = G('cloud'); b = g.n('BsdfDiffuse', 0, None, Color=(.93, .93, .95)); t = g.n('BsdfTranslucent', 0, None, Color=(.95, .92, .92)); m = g.n('MixShader', 0, None, i0=.35, i1=b, i2=t); g.surf(m); s.cloud = mesh('cloud', s.cx, tube_faces(420, 520, False), g.m)
        # steps the mother climbs
        S = []
        for i in range(7): v, f = rbox((.62, 1.9, .30), .035, 14); v = v + .016 * fbm(v + i, 3, 3)[:, None]; S.append((v + [3.62 + .52 * i, .5 + .05 * i, -.20 - .24 * i], f))
        put('steps', join(S), rock)
        # sky, sun
        S = bpy.context.scene; W = s.w = bpy.data.worlds.new('sky'); S.world = W; W.use_nodes = True; W.cycles.sampling_method = 'MANUAL'; W.cycles.sample_map_resolution = 128; t = W.node_tree; t.nodes.clear(); g = object.__new__(G); g.t = t; g.out = t.nodes.new('ShaderNodeOutputWorld'); s.fog = Fog()
        dr = g.n('TexCoord', 0, None); dr = t.nodes[-1].outputs['Generated']; z = g.n('SeparateXYZ', 2, None, Vector=dr); s.sk = {}
        def col(n): q = t.nodes.new('ShaderNodeRGB'); s.sk[n] = q.outputs[0]; return q.outputs[0]
        def val(n): q = t.nodes.new('ShaderNodeValue'); s.sk[n] = q.outputs[0]; return q.outputs[0]
        c = g.mix(g.ramp(z, -.05, .55), col('hor'), col('zen')); amb = g.mix(g.ramp(z, -.5, .7), col('alow'), col('ahigh')); v = g.n('VectorMath', 0, dict(operation='ADD'), i0=g.n('VectorMath', 0, dict(operation='SCALE'), i0=dr, Scale=2500.), i1=cxyz(g, s)); grp = t.nodes.new('ShaderNodeGroup'); grp.node_tree = s.fog.g; t.links.new(v, grp.inputs[0])
        # wisps of high cloud
        ws = g.ramp(g.noise(g.n('Mapping', 0, None, Vector=dr, Scale=(1.6, 1.6, 9.)), 1.6, 7, .6, dist=.4), .48, .74, 0, .65); c = g.mix(g.math('MULTIPLY', ws, val('wisp')), c, col('wc')); dc = g.math('MAXIMUM', g.n('VectorMath', 1, dict(operation='DOT_PRODUCT'), i0=dr, i1=tuple(norm([.93, .30, .165]))), 0.); c = g.mix(g.math('MULTIPLY', g.math('ADD', g.math('POWER', dc, 9000.), g.math('MULTIPLY', g.math('POWER', dc, 260.), .10)), val('disc')), c, (14., 8., 3.6), 'ADD')
        cc = g.mix(grp.outputs[0], c, grp.outputs[1]); lp = t.nodes.new('ShaderNodeLightPath'); f = g.mix(lp.outputs['Is Camera Ray'], amb, cc); bg = g.n('Background', 0, None, Color=f); t.links.new(bg, g.out.inputs[0])
        l = bpy.data.lights.new('sun', 'SUN'); l.angle = .02; s.sun = link(bpy.data.objects.new('sun', l)); s.sd = norm([.93, .30, .165])
        from mathutils import Vector; s.sun.rotation_euler = Vector(-s.sd).to_track_quat('-Z', 'Y').to_euler()
        s.light = {}
        for n in ('key', 'rim', 'fill'): l = bpy.data.lights.new(n, 'AREA'); s.light[n] = link(bpy.data.objects.new(n, l))
        for o in ('range', 'cloud', 'pillars'): s.obj.get(o, s.cloud).visible_diffuse = True
    def bline(s, u, t): P0, P1 = s.bP; q = P0 + (P1 - P0) * np.asarray(u)[:, None]; q[:, 2] -= 4 * .55 * u * (1 - u); q[:, 0] -= (.10 * np.sin(1.9 * t) + .1) * np.sin(np.pi * u); return q
    COLD = dict(rho=.042, h0=-.4, H=3.2, roll=3.4, glow=.0, near=1.5, max=1., low=(.050, .088, .135), high=(.100, .150, .215), suncol=(1, .55, .28), hor=(.12, .18, .25), zen=(.035, .06, .11), alow=(.025, .04, .06), ahigh=(.095, .15, .24), wc=(.2, .25, .33), wisp=.3, disc=0., sun=0., scol=(1., .60, .34))
    WARM = dict(rho=.0095, h0=-7.5, H=4.0, roll=5., glow=1.35, near=2., max=1., low=(.46, .27, .21), high=(.30, .33, .46), suncol=(1, .52, .22), hor=(.92, .45, .24), zen=(.09, .18, .40), alow=(.16, .11, .09), ahigh=(.21, .27, .42), wc=(1.1, .60, .38), wisp=1., disc=1., sun=3.7, scol=(1., .62, .36))
    def state(s, p, t, cam, **ov):
        c = {k: np.asarray(s.COLD[k], float) * (1 - p) + np.asarray(s.WARM[k], float) * p for k in s.COLD}; c['rho'] = np.exp(np.log(s.COLD['rho']) * (1 - p) + np.log(s.WARM['rho']) * p); c.update(ov)
        s.fog.set(cam=cam, sun=s.sd, time=t, **{k: c[k] for k in ('rho', 'h0', 'H', 'roll', 'glow', 'near', 'max', 'low', 'high', 'suncol')})
        for k, q in s.sk.items(): q.default_value = float(c[k]) if np.ndim(c[k]) == 0 else (*[float(a) for a in c[k]], 1)
        for i in range(3): s.wc.inputs[i].default_value = float(cam[i])
        s.sun.data.energy = float(c['sun']); s.sun.data.color = tuple(c['scol'])
    def lamp(s, n, pos, to, e, size, col):
        from mathutils import Matrix, Vector; o = s.light[n]; o.data.energy = float(e); o.data.size = float(size); o.data.color = tuple(col); o.matrix_world = Matrix.Translation(pos) @ (Vector(to) - Vector(pos)).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); o.hide_render = bool(e <= 0)
    def clouds(s, t, wave=None):
        p = s.cx * [1, 1, 0]; q = p + [t * .35, t * .1, t * .22]; r = s.cr; sc = np.clip(r / 60, .55, 5)                      # larger billows far away
        n = 0
        for i, (f, a) in enumerate(((.050, 1.), (.11, .55), (.24, .28), (.5, .13))): n = n + a * (1 - np.abs(noise3(q + i * 11.7, f))) * np.clip(2.2 - r * f / 9, 0, 1)
        z = -11.5 + 3.4 * n * (.8 + r / 260)
        if wave is not None and wave > 0: R = 3 + 46 * wave; z = z + 3.6 * np.exp(-((r - R) / (4 + 5 * wave)) ** 2) * np.exp(-wave * .35) - 2.6 * ss((R - r) / 12)
        return np.c_[p[:, :2], z]
    def flags(s, t, wind):
        o = {'brope': tube(s.bline(np.linspace(0, 1, 40), t), .011, 6)[0]}; n = len(s.fl); a, b = s.fu.T
        for i, f in enumerate(s.fl):
            u = np.array([(i + .7) / (n + .4)]); c = s.bline(u, t)[0]; d = norm(s.bline(u + .01, t)[0] - c); w = .17 * (1 - a); ph = i * 1.7; bl = np.clip(wind * (1 + .25 * np.sin(t * 2.3 + ph)), 0, 1.6); ang = 1.15 * np.tanh(bl); dn = np.array([-np.sin(ang), 0, -np.cos(ang)]); nm = np.cross(d, dn); wv = a ** 1.1 * (.05 + .05 * bl) * np.sin(6.5 * a - (5 + 5 * bl) * t + ph + b * .6); o[f.name] = c + d * (b * w)[:, None] + dn * (a * .46)[:, None] + nm * wv[:, None]
        return o
    def bell(s, t, sw=0., hum=0.):
        """t seconds since the great strike (or None); sw swing angle; hum small continuous vibration amplitude"""
        v = s.gv.copy(); r = np.linalg.norm(v[:, 1:], axis=1); x = 0
        if t is not None and t > 0: x = x + .060 * np.exp(-t * 1.5) * np.sin(r * 9 - t * 46) * ss(t * 11 - r) * (1 - .5 * r / GR)
        if hum: x = x + hum * np.cos(r * 9)
        v[:, 0] += x; R = rot((0, 1, 0), sw); piv = np.array([0, 0, HANG - GZ]); T = lambda q: (q - piv) @ R.T + piv + [GX, 0, GZ]; return {'gong': T(v), 'ropes': T(s.rv)}
    def finish(s):
        for m in bpy.data.materials:
            if m.use_nodes and any(n.type == 'OUTPUT_MATERIAL' and n.inputs[0].is_linked for n in m.node_tree.nodes): s.fog.wrap(m)
