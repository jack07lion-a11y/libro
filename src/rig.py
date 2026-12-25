"""Bones, weights, IK, walk cycle and linear-blend skinning - all plain numpy."""
import numpy as np, scipy.sparse as sp, horse as H
from scipy.interpolate import CubicSpline
ss = lambda x: (lambda t: t * t * (3 - 2 * t))(np.clip(x, 0, 1))
NK = 5                                                   # neck bones
_n = CubicSpline(np.linspace(0, 1, len(H.NECK)), H.NECK)
NP = _n(np.linspace(.12, 1, NK + 1)); NP[-1] = H.POLL - [.03, 0, .06]
BONES = ['body'] + [f'neck{i}' for i in range(NK)] + ['head', 'earL', 'earR'] + [f'{a}{s}_{b}' for a in 'FH' for s in 'LR' for b in ('up', 'mid', 'can', 'pas', 'hoof')]
IX = {b: i for i, b in enumerate(BONES)}
FJ = np.array([(.50, .13, 1.32), H.F['elbow'], H.F['knee'], H.F['fetlock'], H.F['coronet'], H.F['toe']], float)
HJ = np.array([H.H['hip'], H.H['stifle'], H.H['hock'], H.H['fetlock'], H.H['coronet'], H.H['toe']], float)

def laplacian(nv, f):
    e = np.r_[f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]; A = sp.coo_matrix((np.ones(len(e), np.float32), (e[:, 0], e[:, 1])), (nv, nv)).tocsr()
    A = A + A.T; A.data[:] = 1; return sp.diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)).astype(np.float32) @ A

def weights(v, f=None, it=80):
    W = np.zeros((len(v), len(BONES)), np.float32); x, y, z = v.T; ay = np.abs(y)
    # neck / head parameter: blend planes perpendicular to the neck
    run = np.ones(len(v)); prev = 'body'
    for i in range(NK + 1):
        p = NP[i]; d = H.norm(NP[min(i + 1, NK)] - NP[max(i - 1, 0)]); q = (v - p) @ d
        if i == NK: d = H.norm(H.HA * .75 + [0, 0, .0] + H.HD * .35); q = (v - (H.POLL + H.HD * -.06 + H.HA * -.01)) @ d; wd = .10
        else: wd = .16
        t = ss(q / wd + .5) * ss((z - 1.12) / .2) * ss((x - .25) / .15); W[:, IX[prev]] += run * (1 - t); run = run * t; prev = f'neck{i}' if i < NK else 'head'
    W[:, IX['head']] += run
    hl = (v - H.POLL) @ np.linalg.inv(H.HM[:3, :3]).T
    hm = ss(hl[:, 0] / .12) * ss((hl[:, 2] + .21) / .05) * (x > .9) * (z > 1.3); W *= (1 - hm)[:, None]; W[:, IX['head']] += hm
    for s, g in (('L', 1), ('R', -1)):
        t = ss((hl[:, 2] - .055 + -hl[:, 0] * .5) / .03) * (hl[:, 1] * g > .02) * (hl[:, 0] < .045) * (W[:, IX['head']] > .5); W[:, IX['ear' + s]] = t; W *= 1; W[:, IX['head']] *= 1 - t
    for a, J, bx in (('F', FJ, .30), ('H', HJ, -.27)):
        for s, g in (('L', 1), ('R', -1)):
            side = ss((y * g) / .10 + .15)
            if a == 'F': reg = ss((1.36 - z) / .30) * ss((x - .24) / .16) * ss((y * g - .03) / .10); reg = np.where((z < .80), (x > 0) * (y * g > 0), reg * ss((1.36 - z) / .25))
            else: reg = ss((1.42 - z) / .34) * ss((-.22 - x) / .22) * ss((y * g - .01) / .10); reg = np.where(z < .86, (x < -.2) * (y * g > 0), reg)
            run = reg.astype(float); keep = 1 - run; leg = np.zeros((len(v), 5)); r = np.ones(len(v))
            for j in range(1, 6):
                if j < 5:
                    d = H.norm(H.norm(J[j + 1] - J[j]) + H.norm(J[j] - J[j - 1])); wd = (.16 if a == 'F' else .20, .075, .05, .03)[j - 1]; t = ss(((v - J[j]) @ d) / wd + .5)
                else: t = np.zeros(len(v))
                leg[:, j - 1] += r * (1 - t); r = r * t
            W *= keep[:, None]
            for j, b in enumerate(('up', 'mid', 'can', 'pas', 'hoof')): W[:, IX[f'{a}{s}_{b}']] += run * leg[:, j]
    W /= W.sum(1, keepdims=True)
    if f is not None:
        L = laplacian(len(v), f); lk = (z > .72).astype(np.float32)[:, None] * .5
        for _ in range(it): W += lk * (L @ W - W)
        hoof = z < .10
        W /= W.sum(1, keepdims=True)
    return W.astype(np.float32)

