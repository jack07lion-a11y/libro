"""python3 render.py sim.npz work_dir out_dir frames(e.g. 219-526 or 300,400[:step]) [width] [samples] [part n]
frames are footage frames (30 fps); the first gush is F0"""
import bpy, sys, os, numpy as np, time, cv2
from mathutils import Matrix
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); import models
F0 = 264; OV = 1.05                         # overscan for the lens curve
def frames(a):
    if ',' in a or '-' not in a: return [int(x) for x in a.split(',')]
    a, _, st = a.partition(':'); i, j = a.split('-'); return list(range(int(i), int(j) + 1, int(st or 1)))
from motion import wob
def bmat(t): l, tx, ty, tz, x, y = wob(t); return Matrix.Translation((x, y, l)) @ Matrix.Rotation(tx, 4, 'X') @ Matrix.Rotation(ty, 4, 'Y') @ Matrix.Rotation(tz, 4, 'Z')
def tmpl(seg):
    o = models.coin(False, 't', seg); m = o.data; V = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get('co', V); F = np.empty(len(m.loops), np.int32); m.loops.foreach_get('vertex_index', F); U = np.empty(len(m.loops) * 2, np.float32); m.uv_layers[0].data.foreach_get('uv', U); MI = np.empty(len(m.polygons), np.int32); m.polygons.foreach_get('material_index', MI)
    r = V.reshape(-1, 3), F.reshape(-1, 4), U.reshape(-1, 4, 2), MI, list(m.materials); bpy.data.objects.remove(o); return r
def vary(m):       # every coin has its own age: tone and polish
    s = models.N.__new__(models.N); s.m = m; s.t = m.node_tree; s.p = s.t.nodes['Principled BSDF']; a = s('Attribute', attribute_name='rnd'); q = s('SeparateColor', i={0: a.outputs['Color']})
    c = s.p.inputs['Base Color']; src = c.links[0].from_socket if c.links else tuple(c.default_value); g = s('MapRange', i={'Value': q.outputs[0], 'To Min': .74, 'To Max': 1.16}).outputs[0]; warm = s.mix(q.outputs[1], (1.03, 1., .95, 1), (.98, 1., 1.03, 1))
    n = s('Mix', data_type='RGBA', blend_type='MULTIPLY'); n.inputs[0].default_value = 1; s.set(n.inputs[6], src); s.set(n.inputs[7], warm); v = s('VectorMath', operation='SCALE', i={0: n.outputs[2], 'Scale': g}); s.set(c, v.outputs[0])
    r = s.p.inputs['Roughness']; s.set(r, s('Math', operation='ADD', use_clamp=True, i={0: r.links[0].from_socket, 1: s('MapRange', i={'Value': q.outputs[2], 'To Min': -.05, 'To Max': .14}).outputs[0]}).outputs[0])
def rotm(q):
    w, x, y, z = q.T; return np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y), 2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x), 2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)], 1).reshape(-1, 3, 3)
def emit(name, tex=None, col=None):
    s = models.N(name); s.P(Roughness=.9, Specular_IOR_Level=.15)
    if tex: s.P(Base_Color=s('TexImage', image=bpy.data.images.load(tex), extension='EXTEND').outputs[0])
    else: s.P(Base_Color=(*col, 1))
    return s.m
