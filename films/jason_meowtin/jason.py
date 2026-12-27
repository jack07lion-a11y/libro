"""Jason Smile, second design: round smooth head, ink-drawn eyes, brows, mouth and hair; teal T-shirt with a yellow smile."""
from kit import *
HC = np.array([0, 0, .945])
def materials():
    M = {}
    n = NT('J_skin'); base = n.mix(n.math('MULTIPLY', n.at('blush').outputs[2], .5), lin('f8b88a'), lin('f07c56')); c = n.mix(n.at('line').outputs[2], base, lin('2c1410')); c = n.mix(n.at('inner').outputs[2], c, lin('7c1a22')); n.bsdf(c, .52, .35, (1, .34, .18), .045); M['skin'] = n.m
    n = NT('J_ink'); n.bsdf(lin('1d110e'), .38); M['ink'] = n.m
    n = NT('J_eyeink'); n.bsdf((.006, .004, .004), .14, **{'Coat Weight': 1., 'Coat Roughness': .03}); M['eye'] = n.m
    n = NT('J_hairink'); n.bsdf(lin('4a2a18'), .5, normal=n.bump(n.noise(420, 3), .3, .0006)); M['hair'] = n.m
    for k, h, r in (('teeth', 'fffaf0', .3), ('tongue', 'e2616b', .4)): n = NT('J_' + k); n.bsdf(lin(h), r, .15, sc=.015); M[k] = n.m
    cl = lambda n, c, sc=900, st=.35: n.bsdf(c, .88, normal=n.bump(n.noise(sc, 3, n.at('rest').outputs[1]), st, .0009), **{'Sheen Weight': .35, 'Sheen Roughness': .45})
    n = NT('J_shirt'); c = n.mix(n.step(n.at('smile').outputs[2], .0006, -.0006), lin('1fa3a3'), lin('ffd23f')); cl(n, n.mix(n.step(n.at('rib').outputs[2], .4, .6), c, lin('157f84'))); M['shirt'] = n.m
    n = NT('J_shorts'); cl(n, lin('34406e')); M['shorts'] = n.m
    n = NT('J_sock'); cl(n, lin('fbf5e8')); M['sock'] = n.m
    n = NT('J_shoe'); n.bsdf(n.mix(n.at('sole').outputs[2], lin('c8452f'), lin('f4ecdc')), .42, normal=n.bump(n.noise(260, 3), .1, .0006)); M['shoe'] = n.m
    return M
FING = {'thumb': ((-.004, -.026, -.016), (-.014, -.066, -.034), .0200), 'index': ((0, -.028, -.052), (.002, -.050, -.094), .0195), 'middle': ((0, -.004, -.058), (.002, -.010, -.108), .0200), 'ring': ((0, .020, -.054), (.002, .030, -.098), .0190), 'pinky': ((0, .036, -.040), (.002, .062, -.072), .0175)}
SH = np.array([.098, .004, .560]); EL = np.array([.186, .008, .462]); WR = np.array([.262, -.004, .362])
def handframe(): d = norm(WR - EL); z = -d; y = np.array([0, 1., 0]); y = norm(y - (y @ z) * z); return np.c_[np.cross(y, z), y, z]
def bones():
    B = {'hips': (None, (0, 0, .255), (0, 0, .345)), 'spine': ('hips', (0, 0, .345), (0, 0, .445)), 'chest': ('spine', (0, 0, .445), (0, 0, .580)), 'neck': ('chest', (0, 0, .580), (0, 0, .640)), 'head': ('neck', (0, 0, .640), (0, 0, 1.26))}
    H = handframe()
    for s, g in (('.L', 1), ('.R', -1)):
        P = lambda q: tuple(np.asarray(q, float) * [g, 1, 1])
        B['shoulder' + s] = ('chest', P((.018, .004, .556)), P(SH)); B['upper_arm' + s] = ('shoulder' + s, P(SH), P(EL)); B['forearm' + s] = ('upper_arm' + s, P(EL), P(WR)); B['hand' + s] = ('forearm' + s, P(WR), P(WR + H @ np.array([0, 0, -.052])))
        for n, (a, b, r) in FING.items():
            a, b = np.array(a), np.array(b); q = [WR + H @ (a + (b - a) * t) for t in (0, .36, .70, 1.)]
            for i in range(3): B[f'{n}_{i+1:02d}{s}'] = (f'{n}_{i:02d}{s}' if i else 'hand' + s, P(q[i]), P(q[i + 1]))
        B['thigh' + s] = ('hips', P((.066, 0, .270)), P((.072, -.006, .165))); B['shin' + s] = ('thigh' + s, P((.072, -.006, .165)), P((.074, .006, .062))); B['foot' + s] = ('shin' + s, P((.074, .006, .062)), P((.080, -.075, .032))); B['toe' + s] = ('foot' + s, P((.080, -.075, .032)), P((.082, -.130, .030)))
    return B
