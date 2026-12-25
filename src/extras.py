"""Soldiers and galloping horses for the film. Every man = own pose, face, helmet, armour, coat colour, weapon; built from nothing with the SDF engine.
python3 extras.py horses | men   -> cache/x_*.npz"""
import numpy as np, sys, os, rider as R, horse as H, rig, face
from sdf import Sculpt, SUB, RIDGE, INTER, norm
from rig import ss, rot, about
C = R.C; A = lambda *a: np.array(a, float)
UA, FA, TH, SN = .295, .325, .483, .520                                            # limb lengths
def ik(a, c, l1, l2, pole):
    d = c - a; D = np.linalg.norm(d); D = min(D, (l1 + l2) * .998); e = norm(d); x = (l1 * l1 - l2 * l2 + D * D) / (2 * D); h = np.sqrt(max(l1 * l1 - x * x, 0)); p = norm(pole - (pole @ e) * e); return a + e * x + p * h, a + e * D
class Pose:
    """pelvis p, torso pitch/roll/yaw (rad), wrists and ankles in world coordinates, elbow/knee poles"""
    def __init__(s, p, pitch=0., yaw=0., roll=0., lw=None, rw=None, la=None, ra=None, le=(-.3, .6, -1), re=(-.3, -.6, -1), lk=(1, .25, .1), rk=(1, -.25, .1), lt=(1, .15, 0), rt=(1, -.15, 0), head=(0., 0., 0.), hl=None, hr=None):
        s.M = np.eye(4); s.M[:3, :3] = rot('z', yaw) @ rot('y', pitch) @ rot('x', roll); s.M[:3, 3] = A(*p) - s.M[:3, :3] @ A(.03, 0, 1.60); T = lambda q: s.M[:3, :3] @ np.asarray(q, float) + s.M[:3, 3]; s.T = T
        s.SL, s.SR = T(R.SH), T(R.RS); s.EL, s.WL = ik(s.SL, A(*lw), UA, FA, A(*le)); s.ER, s.WR = ik(s.SR, A(*rw), UA, FA, A(*re))
        s.HL, s.HR = A(*p) + rot('z', yaw) @ A(.01, .105, -.02), A(*p) + rot('z', yaw) @ A(.01, -.105, -.02); s.KL, s.AL = ik(s.HL, A(*la), TH, SN, A(*lk)); s.KR, s.AR = ik(s.HR, A(*ra), TH, SN, A(*rk)); s.tl, s.tr = norm(A(*lt)), norm(A(*rt))
        hy, hp, hr_ = head; s.hd = s.M @ about(A(-.02, 0, 2.24), rot('z', hy) @ rot('y', hp) @ rot('x', hr_)) @ R.HF
        s.fl = R.hframe(s.WL, s.WL - s.EL if hl is None else A(*hl[0]), A(0, 0, 1) if hl is None else A(*hl[1]), 1); s.fr = R.hframe(s.WR, s.WR - s.ER if hr is None else A(*hr[0]), A(0, 0, 1) if hr is None else A(*hr[1]), -1)
def mk(s, lo, hi, h, disp=None, it=3):
    v, f = s.mesh(lo, hi, h); L = rig.laplacian(len(v), f)
    for _ in range(it): v = v + .5 * (L @ v - v); v = v - .46 * (L @ v - v)
    if disp is not None:
        n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); N = np.zeros_like(v); [np.add.at(N, f[:, k], n) for k in range(3)]; d = L @ (L @ disp(v)); v = v + norm(L @ norm(N)) * d[:, None]
    return v, f
def boxof(*P, m=.28): P = np.stack(P); return P.min(0) - m, P.max(0) + m
def torso(s, P, o, k=.03, lo=0, hi=7):
    s.frame(P.M); s.tube(R.TP[lo:hi], (R.TW + o)[lo:hi], (R.TB + o)[lo:hi], (R.TF + o)[lo:hi], k=k, n=40, cap=(.03, .012))
    for g in (1, -1): s.ell(R.SH * [1, g, 1] + [0, -.014 * g, -.008], np.array([.084, .080, .092]) + o, k=.055, mir=False)
    s.frame(None)