def quad(n, P, m, uv=None): return models.mesh(n, np.array(P, float), np.array([[0, 1, 2, 3]]), np.array(uv if uv is not None else [(0, 0), (1, 0), (1, 1), (0, 1)], float), [m], smooth=False)
class Film:
    def __init__(s, sim, work, width=1080, spp=8):
        bpy.ops.wm.read_factory_settings(use_empty=True); sc = s.sc = bpy.context.scene; s.z = np.load(sim); s.X, s.Q, s.V, s.W, s.S = [s.z[k] for k in 'XQVWS']; s.t0 = float(s.z['t0']); s.cam = np.load(D + '/assets/camera.npz'); s.id0 = int(s.cam['id'][0]); s.n = s.X.shape[1]
        g = np.random.default_rng(3); s.rnd = g.random((s.n, 3)).astype(np.float32); s.T = {k: tmpl(k) for k in (64, 36, 20)}; s.mats = s.T[20][4]
        for m in s.mats: vary(m)
        sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = float(os.environ.get('AT', .03)); c.adaptive_min_samples = 4; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = os.environ.get('PF', 'ACCURATE')
        c.max_bounces = 4; c.diffuse_bounces = 1; c.glossy_bounces = 3; c.transmission_bounces = 1; c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 4.; c.blur_glossy = .5; c.seed = 1; c.use_animated_seed = True; c.sampling_pattern = 'BLUE_NOISE'
        r = sc.render; r.film_transparent = True; r.use_persistent_data = True; r.fps = 30; r.use_motion_blur = True; r.motion_blur_shutter = .08; r.motion_blur_position = 'CENTER'; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('TH', 4)); sc.view_settings.view_transform = 'Raw'
        s.w = width; s.spp = spp; r.resolution_x = int(width * OV / 2) * 2; r.resolution_y = int(width * 16 / 9 * OV / 2) * 2; i = r.image_settings; i.file_format = 'OPEN_EXR'; i.color_mode = 'RGBA'; i.color_depth = '16'; i.exr_codec = 'DWAA' if hasattr(i, 'exr_codec') else 'ZIP'
        w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; n = w.node_tree.nodes.new('ShaderNodeTexEnvironment'); n.image = bpy.data.images.load(work + '/env.hdr'); w.node_tree.links.new(n.outputs[0], w.node_tree.nodes['Background'].inputs[0]); w.node_tree.nodes['Background'].inputs[1].default_value = float(os.environ.get('ENV', 1.6)); w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 1024
        cam = bpy.data.cameras.new('c'); s.c = bpy.data.objects.new('c', cam); sc.collection.objects.link(s.c); sc.camera = s.c; cam.sensor_fit = 'HORIZONTAL'; cam.sensor_width = 36; cam.lens = s.cam['K'][0, 0] / (720 * OV) * 36; cam.clip_start = 1; cam.clip_end = 3000
        # shadow receivers: floor, right wall, door sill, wall by the door
        fl = quad('pol', [(-90, -260, 0), (90, -260, 0), (90, 43.2, 0), (-90, 43.2, 0)], emit('pol', col=(.40, .375, .36))); wr = quad('devor', [(39.1, 43.2, 0), (58.6, -260, 0), (58.6, -260, 260), (39.1, 43.2, 260)], emit('devor', col=(.36, .33, .32))); si = quad('ostona', [(-39, 43.2, 0), (39, 43.2, 0), (39, 43.2, 3), (-39, 43.2, 3)], emit('os', col=(.5, .5, .5)))
        wl = quad('devor2', [(-60, 24, 0), (-38, 25.5, 0), (-38, 25.5, 200), (-60, 24, 200)], emit('devor2', col=(.25, .22, .21)))
        for o in (fl, wr, si, wl): o.is_shadow_catcher = True
        # the rubbish bags block light and mirror in the coins; the camera sees the real ones (hold-out cut-outs)
        from skimage.measure import marching_cubes      # the measured shape of the bags, the bottle and the box: takes the shadows, hides what is behind
        q = np.load(D + '/assets/solid.npz'); v, t_, _, _ = marching_cubes(q['sdf'], 0); o = models.mesh('buyumlar', v + q['o'], t_[:, ::-1], None, [emit('buyumlar', col=(.16, .14, .07))]); o.is_shadow_catcher = True
        if os.environ.get('CARDS'): s.cards()
        s.b, BO = models.bucket(); s.dress(BO); s.b.rotation_euler[2] = np.radians(float(os.environ.get('BZ', -58))); s.base = Matrix.Rotation(s.b.rotation_euler[2], 4, 'Z'); s.sc.collection.objects.link(o) if False else None; s.co = []
    def dress(s, O):      # as in the footage: light glows through the thin plastic, the handle hangs over the front
        for m in {m.name: m for o in O for m in o.data.materials}.values():
            if 1:
                q = m.node_tree.nodes['Principled BSDF']; c = q.inputs['Base Color'].links[0].from_socket; k = models.N.__new__(models.N); k.m = m; k.t = m.node_tree; k.p = q; x = k('Mix', data_type='RGBA', blend_type='MULTIPLY'); x.inputs[0].default_value = 1; k.set(x.inputs[6], c); x.inputs[7].default_value = (.68, .70, .66, 1); c = x.outputs[2]; k.set(q.inputs['Base Color'], c); m.node_tree.links.new(c, q.inputs['Emission Color']); q.inputs['Emission Strength'].default_value = float(os.environ.get('GLOW', .15)); m.cycles.emission_sampling = 'NONE'
        h = [o for o in O if o.name.startswith('satil_dasta')][0]; n = len(h.data.vertices); V = np.empty(n * 3, np.float32); h.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3); a = np.arctan2(V[:, 1], V[:, 0]); mid = V[np.argmax(np.hypot(V[:, 0], V[:, 1]))]; am = np.arctan2(mid[1], mid[0]); w = np.clip(np.cos(a - am), 0, 1)
        V[:, 2] -= 1.55 * w ** .8; h.data.vertices.foreach_set('co', V.ravel()); h.data.update(); tgt = np.radians(-62) - np.radians(float(os.environ.get('BZ', -58)))
        for o in bpy.data.objects:
            if o.name.startswith('satil_dasta') or o.name.startswith('satil_mix'): M = Matrix.Rotation(tgt - am, 4, 'Z') @ o.matrix_basis; o.matrix_basis = M
    def cards(s):
        R, t = s.cam['R'][400 - s.id0], s.cam['t'][400 - s.id0]; C = -R.T @ t; K = s.cam['K']; m = models.N('kesim')
        for nm, (cx, cy), P in (('kart1', (-42, -28), [(-60, 735), (0, 752), (34, 748), (36, 712), (48, 702), (66, 703), (84, 728), (92, 738), (103, 738), (104, 750), (140, 757), (168, 774), (180, 770), (194, 773), (214, 795), (231, 815), (240, 828), (241, 860), (232, 890), (222, 930), (223, 985), (217, 1006), (205, 1018), (150, 1028), (100, 1034), (-60, 1050)]),
                                ('kart2', (-40, -80), [(-60, 925), (4, 928), (28, 945), (56, 1000), (72, 985), (79, 977), (84, 969), (99, 972), (100, 985), (94, 995), (96, 1040), (88, 1075), (108, 1076), (120, 1098), (126, 1130), (133, 1180), (126, 1225), (112, 1280), (105, 1340), (-60, 1340)])):
            d = np.c_[(np.array(P) - [360, 640]) / K[0, 0], np.ones(len(P))]; r2 = (d[:, :2] ** 2).sum(1); d[:, :2] /= (1 + float(s.cam['k']) * r2)[:, None]; d = d @ R; n = np.array([C[0] - cx, C[1] - cy, 0]); n /= np.linalg.norm(n); V = C + d * (((np.array([cx, cy, 0]) - C) @ n) / (d @ n))[:, None]
            s.cv = getattr(s, 'cv', []) + [V]; me = bpy.data.meshes.new(nm); me.from_pydata(V.tolist(), [], [list(range(len(P)))]); me.materials.append(m.m); o = bpy.data.objects.new(nm, me); s.sc.collection.objects.link(o); o.is_holdout = True
            for a in ('visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_shadow', 'visible_volume_scatter'): setattr(o, a, False)
    def frame(s, p):
        sc = s.sc; t = (p - F0) / 30; f = int(np.clip(round((t - s.t0) * 30), 0, len(s.X) - 1)); sc.frame_set(p); R, tr = s.cam['R'][p - s.id0], s.cam['t'][p - s.id0]
        M = np.eye(4); M[:3, :3] = R.T @ np.diag([1., -1, -1]); M[:3, 3] = -R.T @ tr; s.c.matrix_world = Matrix(M.tolist())
        s.b.rotation_mode = 'XYZ'
        for d in (-1, 0, 1): B = bmat(t + d / 30) @ s.base; s.b.location = B.to_translation(); s.b.rotation_euler = B.to_euler(); s.b.keyframe_insert('location', frame=p + d); s.b.keyframe_insert('rotation_euler', frame=p + d)
        sc.frame_set(p); m = ((s.S[f] > 0) | (s.X[f, :, 2] > .3)); X, V, W, A, rn = s.X[f, m].astype(float), s.V[f, m].astype(float), s.W[f, m], rotm(s.Q[f, m].astype(float)), s.rnd[m]
        hid = s.S[f, m] == 0; V[hid] = 0; W = np.where(hid[:, None], 0, W); g = (s.X[min(f + 1, len(s.X) - 1), m] - s.X[max(f - 1, 0), m]) * 15.; sl = np.linalg.norm(g, axis=1) < 25; V[sl] = g[sl]; W = np.where(sl[:, None], 0, W); V[hid] = 0; rest = s.S[f, m] == 2; V[rest] = 0; W[rest] = 0
        ins = (np.hypot(X[:, 0], X[:, 1]) < 5.6) & (X[:, 2] < 12.2)
        if ins.any():   # coins in the bucket shake with it
            B0, B1 = [np.array(bmat(t + d)) for d in (0, 1 / 120)]; k = np.clip((12.2 - X[ins, 2]) / 1.2, 0, 1)[:, None]; h = np.c_[X[ins], np.ones(ins.sum())]; a, b = (h @ B0.T)[:, :3], (h @ B1.T)[:, :3]; V[ins] += (b - a) * 120 * k; X[ins] = X[ins] * (1 - k) + a * k; A[ins] = np.where(k[..., None] > .5, B0[:3, :3] @ A[ins], A[ins])
        Y = X @ R.T + tr; dep = Y[:, 2]; uv = Y[:, :2] / np.maximum(dep, 1)[:, None] * s.cam['K'][0, 0]; vis = (dep > 6) & (abs(uv[:, 0]) < 460) & (abs(uv[:, 1]) < 760) | (X[:, 2] < 40) & (abs(X[:, 0]) < 60) & (X[:, 1] > -140)
        mv = (abs(V).max(1) + abs(W).max(1)) > 0; old = s.co or []; s.co = []      # coins at rest go into their own mesh: no motion, several times faster to trace
        for nm, sel in (('tinch', vis & ~mv), ('uchar', vis & mv)):
            PV, PF, PU, PM, PW, PC = [], [], [], [], [], []; o = 0
            for k, (a, b) in {64: (-1e9, 62), 36: (62, 135), 20: (135, 1e9)}.items():
                q = sel & (dep >= a) & (dep < b); c = q.sum()
                if not c: continue
                Tv, Tf, Tu, Tm, _ = s.T[k]; L = np.einsum('nij,vj->nvi', A[q], Tv); PV.append((L + X[q][:, None]).reshape(-1, 3)); PW.append((V[q][:, None] + np.cross(np.broadcast_to(W[q][:, None], L.shape), L)).reshape(-1, 3)); PF.append((Tf[None] + (np.arange(c) * len(Tv))[:, None, None] + o).reshape(-1, 4)); PU.append(np.broadcast_to(Tu, (c, *Tu.shape)).reshape(-1, 2)); PM.append(np.tile(Tm, c)); PC.append(np.repeat(rn[q], len(Tv), 0)); o += c * len(Tv)
            if not o: continue
            F = np.concatenate(PF); ob = models.mesh(nm, np.concatenate(PV), F, None, s.mats, np.concatenate(PM)); s.co.append(ob); me = ob.data; u = me.uv_layers.new(name='uv'); u.data.foreach_set('uv', np.concatenate(PU).astype(np.float32).ravel())
            if nm == 'uchar': a = me.attributes.new('velocity', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.concatenate(PW).astype(np.float32).ravel())
            else: ob.cycles.use_motion_blur = False
            a = me.attributes.new('rnd', 'FLOAT_COLOR', 'POINT'); c = np.concatenate(PC); a.data.foreach_set('color', np.c_[c, np.ones(len(c))].astype(np.float32).ravel())
        for ob in old: d = ob.data; bpy.data.objects.remove(ob); bpy.data.meshes.remove(d)
        # only the part of the picture that coins, the bucket and their shadows can touch is traced
        r = sc.render; P = np.r_[X[vis], [[-24, -24, 0], [24, 24, 13], [-24, 24, 13], [24, -24, 0]]]; Y = P @ R.T + tr; k = Y[:, 2] > 6; f_ = s.cam['K'][0, 0] / (720 * OV); u = .5 + f_ * Y[k, 0] / Y[k, 2]; v = .5 - f_ * Y[k, 1] / Y[k, 2] * 9 / 16; r.use_border = True; r.use_crop_to_border = False
        r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = max(0, u.min() - .06), min(1, u.max() + .06), max(0, v.min() - .04), min(1, v.max() + .04)
        ar = (r.border_max_x - r.border_min_x) * (r.border_max_y - r.border_min_y); sc.cycles.samples = int(s.spp * (2.4 if ar < .2 else 1.5 if ar < .5 else .9))
        return int(vis.sum())
if __name__ == '__main__':
    a = sys.argv; os.makedirs(a[3], exist_ok=True); F = Film(a[1], a[2], int(a[5]) if len(a) > 5 else 1080, int(a[6]) if len(a) > 6 else 8); L = frames(a[4])
    if len(a) > 8: L = L[int(a[7])::int(a[8])]
    for p in L:
        fn = f'{a[3]}/{p:04d}.exr'
        if os.path.exists(fn): continue
        t = time.time(); n = F.frame(p); t1 = time.time(); F.sc.render.filepath = fn + '.tmp.exr'; bpy.ops.render.render(write_still=True); os.rename(fn + '.tmp.exr', fn); print('FRAME', p, n, 'build %.1f render %.1f' % (t1 - t, time.time() - t1), flush=True)
