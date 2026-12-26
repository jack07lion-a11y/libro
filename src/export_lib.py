"""Asset library: takes the finished characters, horses, props and places of the film out as separate packed .blend files (no rendering).
python3 export_lib.py <outdir> <shot|props|title> ...      thumbnails: python3 export_lib.py thumb file.blend out.jpg"""
import sys, os, re, time, numpy as np, bpy
from mathutils import Matrix, Vector
T = dict(s01=2., s02=.8, s03=1., s08=.6, s09=1., s10=1., s11=1., s15=.8, s20=2.6, s21=1., s22=1., s23=1., s25=.35, s26=1.5, s28=.8, s12=1.)
HTACK = ('red', 'gld', 'lthr', 'stl', 'stirrup', 'reins', 'rein', 'saddle', 'stirleather', 'lea', 'gems')
NAVK = dict(c0='Sardor', **{f'r{i}': f'Quvgin_otliq_{i + 1}' for i in range(8)}, **{f'f{i}': f'Navkar_piyoda_{i + 1}' for i in range(6)}, **{f'u{i}': f'Lashkar_otliq_{i + 1}' for i in range(4)})
HERO = dict(Tsit='Temur_yosh_otirgan', Tup='Temur_yosh_boshini_kotargan', Tstand='Temur_yosh_tik', Tride='Temur_yosh_ot_ustida')
PLACE = dict(s01='Joy_dasht_tun', s08='Joy_xaroba_tashqi', s11='Joy_xaroba_hovli', s15='Joy_xaroba_ichi', s20='Joy_chumoli_devori', s28='Joy_lashkargoh_gulxan_bayroq', s22='Joy_xaroba_darvoza')
def bounds(L):
    bpy.context.view_layer.update(); P = []
    for o in L:
        if o.type in ('MESH', 'CURVES') and o.data:
            a = o.data.attributes['position'].data; v = np.empty(len(a) * 3, np.float32); a.foreach_get('vector', v); v = v.reshape(-1, 3)[::max(1, len(a) // 4000)]; M = np.array(o.matrix_world); P.append(v @ M[:3, :3].T + M[:3, 3])
    P = np.concatenate(P); return P.min(0), P.max(0)
def save(out, name, groups, center=True, world=None, cam=None, note=''):
    """groups: {collection name: objects}"""
    f = f'{out}/{name}.blend'
    if os.path.exists(f): return
    s = bpy.data.scenes.new(name); s.render.engine = 'CYCLES'; s.world = world; A = [o for L in groups.values() for o in L if o]; keep = {}
    if center:
        a, b = bounds(A); c = Matrix.Translation(-Vector(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, a[2])))
        for o in A:
            if o.parent not in A: keep[o] = o.matrix_world.copy(); o.matrix_world = c @ o.matrix_world
    cols = []
    for n, L in groups.items():
        k = bpy.data.collections.new(n); s.collection.children.link(k); cols.append(k); k.asset_mark(); k.asset_data.description = note or n; [k.objects.link(o) for o in L if o and o.name not in k.objects]
    if cam: s.camera = cam
    src = bpy.context.scene; s.view_settings.view_transform = src.view_settings.view_transform; s.view_settings.look = src.view_settings.look; s.view_settings.exposure = src.view_settings.exposure; s.cycles_curves.shape = src.cycles_curves.shape; s.unit_settings.scale_length = 1
    for i in bpy.data.images:
        if i.users and not i.packed_file and i.source == 'FILE': i.pack()
    g = f'{f}.{os.getpid()}.blend'; bpy.data.libraries.write(g, {s}, fake_user=True, compress=True); os.replace(g, f); bpy.data.scenes.remove(s); [bpy.data.collections.remove(k) for k in cols]
    for o, m in keep.items(): o.matrix_world = m
    print('T', name, round(os.path.getsize(f) / 1e6, 1), 'MB', {k: len(v) for k, v in groups.items()}, flush=True)
def manobjs(m):
    L = [p[0] for p in m.parts] + [p[0] for p in m.rig_] + ([m.fl] if m.fl else []) + ([m.L] if m.L else [])
    if getattr(m, 'mouth', None): L += [m.ho, *m.eyes, *m.mouth.objs]
    return list(dict.fromkeys(L))
def shot(out, k):
    import film, dress, coat; W = film.W; mark = {}; RI = dress.Rider.__init__
    def spy(s, H, *a, **q): mark['h'] = set(bpy.data.objects); RI(s, H, *a, **q); mark['r'] = set(bpy.data.objects) - mark['h']
    dress.Rider.__init__ = spy; before = [None]; KI = film.King.__init__
    def kspy(s, *a, **q): before[0] = set(bpy.data.objects); KI(s, *a, **q)
    film.King.__init__ = kspy; film.setup(k); film.step(T[k]); used = set(); O = lambda: [o for o in bpy.data.objects if o not in used]
    if W.king:
        nm = lambda o: o.name.split('.')[0]; ho = [o for o in (mark['h'] - before[0])]; ri = [o for o in mark['r'] if nm(o) not in HTACK]; ho += [o for o in mark['r'] if nm(o) in HTACK]; ri += [o for o in W.king.mouth.objs if o not in ri]; E = W.king.E; print('king', sorted(nm(o) for o in ho), sorted(nm(o) for o in ri)); used |= set(ho) | set(ri) | {E}
        bpy.context.view_layer.update(); [setattr(o, 'parent', None) or setattr(o, 'matrix_world', M) for o, M in [(o, o.matrix_world.copy()) for o in ho + ri]]; save(out, 'Temur_shoh', {'TEMUR_SHOH': ri}, False); save(out, 'Ot_jiyron_shohona_egar', {'OT_JIYRON': ho}, False)   # one common origin: append both and the king sits in his saddle
    if W.hero:
        h = W.hero; L = list(dict.fromkeys([o for o in h.o.values()] + [h.N.head] + [o for o, _ in h.N.hair] + list(h.N.eyes) + list(h.mouth.objs))); L = [o for o in L if o.name in bpy.data.objects]; used |= set(L); G = {'TEMUR_YOSH': L}
        if h.horse is not None: H = h.horse.objs + [h.horse.reins]; used |= set(H); G['OT_OQ'] = H; save(out, 'Ot_oq_chopayotgan', {'OT_OQ': H})
        save(out, HERO[h.k], G)
    done = set()
    for m in W.men:
        L = manobjs(m); G = {NAVK[m.k].upper(): L}
        if m.horse is not None: G['OT'] = m.horse.objs + [m.horse.reins]
        [used.update(x) for x in G.values()]
        if m.k in done: continue
        done.add(m.k); save(out, NAVK[m.k], G)
    for h in W.horses: used |= set(h.objs) | {h.reins}
    if W.ant: L = W.ant.objs; used |= set(L); save(out, 'Chumoli_don_bilan', {'CHUMOLI': L})
    if k in PLACE:
        R = O(); c = lambda *n: [o for o in R if o.name.split('.')[0] in n]; li = [o for o in R if o.type in ('LIGHT', 'CAMERA')]; back = c('back', 'Cube'); g = [o for o in R if o.type == 'CURVES']; rest = [o for o in R if o not in li and o not in back and o not in g]
        save(out, PLACE[k], {k_: v for k_, v in {'JOY': rest, 'OT_MAYSA': g, 'OSMON_TUMAN': back, 'CHIROQ_KAMERA': li}.items() if v}, False, bpy.context.scene.world, bpy.context.scene.camera)
def props(out):
    import film, army, tack; film.reset('s11'); a = army; P = a.put; F = a.flame; G = {}
    def one(n, *L): G['BUYUM_' + n] = L
    X = lambda i, z=1.: a.place(i * 1.0, 0, z); q = a.data
    one('nayza', P('spear', a.geo(a.spear), a.M('wood'), X(0)), P('spearb', a.geo(a.blade), a.M('steel'), X(0))); one('qilich', P('sabre', a.geo(a.sabre), a.M('steel'), X(1))); one('qin', P('scab', a.geo(a.scabbard), a.M('leather'), X(2))); one('qalqon', P('shield', a.geo(a.shield), a.M('brass'), X(3))); one('mashala', P('torch', a.geo(a.torch), a.M('wood'), X(4)), P(('fl', 1, .9), F(1, .9), a.M('flame'), a.place(4., 0, 1.06)))
    one('oqdon', P('quiver', a.geo(a.quiver), a.M('leather'), X(5))); one('kamon', P('bow', a.geo(a.bow), a.M('wood'), X(6)))
    for i in range(3): one(f'dubulga_{i + 1}', P(('helm', i), a.helmet(i), a.M('steel'), X(7 + i)))
    for i in range(2): one(f'bayroq_{i + 1}', P(('ban', i), a.banner(i), a.banner_mat(i), X(11 + 2 * i, 2.)))
    save(out, 'Buyumlar_qurol_bayroq_mashala', G, False)
def title(out):
    import title as t; q = t.build(); t.pose(q, 1.6); A = list(bpy.data.objects); li = [o for o in A if o.type in ('LIGHT', 'CAMERA')]
    save(out, 'Sarlavha_oltin_harflar', {'SARLAVHA': [o for o in A if o not in li], 'CHIROQ_KAMERA': li}, False, bpy.context.scene.world, q[3])
def thumb(f, o):
    bpy.ops.wm.open_mainfile(filepath=f); s = bpy.data.scenes[0] if len(bpy.data.scenes) == 1 else next(x for x in bpy.data.scenes if x.collection.children); bpy.context.window.scene = s if bpy.context.window else s
    if not s.camera:
        a, b = bounds(list(s.objects)); c = (a + b) / 2; r = float(np.linalg.norm(b - a)) / 2; d = Vector((1., .62, .22)).normalized(); cam = bpy.data.cameras.new('c'); cam.lens = 60; q = bpy.data.objects.new('c', cam); s.collection.objects.link(q); q.location = Vector(c) + d * r * 4.3; q.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); s.camera = q
        w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .55, .62, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .7; l = bpy.data.lights.new('k', 'SUN'); l.energy = 4; l.angle = .1; q = bpy.data.objects.new('k', l); q.rotation_euler = Vector((-.8, -.2, -.9)).to_track_quat('-Z', 'Y').to_euler(); s.collection.objects.link(q)
    s.cycles.samples = 10; s.cycles.use_denoising = True; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 480, 360, 100; s.render.image_settings.file_format = 'JPEG'; s.render.filepath = o; bpy.ops.render.render(write_still=True, scene=s.name)
if __name__ == '__main__':
    if sys.argv[1] == 'thumb': [thumb(f, o) for f, o in zip(sys.argv[2::2], sys.argv[3::2])]
    else:
        out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True); t0 = time.time(); k = sys.argv[2]; (props if k == 'props' else title if k == 'title' else lambda o: shot(o, k))(out); print('T', k, 'done', round(time.time() - t0))
