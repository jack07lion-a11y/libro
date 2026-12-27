"""Meowtin, second design: a cat drawn with the same few lines. Bean head with a soft snout, ink eyes, short plush fur."""
from kit import *
HC = np.array([0, .015, .590]); SH = np.array([.044, .004, .372]); EL = np.array([.100, .002, .300]); WR = np.array([.150, -.010, .225])
TAIL = [(0, .080, .150), (0, .128, .140), (0, .175, .158), (0, .208, .200), (0, .222, .252), (0, .218, .304), (0, .200, .350), (0, .172, .384)]
GIN, DK, CR = [np.array(lin(h)) for h in ('f6a549', 'c0621f', 'fff6e8')]
def materials():
    M = {}
    n = NT('M_under'); c = n.mix(n.at('line').outputs[2], n.at('col').outputs[0], lin('24110d')); c = n.mix(n.at('inner').outputs[2], c, lin('7c1a26')); n.bsdf(c, .85, .15, sc=.012); M['under'] = n.m
    n = NT('M_fur'); h = n.n('BsdfHairPrincipled', {'Roughness': .5, 'Radial Roughness': .85, 'Random Roughness': .1}, parametrization='COLOR'); n.set(h.inputs['Color'], n.at('col').outputs[1]); d = n.n('BsdfDiffuse'); n.set(d.inputs[0], n.at('col').outputs[1]); x = n.n('MixShader', {0: .5, 1: h, 2: d}); n.t.links.new(x.outputs[0], n.out.inputs[0]); M['fur'] = n.m
    n = NT('M_eyeink'); n.bsdf((.006, .004, .004), .14, **{'Coat Weight': 1., 'Coat Roughness': .03}); M['eye'] = n.m
    n = NT('M_ink'); n.bsdf(lin('1d110e'), .4); M['ink'] = n.m
    for k, h, r in (('nose', 'e8737c', .3), ('teeth', 'fffaf0', .3), ('tongue', 'ee7480', .4)): n = NT('M_' + k); n.bsdf(lin(h), r, .2, sc=.012); M[k] = n.m
    n = NT('M_collar'); n.bsdf(lin('1fa3a3'), .6); M['collar'] = n.m
    n = NT('M_bell'); n.bsdf(lin('f7c53f'), .25, Metallic=.9); M['bell'] = n.m
    return M
TO = {'thumb': ((.002, -.020, -.014), (-.004, -.040, -.022), .0125), 'index': ((0, -.018, -.030), (0, -.026, -.050), .0135), 'middle': ((0, .000, -.032), (0, .000, -.056), .0140), 'ring': ((0, .018, -.030), (0, .025, -.049), .0135)}
def handframe(): d = norm(WR - EL); z = -d; y = np.array([0, 1., 0]); y = norm(y - (y @ z) * z); return np.c_[np.cross(y, z), y, z]
EB, ET = np.array([.098, .055, .700]), np.array([.142, .062, .832])
def bones():
    B = {'hips': (None, (0, .020, .125), (0, .014, .205)), 'spine': ('hips', (0, .014, .205), (0, .008, .290)), 'chest': ('spine', (0, .008, .290), (0, .004, .385)), 'neck': ('chest', (0, .004, .385), (0, .004, .430)), 'head': ('neck', (0, .004, .430), (0, .015, .770))}
    for i in range(7): B[f'tail_{i+1:02d}'] = (f'tail_{i:02d}' if i else 'hips', TAIL[i], TAIL[i + 1])
    H = handframe()
    for s, g in (('.L', 1), ('.R', -1)):
        P = lambda q: tuple(np.asarray(q, float) * [g, 1, 1]); B['ear' + s] = ('head', P(EB), P(ET))
        B['shoulder' + s] = ('chest', P((.008, .004, .372)), P(SH)); B['upper_arm' + s] = ('shoulder' + s, P(SH), P(EL)); B['forearm' + s] = ('upper_arm' + s, P(EL), P(WR)); B['hand' + s] = ('forearm' + s, P(WR), P(WR + H @ np.array([0, 0, -.032])))
        for n, (a, b, r) in TO.items():
            for i in range(3): q = lambda t: P(WR + H @ (np.array(a) + (np.array(b) - np.array(a)) * t)); B[f'{n}_{i+1:02d}{s}'] = (f'{n}_{i:02d}{s}' if i else 'hand' + s, q(i / 3), q((i + 1) / 3))
        B['thigh' + s] = ('hips', P((.052, .016, .140)), P((.068, -.006, .092))); B['shin' + s] = ('thigh' + s, P((.068, -.006, .092)), P((.070, .016, .040))); B['foot' + s] = ('shin' + s, P((.070, .016, .040)), P((.076, -.060, .024))); B['toe' + s] = ('foot' + s, P((.076, -.060, .024)), P((.080, -.112, .024)))
    return B