def person(P, h=.0075, seated=False, skirt=1.):
    """clothed body -> dict of meshes with fabric coordinates"""
    out = {}; J = [P.SL, P.SR, P.EL, P.ER, P.WL, P.WR, P.HL, P.HR, P.KL, P.KR]; F = norm(P.M[:3, 0] * [1, 1, 0]); Lt = A(-F[1], F[0], 0)
    s = Sculpt(); torso(s, P, .014)
    for S, E, W in ((P.SL, P.EL, P.WL), (P.SR, P.ER, P.WR)): s.tube([S, E, W - norm(W - E) * .01], [.082, .074, .050], k=.04, n=26, cap=(.02, .006))
    pel = (P.HL + P.HR) / 2
    for HP, K, An, g in ((P.HL, P.KL, P.AL, 1), (P.HR, P.KR, P.AR, -1)): e = K + (An - K) * .16 * skirt; s.tube([HP + [0, 0, .06], (HP + K) / 2 + [0, 0, .01], K, e], [.135, .150, .135, .150], k=.07, n=26, cap=(.03, .008))
    if not seated: q = (P.KL + P.KR) / 2; s.tube([pel + [0, 0, .05], (pel + q) / 2, q + [0, 0, -.04]], [.19, .21, .20], .13, k=.07, n=20, lat=Lt, cap=(.03, .01))
    else: s.ell(pel + [0, 0, -.02], (.19, .21, .12), k=.06, mir=False)
    def fd(v):
        a = R.folds(v, [P.SL, P.EL, P.WL], .006, 24, 1, .9); b = R.folds(v, [P.SR, P.ER, P.WR], .006, 24, 5, .9); l1 = R.limb(v, [P.SL, P.EL, P.WL]); l2 = R.limb(v, [P.SR, P.ER, P.WR]); d = np.where((l1[2] < .13) & (l1[0] > .12), a, 0) + np.where((l2[2] < .13) & (l2[0] > .12), b, 0); lg = np.zeros(len(v))
        for HP, K, An, q in ((P.HL, P.KL, P.AL, 2), (P.HR, P.KR, P.AR, 7)): l = R.limb(v, [HP, K, An]); lg = np.where(l[2] < .2, R.folds(v, [HP, K, An], .010, 9, q, 1.4) + .008 * np.sin(l[1] * 60 + 3 * R.sn(v * 5)) * ss((l[0] - .25) / .2), lg)
        return d + np.where(d == 0, lg, 0)
    out['coat'] = mk(s, *boxof(*J), h, fd)
    s = Sculpt(); torso(s, P, .036, lo=1, hi=6); s.frame(P.M); s.tube([(-.026, 0, 2.10), (-.03, 0, 2.40)], .105, .095, .10, k=.01, op=SUB, cap=(.02, .02)); s.frame(None)
    for S, E in ((P.SL, P.EL), (P.SR, P.ER)): e = norm(E - S); s.tube([S + e * .10, S + e * .34], .098, k=.012, op=SUB, cap=(.01, .01))
    out['cuirass'] = mk(s, *boxof(P.SL, P.SR, pel, P.T((.03, 0, 1.7))), h)
    s = Sculpt()
    for S, E, g in ((P.SL, P.EL, 1), (P.SR, P.ER, -1)):
        e = norm(E - S); o = norm(P.M[:3, 1] * g + [0, 0, .5]); s.tube([S + o * .03 - e * .02, S + o * .035 + e * .09, S + o * .03 + e * .185], [.098, .112, .108], k=.01, n=16, cap=(.05, .004)); s.tube([S - o * .10 - e * .1, S - o * .10 + e * .3], .115, k=.02, op=SUB); s.tube([S + e * .10, S + e * .30], .092, k=.004, op=SUB)
    out['pauldron'] = mk(s, *boxof(P.SL, P.SR, P.EL, P.ER, m=.2), h * .8)
    s = Sculpt()
    for K, An, t in ((P.KL, P.AL, P.tl), (P.KR, P.AR, P.tr)):
        s.tube([K + (An - K) * .05, K + (An - K) * .35, K + (An - K) * .75, An], [.082, .080, .060, .052], k=.02, n=26, cap=(.02, .02)); up = norm(K - An); la = norm(np.cross(up, t)); s.tube([An - t * .045 - up * .035, An + t * .06 - up * .040, An + t * .15 - up * .058, An + t * .215 - up * .055], [.044, .048, .045, .012], [.045, .042, .026, .012], [.040, .036, .026, .014], k=.03, n=24, lat=la)
    out['boot'] = mk(s, *boxof(P.KL, P.KR, P.AL, P.AR), h * .8, lambda v: .004 * R.sn(v * 34) + .003 * R.sn(v * 16))
    s = Sculpt(); s.frame(P.M); s.tube([(.045, 0, 1.665), (.042, 0, 1.725)], .218, .165, .180, k=.01, cap=(.006, .006)); s.tube([(.05, 0, 1.6), (.04, 0, 1.8)], .19, .137, .152, k=.004, op=SUB); s.frame(None)
    out['belt'] = mk(s, *boxof(P.T((.04, 0, 1.7)), m=.30), h * .7, None, 2)
    s = Sculpt(); R.hand(s, P.fl); R.hand(s, P.fr)
    a = mk(_one(P.fl), *boxof(P.fl[:3, 3] + P.fl[:3, 0] * .05, m=.13), .0036, None, 1); b = mk(_one(P.fr), *boxof(P.fr[:3, 3] + P.fr[:3, 0] * .05, m=.13), .0036, None, 1); out['hands'] = (np.r_[a[0], b[0]], np.r_[a[1], b[1] + len(a[0])]); return out
