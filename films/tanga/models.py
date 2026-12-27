"""Tanga (1 somoni) and the smetana bucket.  Units: 1 = 1 cm.   python3 models.py <out.blend>"""
import bpy, numpy as np, os, sys, cv2
D = os.path.dirname(os.path.abspath(__file__)) + '/assets/'
R, T = 1.35, .15                       # coin radius, thickness
RB, RS, HS = 4.6, 5.345, 9.42          # bucket: base radius, radius and height at the skirt (fitted to the photos)
SL = (RS - RB) / HS; PH = 2 * np.pi * (925 / 2000 - .5)   # angle of the handle pin, measured on the label
def mesh(n, V, F, uv=None, mat=None, mi=None, smooth=True):
    m = bpy.data.meshes.new(n); F = np.asarray(F); m.from_pydata([], [], []); V = np.asarray(V, np.float32)
    m.vertices.add(len(V)); m.vertices.foreach_set('co', V.ravel()); k = F.shape[1]; m.loops.add(F.size); m.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start', np.arange(0, F.size, k, dtype=np.int32))
    if mi is not None: m.polygons.foreach_set('material_index', np.asarray(mi, np.int32))
    m.update(calc_edges=True)
    if smooth: m.polygons.foreach_set('use_smooth', np.ones(len(F), bool))
    if uv is not None: u = m.uv_layers.new(name='uv'); u.data.foreach_set('uv', np.asarray(uv, np.float32)[F].ravel())
    for a in mat or []: m.materials.append(a)
    o = bpy.data.objects.new(n, m); bpy.context.scene.collection.objects.link(o); return o
