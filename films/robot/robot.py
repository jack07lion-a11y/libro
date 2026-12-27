"""Sayyoh robot: egasi yuborgan rasm bo'yicha koddan yasalgan. O'lchov: 1 birlik = rasmda 100 piksel. Old tomoni -Y."""
import bpy, numpy as np, math
from geo import *
import mats
SIDE = {'L': 1, 'R': -1}; HC = np.array([0, 0, .90]); TC = np.array([0, 0, .80]); TR = .80
UP, FORE, THIGH, SHIN = 1.15, 1.0, 1.15, 1.15; HIP = (.47, 0, -.18); PELV = 3.2; ANK = .84
# ---------- bosh yuzasi ----------
A, B, CU, CD, PW = 1.10, .92, .92, 1.02, 2.45
def hs(d):
    d = np.asarray(d, float); d = d / np.linalg.norm(d, axis=-1, keepdims=True); c = np.where(d[..., 2] > 0, CU, CD); tp = 1 + .16 * np.clip(-d[..., 2], 0, 1) ** 1.5
    r = (np.abs(d[..., 0] * tp / A) ** PW + np.abs(d[..., 1] / B) ** PW + np.abs(d[..., 2] / c) ** PW) ** (-1 / PW); return d * r[..., None]
ME = math.radians(-39.5); E0 = np.array([0, -math.cos(ME), math.sin(ME)]); E1 = np.array([1., 0, 0]); E2 = np.array([0, math.sin(ME), math.cos(ME)])
E2 = E2 if E2[2] > 0 else -E2
def fs(a, b, h=0.):
    """face chart: (a,b) angles around the mouth centre, h height above the metal"""
    a = np.asarray(a, float); b = np.asarray(b, float); r = np.hypot(a, b) + 1e-9
    def P(a, b): r = np.hypot(a, b) + 1e-9; return hs(np.cos(r)[..., None] * E0 + (np.sin(r) / r)[..., None] * (a[..., None] * E1 + b[..., None] * E2))
    p = P(a, b); e = 2e-3; n = np.cross(P(a + e, b) - P(a - e, b), P(a, b + e) - P(a, b - e)); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-12; n *= np.sign((n * p).sum(-1, keepdims=True)); return p + n * np.broadcast_to(np.asarray(h, float), a.shape)[..., None]
MOUTH = dict(rest=dict(w=.36, c=.050, ou=.008, ol=.010, sk=.02, dy=.0), smile=dict(w=.52, c=.150, ou=.010, ol=.016, sk=.02, dy=.01), grin=dict(w=.55, c=.150, ou=.055, ol=.175, sk=.0, dy=.03), ooh=dict(w=.19, c=.0, ou=.105, ol=.15, sk=0, dy=-.01), talk=dict(w=.34, c=.05, ou=.03, ol=.115, sk=0, dy=0), flat=dict(w=.34, c=-.035, ou=.008, ol=.010, sk=.05, dy=0))
NT = 128
def face(p):
    t = np.linspace(0, 2 * pi, NT, endpoint=False); w, c, ou, ol, sk, dy = (p[k] for k in ('w', 'c', 'ou', 'ol', 'sk', 'dy')); a = w * np.cos(t); s = np.sin(t); b = c * ((a / w) ** 2 - .4) + sk * a + dy + np.where(s > 0, ou, ol) * np.sign(s) * np.abs(s) ** .85
    C = np.stack([a, b], 1); L = []
    for k, d in ((0, .42), (.45, .36), (.72, .26), (.88, .15), (.97, .06)): m = C.mean(0); q = m + (C - m) * k; L.append(fs(q[:, 0], q[:, 1], -d))
    nin = len(L); tg = np.roll(C, -1, 0) - np.roll(C, 1, 0); n2 = np.stack([tg[:, 1], -tg[:, 0]], 1); n2 /= np.linalg.norm(n2, axis=1, keepdims=True); r = .040 * (.62 + .38 * np.abs(s) ** .6)
    for an in np.linspace(-pi * .95, pi * .18, 13)[::1]:  # lip: from inside, over the front, down onto the skin
        o = -np.cos(an + pi * .0) ; ang = pi - (an + pi * .95) / (pi * 1.13) * pi * 1.25 + .15; q = C + n2 * (r * (np.cos(ang) + .55))[:, None]; L.append(fs(q[:, 0], q[:, 1], r * np.sin(ang) * 1.0))
    nlip = len(L); edge = C + n2 * (r * 1.4)[:, None]; O = np.stack([.80 * np.cos(t), .34 * np.sin(t)], 1)
    for k in np.linspace(0, 1, 15)[1:]: q = edge + (O - edge) * k; L.append(fs(q[:, 0], q[:, 1], 0))
    for k in np.linspace(0, 1, 46)[1:]:
        rad = .34 + (pi - .02 - .34) * k; ax = .80 + (pi - .02 - .80) * k; q = np.stack([ax * np.cos(t), rad * np.sin(t)], 1); L.append(fs(q[:, 0], q[:, 1], 0))
    return np.stack(L, 1), nin, nlip
def face_mesh(M):
    G, nin, nlip = face(MOUTH['rest']); nu, nv = G.shape[:2]; F = grid(nu, nv, True); me = bpy.data.meshes.new('yuz'); me.from_pydata((G.reshape(-1, 3) + HC).tolist(), [], F)
    for m in ('head', 'copper', 'mouth'): me.materials.append(M[m])
    me.polygons.foreach_set('material_index', [2 if (f[0] % nv) < nin else 1 if (f[0] % nv) < nlip - 1 else 0 for f in F]); me.polygons.foreach_set('use_smooth', [True] * len(F)); me.update(); return me