def _one(M): s = Sculpt(); R.hand(s, M); return s
def uvs(P, v):
    """metres along / round the nearest limb, for weave and lamellae"""
    q = (v - P.M[:3, 3]) @ P.M[:3, :3]; u = np.c_[np.arctan2(q[:, 1], q[:, 0] - .02) * .19, q[:, 2], 0 * q[:, 0]]
    for L in ((P.SL, P.EL, P.WL), (P.SR, P.ER, P.WR), (P.HL, P.KL, P.AL), (P.HR, P.KR, P.AR)): al, an, r = R.limb(v, L); m = (r < .15) & (al > .12); u[m] = np.c_[an * .08, al, 0 * al][m]
    return u
# ---- horses -------------------------------------------------------------
def gallop(ph, stretch=1.):
    st = rig.neutral(); B = about(A(-.1, 0, 1.2), rot('y', .10 * np.cos(2 * np.pi * (ph + .10)))); B[2, 3] += -.055 + .06 * np.sin(2 * np.pi * (ph + .55)); st['body'] = B
    for k, off, x0, y, fr in (('HR', .00, -.60, -.13, 0), ('HL', .12, -.60, .13, 0), ('FR', .42, .53, -.12, 1), ('FL', .56, .53, .12, 1)):
        q = (ph - off) % 1.; S = .30; amp = .40 * stretch
        if q < S: u = q / S; x = x0 + amp * (1 - 2 * u); z = 0.; pt = -.55 * ss((u - .7) / .3); up = (.30 if fr else .22) * (1 - 2 * u)
        else:
            u = (q - S) / (1 - S); e = ss(u); x = x0 - amp + 2 * amp * e + (.10 if fr else .06) * np.sin(np.pi * u); z = (.40 if fr else .30) * np.sin(np.pi * u) ** .8; pt = -1.55 * np.sin(np.pi * min(1, u * 1.15 + .10)) - .55 * (1 - ss(u / .2)) + .30 * ss((u - .75) / .2); up = (-.30 + .95 * ss(u / .75) - .35 * ss((u - .75) / .25)) if fr else (-.22 + .62 * ss(u / .8) - .18 * ss((u - .8) / .2))
        st['legs'][k] = (A(x, y, z), (pt, pt * .85), up)
    st['neck'] = -.22 + .10 * np.sin(2 * np.pi * (ph + .2)); st['head'] = .30 + .08 * np.sin(2 * np.pi * (ph + .35)); st['ears'] = (-.7, -.7); return st