def mixc(c, m, t): return c + (t - c) * np.clip(m, 0, 1)[:, None]
def facecol(p):                                                                      # one colour, cream snout, three pen-like stripes: nothing more
    q = p - HC; x = np.abs(q[:, 0]); y, z = q[:, 1], q[:, 2]; c = np.repeat(GIN[None], len(p), 0)
    c = mixc(c, sm(1.04, .97, np.sqrt((x / .150) ** 2 + ((y + .215) / .150) ** 2 + ((z + .062) / .100) ** 2)), CR)
    xx = q[:, 0]; e = np.arctan2(z, -y)                                                # angle over the crown
    for x0, a, b in ((0, 1.02, 1.85), (.042, 1.12, 1.70), (-.042, 1.12, 1.70)): c = mixc(c, sm(.0105, .0070, np.abs(xx - x0) / np.maximum(np.sqrt(np.clip(1 - ((e - (a + b) / 2) / ((b - a) / 2)) ** 2, .0001, 1)), .02)) * (z > .05), DK)
    return c
def bodycol(p):
    x = np.abs(p[:, 0]); y, z = p[:, 1], p[:, 2]; c = np.repeat(GIN[None], len(p), 0); c = mixc(c, sm(1.03, .97, np.sqrt((x / .068) ** 2 + ((z - .225) / .115) ** 2)) * sm(.0, -.02, y) * (z > .10), CR)
    c = mixc(c, sm(.052, .046, z) * (y < .06), CR)
    for zz in (.300, .245, .190): c = mixc(c, sm(.0095, .0065, np.abs(z - zz)) * sm(.060, .056, x) * (y > .02) * (y < .125), DK)
    m = y > .115; r = segarc(p, TAIL); k = m * (np.abs((r % .066) - .045) < .009) * (r > .06) * (r < .29); c = mixc(c, k.astype(float), DK); return mixc(c, sm(.300, .305, r) * m, CR)