# ---------- umumiy bo'laklar ----------
def rivet(K, j, p, d, r=.022, m='bronze'): K.add(j, m, lathe([(0, r * .7), (r * .6, r * .55), (r, .0), (r, -r)], 14, 0), aim(p, d))
def buckle(K, j, M, w, h, t=.022, m='bronze'):
    c = [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)]; P = fillet([(0, -h / 2, 0), c[1], c[2], c[3], c[0], (-.001, -h / 2, 0)], .05, 5)[:-1]; K.add(j, m, tube(P, t, 10, closed=True), M); K.add(j, m, tube([(-w * .5, 0, .01), (0, 0, .035), (w * .52, 0, .025)], t * .75, 8), M)
def wheel(K, j, M, r, t, gap, m, rings=(.8, .62), hub=None):
    """yo-yo joint: two embossed discs on a shaft along local X"""
    for s in (1, -1):
        pr = [(0, .012), (r * .30, .012), (r * .34, .0), (r * rings[1], .0), (r * (rings[1] + .04), .022), (r * rings[0], .022), (r * (rings[0] + .04), .0), (r * .92, .002), (r * .96, .015), (r, -.01), (r, -t * .6), (r * .93, -t), (r * .55, -t * 1.12), (0, -t * 1.15)][::-1]
        K.add(j, m, lathe(pr, 64, .012, 3), M @ aim((s * (gap / 2 + t), 0, 0), (s, 0, 0)))
        for a in (.6, 2.7, 4.8): K.add(j, m, lathe([(0, .02), (.02, .016), (.026, 0)], 12, 0), M @ aim((s * (gap / 2 + t), r * .48 * math.cos(a), r * .48 * math.sin(a)), (s, 0, 0)))
    K.add(j, 'steel', cyl(r * .30, gap + t, 32), M @ aim((-(gap + t) / 2, 0, 0), (1, 0, 0)))