def strokes(H, face, arm, mat):
    """hair as a few brush strokes: a wind-swept wave over the forehead and short licks above the ears (his own hairdo)"""
    out = []
    def st(P, th, lift, tp=(.3, .75), k=48):                                          # P: control points (x, z, height) around the head centre, y chosen from the surface; y>0 = back
        from scipy.interpolate import CubicSpline
        P = np.array(P, float); d = norm(P[:, :3]); hgt = P[:, 3]; t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(d, axis=0), axis=1))]; t /= t[-1]; T = np.linspace(0, 1, k); D = norm(CubicSpline(t, d)(T)); h = CubicSpline(t, hgt)(T).clip(0) * lift; p = H.c + D * (H.rad(D) + h)[:, None]
        nr = 12; ph = np.linspace(0, 2 * np.pi, nr, endpoint=False); e = np.sqrt(np.clip(1 - np.abs(2 * T - 1) ** 16, 0, 1)); r = np.maximum(th * e * (1 - tp[0] * (1 - sm(0, .25, T))) * (1 - tp[1] * sm(.35, 1, T)), th * .02); tn = norm(np.gradient(p, axis=0)); b = norm(np.cross(tn, D)); q = np.cross(b, tn)
        v = (p[:, None] + r[:, None, None] * (np.cos(ph)[None, :, None] * b[:, None] + np.sin(ph)[None, :, None] * q[:, None])).reshape(-1, 3); f = [(i * nr + j, i * nr + (j + 1) % nr, (i + 1) * nr + (j + 1) % nr, (i + 1) * nr + j) for i in range(k - 1) for j in range(nr)] + [tuple(range(nr))[::-1], tuple(range((k - 1) * nr, k * nr))]
        o = mesh('Jason_hair', v, f, mat); setw(o, arm, {'head': 1.}); out.append(o)
    # a springy wave: three strokes leave one parting high on the head, roll over and flick up at the tips
    r = np.random.default_rng(4)
    for i in range(9):                                                             # nine strands of one quiff, fanned from front to crown
        f = i / 8; o = r.normal(0, .012, (6, 2)); P = np.array([(-.20 + .10 * f, -.44 + .34 * f, .88 + .06 * f, 0), (-.13 + .14 * f, -.56 + .36 * f, .82 + .10 * f, .030 + .030 * f), (.03 + .16 * f, -.64 + .38 * f, .76 + .13 * f, .046 + .034 * f), (.22 + .15 * f, -.68 + .42 * f, .69 + .14 * f, .034 + .030 * f), (.36 + .14 * f, -.65 + .44 * f, .66 + .12 * f, .022 + .020 * f), (.43 + .15 * f, -.57 + .42 * f, .71 + .08 * f, .034 + .022 * f)])
        P[1:, 0] += o[1:, 0]; P[1:, 2] += o[1:, 1]; st(P, .0078 - .0014 * f, 1., (.15, .75), 56)
    for i in range(4): f = i / 3; st([(-.20 + .08 * f, -.42 + .30 * f, .88 + .05 * f, 0), (-.29 + .06 * f, -.50 + .30 * f, .82 + .08 * f, .028), (-.41 + .04 * f, -.55 + .30 * f, .74 + .10 * f, .022), (-.48 + .03 * f, -.50 + .28 * f, .74 + .10 * f, .026)], .0072, 1., (.15, .7), 40)
    for g in (1, -1):
        for i in range(3): st([(g * .93, .02 + .13 * i, .34 - .02 * i, .0), (g * .95, -.04 + .13 * i, .22, .007), (g * .97, -.02 + .13 * i, .10, .004)], .0064, 1., (.1, .6), 24)
    return out