def stand(i):
    st = rig.neutral(); r = np.random.default_rng(i); st['neck'] = r.uniform(-.25, .05); st['head'] = r.uniform(-.15, .10); st['neck_yaw'] = r.uniform(-.3, .3); st['head_yaw'] = r.uniform(-.25, .25); a = r.uniform(-.09, .09, 4)
    for k, d in zip(('FL', 'FR', 'HL', 'HR'), a): f, p, u = st['legs'][k]; st['legs'][k] = (f + [d, 0, 0], p, d * .5)
    st['body'] = about(A(0, 0, 1.2), np.eye(3), (0, 0, -.02)); return st
PH = [gallop(i / 8) for i in range(8)] + [stand(i) for i in range(4)]
def horses():
    import coat
    v, f = H.build().mesh(H.LO, H.HI, .0075, half=True); L = rig.laplacian(len(v), f)
    for _ in range(3): v = v + .5 * (L @ v - v); v = v - .45 * (L @ v - v)
    W = rig.weights(v, f); hl = (v - H.POLL) @ np.linalg.inv(H.HM[:3, :3]).T; n = coat.fbm(v, 5); s, y, d = hl.T; hd = W[:, rig.IX['head']]
    dk = np.maximum(ss((.70 + .06 * n - v[:, 2]) / .24), hd * ss((s - .42) / .13)); er = np.linalg.norm(np.c_[s - H.EYE[0], np.abs(y) - H.EYE[1], d - H.EYE[2]], axis=1); dk = np.maximum(dk, hd * ss((.045 - er) / .02)); wh = hd * ss((np.interp(s, [.05, .12, .2, .4, .45], [0, .024, .016, .010, 0]) - np.abs(y)) / .007 + .5) * (d > .03)
    Q = []
    for i, st in enumerate(PH): P = rig.pose(st); Q.append(rig.skin(v.astype(np.float32), W, P)); print(i, {k: round(float(x), 2) for k, x in st['reach'].items()})
    np.savez(f'{C}/x_horse.npz', v=v.astype(np.float32), f=f.astype(np.int32), W=W, P=np.array([rig.pose(s) for s in PH]), Q=np.array(Q, np.float32), dk=dk, wh=wh, n=n); print(len(v))
