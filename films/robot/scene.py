"""Butun sahna + harakatni yozish. python3 scene.py <chiqish papka> <eni> <namuna> <kadrlar: 0,30,60 yoki 0:240 yoki 0:240:4>"""
import bpy, sys, os, math, time, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Matrix, Vector
import robot, env, pose, anim
def prepare():
    bpy.ops.wm.read_factory_settings(use_empty=True); Rb = robot.build(); E = env.build('blueprint.jpg'); L = env.lights(E[2]); sc = bpy.context.scene; anim.Rest = (Rb['rest'], Rb['par']); Q = anim.simulate(); J = Rb['J']; cm = bpy.data.cameras.new('Kamera'); co = bpy.data.objects.new('Kamera', cm); sc.collection.objects.link(co); sc.camera = co; co.rotation_mode = 'QUATERNION'; cm.dof.use_dof = True; cm.sensor_width = 36; kb = Rb['face'].data.shape_keys.key_blocks; pq = {}
    data = {n: ([], [], []) for n in J}; F = []; keys = {k: [] for k in ('flat', 'ooh', 'smile', 'grin', 'talk')}; bend = dict(L=[], R=[]); C = []
    for sh, (a, b) in enumerate(anim.SHOTS):
        for t in range(a - 1, b + 1):
            q = Q[t + 1]; Lc = pose.local(pose.solve(q, Rb['rest'], Rb['par']), Rb['par']); F.append(sh * 1000 + t)
            for n, m in Lc.items():
                l, r, s = Matrix(m.tolist()).decompose()
                if n in pq and r.dot(pq[n]) < 0: r = -r
                pq[n] = r; data[n][0].append(l[:]); data[n][1].append(r[:]); data[n][2].append(s[:])
            for k in keys: keys[k].append(q['mouth'][k])
            for k in bend: bend[k].append(q['bend'][k])
            p, g, f, fo, st = anim.cam(t, sh); p, g = Vector(p), Vector(g); r = (g - p).to_track_quat('-Z', 'Y'); r = -r if C and r.dot(C[-1][1]) < 0 else r; C.append((p, r, f, (Vector(fo) - p).dot((g - p).normalized()), st))
    def bake(ob, path, V):
        V = np.asarray(V, float); V = V[:, None] if V.ndim == 1 else V; ob.keyframe_insert(path, frame=-5000) if False else None; ob.animation_data_create(); ad = ob.animation_data
        if not ad.action: act = bpy.data.actions.new('A_' + ob.name); ad.action = act; sl = act.slots.new(ob.id_type, ob.name); ad.action_slot = sl; st = act.layers.new('l').strips.new(type='KEYFRAME'); st.channelbag(sl, ensure=True)
        act = ad.action; cb = act.layers[0].strips[0].channelbag(ad.action_slot)
        for i in range(V.shape[1]): fc = cb.fcurves.new(path, index=i); fc.keyframe_points.add(len(F)); fc.keyframe_points.foreach_set('co', np.stack([F, V[:, i]], 1).ravel()); fc.keyframe_points.foreach_set('interpolation', [1] * len(F)); fc.update()
    for n, (l, r, s) in data.items(): bake(J[n], 'location', l); bake(J[n], 'rotation_quaternion', r); bake(J[n], 'scale', s)
    sk = Rb['face'].data.shape_keys
    for k, v in keys.items(): bake(sk, f'key_blocks["{k}"].value', v)
    for sd in 'LR': bake(bpy.data.objects['R_boot' + sd].data.shape_keys, 'key_blocks["bend"].value', bend[sd])
    bake(co, 'location', [c[0][:] for c in C]); bake(co, 'rotation_quaternion', [c[1][:] for c in C]); bake(cm, 'lens', [c[2] for c in C]); bake(cm, 'dof.focus_distance', [c[3] for c in C]); bake(cm, 'dof.aperture_fstop', [c[4] * .115 for c in C])
    return sc, Rb, E, Q
def settings(sc, W, smp):
    r = sc.render; r.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = smp; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.adaptive_min_samples = min(8, smp); c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transparent_max_bounces = 8; c.transmission_bounces = 2; c.sample_clamp_indirect = 4; c.sample_clamp_direct = 20; c.caustics_reflective = c.caustics_refractive = False; c.use_light_tree = True; r.use_persistent_data = True; r.use_motion_blur = True; r.motion_blur_shutter = .5
    r.resolution_x, r.resolution_y = W, W * 9 // 16; r.resolution_percentage = 100; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; r.image_settings.file_format = 'PNG'; r.image_settings.color_depth = '16'; r.image_settings.color_mode = 'RGB'; r.fps = 24; sc.view_settings.exposure = .3
if __name__ == '__main__':
    out, W, smp, fr = sys.argv[1:5]; out = os.path.abspath(out); os.makedirs(out, exist_ok=True); sc, *_ = prepare(); settings(sc, int(W), int(smp)); fr = [int(x) for x in fr.split(',')] if ',' in fr or ':' not in fr else list(range(*map(int, fr.split(':'))))
    for t in fr:
        fn = f'{out}/{t:04d}.png'
        if os.path.exists(fn): continue
        sh = next(i for i, (a, b) in enumerate(anim.SHOTS) if a <= t < b); t0 = time.time(); sc.frame_set(sh * 1000 + t); sc.render.filepath = f'{out}/tmp_{t:04d}.png'; bpy.ops.render.render(write_still=True); os.replace(f'{out}/tmp_{t:04d}.png', fn); print('KADR', t, round(time.time() - t0, 1), flush=True)