def rot(axis, a):
    c, s = np.cos(a), np.sin(a); R = np.eye(3); i, j = {'x': (1, 2), 'y': (2, 0), 'z': (0, 1)}[axis]
    R[i, i] = R[j, j] = c; R[i, j] = -s; R[j, i] = s; return R
def about(p, R, t=(0, 0, 0)):
    M = np.eye(4); M[:3, :3] = R; M[:3, 3] = p - R @ p + t; return M
ang = lambda d: np.arctan2(d[0], -d[2])                  # 0 = straight down, + = forward

def leg(J, B, foot, pitch, up, bend):
    """J rest joints, B body matrix, foot = world coronet->toe reference (toe point), pitch = hoof pitch, up = extra upper-bone swing"""
    R = {}; g0 = B[:3, :3] @ J[0] + B[:3, 3]
    ys = foot[1] - J[5][1]
    def seg(j, top, a):                                    # place bone j (J[j]->J[j+1]) with its top at `top`, swung by a about y (+ forward)
        Q = rot('y', -a); M = np.eye(4); M[:3, :3] = Q; M[:3, 3] = top - Q @ J[j]; return M, Q @ (J[j + 1] - J[j]) + top
    M1, el = seg(0, g0, up)
    Qh = rot('y', -pitch[0]); co = foot + Qh @ (J[4] - J[5]); Mh = np.eye(4); Mh[:3, :3] = Qh; Mh[:3, 3] = foot - Qh @ J[5]
    Qp = rot('y', -pitch[1]); fe = co + Qp @ (J[3] - J[4]); Mp = np.eye(4); Mp[:3, :3] = Qp; Mp[:3, 3] = co - Qp @ J[4]
    a, b = np.linalg.norm(J[2] - J[1]), np.linalg.norm(J[3] - J[2]); d = fe - el; D2 = np.hypot(d[0], d[2]); D = np.clip(D2, .1, (a + b) * .9995)
    th = ang(d); c = np.arccos(np.clip((a * a + D * D - b * b) / (2 * a * D), -1, 1)) * bend
    M2, kn = seg(1, el, th + c - ang(J[2] - J[1]))
    M3, fe2 = seg(2, kn, ang(fe - kn) - ang(J[3] - J[2]))
    # tiny residual spread down the leg so the hoof never leaves its mark
    return [M1, M2, M3, Mp, Mh], D2 / (a + b)

def pose(st):
    """st: dict(body=4x4, neck=pitch(rad, + = up), neck_yaw, head, head_yaw, ears(2), legs={FL:(foot,pitch,up)..}) -> bone matrices"""
    P = np.tile(np.eye(4), (len(BONES), 1, 1)); B = st['body']; P[0] = B; M = B
    for i in range(NK):
        M = M @ about(NP[i], rot('z', st['neck_yaw'] / NK) @ rot('y', -st['neck'] / NK)); P[IX[f'neck{i}']] = M
    M = M @ about(NP[NK], rot('z', st['head_yaw']) @ rot('x', st.get('head_roll', 0)) @ rot('y', -st['head'])); P[IX['head']] = M
    for k, (s, g) in enumerate((('L', 1), ('R', -1))):
        b = H.HM[:3, :3] @ np.array([.02, .045 * g, .04]) + H.POLL; P[IX['ear' + s]] = M @ about(b, rot('z', st['ears'][k] * g) @ rot('y', .15 * st['ears'][k]))
    st['reach'] = {}
    for a, J, bd in (('F', FJ, 1), ('H', HJ, -1)):
        for s, g in (('L', 1), ('R', -1)):
            foot, pit, up = st['legs'][a + s]; mm, st['reach'][a + s] = leg(J * [1, g, 1], B, np.asarray(foot, float), pit, up, bd)
            for b, m in zip(('up', 'mid', 'can', 'pas', 'hoof'), mm): P[IX[f'{a}{s}_{b}']] = m
    return P

def skin(v, W, P):
    T = np.tensordot(W, P[:, :3, :].astype(np.float32), (1, 0)); return np.einsum('nij,nj->ni', T[:, :, :3], v) + T[:, :, 3]

def neutral():
    return dict(body=np.eye(4), neck=0, neck_yaw=0, head=0, head_yaw=0, ears=(0, 0), legs={a + s: (J[5] * [1, g, 1], (0, 0), 0) for a, J in (('F', FJ), ('H', HJ)) for s, g in (('L', 1), ('R', -1))})
def portrait():
    """the pose of the reference picture: near fore lifted, hind legs apart, neck arched"""
    st = neutral(); st['neck'] = .06; st['head'] = -.10; st['head_yaw'] = .10; st['neck_yaw'] = .06
    st['legs']['FL'] = (np.array([.74, .155, .40]), (-1.15, -1.0), .42)
    st['legs']['FR'] = (np.array([.50, -.155, 0]), (0, 0), -.10)
    st['legs']['HL'] = (np.array([-.78, .16, 0]), (0, .0), -.10)
    st['legs']['HR'] = (np.array([-.42, -.16, 0]), (0, .0), .14)
    return st
