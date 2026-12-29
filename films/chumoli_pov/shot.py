"""Film: chumoli ko'zi bilan, 20 s, bitta uzluksiz kadr. Har narsa faqat vaqt t ga bog'liq.
python3 shot.py <papka> <w> <spp> t1 t2 ...   (storibord)      python3 shot.py <papka> <w> <spp> --frames a b [step]"""
import os, sys, time, numpy as np, bpy, world as W
from world import A, path, frame, surf, at, norm, TRS, inst, tube, smooth_curve, mdata
import ant, preview as pv, coat
from scipy.interpolate import PchipInterpolator
from mathutils import Matrix
FPS, DUR = 30, 20.0
# vaqt -> yo'ldagi o'rin (tezlik o'zgaradi, lekin hech qachon orqaga yurmaydi)
_K = A((0, 0), (.7, .15), (1.4, 1.0), (2.0, 3.6), (3.2, 8.6), (4.5, 13.0), (5.4, 19.5), (6.3, 26.0), (7.6, 30.0), (8.5, 36.0), (9.4, 42.0), (11.0, 47.8), (12.0, 52.5), (13.5, 58.0), (15.0, 65.0), (16.0, 69.3), (16.8, 73.0), (17.6, 77.3), (18.6, 79.6), (20, 80.6))
S = PchipInterpolator(_K[:, 0], _K[:, 1])
def key(t, pts): p = A(*pts); return float(PchipInterpolator(p[:, 0], p[:, 1])(np.clip(t, p[0, 0], p[-1, 0])))
# devorga va shiftga chiqish (daraja): askarlar ustidan aylanib o'tamiz
def roll(t): return key(t, ((0, 0), (12.1, 0), (12.7, 62), (13.35, 178), (13.9, 180), (14.6, 62), (15.1, 0), (20, 0)))
def look_side(t): return key(t, ((0, 0), (1.2, 0), (3.4, -.10), (4.3, -.42), (5.0, -.10), (6.2, .05), (7.0, .55), (7.9, .85), (8.7, .12), (9.8, -.35), (10.7, -.28), (11.3, 0), (20, 0)))
def look_up(t): return key(t, ((0, -.25), (.8, .05), (2.0, -.04), (6.6, .0), (7.8, .16), (8.8, -.04), (16.3, .0), (17.6, .0), (18.4, .10), (19.2, .50), (20, .80)))
def camera(t):
    s = float(S(t)); T, R, U = frame(s); wH = W.WH(s)[1]; phi = np.radians(roll(t))
    step = s / .55 * 2 * np.pi; speed = min(1., float(S(t + .05) - S(t - .05)) * 10 / 3.)
    bob = (.035 * np.sin(step) * speed, .022 * np.sin(step / 2) * speed)
    if phi:                                                            # devor bo'ylab: sirtdan .62 balandlikda
        th = -np.pi / 2 + phi; P, N = surf(s, th); P = P + N * .40 * min(1, abs(np.sin(phi / 2)) * 2); up = N; base = P
        T2, N2 = surf(s + 2.6, th); ahead = T2 + N2 * .40 * min(1, abs(np.sin(phi / 2)) * 2)
        p = base + up * (.66 + bob[0]); w_ = min(1, abs(np.sin(phi / 2)) * 1.3); q = (ahead + N2 * .46) * (1 - w_) + (path(s + 3.4) + U * .55) * w_
    else:
        up = U; p = path(s) + U * (.68 + bob[0]) + R * bob[1]; q = path(s + 2.6) + U * (.52 + 2.6 * look_up(t)) + R * look_side(t) * 3.2
    f = norm(q - p); r = norm(np.cross(f, up)); u = np.cross(r, f)
    return p, f, r, u, step, speed
def set_camera(cam, t):
    p, f, r, u, step, sp = camera(t); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = r, u, -f, p
    roll_ = .02 * np.sin(step / 2) * sp; c, s_ = np.cos(roll_), np.sin(roll_); M[:3, 0], M[:3, 1] = r * c + u * s_, u * c - r * s_
    cam.matrix_world = Matrix(M)
    cam.data.dof.focus_distance = key(t, ((0, 2.2), (3.5, 3.2), (7.4, 5.0), (9.0, 3.6), (12, 3.0), (16.5, 3.2), (18.5, 5.5), (20, 9)))

# ---------------------------------------------------------------- chumolilar (nusxalar)
_body = ant.body
def soldier_body():
    s = _body(); E = lambda *a, **k: s.ell(*a, mir=False, **k)
    E((.66, 0, .39), (.235, .265, .175), ((1, 0, -.3), (0, 0, 1)), k=.035)
    s.tube([(.80, .11, .32), (.99, .19, .28), (1.13, .11, .27), (1.16, .015, .27)], [.062, .050, .030, .006], [.040, .032, .022, .006], k=.02, mir=True)
    return s
