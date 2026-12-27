"""Qasr sahnasi: hammasini yig'adi. step(t) - vaqt bo'yicha harakat."""
import numpy as np, time, sys
from lib import *; import jmats, palace, garden as ga, clouds
from mathutils import Vector
CAM = np.array([-61., -1012., 6.6]); LOOK = np.array([-24., 0., 206.]); LENS = 27.; S = {}
def world(sky='sky'):
    s = bpy.context.scene; w = bpy.data.worlds.new('osmon'); s.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); N = lambda k, **p: [setattr(n := t.nodes.new('ShaderNode' + k), a, b) for a, b in p.items()] and n or t.nodes.new('ShaderNode' + k)
    Z = np.load(W + f'/{sky}.npz'); im = lambda n, a: image(n, a.astype('f4')); a0, a1, e0, e1 = np.radians(clouds.WIN); g = G.__new__(G); g.t = t; g.out = t.nodes.new('ShaderNodeOutputWorld')
    d = g.n('TexCoord', 0); x, y, z = g.n('SeparateXYZ', None, None, Vector=d).outputs; az = g.math('ARCTAN2', x, y); el = g.math('ARCSINE', z)
    def smpl(i, u, v): n = t.nodes.new('ShaderNodeTexImage'); n.image = i; n.extension = 'EXTEND'; g.set(n.inputs[0], g.n('CombineXYZ', 0, None, X=u, Y=v)); return n.outputs[0]
    win = smpl(im('win', Z['win']), g.math('DIVIDE', g.math('SUBTRACT', az, a0), a1 - a0), g.math('DIVIDE', g.math('SUBTRACT', el, e0), e1 - e0)); ful = smpl(im('ful', Z['full']), g.math('ADD', g.math('DIVIDE', az, TAU), .5), g.math('ADD', g.math('DIVIDE', el, np.pi), .5))
    ins = g.math('MULTIPLY', g.math('LESS_THAN', g.math('ABSOLUTE', az), a1), g.math('LESS_THAN', el, e1)); c = g.mix(ins, ful, win); t.links.new(g.n('Background', 0, None, Color=c, Strength=g.n('MapRange', 0, None, Value=g.n('LightPath', 0), To_Min=.72, To_Max=1.)), g.out.inputs[0]); w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 512
def light(name, rot, e, col, ang):
    l = bpy.data.objects.new(name, bpy.data.lights.new(name, 'SUN')); l.data.energy = e; l.data.angle = ang; l.data.color = col; l.rotation_euler = rot; bpy.context.scene.collection.objects.link(l)
