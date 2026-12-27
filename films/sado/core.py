"""Sado: shared helpers. Meshes, curves, tracks, shader-side height fog."""
import sys, os, numpy as np, bpy
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates
D = os.path.dirname(os.path.abspath(__file__)); sys.path.append(D + '/../../src')
from nodes import G as _G
class G(_G):
    def set(s, so, v):
        if not isinstance(v, bpy.types.NodeSocket) and so.type == 'RGBA' and np.ndim(v) == 0: v = (v, v, v)
        _G.set(s, so, v)
C = D + '/../../cache/sado'; os.makedirs(C, exist_ok=True)
def norm(v): v = np.asarray(v, float); return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)
def ss(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
_N = __import__('scipy.ndimage').ndimage.spline_filter(np.random.default_rng(5).random((48, 48, 48)), 3, mode='grid-wrap')
def noise3(p, s=1.): p = np.asarray(p, float); return (map_coordinates(_N, (p.reshape(-1, 3) * s).T % 48, order=3, mode='grid-wrap', prefilter=False) * 2 - 1).reshape(p.shape[:-1])
def fbm(p, s, o=4): return sum(noise3(np.asarray(p) + 7.3 * i, s * 2 ** i) / 2 ** i for i in range(o))
# ---------------------------------------------------------------- rotations
def rot(axis, a):
    x, y, z = norm(axis); c, s = np.cos(a), np.sin(a); K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]]); return np.eye(3) + s * K + (1 - c) * K @ K
def euler(yaw=0, pitch=0, roll=0): return rot((0, 0, 1), yaw) @ rot((0, 1, 0), pitch) @ rot((1, 0, 0), roll)   # pitch>0 = nose down
def swing(a, b):
    a, b = norm(a), norm(b); v = np.cross(a, b); c = a @ b
    if c < -.9999: v = np.cross(a, [.3, .9, .1]); return rot(v, np.pi)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K / (1 + c)
def frame(x, z):
    x = norm(x); y = norm(np.cross(z, x)); return np.stack([x, y, np.cross(x, y)], 1)
def tr(R, p): M = np.eye(4); M[:3, :3] = R; M[:3, 3] = p; return M
def key(t, ks):
    """monotone cubic through (time, value) keys: every extreme eases in and out"""
    T = [k[0] for k in ks]; V = np.array([k[1] for k in ks], float)
    if len(T) == 1: return V[0]
    return PchipInterpolator(T, V, axis=0)(np.clip(t, T[0], T[-1]))
# ---------------------------------------------------------------- blender data
def link(o): bpy.context.scene.collection.objects.link(o); return o
def mesh(name, v, f, mat=None):
    m = bpy.data.meshes.new(name); v = np.asarray(v, np.float32); f = np.asarray(f, np.int32); k = f.shape[1]
    m.vertices.add(len(v)); m.vertices.foreach_set('co', v.ravel()); m.loops.add(f.size); m.loops.foreach_set('vertex_index', f.ravel()); m.polygons.add(len(f)); m.polygons.foreach_set('loop_start', np.arange(len(f)) * k)
    m.update(calc_edges=True); m.validate(); m.shade_smooth()
    if mat: m.materials.append(mat)
    return link(bpy.data.objects.new(name, m))
def attr(o, name, a, dom='POINT'):
    a = np.asarray(a, np.float32); d = o.data; A = d.attributes.get(name) or d.attributes.new(name, 'FLOAT' if a.ndim == 1 else 'FLOAT_VECTOR', dom); A.data.foreach_set('value' if a.ndim == 1 else 'vector', a.ravel())
def setpos(o, v, vel=None):
    v = np.asarray(v, np.float32)
    if o.type == 'MESH': o.data.vertices.foreach_set('co', v.ravel())
    else: o.data.attributes['position'].data.foreach_set('vector', v.ravel())
    if vel is not None: attr(o, 'velocity', vel)
    if o.type == 'MESH': o.data.update()
    o.data.update_tag()
def curves(name, n, k, mat):
    cu = bpy.data.hair_curves.new(name); cu.add_curves([k] * n); o = bpy.data.objects.new(name, cu); cu.materials.append(mat); return link(o)
def tube_faces(n, m, closed=True):
    i, j = np.mgrid[0:n - 1, 0:m if closed else m - 1]; i, j = i.ravel(), j.ravel(); q = (j + 1) % m; return np.stack([i * m + j, i * m + q, (i + 1) * m + q, (i + 1) * m + j], 1)