# ---- the men ------------------------------------------------------------
def men():
    r = np.random.default_rng(12); D = {}
    ast = dict(la=(.19, .375, .905), ra=(.19, -.375, .905), lk=(1, .55, .25), rk=(1, -.55, .25), lt=(1, .12, -.05), rt=(1, -.12, -.05))
    for i in range(8):                                             # riders: 0-3 torch, 4-5 spear, 6 sabre, 7 bow; crouched into the gallop
        lean = r.uniform(.24, .46); p = (.02, 0, 1.66); lw = (.50 + r.uniform(-.04, .04), .07, 1.86 + r.uniform(-.05, .05)); kw = dict(re=(-.6, -.8, -.3))
        if i < 4: rw = (.28 + .1 * r.random(), -.42 - .1 * r.random(), 2.36 + .12 * r.random()); hr = ((.35, -.15, 1), (1, 0, -.2))
        elif i < 6: rw = (.34, -.36, 1.92); hr = ((.75, 0, .5), (-.35, 0, 1)); kw = dict(re=(-1, -.5, -.3))
        elif i == 6: rw = (-.10, -.50, 2.44); hr = ((-.2, -.2, 1), (1, 0, .1))
        else: rw = (.12, -.10, 2.06); lw = (.62, .22, 2.12); hr = ((1, .1, 0), (0, 0, 1))
        D[f'r{i}'] = Pose(p, lean, r.uniform(-.12, .12), r.uniform(-.06, .06), lw=lw, rw=rw, hr=hr, head=(r.uniform(-.25, .25), -lean * .8, r.uniform(-.08, .08)), **ast, **kw)
    for i in range(4): D[f'u{i}'] = Pose((.02, 0, 1.66), .02 + .03 * i, .05 * (i - 1.5), lw=(.36, .09, 1.80), rw=((.34, -.34, 1.95) if i % 2 else (.36, -.10, 1.78)), hr=(((.75, 0, .5), (-.35, 0, 1)) if i % 2 else None), head=(r.uniform(-.2, .2), 0, 0), **ast)     # upright riders of the great army
    up = lambda y: ((.25, y, 1), (1, 0, -.2))
    D['f0'] = Pose((0, 0, 1.02), .10, lw=(.30, .30, 1.02), rw=(.42, -.30, 1.72), la=(.36, .13, .10), ra=(-.34, -.13, .17), hr=up(0), head=(.3, 0, 0))                 # walking with a torch
    D['f1'] = Pose((0, 0, 1.00), .18, -.2, lw=(.44, .16, 1.24), rw=(.22, -.30, 1.10), la=(-.36, .14, .18), ra=(.38, -.13, .10), hr=((1, 0, .1), (0, 0, 1)), head=(-.3, .1, 0))  # stalking, sabre low
    D['f2'] = Pose((0, 0, .60), .42, .2, lw=(.52, .16, .42), rw=(.40, -.30, 1.20), la=(.30, .16, .10), ra=(-.34, -.14, .12), lk=(1, .2, .8), rk=(1, -.2, -.4), hr=up(0), hl=((.5, 0, -1), (.6, .6, 0)), head=(0, .15, 0))  # kneeling over a track
    D['f3'] = Pose((0, 0, 1.05), 0, .3, lw=(.10, .36, 1.05), rw=(.26, -.34, 1.42), la=(.05, .19, .09), ra=(-.05, -.19, .09), hr=((.6, 0, .2), (-.2, 0, 1)), head=(.5, -.05, 0))   # standing with a spear
    D['f4'] = Pose((0, 0, 1.03), .06, -.1, lw=(.46, .34, 1.62), rw=(-.16, -.36, 1.00), la=(-.16, .15, .10), ra=(.24, -.15, .09), le=(-.2, 1, -.6), hl=((.9, .3, .2), (0, 0, 1)), head=(.4, 0, 0))  # pointing
    D['f5'] = Pose((0, 0, .98), .30, .1, lw=(.40, .36, 1.20), rw=(-.02, -.52, 1.60), la=(.50, .13, .16), ra=(-.52, -.13, .32), re=(-1, -.4, 0), hr=((-.2, 0, 1), (1, 0, 0)), head=(-.1, -.25, 0))     # running, blade up
    D['c0'] = Pose((0, 0, 1.06), -.02, 0, lw=(.12, .40, 1.02), rw=(.20, -.42, 1.02), la=(.10, .22, .09), ra=(-.02, -.22, .09), hr=((.75, -.25, -.65), (.6, 0, .7)), head=(0, .06, 0))      # the captain
    only = sys.argv[2:] 
    for k, P in D.items():
        if only and k not in only: continue
        g = person(P, .0075, seated=k[0] in 'ru'); q = {}
        for n, (v, f) in g.items(): q[n + '_v'] = v.astype(np.float32); q[n + '_f'] = f.astype(np.int32); q[n + '_u'] = uvs(P, v).astype(np.float32)
        for a in ('M', 'hd', 'fl', 'fr', 'SL', 'SR', 'EL', 'ER', 'WL', 'WR', 'HL', 'HR', 'KL', 'KR', 'AL', 'AR'): q['J_' + a] = getattr(P, a)
        np.savez(f'{C}/x_{k}.npz', **q); print(k, {n: len(v) for n, (v, f) in g.items()}, flush=True)
def heads():
    v, f = face.build().mesh(face.LO, face.HI, .0026, half=True); L = rig.laplacian(len(v), f)
    for _ in range(2): v = v + .4 * (L @ v - v); v = v - .38 * (L @ v - v)
    np.savez(f'{C}/x_head.npz', v=v.astype(np.float32), f=f.astype(np.int32)); print('head', len(v))
if __name__ == '__main__': dict(horses=horses, men=men, heads=heads)[sys.argv[1]]()
