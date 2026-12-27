"""Shakl asboblari: hammasi numpy, (V,F,uv) qaytaradi. Qismlar (bo'g'im, material) bo'yicha yig'iladi."""
import bpy, numpy as np, math
from mathutils import Matrix, Vector
pi = math.pi
def T(x=0, y=0, z=0): return np.array(Matrix.Translation((x, y, z)))
def R(ax, deg):
    return np.array(Matrix.Rotation(math.radians(deg), 4, ax))
def S(x, y=None, z=None):
    y = x if y is None else y; z = x if z is None else z; return np.diag([x, y, z, 1.]).astype(float)
def aim(p, d, up=(0, 0, 1)):
    """matrix: local +Z -> d, local +Y ~ up"""
    z = np.array(d, float); z /= np.linalg.norm(z); u = np.array(up, float); x = np.cross(u, z)
    if np.linalg.norm(x) < 1e-5: x = np.cross((0, 1, 0), z)
    x /= np.linalg.norm(x); y = np.cross(z, x); M = np.eye(4); M[:3, 0] = x; M[:3, 1] = y; M[:3, 2] = z; M[:3, 3] = p; return M
def ap(M, V): return V @ M[:3, :3].T + M[:3, 3]
def fillet(P, r=.02, n=4):
    """round the corners of a polyline (any dim)"""
    P = [np.array(p, float) for p in P]; out = [P[0]]
    for a, b, c in zip(P, P[1:], P[2:]):
        u = a - b; v = c - b; lu = np.linalg.norm(u); lv = np.linalg.norm(v)
        if lu < 1e-6 or lv < 1e-6: continue
        d = min(r, lu * .45, lv * .45); p = b + u / lu * d; q = b + v / lv * d
        for t in np.linspace(0, 1, n + 1): out.append((1 - t) ** 2 * p + 2 * t * (1 - t) * b + t * t * q)
    out.append(P[-1]); return np.array(out)
def grid(nu, nv, cu=False, cv=False):
    f = []
    for i in range(nu if cu else nu - 1):
        for j in range(nv if cv else nv - 1):
            a = i * nv + j; b = ((i + 1) % nu) * nv + j; c = ((i + 1) % nu) * nv + (j + 1) % nv; d = i * nv + (j + 1) % nv; f.append((a, b, c, d))
    return f
def lathe(prof, seg=64, r=.02, n=4, sx=1, sy=1, cut=None):
    """profile (radius,z), outside when going up on +x"""
    P = fillet(prof, r, n) if r else np.array(prof, float); a = np.linspace(0, 2 * pi, seg, endpoint=False)
    V = np.stack([np.outer(np.cos(a), P[:, 0]) * sx, np.outer(np.sin(a), P[:, 0]) * sy, np.tile(P[:, 1], (seg, 1))], -1)
    if cut: V[..., 2] += cut(V)
    return V.reshape(-1, 3), grid(seg, len(P), True)
def cyl(r, h, seg=40, b=.015, r2=None):
    r2 = r if r2 is None else r2; return lathe([(0, 0), (r, 0), (r2, h), (0, h)], seg, b)
def torus(R0, r, seg=64, n=14, sx=1, sy=1):
    a = np.linspace(0, 2 * pi, n + 1); return lathe(np.stack([R0 + r * np.cos(a), r * np.sin(a)], 1), seg, 0, sx=sx, sy=sy)