class N:
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.p = s.t.nodes['Principled BSDF']
    def __call__(s, ty, **k):
        n = s.t.nodes.new('ShaderNode' + ty); ins = k.pop('i', {})
        for a, v in k.items(): setattr(n, a, v)
        for a, v in ins.items(): s.set(n.inputs[a], v)
        return n
    def set(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        else: sock.default_value = v
    def P(s, **k):
        for a, v in k.items(): s.set(s.p.inputs[a.replace('_', ' ')], v)
    def math(s, op, a, b=0., clamp=False): return s('Math', operation=op, use_clamp=clamp, i={0: a, 1: b}).outputs[0]
    def mix(s, f, a, b): n = s('Mix', data_type='RGBA'); s.set(n.inputs[0], f); s.set(n.inputs[6], a); s.set(n.inputs[7], b); return n.outputs[2]
def img(f, data=True):
    i = bpy.data.images.load(D + f, check_existing=True); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return i
def coin_mat(side, bump):
    s = N('tanga_' + side); m = s('TexImage', image=img(f'coin_{side}_m.jpg')).outputs[0]; q = s('SeparateColor', i={0: m}); w, cav = q.outputs[0], q.outputs[1]
    co = s('TexCoord').outputs['UV']; g = s('TexNoise', i={'Vector': co, 'Scale': 7., 'Detail': 6., 'Roughness': .65}).outputs[0]
    br = s('TexNoise', i={'Vector': s('Mapping', i={'Vector': co, 'Rotation': (0, 0, .06), 'Scale': (9., 120., 1.)}).outputs[0], 'Scale': 1., 'Detail': 4.}).outputs[0]   # hair-fine rubbing from years in pockets
    r = s.math('ADD', s.math('MULTIPLY', g, .26), .06); r = s.math('ADD', r, s.math('MULTIPLY', br, .09)); r = s.math('ADD', r, s.math('MULTIPLY', cav, .25)); r = s.math('SUBTRACT', r, s.math('MULTIPLY', w, .10), True)
    c = s.mix(s.math('MULTIPLY', cav, .42, True), s.mix(g, (.52, .515, .50, 1), (.62, .615, .60, 1)), (.17, .155, .135, 1)); s.P(Base_Color=c, Metallic=1., Roughness=r)
    if bump: h = s('TexImage', image=img(f'coin_{side}_h.png')).outputs[0]; b = s('Bump', i={'Strength': 1., 'Distance': .020, 'Height': h}); s.P(Normal=b.outputs[0])
    return s.m
def coin_far(side):      # copies in the pile: broad maps, so that the "1" and the letters still read when a coin is 30-60 pixels wide
    s = N('tanga_uzoq_' + side); q = s('SeparateColor', i={0: s('TexImage', image=img(f'coin_{side}_uzoq.png')).outputs[0]}); up, sh, h = q.outputs; m = s('SeparateColor', i={0: s('TexImage', image=img(f'coin_{side}_m.jpg')).outputs[0]}).outputs[0]
    g = s('TexNoise', i={'Vector': s('TexCoord').outputs['UV'], 'Scale': 6., 'Detail': 5., 'Roughness': .6}).outputs[0]
    c = s.mix(up, s.mix(g, (.50, .497, .49, 1), (.64, .637, .63, 1)), (.95, .946, .935, 1)); c = s.mix(s.math('MULTIPLY', sh, .95, True), c, (.13, .12, .11, 1))
    r = s.math('ADD', s.math('MULTIPLY', g, .16), .10); r = s.math('ADD', r, s.math('MULTIPLY', sh, .2)); r = s.math('SUBTRACT', r, s.math('ADD', s.math('MULTIPLY', up, .05), s.math('MULTIPLY', m, .08)), True)
    s.P(Base_Color=c, Metallic=1., Roughness=r, Normal=s('Bump', i={'Strength': 1., 'Distance': .045, 'Height': h}).outputs[0]); return s.m
def edge_mat():
    s = N('tanga_qirra'); n = s('TexNoise', i={'Scale': 9., 'Detail': 6.}).outputs[0]; s.P(Base_Color=(.58, .565, .535, 1), Metallic=1., Roughness=s.math('ADD', s.math('MULTIPLY', n, .25), .2), Normal=s('Bump', i={'Strength': .25, 'Distance': .01, 'Height': n}).outputs[0]); return s.m
def coin(hi=True, name="Tanga", seg=72):
    """hi: struck relief is real geometry (close shots).  lo: same look through a bump map, light enough for thousands of copies"""
    na = 1800 if hi else seg; rr = np.r_[np.linspace(0.004, .955, 470), np.linspace(.957, .988, 16)] if hi else np.array([.01, .5, .955, .985]); a = np.arange(na) * 2 * np.pi / na; c, s = np.cos(a), np.sin(a); V, U, MI, F = [], [], [], []
    H = {}
    for side in ('front', 'back'): h = cv2.imread(D + f'coin_{side}_h.png', -1).astype(np.float32) / 65535 * 1.6 - .3; H[side] = h
    def ring(r, z, u): V.append(np.stack([r * c * R, r * s * R, np.broadcast_to(z, c.shape)], 1)); U.append(np.stack([.5 + u * c * (1000 / 2048), .5 + u * s * (1000 / 2048)], 1))
    prof = []
    def face(side, sg):
        for r in (rr if sg > 0 else rr[::-1]):
            x = (1024 + 1000 * r * c * sg).astype(np.float32); y = (1024 - 1000 * r * s).astype(np.float32); z = cv2.remap(H[side], x[None], y[None], 1)[0] if hi else (1.05 if r > .96 else 0.)
            ring(r, sg * (T / 2 - .014 + .013 * z), r); U[-1][:, 0] = .5 + sg * (U[-1][:, 0] - .5); prof.append(0 if sg > 0 else 1)
    face('front', 1)
    k = 6 if hi else 2; e = np.linspace(np.pi / 2, 0, k + 1)[1:]
    for t in e: ring(.988 + .012 * np.cos(t), T / 2 - .016 + .016 * np.sin(t), 1.); prof.append(2)
    for t in e[::-1]: ring(.988 + .012 * np.cos(t), -(T / 2 - .016 + .016 * np.sin(t)), 1.); prof.append(2)
    face('back', -1); n = len(V); V = np.concatenate(V); U = np.concatenate(U); i = np.arange(na); j = (i + 1) % na
    for q in range(n - 1): F.append(np.stack([q * na + i, (q + 1) * na + i, (q + 1) * na + j, q * na + j], 1)); MI.append(np.full(na, prof[q] if prof[q] == prof[q + 1] else 2))
    return mesh(name, V, np.concatenate(F), U, [coin_mat('front', False), coin_mat('back', False), edge_mat()] if hi else [coin_far('front'), coin_far('back'), edge_mat()], np.concatenate(MI))
def plastic(label):
    s = N('satil_' + ('yorliq' if label else 'plastik')); co = s('TexCoord').outputs['Object']; z = s('SeparateXYZ', i={0: co}).outputs[2]
    n = s('TexNoise', i={'Vector': co, 'Scale': 1.1, 'Detail': 9., 'Roughness': .68}).outputs[0]; f = s('TexNoise', i={'Vector': co, 'Scale': 9., 'Detail': 6., 'Roughness': .7}).outputs[0]
    if label: c = s('TexImage', image=img('label.jpg', False), extension='EXTEND').outputs[0]; peb = s('TexVoronoi', i={'Vector': co, 'Scale': 9.}).outputs[0]; bp = s.math('MULTIPLY', peb, .5)
    else:
        ff = s('TexNoise', i={'Vector': co, 'Scale': 34., 'Detail': 5., 'Roughness': .75}).outputs[0]
        gz = s('MapRange', interpolation_type='SMOOTHSTEP', i={'Value': s.math('ABSOLUTE', s.math('SUBTRACT', z, HS + 1.27)), 'From Min': .0, 'From Max': .17, 'To Min': 1., 'To Max': 0.}).outputs[0]   # grime sits in the groove of the lip
        d = s.math('MULTIPLY', s.math('SUBTRACT', s.math('MULTIPLY', n, ff), .285), 9., True); rd = s('VectorMath', operation='LENGTH', i={0: s('VectorMath', operation='MULTIPLY', i={0: co, 1: (1, 1, 0)}).outputs[0]}).outputs[1]; gz = s.math('MULTIPLY', gz, s.math('GREATER_THAN', rd, RS + .1)); d2 = s.math('MULTIPLY', gz, s.math('MULTIPLY', s.math('SUBTRACT', n, .42), 5., True), True)
        c = s.mix(s.math('MULTIPLY', d, .38), (.80, .80, .785, 1), (.42, .37, .28, 1)); c = s.mix(s.math('MULTIPLY', d2, .75), c, (.40, .31, .19, 1))
        sp = s.math('MULTIPLY', s.math('SUBTRACT', s.math('ADD', ff, s.math('MULTIPLY', f, .35)), .93), 14., True); c = s.mix(s.math('MULTIPLY', sp, .8), c, (.13, .09, .055, 1)); bp = s.math('ADD', s.math('MULTIPLY', f, .5), s.math('MULTIPLY', ff, .35))
    s.P(Base_Color=c, Roughness=s.math('ADD', s.math('MULTIPLY', n, .3), .22), IOR=1.49, Subsurface_Weight=.25, Subsurface_Radius=(.5, .48, .42), Subsurface_Scale=.35, Normal=s('Bump', i={'Strength': .35, 'Distance': .012, 'Height': bp}).outputs[0]); return s.m
def bucket():
    na = 360; a = np.arange(na + 1) * 2 * np.pi / na; rad = lambda z: RB + SL * z; W = .11
    # profile, from the label's top edge, over the rim and down the inside (r, z)
    body = [(rad(z), z) for z in np.linspace(HS + .05, .12, 40)] + [(RB - .03, .04), (RB - .10, 0), (RB - .22, 0), (RB - .30, .10), (3.05, .12), (2.95, .15), (2.45, .42), (2.35, .45), (.02, .45)]
    ri = rad(HS + 1.9); rim = [(rad(HS), HS + .02), (RS + .30, HS + .0), (RS + .40, HS - .02), (RS + .46, HS + .03), (RS + .50, HS + 1.05), (RS + .46, HS + 1.16), (RS + .33, HS + 1.20), (RS + .30, HS + 1.26), (RS + .30, HS + 1.44), (RS + .27, HS + 1.50), (RS + .17, HS + 1.52), (RS + .13, HS + 1.60), (RS + .12, HS + 1.82), (RS + .07, HS + 1.89), (RS + .0, HS + 1.88), (RS - .02, HS + 1.80)]
    inn = [(rad(z) - W, z) for z in np.linspace(HS + 1.6, .55, 40)] + [(RB - .25, .30), (RB - .45, .24), (3.1, .26), (2.5, .54), (2.4, .57), (.02, .57)]
    def rev(p, lab=False, dr=None):
        p = np.array(p); V = np.stack([np.outer(p[:, 0], np.cos(a)), np.outer(p[:, 0], np.sin(a)), np.repeat(p[:, 1:], na + 1, 1)], -1)
        if dr is not None: V = dr(V)
        i, j = np.meshgrid(np.arange(len(p) - 1), np.arange(na), indexing='ij'); k = (i * (na + 1) + j).ravel(); F = np.stack([k, k + na + 1, k + na + 2, k + 1], 1)
        # label strip: u = 0.5 looks at angle 0
        U = np.stack([np.broadcast_to(a / (2 * np.pi), V.shape[:2]), V[..., 2] / HS], -1).reshape(-1, 2); return V.reshape(-1, 3), F, U
    def warp(V):   # hand made softness: the mouth is never a perfect circle
        t = np.arctan2(V[..., 1], V[..., 0]); w = np.clip(V[..., 2] / 11, 0, 1)[..., None] ** 2; V = V.copy(); V[..., :2] *= 1 + w * (.012 * np.cos(2 * t + .6) + .004 * np.cos(3 * t))[..., None]; return V
    def skirt(V):  # two torn tabs of the seal and the thumb notch
        V = warp(V); t = np.arctan2(V[..., 1], V[..., 0]); nt = 2 * np.pi * (1448 / 2000 - .5); d = np.abs((t - nt + np.pi) % (2 * np.pi) - np.pi); m = (d < .22) & (V[..., 2] > HS + 1.1) & (V[..., 2] < HS + 1.55) & (np.hypot(V[..., 0], V[..., 1]) > RS + .2)
        V[..., 2] -= np.where(m, .42, 0) * (V[..., 2] > HS + 1.18); return V
    pm, lm = plastic(False), plastic(True); O = []
    # u=.5 -> angle 0, so rotate the angles by pi
    for nm, p, mt, w in (('satil_tana', body[:40], lm, warp), ('satil_tag', body[39:], pm, warp), ('satil_labi', rim, pm, skirt), ('satil_ichi', [(RS - .02, HS + 1.80)] + inn, pm, warp)):
        V, F, U = rev(p, dr=w); Q = V.copy(); Q[:, 0], Q[:, 1] = -V[:, 0], -V[:, 1]; O.append(mesh(nm, Q, F, U, [mt]))
    # handle: flat strip folded over to the left side, pinned at two sides
    n = 120; t = np.linspace(0, np.pi, n); mid = RS + 1.35; X = (RS + .42) * np.cos(t); Y = mid * np.sin(t) ** .92; Z = HS + 1.22 + .30 * np.sin(t); C = np.stack([X, Y, Z], 1); tg = np.gradient(C, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]; up = np.array([0, 0, 1.]); sd = np.cross(tg, up); sd /= np.linalg.norm(sd, axis=1)[:, None]
    sec = [(-.05, -.16), (.05, -.16), (.075, -.13), (.075, .13), (.05, .16), (-.05, .16), (-.075, .13), (-.075, -.13)]; V = np.concatenate([C + sd * x + up * y * (1 + .5 * np.exp(-((t - .0) / .1) ** 2) + .5 * np.exp(-((t - np.pi) / .1) ** 2))[:, None] for x, y in sec]).reshape(8, n, 3).transpose(1, 0, 2).reshape(-1, 3)
    ph = PH; c, s = np.cos(ph), np.sin(ph); V = np.stack([V[:, 0] * c + V[:, 1] * s, V[:, 0] * s - V[:, 1] * c, V[:, 2]], 1)
    i, j = np.meshgrid(np.arange(n - 1), np.arange(8), indexing='ij'); F = np.stack([i * 8 + j, i * 8 + (j + 1) % 8, (i + 1) * 8 + (j + 1) % 8, (i + 1) * 8 + j], -1).reshape(-1, 4); O.append(mesh('satil_dasta', V, F, None, [pm]))
    for sgn in (1, -1):   # pins
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1, location=((RS + .44) * c * sgn, (RS + .44) * s * sgn, HS + 1.2)); q = bpy.context.object; q.scale = (.14, .30, .24); q.rotation_euler[2] = ph; q.name = 'satil_mix'; q.data.materials.append(pm); bpy.ops.object.shade_smooth(); O.append(q)
    e = bpy.data.objects.new('Satilcha', None); bpy.context.scene.collection.objects.link(e)
    for o in O: o.parent = e
    return e, O
def fix(o):   # normals outward
    import bmesh
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.scale_length = .01
    a = coin(True, 'Tanga_yaqin'); b = coin(False, 'Tanga_yengil'); b.location.x = 4; e, _ = bucket(); e.location.x = 14
    for o in (a, b, e): o.asset_mark()
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[1]), compress=True)
