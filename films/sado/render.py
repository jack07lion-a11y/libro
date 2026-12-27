"""python3 render.py outdir W H spp frames [threads]   frames: 'A', 'A:0.5' (seconds), '10-40', '7', comma separated; ready frames are skipped"""
import sys, time, json; from core import *; import film as F, stage
from mathutils import Matrix, Vector
out, Wd, Hd, spp, spec = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; th = int(sys.argv[6]) if len(sys.argv) > 6 else 4; os.makedirs(out, exist_ok=True)
fr = []
for q in spec.split(','):
    if ':' in q: k, x = q.split(':'); fr.append(F.T0[k] + int(round(float(x) * F.FPS)))
    elif q in F.T0: fr += range(F.T0[q], F.T0[q] + F.LEN[q])
    elif '-' in q: a, b = q.split('-'); fr += range(int(a), int(b) + 1)
    else: fr.append(int(q))
bpy.ops.wm.read_factory_settings(use_empty=True); S = stage.setup(Wd, Hd, spp, th); c = S.cycles; r = S.render
c.adaptive_min_samples = 4; c.adaptive_threshold = .08; c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 2; c.transparent_max_bounces = 4; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 2.5; c.sample_clamp_direct = 12.; c.blur_glossy = .8; c.use_light_tree = True; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'; S.cycles_curves.subdivisions = 2
r.use_persistent_data = True; r.use_motion_blur = True; r.motion_blur_shutter = .5; r.motion_blur_position = 'START'; r.image_settings.file_format = 'PNG'; r.image_settings.color_depth = '16'; r.image_settings.compression = 15; r.fps = F.FPS; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .55
FAST = 'FAST' in os.environ
if FAST: r.use_motion_blur = False; c.max_bounces = 1; c.adaptive_min_samples = 1
film = F.Film(.25 if FAST else 1.); cd = bpy.data.cameras.new('cam'); co = link(bpy.data.objects.new('cam', cd)); S.camera = co; cd.clip_start = .03; cd.clip_end = 6000; cd.dof.use_dof = not FAST; cd.dof.aperture_blades = 0
def cmat(p, q): return Matrix.Translation(p) @ (Vector(q) - Vector(p)).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
order = {k: i for i, (k, _) in enumerate(F.SHOTS)}; todo = [f for f in fr if not os.path.exists(f'{out}/{f:04d}.png')]
for f in todo:
    if os.path.exists(f'{out}/{f:04d}.png'): continue
    lk = f'{out}/{f:04d}.lock'
    try: os.close(os.open(lk, os.O_CREAT | os.O_EXCL))                # two workers can share one folder
    except FileExistsError: continue
    t0 = time.time(); k = [n for n, _ in F.SHOTS if F.T0[n] <= f][-1]; t = (f - F.T0[k]) / F.FPS
    if film.shot != k: film.begin(k)
    dt = 1 / 96; O1 = {} if FAST else film.geo(t + dt); O = film.geo(t); O['cloud'] = film.W.clouds(t + F.T0[k] / F.FPS, t if k == 'J' else (4. if k in 'KLM' else None))
    for n, v in O.items(): o = bpy.data.objects[n]; setpos(o, v, (O1[n] - v) / dt if n in O1 else None)
    film.light(t); co.animation_data_clear(); bpy.data.batch_remove(list(bpy.data.actions)); p, q, l, fs, z = F.cam(k, t); cd.lens = l; cd.dof.aperture_fstop = fs; cd.dof.focus_distance = z; pq = None
    for i, tt in ((1, t), (2, t + 1 / F.FPS)):
        m = cmat(*F.cam(k, tt)[:2]); co.location = m.translation; e = m.to_euler(); 
        if pq: e.make_compatible(pq)
        pq = e; co.rotation_euler = e; co.keyframe_insert('location', frame=i); co.keyframe_insert('rotation_euler', frame=i)
    S.frame_set(1); t1 = time.time(); r.filepath = f'{out}/{f:04d}.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(r.filepath, f'{out}/{f:04d}.png'); os.remove(lk); print('FRAME', f, k, round(t, 2), 'prep %.1f render %.1f' % (t1 - t0, time.time() - t1), flush=True)
