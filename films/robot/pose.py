"""Suyak: holat parametrlari -> har bo'g'imning matritsasi. Oyoq va qo'l uchun aniq hisob (tegish sirg'almaydi)."""
import numpy as np, math
from geo import T, R, S, aim
import robot as rb
def eul(rx=0, ry=0, rz=0): return R('Z', rz) @ R('Y', ry) @ R('X', rx)
def limb(H, A, a, b, pole):
    """two-bone solve: returns matrices with -Z along each bone, X the hinge"""
    H, A, pole = map(lambda v: np.array(v, float), (H, A, pole)); d = A - H; L = np.linalg.norm(d); u = d / L; L = min(L, (a + b) * .9995); c = (a * a + L * L - b * b) / (2 * a * L); s = math.sqrt(max(0, 1 - c * c)); p = pole - pole.dot(u) * u; p /= np.linalg.norm(p); K = H + u * a * c + p * a * s; x = np.cross(p, u); E = H + u * L  # x: hinge
    def fr(o, e): z = (o - e) / np.linalg.norm(o - e); y = np.cross(z, x); M = np.eye(4); M[:3, 0] = x; M[:3, 1] = y; M[:3, 2] = z; M[:3, 3] = o; return M
    return fr(H, K), fr(K, E), E
D = dict(root=(0, 0, 0), yaw=0., pz=-.06, px=0., py=0., prot=(0, 0, 0), trot=(0, 0, 0), nrot=(0, 0, 0), hrot=(0, 0, 0), hsq=1., brot=(0, 0, 0), bz=0., bsq=1., a1=(0, 0), a2=(0, 0), bag=(0, 0), pouch=0., look=(0, 0), lid=dict(L=(66, 66, 0), R=(66, 66, 0)),
         arm=dict(L=(0, 6, 0), R=(0, 6, 0)), elb=dict(L=12, R=12), hand=dict(L=(0, 0, 0), R=(0, 0, 0)), fing=dict(L=(14, 16, 18, 10), R=(14, 16, 18, 10)), tgt=dict(L=None, R=None), haim=dict(L=None, R=None), foot=dict(L=None, R=None), bend=dict(L=0., R=0.), spread=dict(L=0., R=0.))
def solve(P, rest, par):
    """world matrices. arm = (forward swing, outward, twist) in degrees; foot = 4x4 of the ankle in world, None = under the hip"""
    p = {**D, **P}; W = {}; Rt = T(*p['root']) @ R('Z', p['yaw']); W['root'] = Rt
    def ch(n, *loc):
        M = W[par[n]] @ rest[n]
        for l in loc: M = M @ l
        W[n] = M; return M
    ch('pelvis', T(p['px'], p['py'], p['pz']), eul(*p['prot'])); ch('torso', eul(*p['trot'])); ch('neck', eul(*p['nrot'])); q = p['hsq']; ch('head', eul(*p['hrot']), S(1 / math.sqrt(q), 1 / math.sqrt(q), q)); b = p['bsq']; ch('beret', T(0, 0, p['bz']), eul(*p['brot']), S(1 / math.sqrt(b), 1 / math.sqrt(b), b)); ch('ant1', eul(p['a1'][0], p['a1'][1])); ch('ant2', eul(p['a2'][0], p['a2'][1])); ch('bag', eul(p['bag'][0], 0, p['bag'][1])); ch('pouch', eul(p['pouch']))
    for sd, s in rb.SIDE.items():
        ch('eye' + sd, R('Y', p['look'][0]) @ R('X', -p['look'][1])); u, l, r = p['lid'][sd]; ch('lu' + sd, R('Z', r), R('X', -u)); ch('ld' + sd, R('Z', r), R('X', l))
        F = p['foot'][sd]; F = Rt @ T(s * rb.HIP[0], 0, rb.ANK) if F is None else F; H = ch('thigh' + sd)[:3, 3]; f = -(W['pelvis'][:3, 1] * .4 + F[:3, 1] * .6); tm, km, E = limb(H, F[:3, 3], rb.THIGH, rb.SHIN, f); W['thigh' + sd] = tm; W['shin' + sd] = km; F = F.copy(); F[:3, 3] = E; W['foot' + sd] = F
        a = p['arm'][sd]; t = p['tgt'][sd]
        if t is None: ch('arm' + sd, R('X', -a[0]) @ R('Y', -s * a[1]) @ R('Z', s * a[2])); ch('fore' + sd, R('X', -p['elb'][sd])); h = p['hand'][sd]; ch('hand' + sd, R('Z', s * h[2]) @ R('Y', s * h[1]) @ R('X', -h[0]))
        else: M = ch('arm' + sd); W['arm' + sd], W['fore' + sd], E = limb(M[:3, 3], Rt[:3, :3] @ np.array(t[0]) + Rt[:3, 3], rb.UP, rb.FORE, Rt[:3, :3] @ np.array(t[1])); h = p['hand'][sd]; ch('hand' + sd, R('Z', s * h[2]) @ R('Y', s * h[1]) @ R('X', -h[0]))
        if p['haim'][sd] is not None:
            d, pl = (Rt[:3, :3] @ np.array(v, float) for v in p['haim'][sd]); z = -d / np.linalg.norm(d); x = -s * pl; x = x - x.dot(z) * z; x /= np.linalg.norm(x); HM = np.eye(4); k = np.linalg.norm(W['hand' + sd][:3, 0]); HM[:3, 0], HM[:3, 1], HM[:3, 2] = x * k, np.cross(z, x) * k, z * k; HM[:3, 3] = W['hand' + sd][:3, 3]; W['hand' + sd] = HM
        for i in range(3): c = p['fing'][sd][i]; sp = p['spread'][sd] * (i - 1); ch(f'f{i}a{sd}', R('X', sp) @ R('Y', s * c)); ch(f'f{i}b{sd}', R('Y', s * c * 1.15))
        c = p['fing'][sd][3]; ch('ta' + sd, R('Y', s * c)); ch('tb' + sd, R('Y', s * c * .8))
    return W
def local(W, par): return {n: (np.linalg.inv(W[par[n]]) @ m if par[n] else m) for n, m in W.items()}
def show(P, Rb):
    from mathutils import Matrix
    L = local(solve(P, Rb['rest'], Rb['par']), Rb['par'])
    for n, m in L.items(): Rb['J'][n].matrix_local = Matrix(m.tolist())
def ref_pose():
    """yuborilgan rasmdagi holat"""
    fL = T(.70, .75, rb.ANK) @ R('Z', 5); fR = T(-.45, -1.05, rb.ANK) @ R('Z', -32)
    return dict(yaw=-34, pz=-.16, prot=(6, 0, -4), trot=(17, 3, 2), nrot=(-2, 0, 0), hrot=(-24, 8, 22), arm=dict(L=(-22, 20, 10), R=(20, 16, 0)), elb=dict(L=78, R=26), hand=dict(L=(-20, 10, -70), R=(10, 0, -70)), fing=dict(L=(10, 10, 10, 6), R=(12, 12, 12, 10)), foot=dict(L=fL, R=fR), look=(-9, -3), mouth=dict(smile=.55))