def queen_body():
    s = _body(); E = lambda *a, **k: s.ell(*a, mir=False, **k)
    E((-.86, 0, .48), (.62, .34, .31), ((1, 0, .10), (0, 0, 1)), k=.05); E((.02, 0, .43), (.19, .14, .15), k=.04)
    for x in (-.55, -.78, -1.02, -1.24):
        a = np.linspace(0, 2 * np.pi, 28); k_ = np.sqrt(max(.05, 1 - ((x + .86) / .62) ** 2)); s.tube(np.c_[np.full(28, x), .34 * k_ * np.cos(a), .48 + .10 * (x + .86) + .31 * k_ * np.sin(a)], .006, op=2, amp=-.022, k=.022, lat=(1, 0, 0))
    return s
class Kind:
    def __init__(s, body, phases, tint=None, gl=1.):
        s.P = []
        for k in range(phases):
            old = set(bpy.data.objects); ant.body = body
            if body is queen_body: lo_hi = True
            ant.build_(np.eye(4), 2 * np.pi * k / phases, False, 1.); new = [o for o in bpy.data.objects if o not in old]; s.P.append([o.data for o in new])
            for o in new:
                if tint and o.name.startswith('ant'):
                    m = o.data.materials[0]; nt = m.node_tree; mx = [n for n in nt.nodes if n.type == 'MIX'][0]; mx.inputs[6].default_value = (*tint[0], 1); mx.inputs[7].default_value = (*tint[1], 1)
                bpy.data.objects.remove(o)
        ant.body = _body
    def add(s, M, phase=0):
        return [inst(me, M) for me in s.P[phase % len(s.P)]]

# ---------------------------------------------------------------- ko'z oldimizdagi mo'ylov va panjalar
class Hero:
    def __init__(s):
        g_ = __import__('nodes').G('herochitin'); o = g_.attr('rest', 'Vector'); n = g_.noise(o, 14, 5); f = g_.noise(o, 80, 3)
        g_.bsdf(Base_Color=g_.mix(n, (.030, .008, .003), (.17, .050, .016)), Roughness=g_.math('ADD', .22, g_.math('MULTIPLY', f, .2)), Coat_Weight=.6, Coat_Roughness=.12, Subsurface_Weight=.15, Subsurface_Scale=.05, Normal=g_.bump(f, .5, .006)); s.mat = g_.m
        s.hm = coat.hair_mat('herohair', .35, .4); s.obj = []
    def part(s, pts, rad, segs, hairs, seed):
        """bo'g'imli a'zo: pts egri chizig'i, rad yo'g'onligi, segs bo'g'im soni"""
        n = 150; c = smooth_curve(pts, n); u = np.linspace(0, 1, n); R = np.interp(u, np.linspace(0, 1, len(rad)), rad)
        if segs: R = R * (.80 + .28 * np.abs(np.sin(np.pi * u * segs)) ** .5)
        v, f = tube(c, R, 16); o = pv.mesh('hero', v, f, s.mat); pv.attr(o, 'rest', tube(np.c_[u * 3, 0 * u, 0 * u + seed], R, 16)[0]); s.obj.append(o)
        r = np.random.default_rng(seed); i = r.integers(0, n, hairs); d = norm(r.normal(0, 1, (hairs, 3))); T = norm(np.gradient(c, axis=0))[i]; d = norm(d - T * (d * T).sum(1, keepdims=True) + T * .7); ln = r.uniform(.018, .055, hairs); q = np.linspace(0, 1, 4)
        P = (c[i] + d * R[i, None] * .9)[:, None] + d[:, None] * (ln[:, None] * q)[..., None]; h = coat.curves('herohairs', hairs, 4, s.hm); coat.cset(h, 'position', P.reshape(-1, 3)); coat.cset(h, 'radius', np.tile(.0017 * (1.1 - q), hairs)); coat.cset(h, 'col', np.tile([.45, .24, .09], (hairs, 1)), 'CURVE'); s.obj.append(h)
    def update(s, t):
        for o in s.obj:
            d = o.data; bpy.data.objects.remove(o); (bpy.data.meshes if isinstance(d, bpy.types.Mesh) else bpy.data.hair_curves).remove(d)
        s.obj = []; p, f, r, u, step, sp = camera(t); L = lambda x, y, z: p + r * x + u * y + f * z
        for g in (1, -1):
            a = np.sin(t * 7.3 + g) * .5 + np.sin(t * 3.1 + 2 * g); b = np.sin(t * 9.7 + 3 * g)
            # mo'ylov: pastdan chiqib, tirsakda keskin bukiladi va oldinni paypaslaydi (ikkalasi har xil)
            base = L(.07 * g, -.90, .62); elbow = L((.40 + .03 * a) * g, -.46 + .05 * b, 1.00)
            s.part([base, L(.24 * g, -.66, .80), elbow], [.046, .032, .044], 0, 700, 3 + g)
            s.part([elbow, L((.47 + .05 * a) * g, -.33 + .07 * a, 1.20), L((.58 + .11 * b) * g, -.17 + .11 * b, 1.50), L((.66 + .15 * b) * g, .04 + .15 * a, 1.84), L((.64 + .18 * a) * g, .24 + .16 * b, 2.20)], [.030, .019, .024, .027, .014], 10, 900, 7 + g)
            # old panja: kadr pastida yerga bosadi
            ph = step / 2 + (0 if g > 0 else np.pi); sw = np.cos(ph) * .26 * sp; li = max(0, np.sin(ph)) * .20 * sp
            hip = L(.20 * g, -1.00, .30); knee = L((.70 + .05 * sw) * g, -.66 + li * .7, .78 + sw * .5); ankle = L(.50 * g, -.80 + li, 1.22 + sw); tip = L(.38 * g, -.76 + li, 1.50 + sw)
            s.part([hip, (hip + knee) / 2 + u * .06, knee], [.050, .058, .030], 0, 700, 11 + g); s.part([knee, (knee + ankle) / 2 + r * .03 * g + u * .03, ankle], [.028, .030, .019], 0, 600, 15 + g); s.part([ankle, (ankle + tip) / 2 + u * .03, tip], [.020, .015, .011], 4.5, 400, 19 + g)
            for k in (1, -1): s.part([tip, tip + f * .045 + r * .035 * k + u * .01, tip + f * .065 + r * .045 * k - u * .05], [.008, .006, .0015], 0, 12, 23 + g + k)
            # jag' uchlari
            op = .03 * max(0, np.sin(t * 5.0))
            s.part([L(.24 * g, -.86, .52), L((.17 + op) * g, -.70, .70), L((.045 + op) * g, -.66, .76)], [.055, .034, .006], 0, 150, 31 + g)