def on_torso(d, h=0.): d = np.array(d, float); d /= np.linalg.norm(d); return TC + d * (TR + h), d
# ---------- qurish ----------
def build(full=True):
    M = mats.make(); K = Kit(); J = {}
    def joint(n, par, m): J[n] = (par, m if np.ndim(m) == 2 else T(*m))
    joint('root', None, (0, 0, 0)); joint('pelvis', 'root', (0, 0, PELV)); joint('torso', 'pelvis', (0, 0, .40)); joint('neck', 'torso', TC + .60 * np.array([0, -.71, .70])); joint('head', 'neck', (0, -.03, .58)); joint('beret', 'head', HC + (0, .02, .66)); joint('ant1', 'beret', (-.06, -.10, .64)); joint('ant2', 'ant1', (.16, 0, .37)); joint('bag', 'torso', (.08, .87, .95)); joint('pouch', 'pelvis', (.10, -.50, .10))
    # --- tana ---
    V, F = ball(TR, 160, sz=.98); hd = np.array([0, -.71, .70]); hd /= np.linalg.norm(hd); keep = V @ hd < TR * math.cos(.31); F = [f for f in F if all(keep[i] for i in f)]; K.add('torso', 'green', (V, F), T(*TC))
    p, d = on_torso(hd); q = TC + hd * TR * math.cos(.31); K.add('torso', 'bronze', torus(TR * math.sin(.31), .045, 72, 16), aim(q + hd * .01, hd)); K.add('torso', 'dark', lathe([(0, -.42), (.20, -.38), (.25, -.05), (.25, 0)], 48, .05), aim(q, hd))
    for a, e in [(.45, 1.05), (.75, 1.12), (.62, .90), (1.0, .95), (1.3, 1.1), (-.5, 1.1), (-.8, .92), (-1.05, 1.08), (-.62, .74), (.35, 1.3), (-.2, 1.32), (.9, 1.25)]:
        dd = np.array([math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)]); pp, dd = on_torso(dd, -.004); K.add('torso', 'dark', lathe([(0, .006), (.017, .006), (.019, 0)], 14, 0), aim(pp, dd))
    K.add('torso', 'green', lathe([(TR + .003, -.02), (TR + .012, -.012), (TR + .012, .012), (TR + .003, .02)], 160, .004), T(*TC) @ R('X', 90) @ R('Y', 0))  # vertical seam
    # porthole with the golden map
    p, d = on_torso((-.03, -.92, -.40), -.03); P = aim(p, d); K.add('torso', 'bronze', lathe([(.205, -.05), (.215, .055), (.235, .075), (.275, .07), (.30, .04), (.30, -.06)], 72, .015), P); K.add('torso', 'dark', lathe([(0, .0), (.22, .0)], 48, 0), P @ T(0, 0, .012))
    rng = np.random.default_rng(4)
    for cx, cy, sx, sy in ((-.09, .03, .085, .13), (.10, .06, .06, .06), (.07, -.08, .07, .075), (-.02, -.13, .06, .03), (.02, .12, .05, .04)):
        t = np.linspace(0, 2 * pi, 40, endpoint=False); rr = 1 + .22 * np.sin(3 * t + rng.uniform(0, 6)) + .13 * np.sin(5 * t + rng.uniform(0, 6)) + .07 * np.sin(9 * t + rng.uniform(0, 6)); c = np.stack([cx + sx * rr * np.cos(t), cy + sy * rr * np.sin(t)], 1); L = [np.c_[c, np.full(40, .012)], np.c_[c, np.full(40, .024)], np.c_[(c - [cx, cy]) * .9 + [cx, cy], np.full(40, .03)], np.tile([[cx, cy, .031]], (40, 1))]; K.add('torso', 'map', (np.stack(L, 1).reshape(-1, 3), grid(40, 4, True)), P)
    K.add('torso', 'glass', lathe([(.215, .045), (.15, .065), (.08, .075), (0, .078)], 48, 0), P)
    for i in range(8): a = i * pi / 4 + .3; rivet(K, 'torso', ap(P, np.array([[.255 * math.cos(a), .255 * math.sin(a), .072]]))[0], d, .015)
    # valve wheel
    p, d = on_torso((.55, -.77, -.33)); P = aim(p, d); K.add('torso', 'steel', cyl(.05, .10, 24), P); K.add('torso', 'copper', torus(.125, .022, 48, 12), P @ T(0, 0, .085)); K.add('torso', 'copper', ball(.04, 20), P @ T(0, 0, .10)); K.add('torso', 'bronze', lathe([(0, .012), (.13, .012), (.145, 0)], 40, .004), P)
    for a in (90, 210, 330): K.add('torso', 'copper', tube([(0, 0, .095), (.12 * math.cos(math.radians(a)), .12 * math.sin(math.radians(a)), .085)], .015, 10), P)
    # diagonal belt
    a0 = np.array([.365, -.86, .36]); c0 = np.array([-.80, -.58, -.22]); n = np.cross(a0, c0); n /= np.linalg.norm(n); e1 = a0 - a0.dot(n) * n; e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1); an = np.linspace(-1.9, 3.7, 150); C = np.cos(an)[:, None] * e1 + np.sin(an)[:, None] * e2
    if (np.cos(1.0) * e1 + np.sin(1.0) * e2)[0] > 0: C = np.cos(an)[:, None] * e1 - np.sin(an)[:, None] * e2; e2 = -e2
    K.add('torso', 'tan', ribbon(TC + C * (TR + .004), C, .21, .032)); s1 = np.linspace(-.62, .62, 50); D = np.cos(s1)[:, None] * e1 + np.sin(s1)[:, None] * e2; w = .235 * np.clip((s1 + .66) / .22, .25, 1) ** .6; K.add('torso', 'tan', ribbon(TC + D * (TR + .034), D, w, .03))
    def bp(s, h): d = math.cos(s) * e1 + math.sin(s) * e2; t = -math.sin(s) * e1 + math.cos(s) * e2; return aim(TC + d * (TR + h), d, np.cross(d, t))
    buckle(K, 'torso', bp(.74, .075), .27, .33, .024, 'tan'); buckle(K, 'torso', bp(.74, .080), .235, .29, .012, 'bronze'); K.add('torso', 'tan', rbox(.085, .27, .045, .018), bp(.36, .072)); K.add('torso', 'tan', rbox(.085, .27, .045, .018), bp(.50, .072))
    for s in (.05, .20, .43, .60): K.add('torso', 'dark', lathe([(0, .006), (.018, .006), (.02, 0)], 14, 0), bp(s, .066))
    P = bp(1.22, .13); K.add('torso', 'brown', rbox(.30, .34, .20, .05), P); K.add('torso', 'tan', rbox(.07, .36, .03, .012), P @ T(0, 0, .10)); K.add('torso', 'tan', rbox(.32, .07, .03, .012), P @ T(0, .06, .10)); rivet(K, 'torso', ap(P, np.array([[.0, .06, .12]]))[0], P[:3, 2], .025)
    # shoulders: rubber bellows and capped drums
    for s in (1, -1):
        X = T(*TC) @ aim((s * .60, -.03, .10), (s, -.10, .05)); b = [(.30, 0)]
        for i in range(6): b += [(.335, .02 + i * .062), (.265, .052 + i * .062)]
        K.add('torso', 'rubber', lathe(b + [(.27, .40)], 56, .02, 3), X); K.add('torso', 'bronze', lathe([(.0, .38), (.29, .38), (.315, .40), (.315, .55), (.30, .575), (.262, .575), (.255, .555), (.25, .55)], 64, .015), X); K.add('torso', 'steel', lathe([(.255, .54), (.24, .555), (.05, .56), (0, .56)], 48, .01), X)
        for a in (.5, 2.6, 4.7): q = X @ T(.15 * math.cos(a), .15 * math.sin(a), .56); K.add('torso', 'bronze', torus(.036, .011, 24, 8), q); K.add('torso', 'dark', lathe([(0, .004), (.03, .004)], 20, 0), q)
        K.add('torso', 'steel', tube([(s * 1.02, 0, .82), (s * 1.10, 0, .64)], .07, 18))
    # --- bel, tos ---
    K.add('torso', 'bronze', lathe([(0, -.16), (.13, -.16), (.13, -.05), (.30, -.04), (.33, .0), (.33, .06), (.30, .09), (.2, .10)], 64, .02)); K.add('pelvis', 'steel', cyl(.12, .5, 32), T(0, 0, -.2))
    bowl = [(0, -.66), (.17, -.65), (.36, -.54), (.49, -.32), (.545, -.05), (.56, .16), (.56, .185), (.525, .185), (.51, .1), (.49, -.05), (.44, -.28), (.32, -.47), (0, -.56)]; K.add('pelvis', 'steel', lathe(bowl, 96, .05, 5)); K.add('pelvis', 'copper', torus(.543, .030, 96, 12), T(0, 0, .185))
    for i in range(12): a = i * pi / 6 + .2; rivet(K, 'pelvis', (.556 * math.cos(a), .556 * math.sin(a), .09), (math.cos(a), math.sin(a), 0), .02)
    K.add('pelvis', 'tan', coil(3.2, .02, .115, .026, .42), T(-.30, -.27, .10) @ R('Z', 78)); K.add('pelvis', 'tan', rbox(.20, .10, .26, .03), T(-.08, -.40, .04)); K.add('pelvis', 'brown', coil(2.6, .02, .09, .026, .4), T(.33, -.10, .12) @ R('Z', 60)); K.add('pelvis', 'red', rbox(.3, .22, .3, .06), T(.12, .30, .1))
    K.add('pouch', 'red', rbox(.27, .15, .28, .05, f=lambda V: V * np.stack([1 + .25 * -V[:, 2], 1 + .3 * -V[:, 2] * 2, np.ones(len(V))], 1)), T(0, -.085, -.09)); K.add('pouch', 'band', rbox(.285, .165, .15, .045), T(0, -.088, -.0)); rivet(K, 'pouch', (0, -.175, -.05), (0, -1, 0), .028); K.add('pouch', 'brown', tube(fillet([(.10, .05, -.02), (.11, .06, .14), (.11, -.09, .15), (.11, -.10, .02)], .05), .02, 10)); K.add('pouch', 'brown', tube(fillet([(-.10, .05, -.02), (-.11, .06, .13), (-.11, -.09, .14), (-.11, -.10, .02)], .05), .02, 10))
    # --- oyoq ---
    for sd, s in SIDE.items():
        t, k, f = 'thigh' + sd, 'shin' + sd, 'foot' + sd; joint(t, 'pelvis', (s * HIP[0], HIP[1], HIP[2])); joint(k, t, (0, 0, -THIGH)); joint(f, k, (0, 0, -SHIN)); m = 'pewter' if sd == 'R' else 'steel'
        cut = lambda V, s=s: np.where(V[..., 2] > -.12, 1, 0) * (s * V[..., 0] * .55)
        K.add(t, m, lathe([(.085, -THIGH + .10), (.10, -THIGH + .13), (.275, -.12), (.285, -.06), (.285, -.04), (.25, -.04), (.235, -.12), (.05, -.8)], 72, .018, cut=cut)); K.add(t, 'steel', ball(.235, 40, sz=.9), T(0, 0, -.09)); K.add(t, 'bronze', cyl(.07, .26, 24), aim((0, 0, -.05), (-s, 0, .1)))
        for a in range(5): a = a * 1.2 + .5; rivet(K, t, (.235 * math.cos(a) * .8, .235 * math.sin(a) * .8, .03), (math.cos(a) * .7, math.sin(a) * .7, .7), .022)
        # strap and canister / tool roll
        z0 = -.52; rr = .195; a = np.linspace(0, 2 * pi, 60, endpoint=False); nn = np.stack([np.cos(a), np.sin(a), 0 * a], 1); tl = .09 * np.cos(a - 1.2); C = nn * (rr + .003 + tl * .17)[:, None] + np.stack([0 * a, 0 * a, z0 + tl], 1); K.add(t, 'brown', ribbon(C, nn + [0, 0, -.17], .10, .024, closed=True))
        i = 45; buckle(K, t, aim(C[i] + nn[i] * .035, nn[i] + [0, 0, -.17], (0, 0, 1)), .13, .13, .014); K.add(t, 'brown', rbox(.03, .13, .035, .012), aim(C[i + 5] + nn[i + 5] * .03, nn[i + 5] + [0, 0, -.17], (0, 0, 1)))
        K.add(t, 'brown', lathe([(0, -.27), (.075, -.27), (.08, -.25), (.08, .13), (.088, .14), (.088, .22), (.07, .25), (0, .26)], 36, .015), T(s * .30, .02, -.44) @ R('Y', s * 9)); K.add(t, 'copper', torus(.082, .012, 32, 8), T(s * .295, .02, -.55) @ R('Y', s * 9))
        if sd == 'L':
            for zz in (-.2, -.27, -.34): a = np.linspace(-2.6, -.5, 24); r_ = .272 + (zz + .12) * .21; K.add(t, 'copper', tube(np.stack([np.cos(a) * r_, np.sin(a) * r_, 0 * a + zz], 1), .014, 8))
        wheel(K, k, T(0, 0, 0), .29, .105, .13, 'copper' if sd == 'R' else 'bronze'); K.add(t, m, cyl(.062, .2, 24), T(0, 0, -THIGH - .03))
        K.add(k, 'pewter', lathe([(.0, -SHIN), (.05, -SHIN), (.058, -SHIN + .03), (.112, -.26), (.118, -.12), (.10, -.03), (.06, .0)], 48, .02)); K.add(k, 'copper', torus(.112, .016, 40, 10), T(0, 0, -.27))
        K.add(f, 'sock', ball(.135, 40, sz=.9), T(0, 0, -.02)); K.add(f, 'sock', lathe([(.14, -.35), (.17, -.12), (.13, -.06)], 40, .03))
        cuff = [(.40, -.36), (.425, -.375), (.44, -.35), (.36, -.13), (.285, .13), (.27, .145), (.255, .13), (.31, -.12), (.40, -.36)]; ctl = lambda V: V[..., 1] * .10 + .02 * np.sin(3 * np.arctan2(V[..., 1], V[..., 0]))
        K.add(f, 'suede', lathe(cuff[:-1], 90, .02, cut=ctl)); a = np.linspace(0, 2 * pi, 90, endpoint=False)
        for r_, z_ in ((.417, -.31), (.293, .10)): P = np.stack([r_ * np.cos(a), r_ * np.sin(a), z_ + r_ * np.sin(a) * .1 + .02 * np.sin(3 * a)], 1); [K.add(f, 'tan', tube(P[i:i + 2], .008, 6)) for i in range(0, 90, 3)]
    # --- qo'l ---
    for sd, s in SIDE.items():
        X = S(s, 1, 1); u, e, h = 'arm' + sd, 'fore' + sd, 'hand' + sd; joint(u, 'torso', (s * 1.13, 0, .60)); joint(e, u, (0, 0, -UP)); joint(h, e, T(0, 0, -FORE) @ S(1.16))
        K.add(u, 'steel', ball(.10, 32)); lid = lambda V: np.where(V[..., 2] > -.10, 1, 0) * V[..., 0] * -.35
        K.add(u, 'pewter' if sd == 'L' else 'steel', lathe([(0, -.44), (.10, -.44), (.145, -.42), (.205, -.07), (.215, -.06), (.215, -.03), (.19, -.015), (0, .02)], 56, .018, cut=lid), X); K.add(u, 'copper', torus(.210, .012, 56, 8), X @ T(0, 0, -.115)); rivet(K, u, (0, -.13, -.01), (0, -.2, 1), .03)
        K.add(u, 'steel', lathe([(.07, -UP), (.07, -.62), (.078, -.60), (.078, -.55), (.095, -.53), (.095, -.42)], 36, .012)); wheel(K, e, T(0, 0, 0), .27, .085, .16, 'brass', (.74, .56)); K.add(u, 'steel', cyl(.08, .16, 24), T(0, 0, -UP - .06))
        K.add(e, 'steel', lathe([(.09, -.70), (.10, -.55), (.085, -.45), (.08, -.2), (.09, -.05), (.05, .02)], 40, .03)); K.add(e, 'copper', torus(.092, .014, 36, 8), T(0, 0, -.30))
        sl = lambda V: V[..., 1] * .16 * np.clip((-V[..., 2] - .5) * 2, 0, 1)
        K.add(e, 'pewter', lathe([(.10, -.50), (.118, -.44), (.135, -.40), (.40, -1.05), (.408, -1.08), (.392, -1.085), (.37, -1.05), (.11, -.47)], 80, .014, sx=.92, cut=sl))
        # hand frame: palm towards the body, thumb forward
        sl2 = lambda V: V[..., 1] * -.13 * np.clip(-V[..., 2] * 1.6, 0, 1); K.add(h, 'sleeve', lathe([(.22, .10), (.27, .06), (.415, -.58), (.42, -.605), (.405, -.612), (.385, -.58), (.25, .04)], 88, .014, sx=.80, sy=1.02, cut=sl2), X); K.add(h, 'dark', lathe([(0, -.40), (.36, -.44)], 48, 0, sx=.80), X); K.add(h, 'steel', ball(.2, 32), T(0, 0, .02))
        for i, (y, L1, r1) in enumerate(((-.235, .40, .115), (.0, .45, .122), (.235, .41, .115))):
            f1, f2 = f'f{i}a{sd}', f'f{i}b{sd}'; joint(f1, h, (0, y * .92, -.44 - y * -.10)); joint(f2, f1, (0, 0, -L1)); K.add(f1, 'steel', lathe([(r1 * .8, -L1 - .02), (r1 * 1.0, -L1 + .02), (r1 * 1.03, -L1 + .06), (r1 * .93, -L1 + .085), (r1 * .90, -.16), (r1 * 1.0, -.13), (r1 * 1.0, -.07), (r1 * .8, .0), (0, .03)], 40, .018, sx=.95))
            K.add(f2, 'brass', lathe([(0, -.33), (.045, -.325), (.09, -.285), (.115, -.20), (.121, -.05), (.112, .015), (.07, .03), (0, .03)], 44, .03, 5, sx=1.0))
        a, b = 'ta' + sd, 'tb' + sd; TM = T(0, -.27, -.27) @ (R('X', -52) @ R('Z', 0)); J[a] = (h, TM); joint(b, a, (0, 0, -.36)); K.add(a, 'steel', lathe([(.08, -.37), (.108, -.35), (.108, -.31), (.095, -.29), (.098, -.12), (.112, -.10), (.112, -.03), (.09, .06)], 40, .016)); K.add(b, 'brass', lathe([(0, -.27), (.05, -.262), (.09, -.21), (.108, -.09), (.105, .0), (.07, .025), (0, .03)], 40, .03, 5))
    # --- bo'yin ---
    K.add('neck', 'steel', ball(.175, 40)); K.add('neck', 'pewter', lathe([(.13, .02), (.15, .06), (.128, .12), (.118, .5), (.14, .53), (.14, .7)], 48, .02)); K.add('neck', 'copper', torus(.135, .016, 48, 10), T(0, 0, .10))
    for s in (1, -1): K.add('neck', 'bronze', cyl(.055, .04, 24), aim((s * .155, -.02, .0), (s, 0, 0)))
    # --- bosh ---
    H = T(*HC); K.add('head', 'copper', lathe([(.13, -1.06), (.20, -1.05), (.23, -1.01), (.23, -.98)], 48, .015), H)
    def tooth(V, a0): a = a0 + V[:, 0]; b = .150 * ((a / .55) ** 2 - .4) + .055 * np.sqrt(np.clip(1 - (a / .6) ** 2, 0, 1)) - .012 + V[:, 1]; return fs(a, b, -.10 + V[:, 2])
    for i in range(8): a0 = (i - 3.5) * .112; g = rbox(.108, .21, .06, .022, 4, 4, f=lambda V: tooth(V, a0)); K.add('head', 'ivory', g, H)
    a = np.linspace(-1, 1, 24); K.add('head', 'tongue', ball(.20, 40, 1.15, 1.0, .5), H @ aim(fs(0., -.13, -.27), E0) @ R('X', 0))
    b = np.linspace(-.30, -1.15, 40); K.add('head', 'dark', tube(fs(0 * b, b, .0005), .0085, 8), H)
    for s in (1, -1):  # side seams with rivets
        for i in range(6): a_ = s * (1.0 + .02 * i); p = fs(np.array(a_), np.array(-.42 + i * .16), .0); rivet(K, 'head', p + HC, p, .02, 'steel')
    NZ = hs((0, -.92, -.27)); nd = np.array([0, -1, -.16]); P = H @ aim(NZ + (0, -.10, .0), nd); K.add('head', 'steel', cyl(.12, .24, 32), P @ T(0, 0, -.28)); K.add('head', 'brass', lathe([(.17, -.05), (.198, -.03), (.198, .02), (.185, .038), (.162, .038), (.155, .022), (.128, .022), (.120, .034), (.104, .034), (.098, .020), (.02, .018), (0, .018)][::1], 64, .008), P)
    t = np.linspace(.7, 5.2, 30); K.add('head', 'brass', tube(np.stack([.052 * np.cos(t), .052 * np.sin(t), 0 * t + .02], 1), np.interp(t, [.7, 2.9, 5.2], [.005, .017, .005]), 10), P)
    # goggles
    for sd, s in SIDE.items():
        G = H @ aim((s * .69, -1.13, .22), (s * .17, -1, .02)); cup = [(.60, -.95), (.60, -.60), (.575, -.52), (.585, -.44), (.55, -.37), (.555, -.30), (.52, -.24), (.50, -.17)]; K.add('head', 'rubber', lathe(cup, 96, .045, 5), G)
        K.add('head', 'ring', lathe([(.47, -.24), (.525, -.235), (.535, -.21), (.535, -.17), (.522, -.16), (.522, -.145), (.540, -.135), (.540, -.085), (.525, -.075), (.525, -.060), (.535, -.050), (.535, -.02), (.515, .010), (.500, .010), (.495, -.002), (.482, -.002), (.476, .012), (.452, .012), (.440, .0), (.436, -.05), (.436, -.40)], 112, .008, 3), G); K.add('head', 'copper', lathe([(.444, .004), (.436, .016), (.426, .012), (.424, -.03)], 96, .004), G)
        for a in (45, 135, 225, 315):
            q = G @ R('Z', a + (6 if a < 180 else -4) * s) @ T(.515, 0, 0); K.add('head', 'copper', rbox(.135, .165, .21, .018), q @ T(.0, 0, -.055)); K.add('head', 'band', rbox(.10, .13, .03, .012), q @ T(-.005, 0, .052)); K.add('head', 'steel', tube([(.055, -.105, .0), (.055, .105, .0)], .026, 14), q)
            for i in (-1, 0, 1): K.add('head', 'dark', lathe([(0, .004), (.011, .004)], 10, 0), q @ T(-.005, i * .036, .066))
        for a in (0, 78, 100, 180, 255, 285):
            for i in (-1, 0, 1): K.add('head', 'dark', rbox(.055, .007, .012, .003, 1, 1), G @ R('Z', a + i * 3.2) @ T(.500, 0, .008))
        K.add('head', 'glass', lathe([(.428, -.010), (.33, .022), (.20, .043), (.08, .052), (0, .053)], 72, 0), G); an = np.linspace(-1.45, 1.45, 50); K.add('head', 'socket', lathe(np.stack([.412 * np.cos(an * .5 + .0) * 1, .412 * np.sin(an * .5)], 1) * [1, 1], 48, 0), G @ T(0, 0, -.52)); K.add('head', 'socket', lathe([(.0, -.10), (.43, -.10)], 48, 0), G @ T(0, 0, -.46))
        EM = T(0, 0, -.50); JG = G @ EM; ph = np.linspace(math.asin(.365 / .42), 0, 28); joint('eye' + sd, 'head', JG); J['eye' + sd] = ('head', JG); K.add('eye' + sd, 'eye', lathe(np.stack([.42 * np.sin(ph), .42 * np.cos(ph)], 1), 72, 0)); K.add('eye' + sd, 'socket', ball(.405, 48)); K.add('eye' + sd, 'bronze', torus(.368, .012, 72, 8), T(0, 0, .42 * math.cos(ph[0]) + .004))
        for nm, sg in (('lu', 1), ('ld', -1)):
            J[nm + sd] = ('head', JG); ph = np.linspace(0, 2.3, 34); te = np.linspace(-pi / 2 + .01, pi / 2 - .01, 40); Rr = .436
            V = np.stack([np.stack([Rr * np.sin(te), Rr * np.cos(te) * math.sin(p_) * sg, Rr * np.cos(te) * math.cos(p_)], 1) for p_ in ph]); FF = grid(34, 40); FF = FF if sg < 0 else [q[::-1] for q in FF]; K.add(nm + sd, 'lid', (V.reshape(-1, 3), FF)); K.add(nm + sd, 'copper', tube(np.stack([Rr * np.sin(te), 0 * te, Rr * np.cos(te)], 1), .013, 8))
    # bridge ladder and nose ribs
    y0 = -1.12; K.add('head', 'ring', tube(fillet([(-.27, y0 + .06, .50), (-.17, y0 - .02, .585), (.17, y0 - .02, .585), (.27, y0 + .06, .50)], .06), .030, 14), H); K.add('head', 'ring', tube(fillet([(-.24, y0 + .02, .33), (-.14, y0 - .02, .43), (.14, y0 - .02, .43), (.24, y0 + .02, .33)], .06), .022, 12), H); K.add('head', 'ring', tube([(-.21, y0, .285), (.21, y0, .285)], .022, 12), H); K.add('head', 'steel', rbox(.34, .12, .20, .03), H @ T(0, y0 + .10, .36))
    for x in np.linspace(-.12, .12, 6): K.add('head', 'ring', tube([(x, y0 - .01, .425), (x * 1.15, y0, .29)], .0095, 8), H)
    for x in (-.05, .05): K.add('head', 'ring', tube([(x, y0 + .03, .30), (x, y0 + .02, .05), (x * 1.1, y0 + .05, -.15)], .026, 12), H)
    K.add('head', 'steel', rbox(.24, .5, .62, .06), H @ T(0, -.80, .08))
    # ears and head strap
    for s in (1, -1):
        X = H @ S(s, 1, 1); a = np.linspace(0, 1, 40); bd = np.stack([np.interp(a, [0, .5, 1], [1.02, 1.06, .85]), np.interp(a, [0, 1], [-.75, .75]), .20 + 0 * a], 1); bd = hs(bd) * 1.0; K.add('head', 'brown', ribbon(bd, bd, .17, .035), X)
        for i, yy in enumerate((-.42, -.30, -.18, -.06)): p = hs((1.0, yy, .20)); K.add('head', 'band' if i % 2 else 'copper', rbox(.10, .23 - .02 * i, .075, .02), X @ aim(p * 1.035, p, (0, 0, 1)))
        E = X @ aim((1.02, -.02, -.10), (1, -.05, -.10)) @ R('Z', 0); K.add('head', 'brass', lathe([(.13, .02), (.12, .12), (.15, .20), (.20, .235), (.265, .22), (.30, .15), (.315, .03), (.30, -.10), (.0, -.12)][::-1], 72, .04, 5, sx=.80, sy=1.18, cut=lambda V: V[..., 1] * -.22), E); K.add('head', 'dark', lathe([(0, .03), (.2, .03)], 32, 0, sx=.7), E)
        K.add('head', 'brass', lathe([(.062, .0), (.055, .16), (.036, .20), (.034, .44), (.04, .45), (.074, .50), (.074, .55), (.045, .60), (0, .61)], 32, .02, 4), E @ R('X', 14))
    # --- beret ---
    na, nr = 168, 80; a = np.linspace(0, 2 * pi, na, endpoint=False); pr = fillet([(.86, .05), (1.02, .01), (1.23, .02), (1.32, .20), (1.21, .44), (.88, .60), (.45, .665), (0, .67)], .22, 7); st = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pr, axis=0), axis=1))]; q = np.linspace(0, st[-1], nr); pr = np.stack([np.interp(q, st, pr[:, 0]), np.interp(q, st, pr[:, 1])], 1)
    V = np.stack([np.outer(np.cos(a), pr[:, 0]), np.outer(np.sin(a), pr[:, 0]) * .97, np.tile(pr[:, 1], (na, 1))], -1); aa = a[:, None]; rr = pr[:, 0][None] / 1.3; V[..., 2] += .035 * np.sin(2 * aa + .6) * rr ** 2 + .022 * np.sin(5 * aa + 1.2) * rr ** 3 + V[..., 0] * -.05 + .012 * np.sin(9 * aa) * rr ** 6; V[..., :2] *= (1 + .018 * np.sin(4 * aa + .4) * rr ** 3)[..., None]
    tilt = R('X', -11); K.add('beret', 'beret', (V.reshape(-1, 3), grid(na, nr, True)), tilt); K.add('beret', 'band', lathe([(.85, .16), (.98, .06), (1.045, -.035), (1.055, -.05), (1.03, -.06), (.93, .0), (.85, .1)], 128, .012, sy=1.03), tilt); K.add('beret', 'dark', lathe([(0, .14), (.95, .09)], 64, 0), tilt); K.add('beret', 'copper', cyl(.045, .05, 20), T(-.06, -.10, .60))
    w1 = fillet([(0, 0, -.08), (.02, 0, 0), (-.05, 0, .07), (.16, 0, .37)], .035, 5); w2 = fillet([(0, 0, 0), (.16, 0, -.07), (.215, 0, -.05), (.235, 0, .28), (.17, .0, .37), (.08, 0, .34), (.04, 0, .26), (-.03, 0, .40)], .04, 5); w2 = np.concatenate([[w2[0]], w2[1:]]); K.add('ant1', 'brass', tube(w1, .019, 12)); K.add('ant2', 'brass', tube(w2, .019, 12)); K.add('ant2', 'brass', ball(.045, 24), T(-.03, 0, .42)); K.add('ant2', 'brass', ball(.026, 16))
    # --- ryukzak ---
    puff = lambda V: V * (1 + .10 * (1 - (V[:, 2:3] / .7) ** 2)) if len(V) else V
    K.add('bag', 'red', rbox(1.20, .56, 1.20, .16, 6, 10, puff), T(0, .06, -.05)); K.add('bag', 'red', rbox(1.30, .66, .42, .13, 5, 6), T(0, .08, .44)); K.add('bag', 'red', rbox(.72, .26, .56, .10, 5, 5, puff), T(0, .44, -.26)); K.add('bag', 'band', rbox(.76, .10, .24, .045), T(0, .56, -.05))
    for s in (1, -1):
        K.add('bag', 'red', rbox(.30, .48, .56, .11, 5, 5, puff), T(s * .74, .06, -.30)); K.add('bag', 'band', rbox(.32, .50, .22, .08, 4), T(s * .755, .06, -.10)); K.add('bag', 'tan', rbox(.03, .10, .30, .012), T(s * .925, .06, -.16)); rivet(K, 'bag', (s * .94, .06, -.24), (s, 0, 0), .03)
        P = fillet([(s * .36, -.30, .10), (s * .36, -.28, .68), (s * .36, .44, .68), (s * .36, .49, -.70), (s * .36, -.22, -.70), (s * .36, -.27, .0)], .10, 6); c = P.mean(0); K.add('bag', 'tan', ribbon(P, P - c, .10, .026)); buckle(K, 'bag', aim((s * .36, .53, .18), (0, 1, 0)), .15, .14, .016)
        K.add('bag', 'tan', ribbon(fillet([(s * .5, -.3, .5), (s * .58, -.62, .42), (s * .62, -.80, .1), (s * .6, -.45, -.5), (s * .5, -.25, -.55)], .15, 8), np.array([[s * .5, -1, .3]] * len(fillet([(s * .5, -.3, .5), (s * .58, -.62, .42), (s * .62, -.80, .1), (s * .6, -.45, -.5), (s * .5, -.25, -.55)], .15, 8))), .11, .028)) if False else None
    K.add('bag', 'roll', coil(3.6, .045, .27, .062, 1.75), T(.05, .16, .90)); 
    for s in (1, -1): a = np.linspace(0, 2 * pi, 48, endpoint=False); nn = np.stack([0 * a, np.cos(a), np.sin(a)], 1); K.add('bag', 'tan', ribbon(nn * .302 + [s * .42 + .05, .16, .90], nn, .09, .024, closed=True)); buckle(K, 'bag', aim((s * .42 + .05, -.14 + .0, .98), (0, -1, .2)), .13, .13, .014)
    # ---------- obyektlar ----------
    col = bpy.data.collections.new('Sayyoh_robot'); bpy.context.scene.collection.children.link(col); O = {}; rest = {}
    for n, (par, m) in J.items():
        e = bpy.data.objects.new('J_' + n, None); e.empty_display_size = .1; col.objects.link(e); e.rotation_mode = 'QUATERNION'; e.parent = O[par] if par else None; from mathutils import Matrix as MM; e.matrix_local = MM(m.tolist()); O[n] = e; rest[n] = m
    for n, it in K.p.items(): obj('R_' + n, to_mesh('R_' + n, it, M), O[n], col)
    fo = obj('R_yuz', face_mesh(M), O['head'], col); fo.shape_key_add(name='Basis')
    for k, p in MOUTH.items():
        if k == 'rest': continue
        sk = fo.shape_key_add(name=k); sk.value = 0.; sk.data.foreach_set('co', (face(p)[0].reshape(-1, 3) + HC).ravel())
    boots(M, O, col); fuzz(col, O, M); return dict(J=O, rest=rest, par={n: p for n, (p, _) in J.items()}, face=fo, coll=col, mats=M)
