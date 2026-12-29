"""O'yin uchun eksport: film uyasining bir bo'lagi (malika xonasi), yorug'ligi Cycles'da pishirilgan.
python3 export.py [namuna]   ->  data/  (teksturalar, mesh'lar, yo'l, chumolilar)"""
import os, sys, json, time, numpy as np, bpy, cv2
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, '..', '..', 'films', 'chumoli_pov'); sys.path.insert(0, F)
import world as W, shot, ant, preview as pv
from world import A, path, frame, surf, norm, fbm, ico, inst, rmat
D = os.path.join(H, 'data'); os.makedirs(D, exist_ok=True)
SPP = int(sys.argv[1]) if len(sys.argv) > 1 else 48
SEGS = [(18, 24), (24, 30), (30, 36), (36, 42)]; DS = .075; NA = 190; EXPO = 2 ** .2
man = dict(segs=[], meshes=[], ants={}, expo=EXPO)
def put(name, a, t): np.ascontiguousarray(a, t).tofile(f'{D}/{name}.bin'); return name
def disp(s, th):
    P, N = surf(s, th); P = P.reshape(-1, 3); N = N.reshape(-1, 3); fl = np.clip(-(np.sin(np.ravel(th)) + .5) * 4, 0, 1)
    d = fbm(P, .55, 4) * 1.0 + fbm(P + 31, 2.1, 3) * .42 + (np.abs(fbm(P + 91, 1.3, 3)) * -.8 + .10)
    return P + N * (d * (1 - .82 * fl))[:, None], N

pv.reset(); W.world(); W.lights()
bpy.context.scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.
# devor: bo'lak-bo'lak, UV = (aylana, uzunlik)
th = np.linspace(-np.pi / 2, 1.5 * np.pi, NA + 1); segs = []
for k, (a, b) in enumerate([(15, 18)] + SEGS + [(42, 45)]):
    ss_ = np.linspace(a, b, int(round((b - a) / DS)) + 1); S, TH = np.meshgrid(ss_, th, indexing='ij'); P, _ = disp(S, TH); n = len(ss_)
    i, j = np.meshgrid(np.arange(n - 1), np.arange(NA), indexing='ij'); q = i * (NA + 1) + j; Fc = np.stack([q, q + 1, q + NA + 2, q + NA + 1], -1).reshape(-1, 4)          # normal ichkariga qaraydi
    uv = np.stack([(TH + np.pi / 2) / (2 * np.pi), (S - a) / (b - a)], -1).reshape(-1, 2)
    o = pv.mesh(f'seg{k}', P, Fc, W.soil(f'soil{k}')); me = o.data; l = me.uv_layers.new(name='uv'); l.data.foreach_set('uv', uv[Fc.ravel()].astype(np.float32).ravel())
    if 0 < k <= len(SEGS): segs.append((o, P, Fc, uv))