def sphere(seg=48, r=1.):
    n = seg // 2 + 1; a = np.linspace(1e-3, np.pi - 1e-3, n); b = np.linspace(0, 2 * np.pi, seg, endpoint=False); A, B = np.meshgrid(a, b, indexing='ij'); return np.stack([np.cos(A), np.sin(A) * np.cos(B), np.sin(A) * np.sin(B)], -1).reshape(-1, 3) * r, tube_faces(n, seg)
def lathe(prof, seg=96, axis='z'):
    """prof (r, h)"""
    p = np.asarray(prof, float); b = np.linspace(0, 2 * np.pi, seg, endpoint=False); v = np.stack([p[:, :1] * np.cos(b), p[:, :1] * np.sin(b), np.repeat(p[:, 1:2], seg, 1)], -1).reshape(-1, 3); return (v if axis == 'z' else v[:, [2, 0, 1]]), tube_faces(len(p), seg)[:, ::-1]
def tube(path, r, m=14, lat=(0, 1, 0)):
    P = np.asarray(path, float); T = norm(np.gradient(P, axis=0)); N = np.zeros_like(P); x = np.asarray(lat, float)
    for i in range(len(P)): x = norm(x - T[i] * (x @ T[i])); N[i] = x
    B = np.cross(T, N); a = np.linspace(0, 2 * np.pi, m, endpoint=False); r = np.broadcast_to(np.asarray(r, float), len(P))[:, None, None]
    return (P[:, None] + r * (N[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None])).reshape(-1, 3), tube_faces(len(P), m)
def join(parts):
    V, F, o = [], [], 0
    for v, f in parts: V.append(v); F.append(f + o); o += len(v)
    return np.concatenate(V), np.concatenate(F)
def rbox(size, bev=.02, sub=6):
    """rounded box as a superellipsoid-free cube sphere clamp"""
    n = 2 * sub + 2; g = np.r_[np.linspace(-1, -1 + 1e-3, 1), np.linspace(-1, 1, n)[1:-1], 1]; V, F, o = [], [], 0; s = np.asarray(size, float) / 2
    for ax in range(3):
        for sg in (-1, 1):
            a, b = np.meshgrid(g, g, indexing='ij'); p = np.zeros((n, n, 3)); p[..., ax] = sg; p[..., (ax + 1) % 3] = a; p[..., (ax + 2) % 3] = b
            # concentrate samples at the corners so the bevel is round
            q = p.copy(); q = np.sign(q) * (1 - (1 - np.abs(q)) ** 1.7); w = q * s; inner = np.clip(w, -(s - bev), s - bev); d = w - inner; e = inner + bev * d / (np.linalg.norm(d, axis=-1, keepdims=True) + 1e-9); f = tube_faces(n, n, False); V.append(e.reshape(-1, 3)); F.append((f if sg < 0 else f[:, ::-1])[:, ::-1] + o if False else (f if sg > 0 else f[:, ::-1]) + o); o += n * n
    return np.concatenate(V), np.concatenate(F)