def build(q=1.):
    t0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; R = jmats.all(); PO = palace.build(R, 46.); pc = bpy.data.collections.new('qasr'); [(pc.objects.link(o), s.collection.objects.unlink(o)) for o in PO]; s.collection.children.link(pc)
    for x, y, z, sc, a in ((-1750, 1900, 190, 1.15, .5), (1950, 2500, 260, 1.5, -.5), (3900, 5200, 500, 2.6, -.4), (-4300, 4700, 520, 2.4, .6)): e = put(None, T(x, y, z, a, sc), 'uzoq'); e.instance_type = 'COLLECTION'; e.instance_collection = pc
    world(); r = ga.rng(11)
    # yer
    tm = ga.terrain(CAM); g = put(tm.data('yer', [ga.m_ground()]), name='yer'); v = np.concatenate(tm.v); c, w = ga.river(v[:, 1]); wet = ((np.abs(v[:, 0] - c) < w + 1) & (v[:, 1] < -290) & (v[:, 1] > -1250)).astype('f4') * (v[:, 2] < ga.lev(v[:, 1]) - .9); a = g.data.attributes.new('wet', 'FLOAT', 'POINT'); a.data.foreach_set('value', wet)
    put(ga.water().data('suv', [ga.m_water()]), name='suv'); put(ga.falls().data('sharshara', [ga.m_falls()]), name='sharshara')
    # pog'ona devorlari: marmar va oltin
    m = M(); I = jmats.I
    for (y, h1), (_, h0) in zip(ga.STEP[1:], ga.STEP[:-1]):
        c, w = map(float, ga.river(np.array(y + 1.)))
        for sg in (-1, 1):
            x0 = c + sg * (w - .5); x1 = c + sg * 330; a, b = min(x0, x1), max(x0, x1); m.box(a, b, y - 1.2, y + 3, h1 - 2, h0 + 1.7, I['pearlvine'], 5.); m.box(a, b, y - 1.7, y + .2, h0 + 1.7, h0 + 2.5, I['gold']); palace.crest(m, a, b, y - .8, h0 + 2.5, 2.4, 110); xx = c + sg * (w + 4.5)
            m.add(S.setdefault('kp', palace.pav(5., 8., 8, 'gold', 1.6, 16, .08, seed=1)), T(xx, y, h0 + 1.7)); 
            for k in range(8): m.add(S.setdefault('kb', palace.bay(9., 6.6, 3., 2.6, 5., dep=1.0, corb=6, det=16)), T(c + sg * (w + 17 + 38 * k), y - 1.4, h1 + .6, 0, 1, max(.4, (h0 - h1 + 1.) / 7.4)))
    put(m.data('devor', [R[k] for k in jmats.ORDER]), name='devor')
    # daraxtlar: har biri boshqa urug'dan
    bark = ga.m_bark(); LF = [ga.m_leaf('barg1', (.03, .17, .015), (.16, .36, .03)), ga.m_leaf('barg2', (.02, .13, .05), (.05, .30, .10)), ga.m_leaf('barg3', (.20, .30, .03), (.50, .48, .05))]; GU = [ga.m_petal('gul1', (1., .72, .78), (.95, .30, .45)), ga.m_petal('gul2', (1., .95, .92), (.98, .82, .84)), ga.m_petal('gul3', (.92, .80, 1.), (.70, .48, .92)), ga.m_petal('gul4', (1., .90, .62), (1., .66, .26))]; ME = [ga.m_fruit((.70, .02, .02), (.95, .22, .04)), ga.m_fruit((1., .55, .06), (1., .30, .03))]
    kinds = [dict(H=17, nl=60000, blossom=.7, leaf=.34), dict(H=21, nl=46000, leaf=.40, blossom=0, fruit=70), dict(H=15, nl=85000, blossom=.93, spread=.7, leaf=.36), dict(H=24, nl=38000, blossom=.12, spread=.55, up=.5), dict(H=16, nl=70000, blossom=.85, spread=.75, up=.05, leaf=.34), dict(H=19, nl=30000, blossom=.0, fruit=60, spread=.68)]
    TR = [ga.tree(31 + i, **k).data(f'daraxt{i}', [bark, LF[i % 3], GU[(0, 0, 1, 3, 2, 0)[i]], ME[i % 2]]) for i, k in enumerate(kinds)]; CY = [ga.cypress(5 + i, 24 + 5 * i).data(f'sarv{i}', [bark, LF[1]]) for i in range(2)]
    HV = [ga.tree(71 + i, H=230, nl=90000, leaf=5.2, spread=.62, up=.15, blossom=(.0, .5)[i]).data(f'ulkan{i}', [bark, LF[0], GU[(1, 0)[i]]]) for i in range(2)]
    def free(x, y, d=6): c, w = ga.river(y); return np.abs(x - c) > w + d
    def drop(me, x, y, sc, nm, sink=.15): z = ga.ground(x, y) - sink; scatter(me, np.stack([x, y, z], -1), sc, r.uniform(0, TAU, len(x)), nm, seed=len(x))
    for i, me in enumerate(TR):
        n = int(1100 * q); x = r.uniform(-1, 1, n) * 1150; y = r.uniform(-970, 700, n); ok = free(x, y, 16) & (np.hypot(x, y) > 335) & (np.abs(x) > 60 + .05 * (y + 1010)) & (np.hypot(x - CAM[0], y - CAM[1]) > 60) & ~((y > -345) & (np.abs(x) < 80)); keep = r.random(n) < .75; ok &= keep; drop(me, x[ok], y[ok], r.uniform(.8, 1.7, ok.sum()), f'dr{i}')
    for i, me in enumerate(CY):
        y = np.repeat(np.arange(-545 + i * 13, -318, 26.), 2); sg = np.tile([-1, 1], len(y) // 2); c, w = ga.river(y); x = c + sg * (w + 13); drop(me, x, y, r.uniform(.8, .95, len(x)), f'sr{i}'); a = np.radians(np.arange(i * 5, 360, 10.)); x, y = 318 * np.cos(a), 318 * np.sin(a); k = np.abs(x) > 75; drop(me, x[k], y[k], r.uniform(.95, 1.3, k.sum()), f'sq{i}')
    for i, (x, y, sc, yaw) in enumerate(((-640, 60, 1.25, .3), (610, 160, 1.4, 1.9), (-1150, 700, 1.7, 2.2), (1240, 620, 1.5, 4.), (-480, 1000, 1.5, 5.1))): put(HV[i % 2], T(x, y, float(ga.ground(np.array(x * 1.), np.array(y * 1.))) - 3, yaw, sc))
    # yaqin daraxtlar (kadr chetida)
    for i, (k, x, y, sc) in enumerate(((2, -82, -975, 1.15), (0, 98, -930, 1.5), (4, -112, -940, 1.35), (1, 122, -905, 1.4), (2, -96, -915, 1.3), (5, 110, -960, 1.2))): put(TR[k], T(x, y, float(ga.ground(np.array(x * 1.), np.array(y * 1.))) - .2, 1.3 * i, sc))
    # o't va gullar: kameraga yaqin qalin, uzoqda siyrak
    GR = ga.m_leaf('ot', (.035, .16, .01), (.17, .36, .03), .45, .4); TF = [ga.tuft(i, 60, .34 + .1 * i).data(f'ot{i}', [GR]) for i in range(3)]; FM = [[GR, GU[0], ME[1]], [GR, GU[1], ME[1]], [GR, GU[1], ME[1]], [GR, GU[2], ME[1]], [GR, ga.m_petal('gul5', (1., .55, .50), (.80, .10, .16)), ME[1]], [GR, ga.m_petal('gul6', (.88, .93, 1.), (.38, .55, .93)), ME[1]]]; FL = [ga.flower(40 + i, (0, 1, 2, 2, 1, 0)[i]).data(f'gul{i}', FM[i]) for i in range(6)]
    def ring(n, r0, r1, pw=1.): u = r.random(n) ** pw; d = r0 * (r1 / r0) ** u; a = r.uniform(-1.0, 1.0, n); return CAM[0] + d * np.sin(a), CAM[1] - 2 + d * np.cos(a), d
    for i, me in enumerate(TF): x, y, d = ring(int(60000 * q), 1.2, 230); k = free(x, y, .6); drop(me, x[k], y[k], (.9 + d[k] / 55) * r.uniform(.7, 1.3, k.sum()), f'ot_{i}', .03)
    for i, me in enumerate(FL): x, y, d = ring(int(38000 * q), 2.2, 330, .8); p = ga.wav(x, y, 26, 60 + i, 2) + .55 * ga.wav(x, y, 7, 80 + i, 2); k = free(x, y, .9) & (p > .30 - .5 * r.random(len(x)) + (.35 if i > 3 else 0)); drop(me, x[k], y[k], (.95 + d[k] / 90) * r.uniform(.7, 1.25, k.sum()), f'gl_{i}', .02)
    # daryo tubi: marvarid va yoqut
    for i, (mt, n) in enumerate((('pearl', 9000), ('ruby', 1500), ('emer', 1200), ('saph', 900), ('gold', 1500))):
        b = M(); t = np.linspace(0, np.pi, 10); b.lathe([(np.sin(x), -np.cos(x) * .82) for x in t], 16, 0); x, y, d = ring(int(n * q), 5, 95); c, w = ga.river(y); e = np.abs(x - c) - w; k = (e < 1.1) & (e > -34); z = ga.ground(x, y); s_ = r.uniform(.05, .17, len(x)) * (1 + d / 60); scatter(b.data('tosh' + mt, [R[mt]]), np.stack([x, y, z + s_ * .5], -1)[k], s_[k], r.uniform(0, 6, k.sum()), 'ts' + mt)
    # qushlar
    BM = G('qush'); BM.bsdf(Base_Color=(.95, .94, .92), Roughness=.5); S['birds'] = []
    for i in range(16): p = np.array([-150 + 26 * i + r.normal(0, 14), -640 + r.normal(0, 60), 105 + 12 * np.sin(i * .9) + r.normal(0, 9)]); o = put(ga.bird(i, r.uniform(-1, 1)).data('q', [BM.m]), T(*p, r.normal(.3, .15), 4.2)); S['birds'].append((o, p))
    light('nur', (np.radians(57), 0, np.radians(-58)), 6.4, (1., .70, .40), .07); light('nur2', (np.radians(62), 0, np.radians(118)), 1.3, (1., .62, .52), .5)
    setup()
    print('sahna', round(time.time() - t0), 's', len(bpy.data.objects), 'obyekt', flush=True)
def setup():
    s = bpy.context.scene
    c = bpy.data.objects.new('kamera', bpy.data.cameras.new('kamera')); s.collection.objects.link(c); c.data.clip_end = 6e4; c.data.clip_start = .1; s.camera = c; S['cam'] = c
    s.render.engine = 'CYCLES'; k = s.cycles; k.use_denoising = True; k.max_bounces = 6; k.diffuse_bounces = 2; k.glossy_bounces = 3; k.transmission_bounces = 3; k.transparent_max_bounces = 10; k.sample_clamp_indirect = 5; k.use_light_tree = False; k.caustics_reflective = False; k.caustics_refractive = False; s.render.threads_mode = 'AUTO'; s.render.use_persistent_data = True
def cam(t=0.):
    p, q = CAM.copy(), LOOK.copy(); c = S['cam']; c.location = p; c.rotation_euler = (Vector(q) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = LENS; c.data.dof.use_dof = False
def shoot(path, w=1280, h=720, spp=16):
    s = bpy.context.scene; s.cycles.samples = spp; s.render.resolution_x, s.render.resolution_y = w, h; s.view_layers[0].use_pass_z = True; f = s.render.image_settings
    if hasattr(f, 'media_type'): f.media_type = 'MULTI_LAYER_IMAGE'
    f.file_format = 'OPEN_EXR_MULTILAYER'; f.color_depth = '16'; s.render.filepath = path; t = time.time(); bpy.ops.render.render(write_still=True); print(path, round(time.time() - t), 's', flush=True)
if __name__ == '__main__':
    build(float(sys.argv[4]) if len(sys.argv) > 4 else 1.); cam(); shoot(sys.argv[1], int(sys.argv[2]), int(sys.argv[2]) * 9 // 16, int(sys.argv[3]))