def sm(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def boot_sdf(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    def el(c, r): q = np.stack([(x - c[0]) / r[0], (y - c[1]) / r[1], (z - c[2]) / r[2]], -1); k0 = np.linalg.norm(q, axis=-1); k1 = np.linalg.norm(q / np.array(r), axis=-1); return k0 * (k0 - 1) / (k1 + 1e-9)
    toe = el((0, -1.02, .28), (.43, .50, .36)); mid = el((0, -.42, .17), (.31, .72, .26)); heel = el((0, .10, .20), (.34, .38, .32)); t = np.clip((z - .15) / .5, 0, 1); shaft = np.maximum(np.hypot(x, y - .02) - (.33 - .06 * t), z - .72)
    d = sm(sm(toe, mid, .14), sm(heel, shaft, .10), .16); fl = .012 - z; return -sm(-d, -fl, .05)
def boots(M, O, col):
    from skimage.measure import marching_cubes
    h = .03; lo = np.array([-.55, -1.65, -.06]); n = (np.array([1.1, 2.25, .92]) / h).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + h * np.arange(n[i]) for i in range(3)], indexing='ij'), -1); V, F, _, _ = marching_cubes(boot_sdf(g), 0, spacing=(h,) * 3); V = V + lo
    for _ in range(4):
        d = boot_sdf(V); e = 1e-3; G = np.stack([boot_sdf(V + np.eye(3)[i] * e) - boot_sdf(V - np.eye(3)[i] * e) for i in range(3)], -1) / (2 * e); V = V - (d / ((G ** 2).sum(-1) + 1e-9))[:, None] * G
    V = V + [0, 0, -ANK]; F = [tuple(map(int, f[::-1])) for f in F]; c = np.mean([np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]).dot(V[f[0]] - V.mean(0)) for f in F[::50]]); F = F if c > 0 else [f[::-1] for f in F]
    s = mats.N('Boot'); s = None
    for sd in 'LR':
        items = [('suede', V, F)]; Z = lambda y, x: None
        # welt: dark leather sole line hugging the outline
        a = np.linspace(0, 2 * pi, 160, endpoint=False); P = []
        for t in a:
            dr = np.array([math.cos(t), math.sin(t) * 1.0, 0]); q = np.array([0, -.5, .075]); lo_, hi = 0, 1.6
            for _ in range(22): md = (lo_ + hi) / 2; lo_, hi = (md, hi) if boot_sdf((q + dr * md)[None])[0] < 0 else (lo_, md)
            P.append(q + dr * lo_ + [0, 0, -ANK])
        P = np.array(P); c = P.mean(0); items.append(('brown', *ribbon(P, P - c, .10, .03, closed=True))); up = np.array([0, 0, .068]); items += [('tan', *tube(P[i:i + 2] + (P[i:i + 2] - c) * .012 + up, .009, 6)) for i in range(0, 159, 3)]
        me = to_mesh('R_boot' + sd, items, M, 1e-6); ob = obj('R_boot' + sd, me, O['foot' + sd], col); ob.shape_key_add(name='Basis'); C = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', C); C = C.reshape(-1, 3); th = math.radians(38); yb, zb = -.62, -ANK + .02; w = np.clip((yb + .18 - C[:, 1]) / .36, 0, 1); w = w * w * (3 - 2 * w); an = w * th; y, z = C[:, 1] - yb, C[:, 2] - zb; D = C.copy(); D[:, 1] = yb + y * np.cos(an) + z * np.sin(an) * .8; D[:, 2] = zb - y * np.sin(an) + z * np.cos(an); sk = ob.shape_key_add(name='bend'); sk.value = 0.; sk.data.foreach_set('co', D.ravel())