# ---------------------------------------------------------------- fog that lives in the shaders (free, noiseless, correct with blur and focus)
class Fog:
    def __init__(s):
        g = s.g = bpy.data.node_groups.new('FOG', 'ShaderNodeTree'); I = g.interface
        I.new_socket('P', in_out='INPUT', socket_type='NodeSocketVector'); I.new_socket('Fac', in_out='OUTPUT', socket_type='NodeSocketFloat'); I.new_socket('Col', in_out='OUTPUT', socket_type='NodeSocketColor')
        t = object.__new__(G); t.t = g; s.v = {}; gi = g.nodes.new('NodeGroupInput'); go = g.nodes.new('NodeGroupOutput'); P = gi.outputs[0]
        def val(n, x): q = g.nodes.new('ShaderNodeValue'); q.outputs[0].default_value = x; s.v[n] = q.outputs[0]; return q.outputs[0]
        def col(n, x): q = g.nodes.new('ShaderNodeRGB'); q.outputs[0].default_value = (*x, 1); s.v[n] = q.outputs[0]; return q.outputs[0]
        def vec(n): q = g.nodes.new('ShaderNodeCombineXYZ'); s.v[n] = q; return q.outputs[0]
        cam, sun = vec('cam'), vec('sun'); rho, h0, H, tm = val('rho', .03), val('h0', 0.), val('H', 3.), val('time', 0.)
        M = t.math; V = lambda op, a, b, o=0: t.n('VectorMath', o, dict(operation=op), i0=a, i1=b)
        d = V('SUBTRACT', P, cam); dist = t.n('VectorMath', 1, dict(operation='LENGTH'), i0=d); dr = t.n('VectorMath', 0, dict(operation='NORMALIZE'), i0=d)
        zz = lambda a: t.n('SeparateXYZ', 2, None, Vector=a)
        zp, zc, dz = zz(P), zz(cam), zz(dr)
        # rolling noise lifts and lowers the top of the fog
        q = t.n('Mapping', 0, None, Vector=P, Scale=(.045, .045, .11)); q = V('ADD', q, t.n('CombineXYZ', 0, None, X=M('MULTIPLY', tm, .16), Y=M('MULTIPLY', tm, .05), Z=0.)); nz = M('ADD', .5, M('MULTIPLY', M('SUBTRACT', t.noise(q, 1., 3.), .5), M('EXPONENT', M('DIVIDE', dist, -110.))))
        lift = M('MULTIPLY', M('SUBTRACT', nz, .5), val('roll', 5.)); hh = M('ADD', h0, lift)
        e = lambda z: M('EXPONENT', M('MINIMUM', M('DIVIDE', M('SUBTRACT', hh, z), H), 6.))
        num = M('SUBTRACT', e(zc), e(zp)); den = M('DIVIDE', M('SUBTRACT', zp, zc), H); aden = M('ABSOLUTE', den)
        flat = M('LESS_THAN', aden, .01); avg = M('ADD', M('MULTIPLY', flat, e(zc)), M('MULTIPLY', M('SUBTRACT', 1., flat), M('DIVIDE', num, M('ADD', den, M('MULTIPLY', flat, 1.)))))
        near = val('near', 0.); dd = M('MAXIMUM', M('SUBTRACT', dist, near), 0.); tau = M('MULTIPLY', M('MULTIPLY', rho, dd), avg); fac = M('MULTIPLY', M('SUBTRACT', 1., M('EXPONENT', M('MULTIPLY', tau, -1.))), val('max', 1.))
        up = t.ramp(dz, -.25, .45); c = t.mix(up, col('low', (.2, .3, .45)), col('high', (.3, .4, .6)))
        sd = M('MAXIMUM', V('DOT_PRODUCT', dr, sun, 1), 0.); gl = M('ADD', M('MULTIPLY', M('POWER', sd, 5.), .35), M('MULTIPLY', M('POWER', sd, 48.), 1.)); c = t.mix(M('MULTIPLY', gl, val('glow', 0.)), c, col('suncol', (1, .6, .3)), 'ADD')
        c = t.mix(1., c, t.n('CombineXYZ', 0, None, X=M('ADD', .82, M('MULTIPLY', nz, .36)), Y=M('ADD', .82, M('MULTIPLY', nz, .36)), Z=M('ADD', .82, M('MULTIPLY', nz, .36))), 'MULTIPLY')
        g.links.new(fac, go.inputs[0]); g.links.new(c, go.inputs[1])
    def set(s, **k):
        for n, x in k.items():
            q = s.v[n]
            if n in ('cam', 'sun'):
                for i in range(3): q.inputs[i].default_value = float(x[i])
            elif np.ndim(x): q.default_value = (*[float(a) for a in x], 1)
            else: q.default_value = float(x)
    def wrap(s, m):
        t = m.node_tree; out = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); src = out.inputs[0].links[0].from_socket; N = t.nodes.new
        grp = N('ShaderNodeGroup'); grp.node_tree = s.g; geo = N('ShaderNodeNewGeometry'); lp = N('ShaderNodeLightPath'); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; em = N('ShaderNodeEmission'); mx = N('ShaderNodeMixShader'); L = t.links.new
        L(geo.outputs['Position'], grp.inputs[0]); L(grp.outputs[0], mu.inputs[0]); L(lp.outputs['Is Camera Ray'], mu.inputs[1]); L(grp.outputs[1], em.inputs[0]); L(mu.outputs[0], mx.inputs[0]); L(src, mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0])
        m.cycles.emission_sampling = 'NONE'
