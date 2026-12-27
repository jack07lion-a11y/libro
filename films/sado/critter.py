"""The jerboa: sculpted, skinned, furred and given a face. Same class makes the child and the mother.
x forward, y left, z up; the child is about one unit tall without the ears."""
from core import *
import sdf
from scipy.sparse import coo_matrix
KID = dict(name='kid', head=1., body=1., eye=1., ear=1., tall=0., hair=95000)
MOM = dict(name='mom', head=.80, body=1.0, eye=.86, ear=.98, tall=.10, hair=70000)
BN = ['hips', 'chest', 'head'] + [b + s for s in 'LR' for b in ('ear1', 'ear2', 'up', 'fo', 'ha', 'th', 'sh', 'ft', 'to')]
IX = {b: i for i, b in enumerate(BN)}
SG = dict(L=1., R=-1.)
def mir(p, g): return np.asarray(p, float) * [1, g, 1]
class Critter:
    def __init__(s, p, h=.0075, hairk=1.):
        s.p = p; T = p['tall']; s.k = k = p['head']; up = lambda q: np.array([q[0], q[1], q[2] + (T if q[2] > .33 else T * max(q[2] - .2, 0) / .13)])
        s.HC = HC = np.array([.03, 0, .57 + T])                         # head pivot; head shapes scale about it
        hd = lambda q: HC + (np.asarray(q, float) - [.03, 0, .57]) * k
        J = s.J = dict(hips=np.array([-.02, 0, .30]), chest=up((-.01, 0, .42)), head=HC)
        s.EYE = hd((.163, .117, .772)); s.ER = .096 * k * p['eye']; s.EO = norm([.90, .44, .06])
        s.NOSE = hd((.352, 0, .700)); e = p['ear']
        ear = [hd((.0, .115, .90)), hd((-.02, .19, 1.10)), hd((-.05, .255, 1.10 + .24 * e)), hd((-.09, .285, 1.10 + .47 * e))]
        J['ear1'] = ear[0] - [0, 0, .02]; J['ear2'] = ear[1] + (ear[2] - ear[1]) * .35; s.ear = ear
        J['up'] = up((.05, .155, .475)); J['fo'] = up((.07, .27, .385)) + [0, .02 * (T > 0), -.02 * (T > 0)]; J['ha'] = up((.10, .375, .30)) + [0, .05 * (T > 0), -.05 * (T > 0)]; J['tip'] = J['ha'] + norm(J['ha'] - J['fo']) * .10
        q = T * .7; J['th'] = np.array([-.02, .115, .27 + q * .6]); J['sh'] = np.array([.13, .165, .235 + q * .4]); J['ft'] = np.array([-.07, .15, .065]); J['to'] = np.array([.11, .16, .03]); J['tt'] = np.array([.21, .165, .025])
        s.build(h); s.fur(int(p['hair'] * hairk)); s.head_bits(); s.face0()
    # ------------------------------------------------------------ sculpt
    def parts(s):
        k, T, J = s.k, s.p['tall'], s.J; hd = lambda q: s.HC + (np.asarray(q, float) - [.03, 0, .57]) * k
        B = sdf.Sculpt(); b = s.p['body']
        B.ell((-.03, 0, .30), (.215 * b, .205 * b, .20), k=.05, mir=False); B.ell((.0, 0, .42 + T * .7), (.165 * b, .170 * b, .19 + T * .4), k=.10, mir=False)
        B.ell((-.08, .09, .25), (.13, .11, .13), k=.08)                                      # haunches
        def head(B):
            B.ell(hd((.025, 0, .775)), np.array((.232, .262, .218)) * k, k=.07 * k, mir=False); B.ell(hd((-.04, 0, .80)), np.array((.19, .22, .19)) * k, k=.08 * k, mir=False)
            B.ell(hd((.115, .125, .672)), np.array((.125, .122, .105)) * k, k=.08 * k)            # cheeks
            B.ell(hd((.250, 0, .672)), np.array((.092, .088, .062)) * k, k=.075 * k, mir=False)     # muzzle
            B.ell(hd((.300, .032, .668)), np.array((.045, .040, .036)) * k, k=.03 * k)            # whisker pads
            B.ell(hd((.245, 0, .622)), np.array((.062, .055, .030)) * k, k=.03 * k, mir=False)      # chin
        head(B); H = sdf.Sculpt(); head(H)
        for S in (B, H):
            S.ell(s.EYE, s.ER * 1.03, op=sdf.SUB, k=.012 * k)
            S.tube([hd(a) for a in ((.308, -.080, .659), (.329, -.056, .646), (.334, -.030, .640), (.327, 0, .644), (.334, .030, .640), (.329, .056, .646), (.308, .080, .659))], .012 * k, .0065 * k, op=sdf.SUB, k=.008 * k, lat=(1, 0, 0), n=24)
        E = sdf.Sculpt(); e = s.ear; w = np.array([.050, .098, .108, .030]) * k; fw = norm([.80, -.55, .10]); lat = norm(np.cross(fw, [0, .25, 1]))
        E.tube(e, w, np.array([.046, .054, .050, .018]) * k, lat=lat, k=.03, mir=True)
        c = [a + fw * o * k for a, o in zip(e, (.066, .062, .056, .030))]; c[0] = c[0] + (c[1] - c[0]) * .22; c[3] = c[3] - (c[3] - c[2]) * .10
        E.tube(c, w * [.60, .86, .86, .6], np.array([.056, .078, .072, .026]) * k, lat=lat, op=sdf.SUB, k=.012, mir=True); s.earlat, s.earfw = lat, fw
        A = sdf.Sculpt(); up, fo, ha, tip = (J[x] for x in ('up', 'fo', 'ha', 'tip')); d = norm(ha - fo); pn = norm(np.array([.35, -.6, -.75])); pn = norm(pn - d * (pn @ d)); sd = np.cross(d, pn); s.hd0 = (d, pn, sd)
        A.tube([up, fo, ha], [.058, .046, .036], [.058, .046, .036], k=.03, mir=True); A.ell(ha + d * .032, (.046, .043, .026), axes=(d, pn), k=.02)
        for a, l, r in ((-.52, .050, .0145), (-.02, .060, .0155), (.50, .050, .0145)):
            v = d * np.cos(a) + sd * np.sin(a); b0 = ha + d * .040 + sd * np.sin(a) * .045; A.tube([b0, b0 + v * l * .6 + pn * .004, b0 + v * l + pn * .010], [r, r, r * .9], k=.010, mir=True, n=14)
        th = d * .35 + sd * -1.; b0 = ha + d * .012 - sd * .026; b0 = ha + d * .015 + np.array([0, 0, 0]); A.tube([b0 - sd * .025, b0 - sd * .055 + d * .022 + pn * .010, b0 - sd * .066 + d * .044 + pn * .016], [.0145, .0140, .0125], k=.012, mir=True, n=14)
        L = sdf.Sculpt(); t, sh, ft, to, tt = (J[x] for x in ('th', 'sh', 'ft', 'to', 'tt'))
        L.tube([t, t + (sh - t) * .5, sh], [.090, .088, .060], k=.03, mir=True); L.tube([sh, sh + (ft - sh) * .4, ft], [.060, .047, .034], k=.03, mir=True)
        L.tube([ft + [-.022, 0, -.022], (ft + to) / 2 + [0, 0, -.012], to], [.034, .042, .054], [.034, .032, .026], [.030, .026, .024], k=.02, mir=True)
        for y, l in ((-.036, .080), (0, .100), (.036, .080)): L.tube([to + [-.01, y, .002], to + [l * .55, y * 1.35, .004], to + [l, y * 1.5, -.006]], [.021, .021, .017], k=.012, mir=True, n=14)
        return B, H, E, A, L
    def build(s, h):
        B, H, E, A, L = s.parts(); al = sdf.Sculpt()
        import hashlib, json
        for S in (B, E, A, L):
            for m, d in zip(S.meta, S.data): m = list(m); m[4] = al.off; al.meta.append(m); al.data.append(d); al.off += d.size
        s.al = al; hsh = hashlib.md5(b''.join(a.tobytes() for a in al.arrays()) + str((h, 7)).encode()).hexdigest()[:8]; fn = f"{C}/{s.p['name']}_{hsh}.npz"
        # subtractive shapes must stay local to their own part: evaluate the parts apart and blend them here
        if not os.path.exists(fn):
            from skimage.measure import marching_cubes
            lo = np.array([-.36, 0, -.02]); hi = np.array([.50, .60, 1.75 + s.p['tall']]); nb_ = np.ceil((hi - lo) / (h * 12)).astype(int); F = [sdf.volume(lo, h, nb_, 12, *S.arrays()) for S in (B, E, A, L)]
            V = F[0]
            for f, k in zip(F[1:], (.045, .045, .050)): q = np.maximum(k - np.abs(V - f), 0) / k; V = np.minimum(V, f) - q * q * k * .25
            v, f, _, _ = marching_cubes(V, 0.); v = v * h + lo; on = v[:, 1] < h * 1e-3; v[on, 1] = 0; m = np.where(on, np.arange(len(v)), 0); mv = v[~on] * [1, -1, 1]; m[~on] = len(v) + np.arange((~on).sum()); v = np.r_[v, mv]; f = np.r_[f, m[f][:, ::-1]]
            f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]; f = f[:, ::-1] if sdf.signed_vol(v, f) < 0 else f
            # largest connected shell only
            from scipy.sparse.csgraph import connected_components
            n, lb = connected_components(coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), shape=(len(v),) * 2), False); g = np.bincount(lb).argmax(); keep = lb == g; ix = np.cumsum(keep) - 1; f = ix[f[keep[f[:, 0]]]]; v = v[keep]
            L_ = s.lap(len(v), f); 
            for _ in range(3): v = v + .5 * (L_ @ v - v); v = v - .52 * (L_ @ v - v)          # taubin: no stair steps
            d = [S.eval(v) for S in (B, E, A, L)]; np.savez(fn, v=v, f=f, d=np.array(d))
        z = np.load(fn); s.v, s.f, d = z['v'], z['f'], z['d']; v, f = s.v, s.f; J = s.J; ay = np.abs(v[:, 1]); q = np.c_[v[:, 0], ay, v[:, 2]]; W = np.zeros((len(v), len(BN))); left = v[:, 1] >= 0
        near = np.minimum(d[0], 9)
        mE, mA, mL = (ss((near - d[i]) / w + .15) for i, w in ((1, .05), (2, .06), (3, .10))); mE *= (v[:, 2] > J['ear1'][2] - .02); mA *= (v[:, 2] < J['head'][2] + .02) * (d[2] < d[3]); mL *= (v[:, 2] < .36)
        body = 1 - np.clip(mE + mA + mL, 0, 1); z_ = v[:, 2]; hz = J['head'][2]; fwd = np.clip(v[:, 0] - .1, 0, 1) * .5
        hh = ss((z_ + fwd - (hz - .035)) / .075); ch = ss((z_ - (J['chest'][2] - .09)) / .16)
        W[:, 2] = body * hh; W[:, 1] = body * (1 - hh) * ch; W[:, 0] = body * (1 - hh) * (1 - ch)
        def along(a, b, w): e = b - a; l = np.linalg.norm(e); return ss(((q - b) @ (e / l)) / w + .5)
        for g, sd in (('L', left), ('R', ~left)):
            m = sd * 1.; I = lambda b: IX[b + g]; t = along(s.ear[0], J['ear2'], .22 * s.k); W[:, I('ear1')] = mE * m * (1 - t); W[:, I('ear2')] = mE * m * t
            a, b = along(J['up'], J['fo'], .07), along(J['fo'], J['ha'], .05); W[:, I('up')] = mA * m * (1 - a); W[:, I('fo')] = mA * m * a * (1 - b); W[:, I('ha')] = mA * m * a * b
            # leg folds in x: use nearest segment there
            def sg(a, b): e = b - a; t = np.clip(((q - a) @ e) / (e @ e), 0, 1); return np.linalg.norm(q - a - t[:, None] * e, axis=1)
            D_ = np.stack([sg(J['th'], J['sh']) - .055, sg(J['sh'], J['ft']) - .02, sg(J['ft'], J['to']), sg(J['to'], J['tt'])], 1); w = np.exp(-np.clip(D_ - D_.min(1, keepdims=True), 0, 1) / .014); w /= w.sum(1, keepdims=True)
            for i, b in enumerate(('th', 'sh', 'ft', 'to')): W[:, I(b)] = mL * m * w[:, i]
        L_ = s.lap(len(v), f)
        for _ in range(5): W = L_ @ W
        s.W = (W / W.sum(1, keepdims=True)).astype(np.float32); s.d = d; s.mE, s.mA, s.mL = mE, mA, mL
        fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); s.ar = np.linalg.norm(fn, axis=1) / 2; n = np.zeros_like(v); [np.add.at(n, f[:, k], fn) for k in range(3)]; s.n = norm(n)
    @staticmethod
    def lap(n, f):
        i = np.r_[f[:, 0], f[:, 1], f[:, 2], f[:, 1], f[:, 2], f[:, 0]]; j = np.r_[f[:, 1], f[:, 2], f[:, 0], f[:, 0], f[:, 1], f[:, 2]]; M = coo_matrix((np.ones(len(i)), (i, j)), shape=(n, n)).tocsr(); M.data[:] = 1; M = M + coo_matrix((np.ones(n), (np.arange(n),) * 2), shape=(n, n)); dg = np.asarray(M.sum(1)).ravel(); return coo_matrix((1 / dg, (np.arange(n),) * 2)).tocsr() @ M
    # ------------------------------------------------------------ colour + fur
    def hl(s, v): q = np.asarray(v, float).copy(); q[:, 1] = np.abs(q[:, 1]); return (q - s.HC) / s.k + [.03, 0, .57]
    def color(s, v, n, d):
        q = s.hl(v); head = ss((v[:, 2] - s.J['head'][2] + .02 + np.clip(v[:, 0] - .1, 0, 1) * .5) / .04) * (d[1] > .002); nz = fbm(v, 9, 3); nf = fbm(v + 4, 40, 2)
        gold = np.array([.56, .285, .095]); back = np.array([.36, .165, .055]); cream = np.array([.86, .74, .57]); c = gold * (1 + .16 * nz + .10 * nf)[:, None]
        mx = lambda c, w, k: c * (1 - w)[:, None] + np.asarray(k) * w[:, None]
        c = mx(c, ss((n[:, 2] * .5 - n[:, 0] * .8 + .1 * nz) / .7) * .75, back)
        belly = ss((n[:, 0] * 1.15 - .28 * n[:, 2] + .12 * nz - .1) / .40) * (1 - head) * (s.mA < .5) * (s.mL < .5) if len(v) == len(s.v) else 0
        c = mx(c, belly, cream)
        # face mask: cream muzzle and cheeks, brow spots, darker stripe up the nose bridge
        mz = ss((.715 + .02 * nz - q[:, 2] + .20 * np.clip(q[:, 1] - .10, 0, 1) - .3 * np.clip(.14 - q[:, 0], 0, 1)) / .035) * ss((q[:, 0] + .06) / .08); c = mx(c, head * mz, cream)
        br = np.linalg.norm((q - [.150, .098, .905]) / [.10, .046, .030], axis=1); c = mx(c, head * ss((1.12 - br) / .35), cream * 1.05)
        st = ss((.026 - q[:, 1] + .006 * nf) / .018) * ss((q[:, 2] - .72) / .02) * ss((.96 - q[:, 2]) / .10); c = mx(c, head * st * .55, back)
        ed = np.linalg.norm(q - (s.EYE - s.HC) / s.k - [.03, 0, .57], axis=1) - s.ER / s.k; c = mx(c, head * ss((.012 - ed) / .010) * .75, (.045, .020, .012))
        return np.clip(c, .004, .95), head
    def fur(s, N):
        v, f, W, d = s.v, s.f, s.W, s.d; rng = np.random.default_rng(3); q = s.hl(v); c, head = s.color(v, s.n, d); s.hm = head
        fl = np.zeros_like(v) + [-.25, 0, -1.]
        q1 = v - s.NOSE; q1[:, 2] *= 1.0; hv = norm(norm(q1) + np.c_[0 * q1[:, :2], .55 * ss((q[:, 2] - .8) / .15) - .15]); fl = fl * (1 - head)[:, None] + hv * head[:, None]
        for g, m in (('L', v[:, 1] >= 0), ('R', v[:, 1] < 0)):
            k = SG[g]; ax = mir(s.ear[3] - s.ear[0], k); fl += (s.mE * m)[:, None] * (3 * norm(ax)); fl += (s.mA * m)[:, None] * 4 * norm(mir(s.J['ha'] - s.J['up'], k)); fl += (s.mL * m)[:, None] * [0, 0, -1.5]
        ft = W[:, [IX['ftL'], IX['ftR'], IX['toL'], IX['toR']]].sum(1); fl = fl * (1 - ft)[:, None] + ft[:, None] * [2., 0, -.1]
        L = s.lap(len(v), f)
        for _ in range(14): fl = fl - (fl * s.n).sum(1, keepdims=True) * s.n; fl = L @ norm(fl)
        fl = norm(fl - (fl * s.n).sum(1, keepdims=True) * s.n)
        inner = s.mE * ss(((s.n * mir(s.earfw, 1) * np.c_[np.ones(len(v)), np.sign(v[:, 1]), np.ones(len(v))]).sum(1) - .1) / .3)   # hollow of the ear
        ed = np.linalg.norm(np.c_[v[:, 0], np.abs(v[:, 1]), v[:, 2]] - s.EYE, axis=1) / s.ER
        nd = np.linalg.norm((v - s.NOSE) / s.k, axis=1); hand = W[:, [IX['haL'], IX['haR']]].sum(1)
        mc = np.min([np.linalg.norm(q - a, axis=1) for a in ((.327, 0, .644), (.331, .015, .642), (.334, .030, .640), (.332, .043, .6425), (.329, .056, .646), (.319, .068, .652), (.308, .080, .659))], 0); s.mouth = ss((.0165 - mc) / .005) * head
        ln = .062 + 0 * ed; ln = np.where(head > .5, .038, ln); ln += .040 * head * ss((q[:, 1] - .13) / .08) * ss((.76 - q[:, 2]) / .08); mzz = ss((q[:, 0] - .20) / .07) * head; ln = ln * (1 - .72 * mzz); ln = ln * (1 - s.mE) + .014 * s.mE; ln = ln * (1 - s.mA) + .022 * s.mA; ln = ln * (1 - .68 * hand); ln = ln * (1 - s.mL) + .030 * s.mL; ln = ln * (1 - ft) + .012 * ft
        ln *= 1 - .78 * ss((1.45 - ed) / .40) * head; ln *= 1 - .8 * inner; ln *= 1 - .75 * ss((.05 - nd) / .03)
        sc = s.J['head'][2] - .035; scf = np.exp(-((v[:, 2] - sc + .10 * v[:, 0]) / .04) ** 2) * (1 - head) * (s.mA < .3); ln *= 1 - .55 * scf
        pad = (ft > .5) * (s.n[:, 2] < -.6); den = (1 - .80 * inner) * (1 - s.mouth) * (ed > 1.06) * (1 - .9 * ss((.034 - nd) / .008)) * (1 - pad) * (1 + 1.4 * mzz + .8 * head + 1.8 * s.mE)
        skin = c * np.array([.55, .50, .46]); skin = skin * (1 - inner)[:, None] + np.array([.62, .33, .25]) * (inner * (.55 + .45 * ss((v[:, 2] - s.ear[0][2]) / .25)))[:, None]; skin = skin * (1 - s.mouth)[:, None] + np.array([.10, .018, .016]) * s.mouth[:, None]; skin = skin * (1 - .8 * pad)[:, None] + np.array([.45, .2, .15]) * .8 * pad[:, None]
        s.o = mesh(s.p['name'], v, f, skin_mat()); attr(s.o, 'rest', v); attr(s.o, 'col', skin); attr(s.o, 'ear', np.clip(s.mE, 0, 1)); attr(s.o, 'wet', s.mouth)
        w = s.ar * den[f].mean(1); t = rng.choice(len(f), N, p=w / w.sum()); b = rng.random((N, 2)); b = np.where(b.sum(1, keepdims=True) > 1, 1 - b, b); b = np.c_[1 - b.sum(1), b]
        g = lambda a: np.einsum('nk,nk...->n...', b, a[f[t]]); p, n, u, l = g(v), norm(g(s.n)), norm(g(fl)), g(ln) * rng.uniform(.6, 1.2, N)
        side = np.cross(n, u); u = norm(u + side * (fbm(p, 14, 2) * .20 + rng.normal(0, .13, N))[:, None]); lift = np.clip(.42 + .16 * fbm(p + 9, 22, 2) + rng.normal(0, .10, N) + .15 * g(head) * (1 - g(mzz)), .15, .9)
        cl = fbm(p, 60, 1)[:, None] * .06                                         # clumps lean together
        K = np.linspace(0, 1, 4); s.K = K; P = np.stack([p - n * .003 + l[:, None] * ((u + side * cl) * k * (1 - .15 * k) + n * (lift[:, None] * (k - .42 * k * k))) for k in K], 1)
        s.hr = P.astype(np.float32); s.hp = p; hw = g(W); s.hW = hw.astype(np.float32); s.hc = curves(s.p['name'] + 'fur', N, 4, hair_mat('fur_' + s.p['name']))
        rad = (.00082 + .0011 * np.clip(l / .05, 0, 1)) * np.sqrt(95000 / N) ** .7; attr(s.hc, 'radius', (rad[:, None] * [1, .85, .55, .10]).ravel())
        cc = g(c) * rng.lognormal(0, .13, N)[:, None]; attr(s.hc, 'col', np.clip(cc, .004, .92), 'CURVE'); s.fl = fl
    # ------------------------------------------------------------ face: soft local pushes, applied to skin and fur alike
    SH = {  # name: [(centre, radius, push)], in head units, mirrored; key suffix L/R splits sides
        'browin': [((.205, .055, .885), .060, (.004, -.004, .040))], 'browout': [((.120, .175, .880), .065, (0, .006, .034))], 'brow': [((.180, .110, .890), .085, (.006, 0, .034))],
        'frown': [((.215, .050, .880), .055, (.012, -.014, -.034))], 'cheek': [((.200, .135, .672), .075, (.012, .008, .034))],
        'smile': [((.308, .082, .659), .070, (-.028, .030, .034))], 'sadm': [((.308, .082, .655), .058, (.002, .004, -.036))],
        'jaw': [((.285, 0, .618), .078, (-.012, 0, -.058))], 'grin': [((.285, 0, .618), .078, (-.012, 0, -.050))], 'pout': [((.300, .05, .650), .045, (.012, -.022, 0))], 'puff': [((.16, .17, .66), .085, (.012, .036, .004))]}
    def face0(s):
        def B(v, keep=None):
            q = s.hl(v); sy = np.where(np.asarray(v)[:, 1] >= 0, 1., -1.); o = {}
            lip = ss((np.interp(np.abs(q[:, 1]), [0, .03, .056, .080, .2], [.6445, .6405, .6465, .6595, .70]) - q[:, 2]) / .006)      # 1 below the mouth line
            for n, L in s.SH.items():
                a = np.zeros((len(q), 3))
                for c, r, d in L:
                    w = np.exp(-(np.linalg.norm(q - c, axis=1) / r) ** 2)
                    if n == 'jaw': w = np.exp(-(np.linalg.norm((q - c) * [1, .52, 1], axis=1) / r) ** 2) * lip
                    if n in ('smile', 'sadm'): w *= np.clip(np.abs(q[:, 1]) / .078, 0, 1) ** 1.5
                    if n == 'grin': w = np.exp(-(np.linalg.norm((q - c) * [1, 0, 1], axis=1) / r) ** 2) * np.clip(1 - (np.abs(q[:, 1]) / .084) ** 2, 0, 1) ** .7 * lip
                    e = np.tile(np.asarray(d, float), (len(q), 1)); e[:, 1] *= sy; a += w[:, None] * e * s.k
                if n in ('browin', 'frown', 'pout'): a[:, 1] *= np.clip(q[:, 1] / .02, 0, 1)
                ed = np.linalg.norm(np.c_[np.asarray(v)[:, 0], np.abs(np.asarray(v)[:, 1]), np.asarray(v)[:, 2]] - s.EYE, axis=1) / s.ER; o[n] = (a * ss((ed - 1.) / .55)[:, None]).astype(np.float32)
            return o, sy
        s.Bv, s.sv = B(s.v); hw = s.hW[:, IX['head']]; s.Bh, s.sh_ = B(s.hp)
        for o, w in ((s.Bv, s.W[:, IX['head']]), (s.Bh, hw)):
            for n in o: o[n] *= np.minimum(w * 1.2, 1)[:, None]
    def fpush(s, B, sy, F):
        o = 0
        for n, a in F.items():
            if n in B and np.any(np.abs(a) > 1e-4): a = np.asarray(a, float); o = o + (B[n] * a if a.ndim == 0 else B[n] * np.where(sy > 0, a[0], a[1])[:, None])
        return o
    def head_bits(s):
        k = s.k; nm = s.p['name']; v, f = sphere(64); em = eye_mat(); s.sph = v; s.eyes = [mesh(nm + 'eye' + g, v, f, em) for g in 'LR']; [attr(o, 'loc', v) for o in s.eyes]
        nv, nf = sphere(40); r = np.array([.026, .036, .025]); w = 1 - .30 * ss((-nv[:, 2] + .2) / 1.0); nv = nv * r * np.c_[np.ones(len(nv)), w, np.ones(len(nv))]; no = np.minimum.reduce([np.linalg.norm((nv - [.020, g * .017, -.006]) / [.012, .008, .007], axis=1) for g in (1, -1)]); nv[:, 0] -= .010 * ss(1.25 - no); s.nv = nv * k * (.9 if nm == 'mom' else 1); s.nose = mesh(nm + 'nose', nv, nf, nose_mat()); attr(s.nose, 'loc', nv * 30)
        # lids: a spherical shell whose edge is re-shaped every frame
        s.la = np.linspace(-1.95, 1.95, 41); s.ls = np.r_[-.10, -.05, 0, .02, np.linspace(.06, 1, 13)]; n = len(s.ls); F = tube_faces(n, len(s.la), False); s.lids = {}; s.lidh = {}; rng = np.random.default_rng(8); lm = skin_mat('lid')
        for g in 'LR':
            for u in 'ud':
                o = s.lids[g + u] = mesh(nm + 'lid' + g + u, np.random.rand(n * len(s.la), 3), F, lm); S = np.repeat(s.ls, len(s.la)); cd = np.array([.050, .022, .013]); cf = np.array([.56, .285, .095]) if u == 'u' else np.array([.70, .52, .34]); w = ss((S - .02) / .18)[:, None]; attr(o, 'col', cd * (1 - w) + cf * w * .85); attr(o, 'rest', np.random.default_rng(1).random((len(S), 3))); attr(o, 'ear', 0 * S); attr(o, 'wet', .7 * (S < .03))
                N = 1500 if u == 'u' else 900; a = rng.uniform(-1.9, 1.9, N); t = .03 + .95 * rng.random(N); h = curves(nm + 'lidfur' + g + u, N, 4, bpy.data.materials['fur_' + nm]); attr(h, 'radius', np.tile(np.array([1, .85, .55, .1]) * .00085 * k, N)); w = ss((t - .02) / .16)[:, None]; attr(h, 'col', (cd * (1 - w) + cf * w) * rng.lognormal(0, .14, N)[:, None], 'CURVE'); s.lidh[g + u] = (h, a, t, rng.normal(0, .25, N), .021 * k * rng.uniform(.6, 1.2, N) * (.25 + .75 * ss(t / .4)))
        # whiskers and lashes
        rng = np.random.default_rng(4); R, Dr, Ln = [], [], []
        for g in (1, -1):
            for i in range(9): a, b = i % 3, i // 3; R.append(mir(s.HC + (np.array([.312 - .018 * b, .050 + .012 * b, .676 - .013 * a]) - [.03, 0, .57]) * k, g)); Dr.append(norm(mir([.25 - .30 * b, 1., .22 - .26 * a], g) + rng.normal(0, .05, 3))); Ln.append((.20 + .06 * b) * rng.uniform(.85, 1.15) * k)
        R, Dr, Ln = map(np.array, (R, Dr, Ln)); t = np.linspace(0, 1, 8)[None, :, None]; s.wr = R[:, None] + Dr[:, None] * t * Ln[:, None, None] + np.array([-.06, 0, -.05]) * k * t ** 2; s.wh = curves(nm + 'whisk', len(R), 8, hair_mat('whisk')); attr(s.wh, 'radius', np.tile(np.linspace(.0013, .0002, 8) * k, len(R))); attr(s.wh, 'col', np.tile([.75, .68, .6], (len(R), 1)), 'CURVE')
        s.la_ = np.linspace(-.95, .95, 15); s.lash = {g: curves(nm + 'lash' + g, len(s.la_), 5, bpy.data.materials['whisk_dark'] if 'whisk_dark' in bpy.data.materials else hair_mat('whisk_dark')) for g in 'LR'}
        for o in s.lash.values(): attr(o, 'radius', np.tile(np.linspace(.0022, .0002, 5) * k, len(s.la_))); attr(o, 'col', np.tile([.02, .01, .007], (len(s.la_), 1)), 'CURVE')
        # tail
        s.tn = 48; s.tv = 12; T = np.linspace(0, 1, s.tn); s.tr = np.interp(T, [0, .06, .5, 1], [.040, .028, .017, .008]); s.tail = mesh(nm + 'tail', np.random.rand(s.tn * s.tv, 3), tube_faces(s.tn, s.tv), bpy.data.materials['skin']); c = np.interp(T, [0, 1], [1, .9])[:, None] * np.array([.50, .26, .095]) * .8; attr(s.tail, 'col', np.repeat(c, s.tv, 0)); attr(s.tail, 'ear', np.zeros(s.tn * s.tv)); attr(s.tail, 'wet', np.zeros(s.tn * s.tv)); attr(s.tail, 'rest', np.random.default_rng(0).random((s.tn * s.tv, 3)))
        rng = np.random.default_rng(6); n1, n2 = 9000, 7000; u = np.r_[rng.uniform(.01, .84, n1), .80 + .20 * rng.random(n2) ** .8]; a = rng.uniform(0, 6.283, n1 + n2); L = np.r_[np.interp(u[:n1], [0, .1, .8], [.036, .018, .016]), .115 * np.interp(u[n1:], [.8, .88, 1.], [.35, .85, .95])] * rng.uniform(.7, 1.15, n1 + n2); s.th = (u, a, L, rng.normal(0, 1, (n1 + n2, 2)))
        s.tf = curves(nm + 'tailfur', n1 + n2, 5, bpy.data.materials['fur_' + nm]); attr(s.tf, 'radius', ((.0010 + .0007 * (u > .8))[:, None] * [1, .9, .75, .5, .1]).ravel()); cg = np.where((u < .80)[:, None], [.52, .27, .095], np.where((u < .925 + .02 * rng.normal(0, 1, len(u)))[:, None], [.030, .016, .011], [.90, .84, .75])); attr(s.tf, 'col', np.clip(cg * rng.lognormal(0, .13, len(u))[:, None], .003, .93), 'CURVE')
        s.objs = [s.o, s.hc, s.nose, s.wh, s.tail, s.tf] + s.eyes + list(s.lids.values()) + [h[0] for h in s.lidh.values()] + list(s.lash.values())
    # ------------------------------------------------------------ pose -> world geometry
    def lidpt(s, u, a, t, op, roll, curve, R=1.):
        """a azimuth, t 0 at the edge .. 1 hidden behind; op edge elevation (rad)"""
        ed = op + roll * np.sin(a) - curve * (1 - np.cos(a)); ed = np.clip(ed, -1.2, 1.35)
        el = np.where(t < 0, ed, ed + t * ((1.75 if u == 'u' else -1.75) - ed)); r = R * np.where(t < 0, 1 + t * .9, 1.) * (1 + .035 * np.exp(-((t - .03) / .05) ** 2) * (t >= 0))
        w = np.cos(a * .5) * 0 + 1; return np.stack([np.cos(el) * np.cos(a), np.cos(el) * np.sin(a), np.sin(el) * w], -1) * r[..., None]
    def solve(s, P):
        """P: world joints and rotations from animate(); returns {object name: positions}"""
        M = np.stack([P['M'][b] for b in BN]).astype(np.float32); O = {}; F = P['face']
        def sk(v, W): T = np.tensordot(W, M[:, :3], (1, 0)); return np.einsum('nij,nj->ni', T[:, :, :3], v) + T[:, :, 3]
        O[s.o.name] = sk((s.v + s.fpush(s.Bv, s.sv, F)).astype(np.float32), s.W)
        T = np.tensordot(s.hW, M[:, :3], (1, 0)); r = s.hr + (np.float32(s.fpush(s.Bh, s.sh_, F))[:, None] if np.ndim(s.fpush(s.Bh, s.sh_, F)) else 0); O[s.hc.name] = (np.einsum('nij,nkj->nki', T[:, :, :3], r) + T[:, None, :, 3]).reshape(-1, 3)
        H = P['M']['head']; hx = lambda q: np.asarray(q) @ H[:3, :3].T + H[:3, 3]; k = s.k
        O[s.nose.name] = hx(s.nv + s.NOSE + [0, 0, .006 * k * np.max(F.get('sniff', 0))]); w = s.wr.reshape(-1, 3); O[s.wh.name] = hx(w + (np.linspace(0, 1, 8)[None, :, None] ** 1.5 * np.array([-.03, 0, .02 * np.sin(P['t'] * 11)]) * F.get('wind', 0) * np.ones((len(s.wr), 1, 1))).reshape(-1, 3))
        two = lambda n, d=0.: np.broadcast_to(np.asarray(F.get(n, d), float), 2)
        for i, g in enumerate('LR'):
            y = SG[g]; c = mir(s.EYE, y); out = mir(s.EO, y); Q = frame(out, (0, 0, 1)); wh = s.ER * 1.030
            # gaze: yaw/pitch relative to the head, slightly converged
            gz = euler(F['gaze'][0] + (-y * F.get('conv', .10)), F['gaze'][1]) @ np.array([1., 0, 0]); gz = norm(gz * .58 + out * .42); E = frame(gz, (0, 0, 1)); O[s.eyes[i].name] = hx(c + s.sph @ E.T * s.ER)
            bl = two('blink')[i]; sq = two('squint')[i]; wd = two('wide')[i]; sad = two('sad')[i]; ang = two('angry')[i]
            fol = -F['gaze'][1] * .35; uo = 1.02 + .16 * wd - .42 * sq + fol * .6 - .22 * abs(ang) - .16 * sad; do = -.88 - .10 * wd + .34 * sq + fol * .3; meet = -.30
            uo = uo * (1 - bl) + meet * bl; do = do * (1 - bl) + (meet - .02) * bl; ru = (-sad * .38 + ang * .40) * y * (1 - .7 * bl); rd = 0.
            cu, cd = .50 * (1 - bl) - .25 * bl, -.42 * (1 - bl) - .25 * bl + .30 * sq * (1 - bl)
            for u, op, rl, cv in (('u', uo, ru, cu), ('d', do, rd, cd)):
                A, S = np.meshgrid(s.la, s.ls); p = s.lidpt(u, A.ravel(), S.ravel(), op, rl, cv); O[s.lids[g + u].name] = hx(c + p @ Q.T * wh)
                h, a, t, j, l = s.lidh[g + u]; e = 1e-3; p = s.lidpt(u, a, t, op, rl, cv); p2 = s.lidpt(u, a, np.minimum(t + .02, 1.02), op, rl, cv); fl = norm(p2 - p); sd = np.cross(p, fl); fl = norm(fl + sd * j[:, None]); X = np.stack([p * wh + l[:, None] * (fl * q + p * (.42 * q - .25 * q * q)) for q in s.K], 1).reshape(-1, 3); O[h.name] = hx(c + X @ Q.T)
                if u == 'u': a = s.la_; p = s.lidpt(u, a, a * 0 + .012, op, rl, cv); t = np.linspace(0, 1, 5); X = np.stack([p * wh + s.ER * (.20 + .10 * a[:, None] * y) * (p * q + np.array([0, 0, .9]) * q * q * .8 + np.c_[0 * a, a * .3, 0 * a] * q) for q in t], 1).reshape(-1, 3); O[s.lash[g].name] = hx(c + X @ Q.T)
        # tail
        tp = P['tail']; q = np.linspace(0, 1, s.tn); tt = np.linspace(0, 1, len(tp)); ce = PchipInterpolator(tt, tp)(q); tv, _ = tube(ce, s.tr * P['scale'], s.tv); O[s.tail.name] = tv
        u, a, L, j = s.th; Tn = norm(np.gradient(ce, axis=0)); N0 = norm(tv.reshape(s.tn, s.tv, 3)[:, 0] - ce); B0 = np.cross(Tn, N0); I = lambda A, x: np.stack([np.interp(x, q, A[:, i]) for i in range(3)], -1); L = L * P['scale']; hw = u > .8; pts = []
        rd = (I(N0, u) * np.cos(a)[:, None] + I(B0, u) * np.sin(a)[:, None]); tr0 = np.interp(u, q, s.tr)[:, None] * P['scale']; ba = I(ce, u); Tt = I(Tn, u); sd = np.cross(Tt, rd); lf = np.where(hw, .62, .45)[:, None]
        for x in np.linspace(0, 1, 5): pts.append(ba + rd * tr0 * .95 + L[:, None] * (Tt * x * .92 + rd * lf * (x - .45 * x * x) + (sd * j[:, :1] * .16 + rd * j[:, 1:] * .08) * x))
        O[s.tf.name] = np.stack(pts, 1).reshape(-1, 3); return O
    # ------------------------------------------------------------ skeleton: every number is a function of time
    def joints(s, a):
        """a: dict of animation values -> bone matrices in world space. scale multiplies the whole body."""
        J, S = s.J, a.get('scale', 1.); g = lambda n, d=0.: a.get(n, d); M = {}; q = g('sq', 0.); sz = 1 + q; sx = 1 / np.sqrt(max(sz, .2)); SC = np.diag([sx, sx, sz])
        R = euler(g('yaw'), g('pitch'), g('roll')); pos = np.asarray(g('pos', (0, 0, 0)), float); hj = J['hips'].copy(); hj[2] = 0
        # body squashes about the pelvis, pelvis itself is lifted by 'hip'
        hp = pos + R @ (np.array([J['hips'][0], 0, J['hips'][2]]) * S) * 1. + np.array([0, 0, g('hip', 0.) * S]) + R @ np.array([g('lean', 0.) * S, g('sway', 0.) * S, 0]); base = R @ euler(g('hy'), g('hp'), g('hr'))
        w = {}; w['hips'] = (base, hp); M['hips'] = tr(base @ SC * S, hp) @ tr(np.eye(3), -J['hips'])
        def child(b, par, Rl, scl=None):
            Rp, _ = w[par]; p = (M[par] @ np.r_[J[b], 1])[:3]; Rw = Rp @ Rl; w[b] = (Rw, p); M[b] = tr(Rw @ (np.eye(3) if scl is None else scl) * S, p) @ tr(np.eye(3), -J[b])
        child('chest', 'hips', euler(g('cy'), g('cp'), g('cr')), SC); hq = 1 + q * .45 + g('hsq'); child('head', 'chest', euler(g('hdy'), g('hdp'), g('hdr')), np.diag([1 / np.sqrt(hq), 1 / np.sqrt(hq), hq]))
        def bone(n, p, Rw, j): M[n] = tr(Rw * S, p) @ tr(np.eye(3), -j); return p
        for i, d in enumerate('LR'):
            y = SG[d]; HR, _ = w['head']; ax = mir(s.earlat, y)
            e = np.broadcast_to(g('ear', 0.), 2)[i]; sp = np.broadcast_to(g('earsp', 0.), 2)[i]; e2 = np.broadcast_to(g('ear2', 0.), 2)[i]     # ear: + back/down ; earsp + outward
            j1 = mir(J['ear1'], y); p = (M['head'] @ np.r_[j1, 1])[:3]; back = np.array([0, 1., 0]); Re = HR @ rot((1, 0, 0), -y * sp) @ rot((0, 1, 0), -e); bone('ear1' + d, p, Re, j1)
            j2 = mir(J['ear2'], y); p2 = (M['ear1' + d] @ np.r_[j2, 1])[:3]; bone('ear2' + d, p2, Re @ rot((1, 0, 0), -y * sp * .6) @ rot((0, 1, 0), -e2), j2)
            # arm: wrist target in chest space (rest units) or world
            CR, _ = w['chest']; ju, jf, jh = (mir(J[n], y) for n in ('up', 'fo', 'ha')); sho = np.broadcast_to(g('shrug', 0.), 2)[i]; pu = (M['chest'] @ np.r_[ju + [0, 0, sho * .05], 1])[:3]; tg = g('ha' + d, None); wt = g('hw' + d, 0.)
            hc = np.array([.12, .27, .30 + s.p['tall'] * .6]) if tg is None else np.asarray(tg, float); tw = (M['chest'] @ np.r_[mir(hc, y), 1])[:3]
            if wt > 0: tw = tw * (1 - wt) + np.asarray(a['HW' + d], float) * wt
            l1, l2 = np.linalg.norm(jf - ju) * S * g('str' + d, 1.), np.linalg.norm(jh - jf) * S * g('str' + d, 1.); pole = CR @ mir(g('ep' + d, (-.55, .55, -.55)), y); el, tw = ik(pu, tw, l1, l2, pole)
            R1 = swing(CR @ (jf - ju), el - pu) @ CR; R2 = swing(R1 @ (jh - jf), tw - el) @ R1; bone('up' + d, pu, R1, ju); bone('fo' + d, el, R2, jf)
            fd, pn = g('fd' + d, None), g('pn' + d, None); d0, n0, _ = s.hd0
            if fd is None: R3 = R2 @ rot(mir(np.cross(d0, n0), y), y * g('curl' + d, 0.))
            else:
                A = frame(mir(d0, y), mir(n0, y)); fw, pw = np.asarray(fd, float), np.asarray(pn, float); sp_ = g('hsp' + d, 'c'); 
                if sp_ == 'c': fw, pw = CR @ mir(fw, y), CR @ mir(pw, y)
                R3 = frame(fw, pw) @ A.T; k = g('hk' + d, 1.)
                if k < 1: R3 = slerp(R2, R3, k)
            bone('ha' + d, tw, R3, jh)
            # leg: ankle target from the foot plant
            jt, js, ja, jo = (mir(J[n], y) for n in ('th', 'sh', 'ft', 'to')); BR = base; pt = (M['hips'] @ np.r_[jt, 1])[:3]
            f = g('ft' + d, None); fy = g('fy' + d, None); fp = g('fp' + d, 0.); yawf = g('yaw') if fy is None else fy; f = pos + rot((0, 0, 1), yawf) @ (np.array([ja[0], ja[1], 0]) * S) if f is None else np.asarray(f, float)     # f = ground point under the ankle
            Rf = euler(yawf, fp, 0.); ball = f + rot((0, 0, 1), yawf) @ (np.array([jo[0] - ja[0], 0, jo[2]]) * S); 
            if fp > 0: ank = ball + Rf @ ((ja - jo) * S)                                   # heel lifts around the ball
            else: ank = f + np.array([0, 0, ja[2] * S])
            la, lb = np.linalg.norm(js - jt) * S, np.linalg.norm(ja - js) * S; kn, an = ik(pt, ank, la, lb, BR @ mir(g('kp', (1., .28, .25)), y)); T1 = swing(BR @ (js - jt), kn - pt) @ BR; T2 = swing(T1 @ (ja - js), an - kn) @ T1; bone('th' + d, pt, T1, jt); bone('sh' + d, kn, T2, js); bone('ft' + d, an, Rf, ja)
            p = (M['ft' + d] @ np.r_[jo, 1])[:3]; bone('to' + d, p, euler(yawf, (0. if fp > 0 else fp) + g('toe', 0.), 0.), jo)
        return M