# donachalar va ildizlar: rangi cho'qqilarga pishiriladi
r = np.random.default_rng(5)
mats = [W.soil('peb0'), W.soil('peb1', (.09, .045, .02), (.34, .20, .09)), W.soil('peb2', (.025, .012, .006), (.12, .06, .028), .2), W.soil('peb3', (.16, .11, .07), (.45, .34, .22))]
shapes = [ico(1), ico(2)]; base = [[(v * (1 + 1.1 * fbm(v + 9 * k, 1.3, 3))[:, None] * [1, .8, .62], f) for k in range(8)] for v, f in shapes]
def scatter(n, a0, a1, smin, smax, sink, bias, lod, out):
    s = r.uniform(18, 42, n); t = r.uniform(a0, a1, n); P, N = disp(s, t); sz = smin + (smax - smin) * r.random(n) ** bias
    for k in range(n):
        v, f = base[lod if sz[k] < .11 else 1][r.integers(8)]; M = rmat(r, P[k] - N[k] * sz[k] * sink, sz[k]); out[min(3, int((s[k] - 18) // 6))][r.integers(4)].append((v @ M[:3, :3].T + M[:3, 3], f))
chunks = [[[] for _ in range(4)] for _ in range(4)]
scatter(3200, -np.pi / 2, 1.5 * np.pi, .04, .24, .3, 2.6, 0, chunks); scatter(2600, -2.5, -.65, .02, .10, .3, .5, 0, chunks); scatter(350, -2.9, -2.2, .08, .28, .35, 1.5, 1, chunks); scatter(350, -.95, -.25, .08, .28, .35, 1.5, 1, chunks)
vobj = []
def join(name, parts, mat):
    off = 0; V, Fs = [], []
    for v, f in parts: V.append(v); Fs.append(np.asarray(f) + off); off += len(v)
    o = pv.mesh(name, np.concatenate(V), np.concatenate(Fs), mat, False); vobj.append(o); return o
for i in range(4):
    for m in range(4):
        if chunks[i][m]: join(f'peb{i}_{m}', chunks[i][m], mats[m])
roots = []
rm = W.simple('root', (.30, .19, .09), .65, .25, var=.45, sc=9)
for k in range(110):
    s = r.uniform(18, 42); t = r.uniform(.1, np.pi - .1); P0, N = surf(s, t); d = norm(r.normal(0, 1, 3) * [1, 1, .4]); L = r.uniform(.7, 3.2); pts = [P0 - N * .15]; q = P0.copy()
    for i in range(5): q = q + d * L / 5 + r.normal(0, .12, 3); pts.append(q + N * r.uniform(.0, .28) * np.sin(np.pi * (i + 1) / 6))
    c = W.smooth_curve(pts, 18); v, f = W.tube(c, r.uniform(.012, .05) * np.linspace(1, .12, 18), 5); roots.append((v, np.r_[f[:, [0, 1, 2]], f[:, [0, 2, 3]]]))
join('roots', roots, rm)

sc = bpy.context.scene; sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = SPP; c.max_bounces = 4; sc.render.bake.margin = 6
def pick(o):
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o
enc = lambda x: np.clip(np.where(x <= .0031308, x * 12.92, 1.055 * np.maximum(x, 0) ** (1 / 2.4) - .055), 0, 1)
for k, (o, P, Fc, uv) in enumerate(segs):
    t0 = time.time(); img = bpy.data.images.new(f'b{k}', 4096, 1024, float_buffer=True); nt = o.data.materials[0].node_tree; nd = nt.nodes.new('ShaderNodeTexImage'); nd.image = img; nt.nodes.active = nd; pick(o)
    bpy.ops.object.bake(type='COMBINED', use_clear=True)
    px = np.empty(4096 * 1024 * 4, np.float32); img.pixels.foreach_get(px); im = px.reshape(1024, 4096, 4)[::-1, :, 2::-1]
    out = (enc(im * .5) * 255 + .5).astype(np.uint8); out = cv2.fastNlMeansDenoisingColored(out, None, 4, 5, 5, 15); cv2.imwrite(f'{D}/seg{k}.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 91])
    Ft = np.r_[Fc[:, [0, 1, 2]], Fc[:, [0, 2, 3]]]; man['segs'].append(dict(p=put(f'seg{k}_p', P, np.float32), uv=put(f'seg{k}_u', uv, np.float32), f=put(f'seg{k}_f', Ft, np.uint32), tex=f'seg{k}.jpg'))
    nt.nodes.remove(nd); print('devor', k, round(time.time() - t0), 's', flush=True)
for o in vobj:
    t0 = time.time(); me = o.data; a = me.color_attributes.new('bake', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = a; pick(o)
    bpy.ops.object.bake(type='COMBINED', target='VERTEX_COLORS')
    col = np.empty(len(me.vertices) * 4, np.float32); me.color_attributes['bake'].data.foreach_get('color', col); col = col.reshape(-1, 4)[:, :3]
    v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); fi = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', fi)
    man['meshes'].append(dict(p=put(o.name + '_p', v, np.float32), c=put(o.name + '_c', col, np.float32), f=put(o.name + '_f', fi.reshape(-1, 3), np.uint32))); print(o.name, len(me.vertices), round(time.time() - t0), 's', flush=True)

# chumolilar (harakatlanadi: yorug'ligi o'yinda hisoblanadi)
pv.reset()
def antset(name, body, phases, ratio):
    man['ants'][name] = []; old_body = ant.body
    for k in range(phases):
        old = set(bpy.data.objects); ant.body = body; ant.build_(np.eye(4), 2 * np.pi * k / phases, False, .02); ant.body = old_body
        new = [o for o in bpy.data.objects if o not in old]; o = [x for x in new if x.name.startswith('ant')]; V, Fs, N, off = [], [], [], 0
        for x in o:
            md = x.modifiers.new('d', 'DECIMATE'); md.ratio = ratio; me = x.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles()
            v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); n = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('normal', n)
            f = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', f); V.append(v.reshape(-1, 3)); N.append(n.reshape(-1, 3)); Fs.append(f.reshape(-1, 3) + off); off += len(me.vertices)
        for x in new: bpy.data.objects.remove(x)
        man['ants'][name].append(dict(p=put(f'{name}{k}_p', np.concatenate(V), np.float32), n=put(f'{name}{k}_n', np.concatenate(N), np.float32), f=put(f'{name}{k}_f', np.concatenate(Fs), np.uint32)))
    print(name, off, flush=True)
antset('worker', shot._body, 8, .09); antset('soldier', shot.soldier_body, 8, .09); antset('queen', shot.queen_body, 1, .35)
ss_ = np.arange(12, 48.01, .25); T, R, U = frame(ss_); wq, hq = W.WH(ss_)
man['path'] = dict(s0=12, ds=.25, p=path(ss_).round(4).tolist(), t=T.round(4).tolist(), r=R.round(4).tolist(), w=np.round(wq, 3).tolist(), h=np.round(hq, 3).tolist())
man['grain'] = None
sd = W.grain_mesh()[0]; v = np.empty(len(sd.vertices) * 3, np.float32); sd.vertices.foreach_get('co', v); sd.calc_loop_triangles(); f = np.empty(len(sd.loop_triangles) * 3, np.int32); sd.loop_triangles.foreach_get('vertices', f)
man['grain'] = dict(p=put('grain_p', v, np.float32), f=put('grain_f', f, np.uint32))
json.dump(man, open(f'{D}/man.json', 'w')); print('tayyor', flush=True)