def build(hi=True):
    M = materials(); arm = armature('Jason_rig', bones()); O = {'arm': arm}; h = .0042 if hi else .008
    s = Sculpt(); s.ell(HC, (.322, .305, .310), k=.05); s.ell(HC + [0, -.035, -.085], (.292, .268, .222), k=.18); s.ell(HC + [0, -.320, -.022], (.055, .058, .051), k=.012)
    H = Head(s, HC, (0, -.88, -.475), .56, lambda x: .27 * x ** 2 - .075, lines=.0205, nth=256, nmu=140 if hi else 90); H.nose = HC + [0, -.345, -.022]; H.nr0 = .056; f = H.build('Jason_face', M['skin'], ['noseTwitch']); O['face'] = f; O['H'] = H; v = H.v0
    q = np.exp(-(((np.abs(v[:, 0]) - .19) / .10) ** 2 + ((v[:, 2] - HC[2] + .065) / .075) ** 2)) * (v[:, 1] < 0); attr(f, 'blush', np.clip(.75 * q + .75 * np.exp(-((v - H.nose) ** 2).sum(1) / .055 ** 2), 0, 1)); setw(f, arm, {'head': 1.})
    for g, sd in ((1, L), (-1, R)):
        s = Sculpt(); e = HC + [g * .326, .012, -.075]; s.ell(e, (.052, .044, .064), k=.02); s.ell(e + [g * .018, -.036, .002], (.018, .014, .028), op=SUB, k=.022); a, b = s.mesh(e - .1, e + .1, .0028); o = mesh('Jason_ear' + sd, a, b, M['skin']); attr(o, 'blush', .35 * np.exp(-((a - e) ** 2).sum(1) / .05 ** 2) + .25); [attr(o, k, a[:, 0] * 0) for k in ('line', 'inner')]; setw(o, arm, {'head': 1.})
        c = at(H, g * .064, .070); O['eye' + sd] = doteye('Jason_eye' + sd, H, f, arm, M['eye'], sd, c, (.052, .104), .021)
        cb = at(H, g * .074, .158)
        def br(w, t, g=g, sd=sd, cb=cb):
            x = 2 * t - 1; inn, ou = sm(.6, -1, x), sm(-.5, 1, x); u = cb[0] + g * (x * .075 - .02 * w.get('browDown' + sd, 0)); z = .026 * (1 - x ** 2) + .006 * x + .13 * w.get('browInnerUp', 0) * inn - w.get('browDown' + sd, 0) * (.06 + .08 * inn) + w.get('browOuterUp' + sd, 0) * .11 * (ou + .3) - .03 * w.get('noseSneer' + sd, 0) * inn; return u, cb[1] + z
        ink('Jason_brow' + sd, H, f, arm, M['ink'], br, ['browInnerUp', 'browDown' + sd, 'browOuterUp' + sd, 'noseSneer' + sd], th=.0064, taper=(.4, .5))
    teeth_tongue('Jason', H, f, arm, M, O, tw=.70, th=.085); O['hair'] = strokes(H, f, arm, M['hair'])
    # T-shirt
    s = Sculpt(); s.tube([(0, 0, .270), (0, -.004, .340), (0, -.004, .430), (0, 0, .520), (0, 0, .600)], [.136, .146, .138, .124, .080], [.120, .128, .118, .098, .066], k=.03, cap=[.012, .05]); se = SH + (EL - SH) * .80
    v, fc = s.mesh((-.32, -.2, .20), (.32, .2, .68), h); o = mesh('Jason_shirt', v, fc, M['shirt']); attr(o, 'rest', v); tt = (np.c_[np.abs(v[:, 0]), v[:, 1:]] - SH) @ norm(EL - SH); ln = np.linalg.norm(EL - SH)
    attr(o, 'rib', sm(.283, .280, v[:, 2]))
    y = .400 + 7.5 * v[:, 0] ** 2; dd = np.abs(v[:, 2] - y) / np.sqrt(1 + (15 * v[:, 0]) ** 2); attr(o, 'smile', np.where(v[:, 1] < -.03, np.hypot(dd, np.maximum(np.abs(v[:, 0]) - .078, 0)) - .0115, .1)); setw(o, arm, torsow(v, (.345, .445, .56)), 4); O['shirt'] = o
    for g, sd in ((1, '.L'), (-1, '.R')):                                          # sleeves are separate, so a raised arm never drags the shirt
        s = Sculpt(); s.tube([SH - [.045, 0, -.008], SH, se], [.054, .064, .070], k=.02, cap=[.05, .012]); s.tube([se - norm(EL - SH) * .020, se + norm(EL - SH) * .004], [.0725, .074], k=.004, cap=[.006, .006]); a, b = s.mesh((-.05, -.12, .38), (.30, .12, .68), h); W = armw(a, sd, SH, EL, WR, arm.data.bones, {'hand.L': 1.}); rb = sm(-.026, -.023, (a - se) @ norm(EL - SH)); q0 = a
        if g < 0: a = a * [-1, 1, 1]; b = b[:, ::-1]
        q = mesh('Jason_sleeve' + sd, a, b, M['shirt']); attr(q, 'rest', a); attr(q, 'rib', rb); attr(q, 'smile', a[:, 0] * 0 + .1); setw(q, arm, W, 0)
    s = Sculpt(); s.tube([(0, 0, .52), (0, 0, .72)], .058, k=.01); a, b = s.mesh((-.1, -.1, .46), (.1, .1, .8), .005); sk = lambda q, a: [attr(q, k, a[:, 0] * 0) for k in ('line', 'inner', 'blush')]; q = mesh('Jason_neck', a, b, M['skin']); sk(q, a); t = sm(.59, .67, a[:, 2]); setw(q, arm, {'neck': 1 - t, 'head': t})
    # bare arms flow into the hands: one smooth shape
    HF = handframe(); X = np.eye(4); X[:3, :3] = HF; X[:3, 3] = WR; B = arm.data.bones
    for g, sd in ((1, '.L'), (-1, '.R')):
        s = Sculpt(); s.tube([SH, SH + (EL - SH) * .6, EL, EL + (WR - EL) * .5, WR], [.046, .050, .050, .050, .040], k=.02); s.ell(WR + HF @ np.array([0, .004, -.030]), (.028, .046, .044), axes=(HF[:, 0], HF[:, 2]), k=.03)
        for n, (_, _, r) in FING.items(): q = [np.array(B[f'{n}_{i:02d}.L'].head_local) for i in (1, 2, 3)] + [np.array(B[f'{n}_03.L'].tail_local)]; s.tube(q, [r * .95, r, r * 1.04, r * 1.0], k=.010, cap=[r, r])
        a, b = s.mesh((.03, -.13, .20), (.40, .13, .64), .0030 if hi else .005); q0 = a; W = {}; ua, fa = norm(EL - SH), norm(WR - EL); fo = sm(-.035, .035, (a - EL) @ norm(ua + fa)); on = sm(-.026, .022, (a - WR) @ fa); rd = {'hand.L': .036}; rd.update({f'{n}_{i:02d}.L': FING[n][2] for n in FING for i in (1, 2, 3)}); hw = np.array([(np.maximum(segd(a, B[n].head_local, B[n].tail_local), 1e-4) / r) ** -7 for n, r in rd.items()]).T; hw /= hw.sum(1, keepdims=True)
        W['upper_arm' + sd] = 1 - fo; W['forearm' + sd] = fo * (1 - on)
        for i, n in enumerate(rd): W[n.replace('.L', sd)] = fo * on * hw[:, i]
        if g < 0: a = a * [-1, 1, 1]; b = b[:, ::-1]
        q = mesh('Jason_arm' + sd, a, b, M['skin']); sk(q, a); tips = np.min([np.linalg.norm(a - np.array(B[f'{n}_03{sd}'].tail_local), axis=1) for n in FING], 0); attr(q, 'blush', .5 * np.exp(-(tips / .028) ** 2) + .35 * np.exp(-(np.linalg.norm(q0 - EL - [0, .04, 0], axis=1) / .04) ** 2)); setw(q, arm, W, 3); O['armmesh' + sd] = q
    # shorts, legs, socks, shoes
    def legs(name, v, fc, mat):
        q = mesh(name, v, fc, mat); hp = sm(.200, .285, v[:, 2]); kn = sm(.200, .130, v[:, 2]); sl = sm(-.018, .018, v[:, 0]); W = {'hips': hp}
        for sd, ss in (('.L', sl), ('.R', 1 - sl)): W['thigh' + sd] = (1 - hp) * ss * (1 - kn); W['shin' + sd] = (1 - hp) * ss * kn
        setw(q, arm, W, 4); return q
    s = Sculpt(); s.tube([(0, 0, .310), (0, 0, .24)], [.128, .118], [.114, .104], k=.03); s.tube([(.060, 0, .26), (.072, -.004, .160)], [.072, .072], k=.03, mir=True, cap=[.03, .010]); v, fc = s.mesh((-.2, -.15, .1), (.2, .15, .38), h); q = legs('Jason_shorts', v, fc, M['shorts']); attr(q, 'rest', v); O['shorts'] = q
    s = Sculpt(); s.tube([(.072, -.004, .22), (.074, .004, .060)], [.050, .040], k=.01, mir=True); v, fc = s.mesh((-.2, -.1, 0), (.2, .1, .3), .005); q = legs('Jason_legs', v, fc, M['skin']); sk(q, v)
    s = Sculpt(); s.tube([(.0735, .003, .112), (.074, .005, .055)], [.0475, .046], k=.01, mir=True, cap=[.012, .02]); v, fc = s.mesh((-.2, -.1, 0), (.2, .1, .2), .004); q = legs('Jason_socks', v, fc, M['sock']); attr(q, 'rest', v)
    for g, sd in ((1, '.L'), (-1, '.R')):
        s = Sculpt(); s.tube([(.076, .040, .044), (.078, -.03, .046), (.081, -.082, .044), (.082, -.108, .042)], [.050, .056, .066, .058], [.040, .044, .042, .036], [.036] * 4, k=.02, cap=[.036, .045]); s.ell((0, 0, -.5), (3, 3, .503), op=SUB, k=.004); s.tube([(.076, .062, .014), (.077, 0, .014), (.081, -.082, .014), (.082, -.118, .014)], [.048, .058, .070, .060], [.012] * 4, k=.005, cap=[.03, .045]); a, b = s.mesh((0, -.2, -.01), (.18, .12, .13), .0034)
        if g < 0: a = a * [-1, 1, 1]; b = b[:, ::-1]
        q = mesh('Jason_shoe' + sd, a, b, M['shoe']); attr(q, 'sole', sm(.0265, .0245, a[:, 2])); t = sm(-.05, -.10, a[:, 1]); setw(q, arm, {'toe' + sd: t, 'foot' + sd: 1 - t})
    return O