def build(hi=True, dens=1.):
    M = materials(); arm = armature('Meowtin_rig', bones()); O = {'arm': arm}; h = .0034 if hi else .006
    s = Sculpt(); s.ell(HC + [0, .020, .030], (.170, .160, .150), k=.05); s.ell(HC + [0, -.050, -.030], (.172, .150, .122), k=.13); s.ell(HC + [0, -.150, -.055], (.132, .110, .092), k=.13)
    H = Head(s, HC, (0, -.92, -.36), .58, lambda x: .26 * x ** 2 - .045 - .050 * np.abs(np.sin(np.pi * np.clip(x * 1.55, -1, 1))) ** .85 * (np.abs(x) < .645), lines=.021, nth=256, nmu=140 if hi else 90, depth=.10)
    H.ck = .25; nd = norm(np.array([[0, -.245, -.006]])); H.nose = (HC + nd * H.rad(nd)[:, None])[0]; H.nr0 = .030; f = H.build('Meowtin_face', M['under'], ['noseTwitch']); O['face'] = f; O['H'] = H; setw(f, arm, {'head': 1.}); v = H.v0; attr(f, 'col', facecol(v)); top = .0050
    s = Sculpt(); s.ell((0, 0, 0), (.0270, .0165, .0170), k=.01); a, b = s.mesh((-.04,) * 3, (.04,) * 3, .0016); a[:, 0] *= 1 + a[:, 2] * 9; a = a + H.nose + [0, -.006, 0]
    nf = lambda w: a + np.array([w.get('noseTwitch', 0) * .010, 0, .010 * (w.get('noseSneerLeft', 0) + w.get('noseSneerRight', 0)) * .5]); o = mesh('Meowtin_nose', a, b, M['nose']); keys(o, nf, a, ['noseSneerLeft', 'noseSneerRight', 'noseTwitch']); follow(o, f); setw(o, arm, {'head': 1.}); O['nose'] = o
    u0, v0 = H.uvof(H.nose[None] + [0, 0, -.014])
    def ph(w, t):
        vm = H.rest(np.zeros(1))[0]; dv = du = 0.
        for k, x in w.items():
            q = H.lips(k, np.zeros(1), np.ones(1)) if not k.startswith('_') else None
            if q is not None: dv += q[1][0] * x; du += q[0][0] * x
        return du * t, v0[0] + (vm + dv - v0[0]) * t
    ink('Meowtin_philtrum', H, f, arm, M['ink'], ph, [k for k in ARKIT if k.startswith('mouth') or k == 'jawOpen'], th=.0044, up=.006, taper=(0, 0))
    teeth_tongue('Meowtin', H, f, arm, M, O, teeth=False, tv=-.02, td=.060)
    dn = sm(.026, .040, H.far) * (H.dp == 0) * sm(.020, .030, np.linalg.norm((v - H.nose) * [.8, 1, 1.2], axis=1)); ED = []
    for g, sd in ((1, L), (-1, R)):
        c = at(H, g * .050, .086); O['eye' + sd] = doteye('Meowtin_eye' + sd, H, f, arm, M['eye'], sd, c, (.062, .130), .026, slide=(.09, .08), hh=.0045, hb=.0112, lean=.22); e = lift(H, np.array([c[0]]), np.array([c[1]]), 0)[0]; ED.append(c)
        cb = at(H, g * .056, .140)
        def br(w, t, g=g, sd=sd, cb=cb):
            x = 2 * t - 1; inn, ou = sm(.6, -1, x), sm(-.5, 1, x); return cb[0] + g * (x * .105 - .02 * w.get('browDown' + sd, 0)), cb[1] + .040 * (1 - x ** 2) + .13 * w.get('browInnerUp', 0) * inn - w.get('browDown' + sd, 0) * (.05 + .09 * inn) + w.get('browOuterUp' + sd, 0) * .11 * (ou + .3) - .03 * w.get('noseSneer' + sd, 0) * inn
        ink('Meowtin_brow' + sd, H, f, arm, M['ink'], br, ['browInnerUp', 'browDown' + sd, 'browOuterUp' + sd, 'noseSneer' + sd], th=.0046, taper=(.4, .5), up=.0110)
        for i in range(3):                                                         # whiskers: three pen strokes on the cheek
            c0 = at(H, g * .152, -.010 - .026 * i)
            def wh(w, t, g=g, i=i, c0=c0, sd=sd): return c0[0] + g * (.02 + .34 * t + .03 * w.get('mouthSmile' + sd, 0)), c0[1] + (.09 - .085 * i) * t + .03 * np.sin(np.pi * t) + .07 * w.get('mouthSmile' + sd, 0) + .10 * w.get('cheekPuff', 0) * t * (1 - i)
            ink(f'Meowtin_whisker{i}{sd}', H, f, arm, M['ink'], wh, ['mouthSmile' + sd, 'cheekPuff'], th=.0032, taper=(.2, .6), up=.0120)
    # short even plush, thinner under the drawn eyes so ink stays on top
    def fl(p):
        U, V = H.uvof(p); k = np.ones(len(p))
        for c in ED: k = np.minimum(k, sm(.9, 1.5, np.hypot((U - c[0]) / .115, (V - c[1]) / .19)))
        lip = .22 + .78 * sm(.030, .085, nearest(v, H.far + 9. * (H.dp > 0) * 0, p))                      # clipped short along the mouth, so the line stays clean
        return lip * (.0095 + .0045 * sm(-.12, .02, p[:, 1] - HC[1])) * (.72 + .28 * k) * (.55 + .45 * sm(.02, .10, np.abs(np.arange(len(p)) * 0 + np.linalg.norm(p - H.nose, axis=1))))
    for o in bpy.data.objects:
        if o.name.startswith('Meowtin_eye') and o.type == 'MESH': pass
    O['fur_face'] = fur(f, int(260000 * dens), fl, lambda p: (p - H.nose) * [1, .4, 1] + np.array([0, .10, -.02]), facecol, M['fur'], .00042, dens=dn, seed=5, curl=.07, lift=.62)
    X = norm(np.array([.94, .10, -.32]))
    for g, sd, bs in ((1, L, '.L'), (-1, R, '.R')):
        s = Sculpt(); e = ET - EB; s.tube([EB - e * .35, EB, EB + e * .5, EB + e * .86], [.066, .064, .044, .021], [.030, .029, .023, .016], lat=X, k=.01, cap=[.03, .021]); s.tube([EB + e * .02 + [0, -.034, 0], EB + e * .45 + [0, -.028, 0], EB + e * .78 + [0, -.020, 0]], [.040, .027, .010], [.020, .018, .010], lat=X, op=SUB, k=.010); a, b = s.mesh(np.minimum(EB, ET) - .10, np.maximum(EB, ET) + .08, .0026)
        c = (a - EB) @ norm(e); lx = np.abs((a - EB - c[:, None] * norm(e)) @ X); inn = sm(1., .75, lx / np.interp(c, [0, .065, .115], [.040, .027, .009])) * (a[:, 1] < EB[1] - .004) * sm(-.02, .0, c) * sm(.118, .106, c); a0 = a.copy()
        if g < 0: a = a * [-1, 1, 1]; b = b[:, ::-1]
        pk = np.array(lin('f7b9a4')); ec = lambda p, a=a, inn=inn: mixc(np.repeat(GIN[None], len(p), 0), nearest(a, inn, p), pk); o = mesh('Meowtin_ear' + sd, a, b, M['under']); attr(o, 'col', ec(a)); [attr(o, k, a[:, 0] * 0) for k in ('line', 'inner')]; t = sm(-.015, .03, c); setw(o, arm, {'ear' + bs: t, 'head': 1 - t}); ax = norm(e * [g, 1, 1]); fur(o, int(30000 * dens), lambda p: np.full(len(p), .0068), lambda p, ax=ax: np.repeat(ax[None], len(p), 0), ec, M['fur'], .00048, seed=21 + g, curl=.15, lift=.45)
    # little pear body, thin arms, big soft feet
    s = Sculpt(); s.tube([(0, .022, .085), (0, .020, .135), (0, .012, .215), (0, .006, .300), (0, .004, .380), (0, .004, .450)], [.080, .108, .104, .076, .054, .046], [.078, .102, .096, .070, .052, .044], k=.03, cap=[.05, .04])
    s.tube([(.050, .018, .140), (.066, -.004, .092), (.070, .012, .045)], [.056, .044, .036], k=.04, mir=True); s.tube([(.070, .030, .034), (.075, -.045, .038), (.079, -.090, .036)], [.036, .044, .047], [.032, .036, .036], [.030] * 3, k=.025, mir=True, cap=[.024, .034]); s.ell((0, 0, -.5), (3, 3, .501), op=SUB, k=.004)
    for x in (.066, .092): s.tube([(x, -.128, .018), (x, -.122, .046), (x, -.102, .064)], .004, op=RIDGE, k=.0065, amp=-.007, mir=True)
    s.tube(TAIL, [.021, .022, .022, .0225, .023, .024, .024, .019], k=.03, cap=[.01, .019]); a, b = s.mesh((-.24, -.17, -.01), (.24, .28, .47), h); o = mesh('Meowtin_body', a, b, M['under']); O['body'] = o
    tl = sm(.092, .120, a[:, 1]) * (a[:, 2] > .08); wt = torsow(a, (.205, .290, .385))
    B = arm.data.bones; lg = sm(.145, .095, a[:, 2]) * sm(.025, .055, np.abs(a[:, 0])); kn = sm(.110, .070, a[:, 2]); ft = np.maximum(sm(.055, .035, a[:, 2]), sm(-.040, -.055, a[:, 1]) * (a[:, 2] < .08)); toe = sm(-.045, -.080, a[:, 1])
    for k in wt: wt[k] = wt[k] * (1 - lg) * (1 - tl)
    for bs, g in (('.L', 1), ('.R', -1)):
        sd = (a[:, 0] * g > 0)
        k = lg * (1 - tl) * sd; wt['thigh' + bs] = k * (1 - kn); wt['shin' + bs] = k * kn * (1 - ft); wt['foot' + bs] = k * kn * ft * (1 - toe); wt['toe' + bs] = k * kn * ft * toe
    tb = [f'tail_{i:02d}' for i in range(1, 8)]; tw = np.array([(np.maximum(segd(a, B[n].head_local, B[n].tail_local), 1e-4)) ** -6 for n in tb]).T; tw /= tw.sum(1, keepdims=True)
    for i, n in enumerate(tb): wt[n] = tl * tw[:, i]
    setw(o, arm, wt, 3); attr(o, 'col', bodycol(a)); [attr(o, k, a[:, 0] * 0) for k in ('line', 'inner')]
    def cmb(p):
        c = np.repeat([[0, .25, -1.]], len(p), 0); m = p[:, 1] > .115; T = np.array(TAIL); i = ((p[:, None] - T[None]) ** 2).sum(-1).argmin(1).clip(0, 6); c[m] = norm(T[i + 1] - T[i])[m]; q = (p[:, 2] < .06) & (p[:, 1] < .05); c[q] = (0, -1, -.2); return c
    fl2 = lambda p: .0110 + .0030 * sm(.09, .14, p[:, 1]) - .0035 * sm(.06, .03, p[:, 2])
    O['fur_body'] = fur(o, int(200000 * dens), fl2, cmb, bodycol, M['fur'], .00042, dens=(a[:, 2] > .003).astype(float), seed=8, curl=.10, lift=.58)
    HF = handframe(); pt = lambda q: WR + HF @ np.array(q, float); rd = {'hand.L': .025}; rd.update({f'{n}_{i:02d}.L': TO[n][2] for n in TO for i in (1, 2, 3)})
    s = Sculpt(); s.tube([SH, EL, WR], [.032, .0280, .0265], k=.02, cap=[.028, .02]); s.ell(pt((0, 0, -.018)), (.023, .030, .027), axes=(HF[:, 0], HF[:, 2]), k=.022)
    for n, (a, b, r) in TO.items(): s.tube([pt(a), pt(np.array(a) + (np.array(b) - a) * .9)], [r, r], k=.007, cap=[r, r])
    a0, b0 = s.mesh((-.03, -.09, .12), (.24, .09, .45), h * .85)
    for g, sd in ((1, '.L'), (-1, '.R')):
        a, b = a0 * [g, 1, 1], b0 if g > 0 else b0[:, ::-1]; o = mesh('Meowtin_arm' + sd, a, b, M['under']); col = lambda p: mixc(np.repeat(GIN[None], len(p), 0), sm(-.012, -.004, (np.c_[np.abs(p[:, 0]), p[:, 1:]] - WR) @ norm(WR - EL)), CR); attr(o, 'col', col(a)); [attr(o, k, a[:, 0] * 0) for k in ('line', 'inner')]; setw(o, arm, armw(a0, sd, SH, EL, WR, arm.data.bones, rd, .026, .018), 2)
        fur(o, int(36000 * dens), lambda p: .0098 - .0035 * sm(-.02, .02, (np.c_[np.abs(p[:, 0]), p[:, 1:]] - WR) @ norm(WR - EL)), lambda p, g=g: np.repeat((norm(WR - EL) * [g, 1, 1])[None], len(p), 0), col, M['fur'], .00042, dens=sm(-.012, .006, (a0 - SH) @ norm(EL - SH)), seed=31 + g, curl=.10, lift=.55)
    s = Sculpt(); T = np.linspace(0, 2 * np.pi, 25); s.tube(np.c_[.064 * np.sin(T), .004 - .061 * np.cos(T), .416 + .004 * np.cos(T)], .0110, .0080, lat=(0, 0, 1), k=.002); a, b = s.mesh((-.1, -.1, .38), (.1, .1, .46), .003); o = mesh('Meowtin_collar', a, b, M['collar']); setw(o, arm, {'neck': 1.})
    s = Sculpt(); c = np.array([0, -.076, .394]); s.ell(c, (.0175,) * 3, k=.003); s.tube([c + [0, -.021, -.010], c + [0, -.006, -.020]], .0028, op=SUB, k=.002); a, b = s.mesh(c - .03, c + .03, .0014); o = mesh('Meowtin_bell', a, b, M['bell']); setw(o, arm, {'neck': 1.}); O['bell'] = o
    return O
def nearest(a, val, p):
    from scipy.spatial import cKDTree; return val[cKDTree(a).query(p)[1]]
def segarc(p, T):
    T = np.array(T); LL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(T, axis=0), axis=1))]; best = np.full(len(p), 9.); out = np.zeros(len(p))
    for i in range(len(T) - 1): e = T[i + 1] - T[i]; t = np.clip((p - T[i]) @ e / (e @ e), 0, 1); d = np.linalg.norm(p - T[i] - t[:, None] * e, axis=1); m = d < best; best[m] = d[m]; out[m] = (LL[i] + t * (LL[i + 1] - LL[i]))[m]
    return out