def ball(r, seg=40, sx=1, sy=1, sz=1):
    a = np.linspace(-pi / 2, pi / 2, seg // 2 + 1); V, F = lathe(np.stack([r * np.cos(a), r * np.sin(a) * sz], 1), seg, 0, sx=sx, sy=sy); return V, F
def rbox(sx, sy, sz, r=.03, n=3, m=2, f=None):
    """rounded box, full sizes"""
    H = np.array([sx, sy, sz]) / 2; r = min(r, H.min() * .98); V = []; F = []
    def ln(h): return np.concatenate([np.linspace(-h, -h + r, n + 1), np.linspace(-h + r, h - r, m + 1)[1:-1], np.linspace(h - r, h, n + 1)])
    for ax in range(3):
        u, v = (ax + 1) % 3, (ax + 2) % 3; A, B = ln(H[u]), ln(H[v])
        for s in (-1, 1):
            g = np.zeros((len(A), len(B), 3)); g[..., ax] = s * H[ax]; g[..., u] = A[:, None]; g[..., v] = B[None]; o = sum(len(x) for x in V); V.append(g.reshape(-1, 3))
            F += [tuple(o + k for k in (q if s > 0 else q[::-1])) for q in grid(len(A), len(B))]
    V = np.concatenate(V); I = np.clip(V, -(H - r), H - r); D = V - I; L = np.linalg.norm(D, axis=1, keepdims=True); V = I + D / np.maximum(L, 1e-9) * r
    if f: V = f(V)
    return V, F
def frames(P, nrm=None, closed=False):
    P = np.asarray(P, float); Tn = np.roll(P, -1, 0) - np.roll(P, 1, 0) if closed else np.gradient(P, axis=0); Tn /= np.linalg.norm(Tn, axis=1, keepdims=True) + 1e-12
    if nrm is not None:
        N = np.asarray(nrm, float); N = N - (N * Tn).sum(1, keepdims=True) * Tn; N /= np.linalg.norm(N, axis=1, keepdims=True); return Tn, N, np.cross(Tn, N)
    n = np.cross(Tn[0], (0, 0, 1)); n = np.cross(Tn[0], (0, 1, 0)) if np.linalg.norm(n) < .1 else n; n /= np.linalg.norm(n); N = [n]
    for t in Tn[1:]: n = n - n.dot(t) * t; n = n / np.linalg.norm(n); N.append(n)
    N = np.array(N); return Tn, N, np.cross(Tn, N)
def tube(P, r=.03, seg=14, closed=False, caps=True):
    P = np.asarray(P, float); rr = np.broadcast_to(np.asarray(r, float), (len(P),)).copy()
    if caps and not closed:
        t0 = P[0] - P[1]; t0 /= np.linalg.norm(t0); t1 = P[-1] - P[-2]; t1 /= np.linalg.norm(t1); k = [(1., 0.02), (.94, .4), (.7, .75), (.02, 1.)]
        P = np.concatenate([[P[0] + t0 * rr[0] * h for _, h in k[::-1]], P, [P[-1] + t1 * rr[-1] * h for _, h in k]]); rr = np.concatenate([[rr[0] * c for c, _ in k[::-1]], rr, [rr[-1] * c for c, _ in k]])
    _, N, B = frames(P, closed=closed); a = np.linspace(0, 2 * pi, seg, endpoint=False)
    V = P[:, None] + rr[:, None, None] * (np.cos(a)[None, :, None] * N[:, None] + np.sin(a)[None, :, None] * B[:, None]); return V.reshape(-1, 3), grid(len(P), seg, closed, True)
def ribbon(P, nrm, w=.2, t=.03, closed=False, off=None):
    """leather band: flat side along nrm; w may vary"""
    P = np.asarray(P, float); _, N, B = frames(P, nrm, closed); w = np.broadcast_to(np.asarray(w, float), (len(P),)); e = min(t * .45, .02)
    c = [(-.5, 0, 0, e), (-.5, 1, e, 0), (.5, 1, -e, 0), (.5, 0, 0, e)]; Q = []
    for u, k, du, _ in c: pass
    prof = [(-.5, 0, 0), (-.5, .7, 0), (-.5, .93, e * .4), (-.5, 1, e * 1.2), (-.25, 1.06, 0), (0, 1.08, 0), (.25, 1.06, 0), (.5, 1, -e * 1.2), (.5, .93, -e * .4), (.5, .7, 0), (.5, 0, 0)]
    V = np.stack([P + B * (w * u + d)[:, None] + N * (t * k) for u, k, d in prof], 1); F = grid(len(P), len(prof), closed, True)
    if not closed: n = len(prof); F += [tuple(range(n))[::-1], tuple((len(P) - 1) * n + i for i in range(n))]
    return V.reshape(-1, 3), F
def coil(turns, r0, r1, th, L, n=220, wob=0):
    """rolled blanket: spiral band extruded along X"""
    a = np.linspace(0, turns * 2 * pi, n); r = np.linspace(r0, r1, n); mid = np.stack([r * np.cos(a), r * np.sin(a)], 1); t = np.gradient(mid, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nn = np.stack([t[:, 1], -t[:, 0]], 1)
    k = 10; xs = np.array([-.5, -.5, -.485, -.4, 0, .4, .485, .5, .5]); os_ = np.array([.1, .75, 1, 1, 1, 1, 1, .75, .1]) * th / 2
    prof = [(x * L, o) for x, o in zip(xs, os_)] + [(x * L, -o) for x, o in zip(xs[::-1], os_[::-1])]
    V = np.stack([np.concatenate([np.full((n, 1), x), mid + nn * o], 1) for x, o in prof], 1); return V.reshape(-1, 3), grid(n, len(prof), False, True) + [tuple(range(len(prof)))[::-1], tuple((n - 1) * len(prof) + i for i in range(len(prof)))]
class Kit:
    def __init__(s): s.p = {}
    def add(s, joint, mat, g, M=None):
        V, F = g; V = np.asarray(V, float); V = ap(M, V) if M is not None else V
        if M is not None and np.linalg.det(M[:3, :3]) < 0: F = [f[::-1] for f in F]
        s.p.setdefault(joint, []).append((mat, V, F))
def to_mesh(name, items, mats, merge=1e-5):
    import bmesh
    V = []; F = []; mi = []; o = 0; slots = sorted({m for m, _, _ in items})
    for m, v, f in items: V.append(v); F += [tuple(int(i) + o for i in q) for q in f]; mi += [slots.index(m)] * len(f); o += len(v)
    me = bpy.data.meshes.new(name); me.from_pydata(np.concatenate(V).tolist(), [], F)
    for m in slots: me.materials.append(mats[m])
    me.polygons.foreach_set('material_index', mi); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=merge); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-6); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.update(); return me
def obj(name, me, parent=None, coll=None):
    ob = bpy.data.objects.new(name, me); (coll or bpy.context.scene.collection).objects.link(ob)
    if parent: ob.parent = parent
    return ob