def slerp(A, B, k):
    from scipy.spatial.transform import Rotation as Ro; r = Ro.from_matrix(A.T @ B).as_rotvec(); return A @ Ro.from_rotvec(r * k).as_matrix()
def ik(a, t, l1, l2, pole):
    d = t - a; L = np.linalg.norm(d); m = (l1 + l2) * .995
    if L > m: t = a + d / L * m; L = m; d = t - a
    L = max(L, abs(l1 - l2) * 1.05 + 1e-4); u = norm(d); c = np.clip((l1 * l1 + L * L - l2 * l2) / (2 * l1 * L), -1, 1); p = np.asarray(pole, float); p = norm(p - u * (p @ u)); return a + u * l1 * c + p * l1 * np.sqrt(1 - c * c), t
# ---------------------------------------------------------------- materials
def hair_mat(name, rough=.34, rad=.42):
    if name in bpy.data.materials: return bpy.data.materials[name]
    g = G(name); return g.surf(g.n('BsdfHairPrincipled', 0, dict(model='CHIANG', parametrization='COLOR'), Color=g.attr('col', 'Vector'), Roughness=rough, Radial_Roughness=rad, Random_Roughness=.2, Coat=0.))
def skin_mat(name='skin'):
    if name in bpy.data.materials: return bpy.data.materials[name]
    g = G(name); r = g.attr('rest', 'Vector'); c = g.attr('col', 'Vector'); e = g.attr('ear', 'Fac'); wet = g.attr('wet', 'Fac'); p = g.noise(r, 90, 4); veins = g.noise(r, 14, 5, dist=1.5)
    col = g.mix(g.math('MULTIPLY', e, g.ramp(veins, .50, .62, 0, .35)), c, (.45, .18, .14)); col = g.mix(.25, col, g.mix(p, (.6, .6, .6), (1.3, 1.3, 1.3)), 'MULTIPLY')
    b = g.bsdf(False, Base_Color=col, Roughness=g.math('SUBTRACT', .60, g.math('MULTIPLY', wet, .40)), Normal=g.bump(p, .25, .002), Subsurface_Weight=.25, Subsurface_Radius=(.06, .02, .01), Subsurface_Scale=.5, Sheen_Weight=.3, Sheen_Roughness=.4)
    t = g.n('BsdfTranslucent', 0, None, Color=(.60, .40, .32)); return g.surf(g.n('MixShader', 0, None, i0=g.math('MULTIPLY', e, .32), i1=b, i2=t))
