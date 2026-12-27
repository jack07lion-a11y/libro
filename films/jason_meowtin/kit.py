"""Character kit: sculpted heads with a real mouth, 52 ARKit face shapes, skeleton, skin weights, attached fur."""
import sys, os, numpy as np, bpy
from mathutils import Matrix, Vector
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../src'))
from sdf import Sculpt as Sculpt0, UNION, SUB, RIDGE, INTER, norm
class Sculpt(Sculpt0):
    """the horse engine mirrors across y; people face -y here, so mirror across x"""
    def ell(s, c, r, axes=None, op=UNION, k=.02, amp=0, mir=False):
        super().ell(c, r, axes, op, k, amp, False)
        if mir: super().ell(np.array(c) * [-1, 1, 1], r, axes, op, k, amp, False)
    def mesh(s, lo, hi, h, half=False):
        from skimage.measure import marching_cubes; lo = np.array(lo, float); n = np.ceil((np.array(hi, float) - lo) / h).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + h * np.arange(n[i]) for i in range(3)], indexing='ij'), -1)
        v, f, _, _ = marching_cubes(s.eval(g), 0.); v = v * h + lo; v, f = weld(v, f, .22 * h); a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; return v, f[:, ::-1] if np.einsum('ij,ij->', a, np.cross(b, c)) < 0 else f
    def tube(s, pts, w, hu=None, hd=None, lat=(1, 0, 0), op=UNION, k=.02, amp=0, mir=False, n=40, cap=None):
        P = np.asarray(pts, float); super().tube(P, w, hu, hd, lat, op, k, amp, False, n, cap)
        if mir: super().tube(P * [-1, 1, 1], w, hu, hd, lat, op, k, amp, False, n, cap)
def weld(v, f, r):
    """needle triangles from marching cubes shade as dark specks: join points that nearly coincide"""
    from scipy.spatial import cKDTree; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    p = cKDTree(v).query_pairs(r, output_type='ndarray'); n = len(v); m, l = connected_components(coo_matrix((np.ones(len(p)), (p[:, 0], p[:, 1])), (n, n)), directed=False); c = np.bincount(l, minlength=m)[:, None]
    q = np.stack([np.bincount(l, v[:, i], m) for i in range(3)], 1) / c; g = l[f]; return q, g[(g[:, 0] != g[:, 1]) & (g[:, 1] != g[:, 2]) & (g[:, 0] != g[:, 2])]
rng = np.random.default_rng(7)
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
L, R = 'Left', 'Right'
ARKIT = ['browDownLeft','browDownRight','browInnerUp','browOuterUpLeft','browOuterUpRight','cheekPuff','cheekSquintLeft','cheekSquintRight',
 'eyeBlinkLeft','eyeBlinkRight','eyeLookDownLeft','eyeLookDownRight','eyeLookInLeft','eyeLookInRight','eyeLookOutLeft','eyeLookOutRight',
 'eyeLookUpLeft','eyeLookUpRight','eyeSquintLeft','eyeSquintRight','eyeWideLeft','eyeWideRight','jawForward','jawLeft','jawOpen','jawRight',
 'mouthClose','mouthDimpleLeft','mouthDimpleRight','mouthFrownLeft','mouthFrownRight','mouthFunnel','mouthLeft','mouthLowerDownLeft',
 'mouthLowerDownRight','mouthPressLeft','mouthPressRight','mouthPucker','mouthRight','mouthRollLower','mouthRollUpper','mouthShrugLower',
 'mouthShrugUpper','mouthSmileLeft','mouthSmileRight','mouthStretchLeft','mouthStretchRight','mouthUpperUpLeft','mouthUpperUpRight',
 'noseSneerLeft','noseSneerRight','tongueOut']

# ---------- blender helpers
def link(ob, col=None): (col or bpy.context.scene.collection).objects.link(ob); return ob
def mesh(name, v, f, mat=None, smooth=True, col=None):
    me = bpy.data.meshes.new(name); me.from_pydata(np.asarray(v).tolist(), [], [list(map(int, q)) for q in f]) if not isinstance(f, np.ndarray) else tri(me, v, f)
    me.update(); me.shade_smooth() if smooth else None; ob = link(bpy.data.objects.new(name, me), col)
    if mat: me.materials.append(mat)
    return ob
def tri(me, v, f):
    n, k = f.shape; me.vertices.add(len(v)); me.vertices.foreach_set('co', np.asarray(v, np.float32).ravel()); me.loops.add(n * k); me.polygons.add(n)
    me.loops.foreach_set('vertex_index', f.astype(np.int32).ravel()); me.polygons.foreach_set('loop_start', np.arange(0, n * k, k, dtype=np.int32)); me.update(calc_edges=True)
def attr(ob, name, a, dom='POINT'):
    a = np.asarray(a, np.float32); A = ob.data.attributes
    if name in A: A.remove(A[name])
    t = 'FLOAT' if a.ndim == 1 else 'FLOAT_VECTOR'; x = A.new(name, t, dom); x.data.foreach_set('value' if a.ndim == 1 else 'vector', a.ravel())
