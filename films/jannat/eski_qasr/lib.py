"""Jannat filmi: to'r (mesh) quruvchi va yordamchilar. Hammasi koddan."""
import numpy as np, bpy, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'src'))
from nodes import G
W = os.environ.get('JW', '/tmp/jannat'); os.makedirs(W, exist_ok=True)
TAU = 2 * np.pi
class M:
    """Bir nechta to'rni bitta obyektga yig'adi: nuqta, yuz, material, uv."""
    def __init__(s): s.v, s.f, s.m, s.uv, s.s, s.n = [], [], [], [], [], 0
    def raw(s, v, f, uv, mat, smooth):
        s.v.append(np.asarray(v, 'f4')); s.f.append(np.asarray(f, 'i4') + s.n); s.uv.append(np.asarray(uv, 'f4')); k = len(f)
        s.m.append(np.broadcast_to(np.asarray(mat, 'i4'), (k,)).copy()); s.s.append(np.full(k, smooth)); s.n += len(v)
    def grid(s, P, uv, mat=0, smooth=True, flip=False):
        h, w = P.shape[:2]; i = np.arange(h * w).reshape(h, w); f = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
        if flip: f = f[:, ::-1]
        if not np.isscalar(mat): mat = np.repeat(np.asarray(mat), w - 1)
        s.raw(P.reshape(-1, 3), f, uv.reshape(-1, 2), mat, smooth)
    def box(s, x0, x1, y0, y1, z0, z1, mat, t=4.):
        for a, b, c, d in (((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)), ((x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)), ((x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)), ((x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)), ((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)), ((x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0))):
            p = np.array([a, b, c, d], 'f4'); e = np.abs(p - p[0]); u = e[:, 0] + e[:, 1] if e[:, 2].max() > 0 else e[:, 0]; v = e[:, 2] if e[:, 2].max() > 0 else e[:, 1]
            s.raw(p, [[0, 1, 2, 3]], np.stack([u + p[0, 0], v + p[0, 2]], -1) / t, mat, False)
    def lathe(s, prof, n=32, mat=0, c=(0, 0, 0), ur=1., vr=1., lobes=0, amp=0., twist=0., smooth=True, a0=0., a1=TAU):
        prof = np.asarray(prof, float); th = np.linspace(a0, a1, n + 1); r, z = prof[:, 0:1], prof[:, 1:2]; q = (z - z.min()) / max(np.ptp(z), 1e-6)
        rr = r * (1 + (amp * (np.abs(np.cos((th[None] + twist * q) * lobes / 2)) - .65) if lobes else 0 * th[None]))
        P = np.stack([rr * np.cos(th) + c[0], rr * np.sin(th) + c[1], np.broadcast_to(z, rr.shape) + c[2]], -1)
        L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(prof, axis=0).T))]); uv = np.stack(np.broadcast_arrays(th[None] / TAU * ur, L[:, None] / L[-1] * vr), -1)
        s.grid(P, uv, mat, smooth)
    def add(s, o, T=None):
        for v, f, uv, m, sm, off in zip(o.v, o.f, o.uv, o.m, o.s, np.cumsum([0] + [len(v) for v in o.v[:-1]])):
            vv = v if T is None else v @ T[:3, :3].T + T[:3, 3]; s.raw(vv, f - off, uv, m, False); s.s[-1] = sm
    def data(s, name, mats):
        tri = [f for f in s.f if f.shape[1] == 3]; v = np.concatenate(s.v); me = bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co', v.ravel())
        cnt = np.concatenate([np.full(len(f), f.shape[1]) for f in s.f]); L = np.concatenate([f.ravel() for f in s.f]); me.loops.add(len(L)); me.loops.foreach_set('vertex_index', L)
        me.polygons.add(len(cnt)); me.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(cnt)[:-1]]).astype('i4')); me.polygons.foreach_set('material_index', np.concatenate(s.m)); me.polygons.foreach_set('use_smooth', np.concatenate(s.s))
        u = me.uv_layers.new(name='uv'); u.data.foreach_set('uv', np.concatenate(s.uv)[L].ravel()); 
        for m in mats: me.materials.append(m)
        me.update(); me.validate(); return me
def T(x=0, y=0, z=0, rz=0., s=1., sz=None):
    c, k = np.cos(rz), np.sin(rz); m = np.eye(4); m[:3, :3] = np.array([[c, -k, 0], [k, c, 0], [0, 0, 1]]) @ np.diag([s, s, sz or s]); m[:3, 3] = x, y, z; return m
def put(me, t=None, name='o'):
    from mathutils import Matrix
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if t is not None: o.matrix_world = Matrix(t.tolist())
    return o
def scatter(me, pos, scale, yaw, name='sc', tilt=.0, seed=0):
    """Ko'p nusxa: har yuzcha bitta nusxa (joy, burilish, kattalik)."""
    r = np.random.default_rng(seed); n = len(pos); c, s = np.cos(yaw), np.sin(yaw); X = np.stack([c, s, r.normal(0, tilt, n)], -1); Y = np.stack([-s, c, r.normal(0, tilt, n)], -1); h = np.asarray(scale)[:, None] * .5
    # FACES nusxasi: X o'qi birinchi qirra bo'ylab, kattalik = sqrt(yuza)
    v = np.stack([pos - X * h - Y * h, pos + X * h - Y * h, pos + X * h + Y * h, pos - X * h + Y * h], 1).reshape(-1, 3); k = M(); k.raw(v, np.arange(4 * n).reshape(-1, 4), v[:, :2], 0, False)
    p = put(k.data(name, []), name=name); p.instance_type = 'FACES'; p.use_instance_faces_scale = True; p.show_instancer_for_render = False; p.show_instancer_for_viewport = False
    o = put(me, name=name + '_src'); o.parent = p; return p
def image(name, a, data=True):
    h, w = a.shape[:2]; a = a if a.ndim == 3 else np.repeat(a[..., None], 3, -1); im = bpy.data.images.new(name, w, h, float_buffer=True, is_data=data); im.pixels.foreach_set(np.concatenate([a, np.ones((h, w, 1))], -1)[::-1].astype('f4').ravel()); im.update(); im.pack(); return im