# ---------------------------------------------------------------- hamma narsa
class Film:
    def __init__(s):
        t0 = time.time(); pv.reset(); W.world(); W.nest(); print('nest', time.time() - t0, flush=True); larva = W.brood(); W.store(); old = set(bpy.data.objects); W.outside(); s.out_objs = [o for o in bpy.data.objects if o not in old]; s.lights = W.lights()
        print('props', time.time() - t0, flush=True)
        s.worker = Kind(_body, 6); s.soldier = Kind(soldier_body, 6, ((.040, .006, .002), (.24, .045, .012))); s.queen = Kind(queen_body, 1, ((.060, .016, .004), (.30, .11, .025)))
        print('ants', time.time() - t0, flush=True)
        s.shoe = W.shoe(); s.shoe0 = [np.array(o.matrix_world) for o in s.shoe]
        s.fill = W.light('POINT', (0, 0, 0), 9, (1, .80, .62), .5); s.hero = Hero(); cam = pv.cam((0, 0, 1), (1, 0, 1), 16.5, .75); s.cam = cam; s.dyn = []
    def crowd(s, t):
        for o in s.dyn: bpy.data.objects.remove(o)
        s.dyn = []; r = np.random.default_rng(77)
        def ground(sv, side, th=None):
            T, R, U = frame(sv); return path(sv) + R * side, T, R, U
        def walk(kind, sv, side, dirn, sc, v, o=0., yaw=0., h=0.):
            sv = sv + dirn * v * t; p, T, R, U = ground(sv, side); fw = T * dirn * np.cos(yaw) + R * np.sin(yaw); s.dyn.extend(kind.add(TRS(p + U * h, fw, U, sc), int((v * t / sc / .52 + o) * len(kind.P))))
        def stand(kind, sv, side, fw, sc, ph=0, h=0.):
            p, T, R, U = ground(sv, side); f = T * fw[0] + R * fw[1]; bob = .02 * np.sin(t * 2.3 + sv); s.dyn.extend(kind.add(TRS(p + U * (h + bob), f, U, sc), ph))
        # birinchi xonada ukxlab yotgan sheriklar
        stand(s.worker, 3.0, -1.35, (.5, .9), .9, 1); stand(s.worker, 6.2, 1.25, (-1, -.4), .85, 4)
        walk(s.worker, 6.0, -.65, 1, .8, 1.6, .2)
        # bolaxona enagalari
        for i, (sv, side, fw) in enumerate(((11.2, -1.5, (.3, -1)), (13.2, -2.2, (-.6, -1)), (14.6, -1.2, (-.2, -1)), (12.8, 2.0, (.2, 1)), (15.8, 2.1, (-.8, .7)), (17.4, -1.6, (-1, .4)))): stand(s.worker, sv, side, fw, .85, i)
        walk(s.worker, 19.0, .85, -1, .85, .9, .3); walk(s.worker, 21.5, -.8, -1, .8, 1.0, .6)
        # MALIKA va uning xizmatchilari
        stand(s.queen, 33.2, 3.1, (.62, -.78), 3.0, 0, .05)
        for i, (sv, side, fw) in enumerate(((29.6, 3.9, (.9, .4)), (31.0, .95, (.5, .8)), (35.4, 1.3, (-.3, 1)), (34.8, 2.0, (-.9, .5)), (31.5, 4.9, (.2, -1)), (35.6, 4.0, (-1, -.2)), (28.6, 4.2, (1, -.1)), (33.8, -3.6, (.3, .9)), (30.0, -3.0, (.5, .7)))): stand(s.worker, sv, side, fw, .78, i)
        for i in range(12): walk(s.worker, 27 + 1.35 * i + r.uniform(0, .5), -3.4 - r.uniform(0, 1.6), 1 if i % 2 else -1, .72, 1.1, r.random())
        # ombordagi ishchilar
        for i, (sv, side, fw) in enumerate(((45.6, -1.25, (.1, -1)), (47.2, -1.45, (-.3, -1)), (48.4, -.95, (.8, -.6)), (46.6, 1.9, (.2, 1)))): stand(s.worker, sv, side, fw, .8, i + 2)
        walk(s.worker, 43.0, 1.1, 1, .8, 1.3)
        # ASKARLAR safi ro'paradan
        for i in range(9):
            sv = 62.0 + 2.05 * i; walk(s.soldier, sv, .78 + r.normal(0, .08), -1, 1.0, .75, i * .17); walk(s.soldier, sv + 1.0, -.80 + r.normal(0, .08), -1, .97, .75, i * .31)
        # eshikdagi qo'riqchilar
        p, T, R, U = ground(71.0, 0)
        for g, ph in ((1, 1), (-1, 4)):
            p, T, R, U = ground(71.1, 1.02 * g); s.dyn.extend(s.soldier.add(TRS(p + U * .02, -T * .75 - R * .62 * g, U, .95), ph))
    def shoe_at(s, t):
        k = key(t, ((0, 0), (18.3, 0), (19.0, .42), (19.6, .80), (20, .97))); T, R, U = frame(W.END)
        end = path(S(20.0)); base = end + T * 3.0; h = 34 * (1 - k) + 3.6
        M = TRS(base + A(0, 0, h) - R * (1 - k) * 2, -T * .5 + R * .86, A(-T[0] * .16, -T[1] * .16, 1), 1.0); vis = t > 18.2
        for o, M0 in zip(s.shoe, s.shoe0): o.matrix_world = Matrix(M @ M0); o.hide_render = not vis
    def frame_(s, t):
        set_camera(s.cam, t)
        hide = float(S(t)) < 63
        for o in s.out_objs: o.hide_render = hide; o.hide_viewport = hide
        cp, cf, cr, cu, _, _ = camera(t); s.fill.location = (cp + cu * .45 + cr * .5 - cf * .2).tolist(); s.fill.data.energy = key(t, ((0, 8), (2, 16), (15.5, 16), (17, 14), (20, 22))); s.hero.update(t); s.crowd(t); s.shoe_at(t)
        sc = bpy.context.scene; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
        sc.view_settings.exposure = key(t, ((0, .45), (2, .2), (15.5, .2), (16.8, .1), (17.6, .25), (20, .15)))
        out = bpy.data.lights
    def render(s, t, out, w, spp):
        t0 = time.time(); s.frame_(t); bpy.context.scene.render.use_persistent_data = True; pv.render(out, w, w * 16 // 9, spp, 4); print('F', out, round(time.time() - t0, 1), flush=True)

if __name__ == '__main__':
    out, w, spp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); os.makedirs(out, exist_ok=True); F = Film()
    if sys.argv[4] == '--frames':
        a, b = int(sys.argv[5]), int(sys.argv[6]); st = int(sys.argv[7]) if len(sys.argv) > 7 else 1
        for i in range(a, b + 1, st): F.render(i / FPS, f'{out}/f{i:04d}.png', w, spp)
    else:
        for x in sys.argv[4:]: F.render(float(x), f'{out}/t{int(float(x) * 1000):05d}.jpg', w, spp)