def nose_mat():
    if 'nose' in bpy.data.materials: return bpy.data.materials['nose']
    g = G('nose'); l = g.attr('loc', 'Vector'); vo = g.n('TexVoronoi', 0, None, Vector=l, Scale=9.); g.bsdf(Base_Color=g.mix(g.noise(l, 2), (.22, .060, .050), (.36, .110, .090)), Roughness=.30, Normal=g.bump(vo, .35, .002), Subsurface_Weight=.3, Subsurface_Radius=(.03, .01, .006), Coat_Weight=.6, Coat_Roughness=.15); return g.m
def eye_mat():
    if 'eye' in bpy.data.materials: return bpy.data.materials['eye']
    g = G('eye'); l = g.attr('loc', 'Vector'); x, y, z = g.n('SeparateXYZ', None, None, Vector=l).outputs; q = g.math('SQRT', g.math('ADD', g.math('POWER', y, 2), g.math('POWER', z, 2))); q = g.math('ADD', q, g.math('MULTIPLY', g.math('LESS_THAN', x, 0.), 2.))
    an = g.math('ARCTAN2', z, y); st = g.noise(g.n('CombineXYZ', 0, None, X=g.math('MULTIPLY', g.math('COSINE', an), 5.), Y=g.math('MULTIPLY', g.math('SINE', an), 5.), Z=g.math('MULTIPLY', q, 1.6)), 2.4, 4, .65)
    lo = g.ramp(z, .35, -.55); ir = g.mix(st, (.060, .020, .006), (.30, .115, .022)); ir = g.mix(lo, ir, (.62, .27, .055), 'ADD'); ir = g.mix(g.ramp(q, .46, .58, .75, 0.), ir, (.03, .010, .004)); ir = g.mix(g.ramp(q, .76, .86), ir, (.010, .005, .003))      # lower half glows, dark limbus
    c = g.mix(g.ramp(q, .44, .48), (.0015, .001, .001), ir); sc = g.mix(g.noise(l, 5, 5), (.36, .30, .27), (.48, .42, .38)); c = g.mix(g.ramp(q, .86, .91), c, sc)
    g.bsdf(Base_Color=c, Roughness=.55, Specular_IOR_Level=0., Coat_Weight=1., Coat_Roughness=.01, Coat_IOR=1.45, Subsurface_Weight=.05, Subsurface_Radius=(.02, .01, .008)); return g.m