def coords(ob):
    a = np.empty(len(ob.data.vertices) * 3, np.float32); ob.data.vertices.foreach_get('co', a); return a.reshape(-1, 3).astype(float)

# ---------- head
class Head:
    """star-shaped sculpt; vertices live in an elliptic grid around the mouth slit, so the mouth really opens"""
    def __init__(s, sc, c, m, a, rest, lines=.014, nth=256, nmu=130, depth=.15):
        s.S = sc; s.c = np.array(c, float); s.m = norm(np.array(m, float)); s.X = np.array([1., 0, 0]); s.Z = np.cross(s.X, s.m) * -1
        if s.Z[2] < 0: s.Z = -s.Z
        s.a = a; s.rest = rest; s.ck = 1.; s.nth = nth; s.nmu = nmu; s.lw = lines; s.depth = depth; s.arr = sc.arrays()
        th = np.linspace(0, 2 * np.pi, nth, endpoint=False) + np.pi / nth; mu = np.linspace(0, 1, nmu) ** 1.25 * np.arccosh(np.pi / a)
        M, T = np.meshgrid(mu, th, indexing='ij'); u, v = a * np.cosh(M) * np.cos(T), a * np.sinh(M) * np.sin(T)
        rho = np.hypot(u, v); k = sm(.75, 1, np.linspace(0, 1, nmu))[:, None]; tgt = (a * np.cosh(M)); f = 1 + k * (tgt / np.maximum(rho, 1e-6) - 1); u *= f; v *= f
        ni = 14; e = np.linspace(0, 1, ni + 1)[1:]
        ui = np.repeat(a * np.cos(th)[None], ni, 0) * (1 - .25 * e[:, None] ** 2); dp = depth * e ** 1.3
        s.u = np.r_[ui[::-1].ravel(), u.ravel()]; s.v = np.r_[np.zeros(ni * nth), v.ravel()]; s.side = np.tile(np.sin(th), ni + nmu)
        s.dp = np.r_[np.repeat(dp[::-1], nth), np.zeros(nmu * nth)]; s.nr = ni + nmu; s.ni = ni
        i = np.arange(s.nr - 1)[:, None] * nth; j = np.arange(nth)[None]; j2 = (j + 1) % nth
        q = np.stack([i + j, i + j2, i + nth + j2, i + nth + j], -1).reshape(-1, 4)[:, ::-1]
        s.f = np.r_[q, [[0 + k, (k + 1) % nth, (nth - 2 - k) % nth, (nth - 1 - k) % nth] for k in range(nth // 2 - 1)]]
        s.hang = np.zeros(len(s.u))
    def dir(s, u, v):
        r = np.hypot(u, v); q = np.sinc(r / np.pi); return np.cos(r)[..., None] * s.m + q[..., None] * (u[..., None] * s.X + v[..., None] * s.Z)
    def rad(s, d):
        from sdf import eval_pts
        ev = lambda r: eval_pts(s.c + d * r[:, None], *s.arr); n = len(d); hi = np.full(n, .75); done = np.zeros(n, bool)
        for _ in range(60):
            q = ev(hi); done |= q < 1e-5; hi = np.where(done, hi, hi - np.maximum(q * .8, 1e-6))
        return hi
    def radpoint(s, x, z):
        d = norm(np.array([[x, -np.sqrt(max(.3 ** 2 - x * x - z * z, .01)), z]])); return d * s.rad(d)[:, None]
    def uvof(s, p):
        d = norm(np.asarray(p, float) - s.c); r = np.arccos(np.clip(d @ s.m, -1, 1)); a, b = d @ s.X, d @ s.Z; h = np.hypot(a, b) + 1e-9; return r * a / h, r * b / h
    # displacement of the lip line: returns du,dv,h (radial) for lip parameter x=-1..1 and side
    def lips(s, k, x, up, far=0.):
        p = np.clip(1 - x * x, 0, 1); q = p ** (.55 + 1.1 * sm(0, .16, far)); Lw = sm(-.25, .9, x); Rw = sm(-.25, .9, -x); W = Lw if k.endswith(L) else Rw; sg = 1 if k.endswith(L) else -1
        A = s.a / .36; o = np.zeros_like(x); lo = 1 - up; b = k.replace(L, '').replace(R, '') if k not in ('mouthLeft', 'mouthRight', 'jawLeft', 'jawRight') else k
        t = {'jawOpen': (-.05 * x, -.46 * q * lo + .035 * q * up - .05 * x * x, 0), 'mouthSmile': (.085 * sg * W, .125 * W ** 1.6 - .012 * p * W, 0), 'mouthFrown': (.01 * sg * W, -.13 * W ** 1.5, 0),
             'mouthPucker': (-.23 * x, .02 * p * up - .03 * p * lo, .03), 'mouthFunnel': (-.17 * x, .075 * q * up - .12 * q * lo, .022), 'mouthStretch': (.09 * sg * W, -.035 * W, 0),
             'mouthLowerDown': (o, -.10 * q * lo * (.35 + W), 0), 'mouthUpperUp': (o, .09 * q * up * (.35 + W), 0), 'mouthLeft': (o + .10, .02 * x, 0), 'mouthRight': (o - .10, -.02 * x, 0),
             'mouthRollLower': (o, .02 * p * lo, -.012 * lo), 'mouthRollUpper': (o, -.02 * p * up, -.012 * up), 'mouthShrugLower': (o, .05 * p, .01 * lo), 'mouthShrugUpper': (o, .045 * p, .008 * up),
             'mouthPress': (.015 * sg * W, .01 * W, -.008 * W), 'mouthDimple': (.045 * sg * W, .02 * W, -.012 * W), 'mouthClose': (o, .44 * q * lo - .02 * q * up, 0),
             'jawLeft': (.09 * p * lo + .03, o, 0), 'jawRight': (-.09 * p * lo - .03, o, 0), 'jawForward': (o, .012 * lo * p, .025 * lo), 'noseSneer': (o, .045 * W * p * up, 0), 'cheekSquint': (.01 * sg * W, .03 * W, 0)}.get(b)
        if t is None: return None
        return t[0] * A, t[1] * A, t[2] + o
    def deform(s, w, u=None, v=None, side=None, dp=None, lipw=None):
        """w: {shape: value}; returns 3D points"""
        own = u is None
        if own: u, v, side, dp = s.u, s.v, s.side, s.dp
        up = (side > 0).astype(float); far = np.maximum(np.hypot(np.maximum(np.abs(u) - s.a, 0), v), 0); x = np.clip(u / (s.a + .55 * far), -1, 1)
        fall = np.exp(-(far / .30) ** 2) if lipw is None else np.full(len(u), float(lipw)); jaw = np.where(side > 0, fall, np.exp(-(far / .55) ** 2)) if lipw is None else fall
        du = np.zeros(len(u)); dv = s.rest(x) * (np.exp(-(far / .22) ** 2) if lipw is None else 1); h = np.zeros(len(u))
        for k, a in w.items():
            t = s.lips(k, x, up, far)
            if t is None or a == 0: continue
            W = jaw if k in ('jawOpen', 'jawForward', 'jawLeft', 'jawRight', 'mouthClose') else fall; du = du + a * W * t[0]; dv = dv + a * W * t[1]; h = h + a * W * t[2]
        U, V = u + du, v + dv; d = s.dir(U, V); P = s.rad(d)
        crease = np.exp(-(far / .028) ** 2) * .007 if lipw is None else 0
        for g in (1, -1):
            n = L if g > 0 else R; C = lambda cu, cv, r: np.exp(-((U - g * cu * s.a / .36) ** 2 + (V - cv * s.a / .36) ** 2) / (r * s.a / .36) ** 2)
            h = h + w.get('cheekPuff', 0) * .045 * C(.46, .02, .25) + s.ck * w.get('cheekSquint' + n, 0) * .018 * C(.44, .30, .15) + s.ck * w.get('mouthSmile' + n, 0) * .016 * C(.50, .20, .15) - w.get('mouthDimple' + n, 0) * .01 * C(.46, .05, .05)
        p = s.c + d * (P + h - crease - dp)[:, None]
        for g in (1, -1):                                       # nose wrinkle: a real 3D pull
            a = w.get('noseSneer' + (L if g > 0 else R), 0)
            if a: 
                q = p - s.nose; q0 = q[:, 0] * g; r2 = (q ** 2).sum(1); r0 = s.nr0
                p = p + a * (np.exp(-r2 / (1.5 * r0) ** 2) * sm(-.6 * r0, .5 * r0, q0))[:, None] * np.array([0, -.10 * r0, .42 * r0])
                br = np.exp(-((q[:, 0] - g * .45 * r0) / (.45 * r0)) ** 2) * np.exp(-((q[:, 2] - 1.35 * r0) / (.5 * r0)) ** 2); p = p + (a * br * .10 * r0 * np.cos((q[:, 2] / r0 - 1.35) * 11))[:, None] * d
        if w.get('noseTwitch'): p = p + w['noseTwitch'] * (np.exp(-((p - s.nose) ** 2).sum(1) / (1.3 * s.nr0) ** 2))[:, None] * np.array([.35 * s.nr0, 0, .1 * s.nr0])
        return p
    def build(s, name, mat, extra=()):
        v = s.deform({}); s.v0 = v; ob = mesh(name, v, s.f.astype(int), mat); keys(ob, lambda w: s.deform(w), v, list(ARKIT) + list(extra))
        far = np.hypot(np.maximum(np.abs(s.u) - s.a, 0), s.v); attr(ob, 'line', np.where(s.dp > 0, 1, 1 - sm(s.lw * .75, s.lw * 1.15, far))); attr(ob, 'inner', sm(.006, .02, s.dp)); s.far = far
        attr(ob, 'rest', v); return ob
def keys(ob, fn, v, names):
    ob.shape_key_add(name='Basis')
    for k in names:
        q = fn({k: 1.}); b = ob.shape_key_add(name=k); b.value = 0; b.slider_min = -.5; b.slider_max = 1.5
        if np.abs(q - v).max() > 1e-6: b.data.foreach_set('co', q.astype(np.float32).ravel())
def follow(ob, face, names=None):
    """shape keys of ob copy the values of the main face mesh"""
    for b in ob.data.shape_keys.key_blocks[1:]:
        if names and b.name not in names: continue
        d = b.driver_add('value').driver; d.type = 'SUM'; x = d.variables.new(); x.targets[0].id_type = 'KEY'; x.targets[0].id = face.data.shape_keys; x.targets[0].data_path = f'key_blocks["{b.name}"].value'

# ---------- drawn features: ink that slides over the surface (u,v = angles around the mouth, n = height)
def lift(H, u, v, n, w=None):
    d = H.dir(u, v); return H.c + d * (H.rad(d) + n)[:, None]
def at(H, x, z): return [float(q[0]) for q in H.uvof(H.c[None] + H.radpoint(x, z))]
def ink(name, H, face, arm, mat, line, names, th=.0045, m=36, nr=10, taper=(.35, .35), flat=.8, bone='head', up=.0005):
    """line(w, t) -> (u, v): a pen stroke with round, slightly thinned ends"""
    t = np.linspace(0, 1, m); ph = np.linspace(0, 2 * np.pi, nr, endpoint=False); e = np.sqrt(np.clip(1 - np.abs(2 * t - 1) ** 14, .0, 1)); pr = th * e * (1 - taper[0] * (1 - sm(0, .3, t))) * (1 - taper[1] * sm(.7, 1, t)); pr = np.maximum(pr, th * .02)
    def fn(w):
        u, v = line(w, t); d = H.dir(u, v); p = H.c + d * (H.rad(d) + up)[:, None]; tn = norm(np.gradient(p, axis=0)); b = norm(np.cross(tn, d)); k = pr * w.get('_th', 1.)
        return (p[:, None] + k[:, None, None] * (np.cos(ph)[None, :, None] * b[:, None] + flat * np.sin(ph)[None, :, None] * d[:, None])).reshape(-1, 3)
    v = fn({}); f = [(i * nr + j, i * nr + (j + 1) % nr, (i + 1) * nr + (j + 1) % nr, (i + 1) * nr + j) for i in range(m - 1) for j in range(nr)] + [tuple(range(nr))[::-1], tuple(range((m - 1) * nr, m * nr))]
    o = mesh(name, v, f, mat); keys(o, fn, v, names); follow(o, face); setw(o, arm, {bone: 1.}); return o
def doteye(name, H, face, arm, mat, side, c, r, th, slide=(.085, .075), hh=.0045, hb=0., lean=0.):
    """one drawn eye: a glossy ink oval that slides, stretches, and becomes a pen line when it closes"""
    nr, na = 9, 40; R_ = np.linspace(0, 1, nr)[1:]; A = np.linspace(0, 2 * np.pi, na, endpoint=False); rr = np.r_[0, np.repeat(R_, na)]; aa = np.r_[0, np.tile(A, nr - 1)]; x, y = rr * np.cos(aa), rr * np.sin(aa); sg = 1 if side == L else -1; dome = np.sqrt(np.clip(1 - rr ** 2, 0, 1))
    def fn(w):
        g = lambda k: w.get(k + side, 0.); b, s, wd, q = g('eyeBlink'), g('eyeSquint'), g('eyeWide'), g('cheekSquint'); U = x * r[0] * (1 + .10 * wd); V = y * r[1] * (1 + .28 * wd - .35 * s - .12 * q)
        lw = 2.5 * r[0]; U = U + b * (x * lw - x * r[0]); U = U + (1 - b) * sg * lean * V; V = V + b * (y * th * np.sqrt(np.clip(1.02 - x ** 6, 0, 1)) - .20 * r[1] * (1 - x ** 2) - .10 * r[1] - y * r[1]) + q * .55 * r[1] * (1 - x ** 2) * (1 if w.get('_happy') else 0)
        U = U + c[0] + sg * slide[0] * (g('eyeLookOut') - g('eyeLookIn')); V = V + c[1] + slide[1] * (g('eyeLookUp') - g('eyeLookDown')); return lift(H, U, V, hh * dome - .0008 + hb)
    f = [(0, 1 + j, 1 + (j + 1) % na) for j in range(na)] + [(1 + i * na + j, 1 + (i + 1) * na + j, 1 + (i + 1) * na + (j + 1) % na, 1 + i * na + (j + 1) % na) for i in range(nr - 2) for j in range(na)]
    v = fn({}); o = mesh(name, v, f, mat); keys(o, fn, v, [k + side for k in ('eyeBlink', 'eyeSquint', 'eyeWide', 'cheekSquint', 'eyeLookUp', 'eyeLookDown', 'eyeLookIn', 'eyeLookOut')]); follow(o, face)
    hk = o.shape_key_add(name='happyLine'); q = v + fn({'eyeBlink' + side: 1., 'cheekSquint' + side: 1., '_happy': 1}) - fn({'eyeBlink' + side: 1., 'cheekSquint' + side: 1.}); hk.data.foreach_set('co', q.astype(np.float32).ravel()); hk.value = 0       # closed + cheek up = happy arch
    d = hk.driver_add('value').driver; d.type = 'SCRIPTED'
    for vn, k in (('b', 'eyeBlink'), ('q', 'cheekSquint')): z = d.variables.new(); z.name = vn; z.targets[0].id_type = 'KEY'; z.targets[0].id = face.data.shape_keys; z.targets[0].data_path = f'key_blocks["{k}{side}"].value'
    d.expression = 'b*q'; setw(o, arm, {'head': 1.})
    if side == L:                                                               # a closed eye is a matt pen line, not a wet bead
        for x in mat.node_tree.nodes:
            if x.type == 'BSDF_PRINCIPLED':
                for i, v0 in (('Coat Weight', 1.), ('Specular IOR Level', .5)): d = x.inputs[i].driver_add('default_value').driver; d.type = 'SCRIPTED'; z = d.variables.new(); z.name = 'b'; z.targets[0].id_type = 'KEY'; z.targets[0].id = face.data.shape_keys; z.targets[0].data_path = 'key_blocks["eyeBlinkLeft"].value'; d.expression = f'{v0}*max(0,1-1.6*b)'
    return o

# ---------- eyes: an ellipsoid socket holds a turning ball and two turning lids
def shell(r, a0, a1, na=26, nb=40, rim=True, up=1):
    be = np.linspace(.03, np.pi - .03, nb); al = np.linspace(a0, a1, na); al = a0 + (a1 - a0) * np.linspace(0, 1, na) ** 1.5; P = []; ln = []
    rows = [(a0, r * .965)] + [(a0 - .012, r * .985)] + [(q, r) for q in al]
    for i, (q, rr) in enumerate(rows): P.append(np.c_[np.cos(be) * rr, -np.sin(be) * np.cos(q) * rr, np.sin(be) * np.sin(q) * rr * up]); ln.append(np.full(nb, q - a0))
    n = len(rows); f = [(i * nb + j, i * nb + j + 1, (i + 1) * nb + j + 1, (i + 1) * nb + j) for i in range(n - 1) for j in range(nb - 1)]
    return np.concatenate(P), f, np.concatenate(ln)
def eye(name, side, c, r, rot, arm, face, mball, mlid, o=(50, -60), lash=.11):
    """c centre, r radii, rot euler of the socket; side Left/Right"""
    sock = link(bpy.data.objects.new(f'{name}_socket{side}', None)); sock.empty_display_size = .02; sock.matrix_world = Matrix.LocRotScale(Vector(c), rot, Vector(r)); bparent(sock, arm, 'head')
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=40, radius=1); b = bpy.context.object; b.name = f'{name}_eye{side}'; b.data.shade_smooth(); b.data.materials.append(mball); b.parent = sock
    out = [b]
    for up in (1, -1):
        v, f, ln = shell(1.055 + .008 * up, 0, 2.0, up=up); q = mesh(f'{name}_lid{"Up" if up > 0 else "Low"}{side}', v, f if up < 0 else [t[::-1] for t in f], mlid); q.parent = sock
        attr(q, 'line', (1 - sm(lash * .8, lash * 1.2, ln)) * (1 if up > 0 else .0)); attr(q, 'low', np.full(len(v), float(up < 0))); out.append(q)
    K = face.data.shape_keys
    def drv(ob, ax, expr, names):
        d = ob.driver_add('rotation_euler', ax).driver; d.type = 'SCRIPTED'
        for vn, k in names.items(): x = d.variables.new(); x.name = vn; x.targets[0].id_type = 'KEY'; x.targets[0].id = K; x.targets[0].data_path = f'key_blocks["{k}{side}"].value'
        d.expression = expr
    sg = 1 if side == L else -1
    drv(b, 0, '.42*d-.42*u', {'u': 'eyeLookUp', 'd': 'eyeLookDown'}); drv(b, 2, f'{sg}*(.45*o-.45*i)', {'o': 'eyeLookOut', 'i': 'eyeLookIn'})
    low = f'({o[1]}+{-14 - o[1]}*b+24*s+34*c)'; N = {'b': 'eyeBlink', 's': 'eyeSquint', 'c': 'cheekSquint'}
    drv(out[2], 0, f'-radians(min({low},32))', N)                                       # lower lid
    drv(out[1], 0, f'-radians(max({o[0]}+26*w-{o[0] + 14}*b-10*s-9*d+7*u, min({low},32)))', dict(N, w='eyeWide', d='eyeLookDown', u='eyeLookUp'))
    return sock, out

# ---------- skeleton
def armature(name, bones):
    """bones: {name: (parent, head, tail)}"""
    A = bpy.data.armatures.new(name); ob = link(bpy.data.objects.new(name, A)); bpy.context.view_layer.objects.active = ob; bpy.ops.object.mode_set(mode='EDIT')
    for n, (p, h, t) in bones.items():
        b = A.edit_bones.new(n); b.head = h; b.tail = t; d = Vector(t) - Vector(h); b.align_roll(Vector((0, -1, 0)) if abs(d.normalized().y) < .8 else Vector((0, 0, 1)))
        if p: b.parent = A.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT')
    for b in ob.pose.bones: b.rotation_mode = 'QUATERNION'
    A.display_type = 'STICK'; ob.show_in_front = True; return ob
def bparent(ob, arm, bone):
    M = ob.matrix_world.copy(); ob.parent = arm; ob.parent_type = 'BONE'; ob.parent_bone = bone; b = arm.data.bones[bone]
    ob.matrix_parent_inverse = (arm.matrix_world @ b.matrix_local @ Matrix.Translation((0, b.length, 0))).inverted(); ob.matrix_world = M
def segd(p, a, b):
    a, b = np.array(a, float), np.array(b, float); e = b - a; t = np.clip((p - a) @ e / (e @ e), 0, 1); return np.linalg.norm(p - a - t[:, None] * e, axis=1)
def skin(ob, arm, rad, p=5, smooth=0):
    """weights from normalised distance to bones; rad {bone: radius}"""
    v = coords(ob); B = arm.data.bones; W = np.array([(np.maximum(segd(v, B[n].head_local, B[n].tail_local), 1e-4) / r) ** -p for n, r in rad.items()]).T; W /= W.sum(1, keepdims=True)
    W[W < .02] = 0; W /= W.sum(1, keepdims=True); setw(ob, arm, dict(zip(rad, W.T))); return W
def setw(ob, arm, w, corr=0):
    for n, a in w.items():
        g = ob.vertex_groups.new(name=n); q = np.round(np.broadcast_to(a, len(ob.data.vertices)), 2)
        for x in np.unique(q):
            if x > 0: g.add(np.nonzero(q == x)[0].tolist(), float(x), 'REPLACE')
    m = ob.modifiers.new('Armature', 'ARMATURE'); m.object = arm; ob.parent = arm
    if corr: c = ob.modifiers.new('Smooth', 'CORRECTIVE_SMOOTH'); c.iterations = corr; c.factor = .5; c.use_only_smooth = False

# ---------- fur and hair that ride on any deforming mesh
def trimesh(ob):
    me = ob.data; me.calc_loop_triangles(); n = len(me.loop_triangles); t = np.empty(n * 3, np.int32); me.loop_triangles.foreach_get('vertices', t); lp = np.empty(n * 3, np.int32); me.loop_triangles.foreach_get('loops', lp)
    return t.reshape(-1, 3), lp.reshape(-1, 3)
def celluv(ob):
    """every polygon gets its own little cell: enough for attaching curves exactly"""
    me = ob.data; n = len(me.polygons); g = int(np.ceil(np.sqrt(n))); tot = np.empty(n, np.int32); me.polygons.foreach_get('loop_total', tot); st = np.empty(n, np.int32); me.polygons.foreach_get('loop_start', st)
    uv = np.zeros((len(me.loops), 2)); pid = np.repeat(np.arange(n), tot); k = np.arange(len(me.loops)) - np.repeat(st, tot); base = np.c_[pid % g, pid // g]
    uv = (base + np.array([[.1, .1], [.9, .1], [.9, .9], [.1, .9]])[k]) / g; U = me.uv_layers.new(name='attach'); U.data.foreach_set('uv', uv.astype(np.float32).ravel()); return uv
def scatter(ob, n, dens=None, seed=3):
    r = np.random.default_rng(seed); v = coords(ob); t, lp = trimesh(ob); a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; N = np.cross(b - a, c - a); A = np.linalg.norm(N, axis=1)
    if dens is not None: A = A * dens[t].mean(1)
    i = r.choice(len(t), n, p=A / A.sum()); x, y = r.random((2, n)); fl = x + y > 1; x[fl], y[fl] = 1 - x[fl], 1 - y[fl]; w = np.c_[1 - x - y, x, y]
    vn = np.empty(len(v) * 3, np.float32); ob.data.vertices.foreach_get('normal', vn); vn = vn.reshape(-1, 3)
    return (v[t[i]] * w[..., None]).sum(1), norm((vn[t[i]] * w[..., None]).sum(1)), t[i], lp[i], w
def gn_fur():
    g = bpy.data.node_groups.get('FurFollow')
    if g: return g
    g = bpy.data.node_groups.new('FurFollow', 'GeometryNodeTree'); I = g.interface; I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); I.new_socket('Sway', in_out='INPUT', socket_type='NodeSocketVector'); I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    N = g.nodes; a = N.new('NodeGroupInput'); o = N.new('NodeGroupOutput'); d = N.new('GeometryNodeDeformCurvesOnSurface'); sp = N.new('GeometryNodeSetPosition'); p = N.new('GeometryNodeInputNamedAttribute'); p.data_type = 'FLOAT'; p.inputs[0].default_value = 'tt'
    m = N.new('ShaderNodeVectorMath'); m.operation = 'SCALE'; k = g.links.new; k(a.outputs[0], d.inputs[0]); k(d.outputs[0], sp.inputs[0]); k(a.outputs[1], m.inputs[0]); k(p.outputs[0], m.inputs['Scale']); k(m.outputs[0], sp.inputs['Offset']); k(sp.outputs[0], o.inputs[0]); return g
def curves(name, P, rad, mat, surf=None, uv=None, col=None, sway=None):
    """P (n,k,3) points, rad (k,) or (n,k)"""
    n, k = P.shape[:2]; H = bpy.data.hair_curves.new(name); H.add_curves([k] * n); H.position_data.foreach_set('vector', P.astype(np.float32).ravel()); ob = link(bpy.data.objects.new(name, H))
    A = H.attributes; q = A.get('radius') or A.new('radius', 'FLOAT', 'POINT'); q.data.foreach_set('value', np.broadcast_to(rad, (n, k)).astype(np.float32).ravel())
    q = A.new('tt', 'FLOAT', 'POINT'); q.data.foreach_set('value', np.tile(np.linspace(0, 1, k) ** 2 if sway is None else sway, n).astype(np.float32) if sway is None or np.ndim(sway) == 1 else sway.astype(np.float32).ravel())
    if col is not None: q = A.new('col', 'FLOAT_VECTOR', 'CURVE'); q.data.foreach_set('vector', col.astype(np.float32).ravel())
    H.materials.append(mat)
    if surf:
        H.surface = surf; H.surface_uv_map = 'attach'; surf.add_rest_position_attribute = True; q = A.new('surface_uv_coordinate', 'FLOAT2', 'CURVE'); q.data.foreach_set('vector', uv.astype(np.float32).ravel())
        m = ob.modifiers.new('Follow', 'NODES'); m.node_group = gn_fur(); ob.parent = surf.parent; ob.matrix_world = surf.matrix_world
    return ob
def fur(ob, n, length, comb, col, mat, r=.0007, dens=None, k=5, seed=3, curl=.25, lift=.55, name=None):
    """length(p), comb(p)->flow vector, col(p)->rgb"""
    uv = celluv(ob); p, nn, t, lp, w = scatter(ob, n, dens, seed); g = np.random.default_rng(seed + 1); u = (uv[lp] * w[..., None]).sum(1)
    c = comb(p); c = c - (c * nn).sum(1, keepdims=True) * nn; c = norm(c + g.normal(0, .08, c.shape)); ln = length(p) * g.uniform(.7, 1.15, n); T = np.linspace(0, 1, k)[None, :, None]
    P = p[:, None] - nn[:, None] * .002 + ln[:, None, None] * (T * (nn * lift)[:, None] + (T ** 1.6) * (c * (1 - lift * .5))[:, None] - .18 * T ** 2 * nn[:, None]); P = P + g.normal(0, 1, (n, 1, 3)) * (T ** 2) * curl * ln[:, None, None] * .3
    rr = r * np.array([1, .95, .8, .55, .12]) if k == 5 else r * (1 - np.linspace(0, 1, k) ** 2 * .9)
    C = col(p) * (1 + g.normal(0, .07, (n, 1))); return curves(name or ob.name + '_fur', P, rr, mat, ob, u, np.clip(C, 0, 1))

# ---------- materials
class NT:
    def __init__(s, name, world=False):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear(); s.out = s.t.nodes.new('ShaderNodeOutputMaterial')
    def n(s, typ, inp=None, **kw):
        x = s.t.nodes.new('ShaderNode' + typ)
        for k, v in kw.items(): setattr(x, k, v)
        for k, v in (inp or {}).items(): s.set(x.inputs[k], v)
        return x
    def set(s, i, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, i)
        elif hasattr(v, 'outputs'): s.t.links.new(v.outputs[0], i)
        else: i.default_value = (*v, 1) if i.type == 'RGBA' and len(v) == 3 else v
    def at(s, name): return s.n('Attribute', attribute_name=name)
    def mix(s, f, a, b): return s.n('Mix', {0: f, 6: a, 7: b}, data_type='RGBA').outputs[2]
    def math(s, op, a, b=0, c=0): return s.n('Math', {0: a, 1: b, 2: c}, operation=op).outputs[0]
    def step(s, v, a, b): return s.n('MapRange', {'Value': v, 'From Min': a, 'From Max': b}).outputs[0]
    def noise(s, sc, det=3, vec=None): return s.n('TexNoise', dict({'Scale': sc, 'Detail': det}, **({'Vector': vec} if vec else {}))).outputs[0]
    def bump(s, h, st=.2, d=.002): return s.n('Bump', {'Height': h, 'Strength': st, 'Distance': d}).outputs[0]
    def bsdf(s, col, rough=.5, sss=0, ssr=(1, .35, .2), sc=.03, normal=None, **kw):
        d = {'Base Color': col, 'Roughness': rough, 'Subsurface Weight': sss, 'Subsurface Radius': ssr, 'Subsurface Scale': sc}; d.update(kw)
        if normal: d['Normal'] = normal
        b = s.n('BsdfPrincipled', d); s.t.links.new(b.outputs[0], s.out.inputs[0]); return b
lin = lambda h: tuple(((c / 255 + .055) / 1.055) ** 2.4 if c > 10 else c / 255 / 12.92 for c in bytes.fromhex(h))

def bodyw(v, arm, SH, EL, WR, z=(.39, .48, .60), sx=(.075, .150)):
    """hand-made smooth weights for a torso with arms"""
    W = {}; a = np.abs(v[:, 0]); q = np.c_[a, v[:, 1:]]; ua = norm(EL - SH); along = (q - SH) @ ua; arm_ = sm(-.045, .055, along + .35 * (a - SH[0])) * sm(sx[0], sx[0] + .055, a); fd = norm(ua + norm(WR - EL)); fo = sm(-.032, .032, (q - EL) @ fd)
    b = 1 - arm_; h = sm(z[0] + .05, z[0] - .05, v[:, 2]); c = sm(z[1] - .05, z[1] + .05, v[:, 2]); W['hips'] = b * h; W['chest'] = b * c; W['spine'] = b * np.clip(1 - h - c, 0, 1); shd = np.exp(-((along + .03) / .05) ** 2) * .35 * b * (a > .05); W['chest'] = W['chest'] - np.minimum(shd, W['chest'])
    for sd, g in (('.L', 1), ('.R', -1)): on = (v[:, 0] * g > 0); W['upper_arm' + sd] = arm_ * (1 - fo) * on; W['forearm' + sd] = arm_ * fo * on; W['shoulder' + sd] = shd * on
    return W
def teeth_tongue(nm, H, face, arm, M, O, tw=.74, th=.07, dp=.030, tv=-.075, td=.075, teeth=True):
    n, m = 60, 10; x = np.linspace(-tw, tw, n) * H.a; t = np.linspace(0, 1, m); X, T = np.meshgrid(x, t, indexing='ij'); edge = np.sqrt(np.clip(1 - (X / (tw * H.a)) ** 4, 0, 1)); u, v = X.ravel(), (.03 - (th * edge + .03) * T).ravel(); dpp = dp + (.010 * (2 * T - 1) ** 4).ravel()
    fn = lambda w: H.deform({k: a for k, a in w.items() if k not in ('jawOpen', 'mouthClose')}, u, v, np.ones(len(u)), dpp, 1.)
    f = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]; q0 = fn({}); o = mesh(nm + '_teeth', q0, f, M['teeth']); keys(o, fn, q0, [k for k in ARKIT if k.startswith('mouth') or k.startswith('noseS')]); follow(o, face); setw(o, arm, {'head': 1.}); so = o.modifiers.new('Solid', 'SOLIDIFY'); so.thickness = .008; O['teeth'] = o
    if not teeth: bpy.data.objects.remove(O.pop('teeth'))
    s = Sculpt(); s.ell((0, 0, 0), (1, 1, 1), k=.1); a, b = s.mesh((-1.3,) * 3, (1.3,) * 3, .07); uu = a[:, 0] * H.a * .50; vv = tv + a[:, 2] * .068 * H.a / .4; dq = td + a[:, 1] * .042
    def tf(w):
        p = H.deform({k: z for k, z in w.items() if k in ('jawOpen', 'mouthLeft', 'mouthRight', 'jawLeft', 'jawRight', 'mouthFunnel', 'mouthClose')}, uu, vv, -np.ones(len(uu)), dq, 1.); to = w.get('tongueOut', 0)
        if to: p = p + to * sm(.5, -1, a[:, 1])[:, None] * np.array([0, -.075, -.045])
        return p
    q0 = tf({}); o = mesh(nm + '_tongue', q0, b, M['tongue']); keys(o, tf, q0, ['jawOpen', 'jawLeft', 'jawRight', 'mouthClose', 'mouthLeft', 'mouthRight', 'mouthFunnel', 'tongueOut']); follow(o, face); setw(o, arm, {'head': 1.}); O['tongue'] = o

def torsow(v, z=(.39, .48, .60)):
    h = sm(z[0] + .05, z[0] - .05, v[:, 2]); c = sm(z[1] - .05, z[1] + .05, v[:, 2]); return {'hips': h, 'chest': c, 'spine': np.clip(1 - h - c, 0, 1)}
def armw(a, sd, SH, EL, WR, B, rd, w0=.035, w1=.024):
    """a: points on the character's left side; returns weights for a separate arm (or sleeve) mesh"""
    ua, fa = norm(EL - SH), norm(WR - EL); fo = sm(-w0, w0, (a - EL) @ norm(ua + fa)); on = sm(-w1, w1 * .85, (a - WR) @ fa); hw = np.array([(np.maximum(segd(a, B[n].head_local, B[n].tail_local), 1e-4) / r) ** -7 for n, r in rd.items()]).T; hw /= hw.sum(1, keepdims=True); s = sm(.02, -.03, (a - SH) @ ua) * .6
    W = {'shoulder' + sd: (1 - fo) * s, 'upper_arm' + sd: (1 - fo) * (1 - s), 'forearm' + sd: fo * (1 - on)}
    for i, n in enumerate(rd): W[n.replace('.L', sd)] = fo * on * hw[:, i]
    return W