def fuzz(col, O, M, n=30000):
    """short wool on the beret: real hair strands"""
    ob = bpy.data.objects['R_beret']; me = ob.data; me.calc_loop_triangles(); T3 = np.array([t.vertices for t in me.loop_triangles]); mi = np.array([t.material_index for t in me.loop_triangles]); w = [i for i, m in enumerate(me.materials) if m.name == 'Beret_jun'][0]; T3 = T3[mi == w]; C = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', C); C = C.reshape(-1, 3); a, b, c = C[T3[:, 0]], C[T3[:, 1]], C[T3[:, 2]]; N_ = np.cross(b - a, c - a); ar = np.linalg.norm(N_, axis=1); g = np.random.default_rng(1); i = g.choice(len(T3), n, p=ar / ar.sum()); u, v = g.random((2, n)); f = u + v > 1; u[f], v[f] = 1 - u[f], 1 - v[f]; p = a[i] + (b[i] - a[i]) * u[:, None] + (c[i] - a[i]) * v[:, None]; nn = N_[i] / ar[i][:, None]; d = nn + g.normal(0, .55, (n, 3)); L = g.uniform(.007, .021, n)[:, None]; bd = g.normal(0, .5, (n, 3)); P = np.stack([p - nn * .004, p + d * L * .5, p + d * L + bd * L * .5], 1)
    cu = bpy.data.hair_curves.new('Beret_tuk'); cu.add_curves([3] * n); cu.attributes['position'].data.foreach_set('vector', P.astype(np.float32).ravel()); r = cu.attributes.get('radius') or cu.attributes.new('radius', 'FLOAT', 'POINT'); r.data.foreach_set('value', np.tile([.0017, .0014, .0005], n).astype(np.float32)); cu.materials.append(mats.cloth('Tuk', (.16, .22, .11), (.26, .34, .19), 1, 1, 0, 0)); o = bpy.data.objects.new('R_beret_tuk', cu); col.objects.link(o); o.parent = O['beret']
