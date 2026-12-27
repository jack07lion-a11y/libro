"""Film "Meowtin?": 10 s, poses on twos (12 a second), no motion blur. python3 film.py <shot> <outdir> <w> <h> <spp> [frames...]"""
import sys, time, json; from kit import *
from mathutils import Quaternion, Euler
import park, jason, meowtin
from scipy.interpolate import PchipInterpolator
SHOTS = {'A': (0, 64), 'B': (64, 112), 'C': (112, 152), 'D': (152, 240)}; FPS = 24
def tr(*k):
    """track: (t, value) pairs with soft holds"""
    t, v = zip(*k); f = PchipInterpolator(t, np.array(v, float)); return lambda x: f(np.clip(x, t[0], t[-1]))
def spring(f, k=70., c=9., dt=1 / 96, T=11):
    n = int(T / dt); y = np.array(f(0.), float); vel = y * 0; out = np.zeros((n, *np.shape(y)))
    for i in range(n): out[i] = y; vel = vel + (k * (np.array(f(i * dt)) - y) - c * vel) * dt; y = y + vel * dt
    return lambda t: out[int(np.clip(t / dt, 0, n - 1))]
class Actor:
    def __init__(s, O, name):
        s.O = O; s.arm = O['arm']; s.kb = O['face'].data.shape_keys.key_blocks; s.root = link(bpy.data.objects.new(name + '_root', None)); s.arm.parent = s.root; s.tg = {}; s.rest = {b.name: b.matrix_local.to_quaternion() for b in s.arm.data.bones}
        for sd in ('.L', '.R'):
            e = link(bpy.data.objects.new(f'{name}_hand{sd}', None)); p = link(bpy.data.objects.new(f'{name}_elbow{sd}', None)); c = s.arm.pose.bones['forearm' + sd].constraints.new('IK'); c.target = e; c.pole_target = p; c.chain_count = 2; c.influence = 0; c.name = 'ArmIK'; s.tg[sd] = (e, p, c); c.pole_angle = 0
    def rot(s, b, x=0, y=0, z=0):                                       # degrees about the character's own axes: x nod, y tilt, z turn
        q = Euler(np.radians([x, y, z]).tolist(), 'XYZ').to_quaternion(); r = s.rest[b]; s.arm.pose.bones[b].rotation_quaternion = r.inverted() @ q @ r
    def place(s, loc, rz=0, rx=0, ry=0, sc=(1, 1, 1)): s.root.location = loc; s.root.rotation_euler = np.radians([rx, ry, rz]).tolist(); s.root.scale = sc
    def face(s, **w):
        for k in s.kb[1:]: k.value = 0
        for k, v in w.items():
            for n in ([k] if k in s.kb else [k + L, k + R]): s.kb[n].value += float(v)
    def hand(s, sd, p, pole, inf=1.): e, q, c = s.tg[sd]; e.location = p; q.location = pole; c.influence = inf
    def grip(s, a, sp=0, names=('index', 'middle', 'ring', 'pinky')):
        for sd, g in (('.L', 1), ('.R', -1)):
            for n in names:
                if f'{n}_01{sd}' in s.rest:
                    for i in (1, 2, 3): s.rot(f'{n}_{i:02d}{sd}', 0, g * a, 0)
def calib(A):
    """pole angle so that the elbow bends towards the pole"""
    for sd in ('.L', '.R'):
        e, p, c = A.tg[sd]; best = None; B = A.arm.pose.bones; g = 1 if sd == '.L' else -1; e.location = A.root.matrix_world @ Vector((g * .12, -.22, .45 if 'thumb_01.L' in B and A.arm.name.startswith('J') else .30)); p.location = A.root.matrix_world @ Vector((g * .6, .1, .2)); c.influence = 1
        for a in range(-180, 180, 15):
            c.pole_angle = np.radians(a); bpy.context.view_layer.update(); q = (A.arm.matrix_world @ B['forearm' + sd].head - p.location).length
            if best is None or q < best[0]: best = (q, a)
        c.pole_angle = np.radians(best[1]); c.influence = 0
def camera(loc, at, lens, f=None, stop=4.):
    c = bpy.data.cameras.new('cam'); c.lens = lens; o = link(bpy.data.objects.new('cam', c)); o.location = loc; o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o
    if f: c.dof.use_dof = True; c.dof.focus_distance = f; c.dof.aperture_fstop = stop
    return o
def say(t, t0, d):
    """mouth for the word Meow-tin"""
    x = (t - t0) / d; j = np.interp(x, [0, .10, .22, .46, .64, .72, .84, 1.02], [0, 0, .22, .78, .40, .06, .26, 0]); fn = np.interp(x, [0, .2, .46, .66, .75], [0, 0, .5, .45, 0]); pr = np.interp(x, [-.06, .0, .09, .16], [0, 1, 1, 0]); return dict(jawOpen=j, mouthFunnel=fn * .8, mouthPress=pr * .8)
def merge(*ds):
    o = {}
    for d in ds:
        for k, v in d.items(): o[k] = o.get(k, 0) + v
    return o
blink = lambda t, *ts: max([float(np.interp(t - x, [-.09, 0, .05, .16], [0, 1, 1, 0])) for x in ts] + [0.])

def tail(C, t, amp=1., base=0.):
    for i in range(1, 8): C.rot(f'tail_{i:02d}', base * .3, 0, amp * (6 + 2.2 * i) * np.sin(2 * np.pi * (t * .9 - i * .09)))
class Film:
    def __init__(s, k, grass=1., dens=1.):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.k = k; s.park = park.build(grass=grass)
        s.J = Actor(jason.build(), 'Jason') if k != 'B' else None; s.C = Actor(meowtin.build(dens=dens), 'Meowtin') if k in 'BD' else None
        [calib(a) for a in (s.J, s.C) if a]; getattr(s, 'setup' + k)()
    # A: Jason on the path looks for his cat and calls
    def setupA(s):
        s.cam = camera((.35, -5.6, .94), (.02, 0, .835), 92, 5.4, 3.2); s.turn = tr((0, -24), (.35, -26), (.75, -22), (1.15, 20), (1.6, 27), (2.1, 25), (2.7, 24)); s.lag = spring(lambda t: float(s.turn(t)), 60, 11)
    def poseA(s, t):
        J = s.J; h = float(s.turn(t)); b = float(s.lag(t)); up = float(tr((0, 0), (.1, .1), (.26, 1), (.80, 1), (1.12, .45), (1.4, 1), (2.2, 1), (2.7, .9))(t)); call = float(tr((0, 0), (.20, 1), (.75, .6), (1.15, .1), (1.42, 1.15), (2.0, .9), (2.7, .2))(t))
        J.place((0, 0, 0), b * .35); J.rot('hips', 0, 1.5 * np.sin(t * 2.2)); J.rot('spine', 3 * call); J.rot('chest', 4 * call, 0, b * .25); J.rot('head', -4 + 5 * call + 1.5 * np.sin(t * 5), 5 * np.sin(h / 25), h * .55)
        s.weight(J, t); bpy.context.view_layer.update(); M = J.arm.matrix_world @ J.arm.pose.bones['head'].matrix @ J.arm.data.bones['head'].matrix_local.inverted()
        for sd, g in (('.L', 1), ('.R', -1)): dn = J.root.matrix_world @ Vector((g * .27, -.05, .35)); m = M @ Vector((g * .235, -.335, .775)); J.hand(sd, dn.lerp(m, up), J.root.matrix_world @ Vector((g * .75, .05, .20)))
        for sd, g in (('.L', 1), ('.R', -1)): J.rot('hand' + sd, -20 * up, g * 25 * up, g * 20 * up)
        w = merge(say(t, .20, .65), say(t, 1.45, .56), dict(browInnerUp=.75, browOuterUp=.15, mouthFrown=1.25 * (1 - .72 * min(call, 1)), eyeWide=.25 * call, eyeBlink=blink(t, .98, 2.42)), look(h / 27 * .9, .05)); w['mouthSmile'] = -.5; J.face(**w)
    def weight(s, J, t): pass
    # B: ears, then the head pop out of the grass
    def setupB(s):
        s.cam = camera((.30, -2.6, .66), (0, 1.35, .52), 82, 3.95, 3.5); s.rise = spring(lambda t: float(np.interp(t, [0, .25, .26, .70, .71, 9], [-.52, -.52, -.245, -.245, .015, .015])), 190, 15); s.P0 = s.park['P'].copy(); s.root = s.P0[:, 0]
        s.ear = spring(lambda t: float(np.interp(t, [0, .25, .26, .70, .71, 9], [0, 0, 1, 1, 2, 2])), 160, 9)
    def poseB(s, t):
        t = t - SHOTS['B'][0] / FPS; C = s.C; z = float(s.rise(t)); vz = (float(s.rise(t + .02)) - float(s.rise(t - .02))) / .04; st = float(np.clip(vz * .045, -.10, .14)); hd = float(tr((0, 0), (.40, -18), (.62, 16), (.85, 6), (1.2, 0), (2, 3))(t)); C.place((0, 1.35, z), 4, 0, 0, (1 - st * .5, 1 - st * .5, 1 + st)); C.rot('head', -6 + 5 * np.sin(t * 3), float(tr((0, 0), (.85, 0), (1.12, -9), (1.5, -7), (2, 6))(t)), hd)
        wob = float(s.ear(t + .001) - s.ear(t - .06)) * 28; tw = 16 * np.exp(-((t - .50) / .05) ** 2)
        for sd, g in (('.L', 1), ('.R', -1)): C.rot('ear' + sd, wob, g * (4 + wob * .3) + (tw if g > 0 else 0), 0)
        for sd, g in (('.L', 1), ('.R', -1)): C.hand(sd, C.root.matrix_world @ Vector((g * .10, -.155, .325 + .02 * np.sin(t * 5 + g))), C.root.matrix_world @ Vector((g * .5, .1, .1)))
        m = float(tr((0, 0), (1.10, 0), (1.18, .35), (1.34, 1), (1.55, .8), (1.78, 0), (2, 0))(t)); joy = float(tr((0, 0), (.9, 0), (1.1, .4), (1.75, .8), (2, 1))(t))
        C.face(**merge(dict(jawOpen=.85 * m, mouthFunnel=.15 * m, eyeWide=.5 * np.exp(-((t - .92) / .14) ** 2), eyeBlink=max(blink(t, .84), m * .97), cheekSquint=m * .8, browOuterUp=.7 * joy + .3 * m, browInnerUp=.5 * m, mouthSmile=.45 * joy), look(hd / 18 * .9 if t < .8 else 0, 0)))
        # the blades part around him and shake
        near = float(np.clip((z + .52) / .5, 0, 1)); d = s.root[:, :2] - [0, 1.35]; r = np.linalg.norm(d, axis=1); k = np.exp(-(r / .20) ** 2)[:, None, None] * near; T = np.linspace(0, 1, s.P0.shape[1])[None, :, None]; dirn = np.c_[d / (r[:, None] + 1e-4), np.full(len(d), -.45)]; sh = np.sin(t * 38 + r * 22) * np.exp(-max(t - .26, 0) * 4 if t < .71 else -(t - .71) * 4) * (t > .1)
        P = s.P0 + dirn[:, None] * k * T ** 1.3 * (.17 + .035 * sh[:, None, None]); s.wind(P, T, t); s.setgrass(P)
    def wind(s, P, T, t): ph = P[:, 0, 0] * 1.7 + P[:, 0, 1] * .9; P[:, :, 0] += (T[..., 0] ** 2) * (.014 * np.sin(ph - t * 2.6))[:, None]
    def setgrass(s, P): o = s.park['grass'].data; o.position_data.foreach_set('vector', P.astype(np.float32).ravel()); o.update_tag()
    # C: he sees him
    def setupC(s): s.cam = camera((-.55, -4.5, 1.02), (.0, 0, .915), 84, 4.3, 3.2); s.pop = spring(lambda t: float(np.interp(t, [0, .10, .30, .40, .62, .64, 9], [0, 0, 0, -.9, -.9, 1, 1])), 170, 13)
    def poseC(s, t):
        t = t - SHOTS['C'][0] / FPS; J = s.J; p = float(s.pop(t)); o = float(np.clip(p, 0, 1.3)); hd = float(tr((0, 22), (.12, 20), (.34, -16), (1.7, -14))(t)); sq = float(np.clip(-p, -1.2, 1)); J.place((0, 0, .030 * max(p, 0) * abs(np.sin(t * 9)) * (t > .62)), -10, 0, 0, (1 + .035 * sq, 1 + .035 * sq, 1 - .045 * sq)); J.rot('spine', -5 * p); J.rot('chest', -5 * p, 0, 0); J.rot('head', -3 - 5 * o + 7 * max(-p, 0), 6 * np.sin(t * 7) * o * .6, hd); up = o
        for sd, g in (('.L', 1), ('.R', -1)): J.hand(sd, J.root.matrix_world @ Vector((g * .27, -.05, .35)).lerp(Vector((g * (.36), -.20, .60 + .02 * np.sin(t * 12 + g))), up), J.root.matrix_world @ Vector((g * .6, .25, .15))); J.rot('hand' + sd, 0, -g * 30 * up, 0)
        gasp = float(tr((0, 0), (.22, 0), (.42, .75), (.62, .5), (.70, 0), (2, 0))(t)); J.face(**merge(say(t, .74, .66), dict(jawOpen=gasp * .7 + .55 * float(sm(1.40, 1.6, t)), mouthFunnel=gasp * .9, mouthSmile=1.0 * o - .5 * (1 - min(o, 1)), mouthFrown=1.1 * (1 - min(o, 1)) * (1 - min(1.25 * gasp, 1)), browOuterUp=.65 * abs(np.clip(p, -1, 1)) + .1, browInnerUp=.85 * float(sm(.2, .4, t)), eyeWide=.8 * float(sm(.25, .4, t)) * (1 - .6 * o), cheekSquint=.4 * o, eyeBlink=blink(t, .16)), look(-.6 * float(sm(.2, .35, t)), 0)))
    # D: the leap and the hug
    def setupD(s):
        s.cam = camera((-.30, -5.2, .86), (-.12, 0, .74), 80, 5.0, 3.2); s.hit = .50; h = s.hit; s.rock = spring(lambda t: float(np.interp(t, [0, h, h + .02, h + .20, h + .30, 9], [0, 0, 1, 1, 0, 0])), 90, 8); s.sq = spring(lambda t: float(np.interp(t, [0, h, h + .01, h + .10, h + .12, 9], [0, 0, 1, 1, 0, 0])), 260, 14)
    def poseD(s, t):
        t = t - SHOTS['D'][0] / FPS; J, C, h = s.J, s.C, s.hit; rk = float(s.rock(t)); sq = float(s.sq(t)); hug = float(sm(h - .10, h + .22, t)); cud = float(sm(h + .5, h + 1.3, t)); sway = 2.6 * np.sin((t - h) * 2.3) * float(sm(h + .5, h + 1.2, t))
        J.place((.10 + .055 * rk, .02 + .02 * rk, 0), -16 * (1 - .3 * hug), 0, sway * .35 + 5 * rk); J.rot('spine', 2 * hug, 3 * rk + sway * .5); J.rot('chest', 3 * hug - 5 * (1 - hug), 3 * rk + sway * .5); J.rot('head', 3 * hug - 6 * (1 - hug) - 4 * rk, -13 * hug * (.55 + .45 * cud) + 8 * rk + 2.0 * np.sin((t - h) * 4.6) * cud, -14 * (1 - hug) + 14 * hug)
        u = float(np.clip(t / h, 0, 1)); hold = J.root.matrix_world.to_translation(); bpy.context.view_layer.update(); hold = J.root.matrix_world @ Vector((-.315, -.225, .262)); st = Vector((-1.85, -.35, .10)); e = u ** .92; p = st.lerp(hold, e); p.z += .42 * 4 * e * (1 - e) * (1 - .15 * e); p.y -= .34 * 4 * e * (1 - e); air = 1 - float(sm(h - .10, h + .10, t))
        pitch = float(np.interp(u, [0, .5, .9, 1], [-38, 8, 28, 0])) * (t < h + .001) ; q = float(np.interp(t, [0, h, h + .16, h + .35, 9], [0, 0, 1, 1, 1])); yaw = 62 * air + 34 * (1 - air); lean = 13 * (1 - air)
        C.place(p, yaw, (float(np.interp(u, [0, .35, .85, 1], [58, 62, 30, 0])) if t < h else 0), -lean + sway * .4 - 6 * rk, (1 + .10 * sq - .05 * air, 1 + .10 * sq - .05 * air, 1 - .10 * sq + .10 * air))
        C.rot('head', -46 * air * (1 - .5 * u) + 2 * (1 - air), 14 * (1 - air) * (.6 + .4 * cud) + 2.2 * np.sin((t - h) * 4.6 + .5) * cud, -30 * (1 - air) + 6 * cud)
        for sd, g in (('.L', 1), ('.R', -1)):
            kick = np.sin((t - h) * 9 + (g > 0) * 2.4) * np.exp(-max(t - h, 0) * 1.1) * 16; C.rot('thigh' + sd, 34 * air + (-24 + kick) * (1 - air), 0, 0); C.rot('shin' + sd, 10 * air + (30 - kick * .6) * (1 - air)); C.rot('foot' + sd, 30 * (1 - air)); C.rot('ear' + sd, 30 * air * u + 7 * rk - 4 * sq * 3, g * (5 + 9 * cud) , 0)
        tail(C, t, 1.1 - .3 * cud, -60 * air - 20); bpy.context.view_layer.update(); R_ = C.root.matrix_world; Jw = J.root.matrix_world
        # cat's arms: reach, then round his neck; Jason's arms: open, then across the cat's back
        C.hand('.L', (R_ @ Vector((.10, -.27, .50))).lerp(Jw @ Vector((.03, -.215, .520)), hug), R_ @ Vector((.5, .2, .15))); C.hand('.R', (R_ @ Vector((-.10, -.27, .50))).lerp(Jw @ Vector((-.10, -.235, .500)), hug), R_ @ Vector((-.5, -.1, .05)))
        J.hand('.R', (Jw @ Vector((-.42, -.24, .62))).lerp(R_ @ Vector((-.085, -.125, .185)), hug), Jw @ Vector((-.85, .05, .25))); J.hand('.L', (Jw @ Vector((.34, -.28, .62))).lerp(R_ @ Vector((.015, -.150, .285 - .012 * np.sin((t - h) * 4) * cud)), hug), Jw @ Vector((.8, -.15, .22)))
        for sd, g in (('.L', 1), ('.R', -1)): J.rot('hand' + sd, 0, g * (18 * hug - 28 * (1 - hug)), 0)
        J.grip(16 * hug); cl = float(sm(h + .02, h + .16, t)); gig = (.45 + .35 * np.sin(t * 26)) * float(np.interp(t, [.0, .15, h + .1, h + .5, h + .75], [.6, 1, 1, .5, 0]))
        J.face(**merge(dict(mouthSmile=1.0 - .35 * cud, jawOpen=.45 * gig + .5 * (1 - hug), browOuterUp=.45 * (1 - cud) + .1, browInnerUp=.55 + .1 * cud, eyeBlink=cl, cheekSquint=.75 * cl * (1 - .75 * cud)), look(-.7 * (1 - cl), 0)))
        C.face(**merge(dict(mouthSmile=.55 + .15 * cud, jawOpen=.55 * air, browOuterUp=.6 * air + .25, browInnerUp=.4 * cud, eyeBlink=cl, cheekSquint=.2 * cl, eyeWide=.3 * air), look(0, 0)))
def look(x, y): return dict(eyeLookOutLeft=max(x, 0), eyeLookInRight=max(x, 0), eyeLookInLeft=max(-x, 0), eyeLookOutRight=max(-x, 0), eyeLookUp=max(y, 0), eyeLookDown=max(-y, 0))
if __name__ == '__main__':
    k, out, w, h, spp = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6]); fr = list(map(int, sys.argv[6:])) or list(range(SHOTS[k][0], SHOTS[k][1], 2)); os.makedirs(out, exist_ok=True); fr = [f for f in fr if not os.path.exists(f'{out}/{f:04d}.png')]
    if not fr: sys.exit()
    t0 = time.time(); F = Film(k); park.quality(w, h, spp); print('build', time.time() - t0, flush=True); S = bpy.context.scene
    for f in fr:
        t1 = time.time(); S.cycles.seed = f; getattr(F, 'pose' + k)(f / FPS)
        if k != 'B' and k != 'X': P = F.park['P'].copy(); F.wind(P, np.linspace(0, 1, P.shape[1])[None, :, None], f / FPS); F.setgrass(P)
        bpy.context.view_layer.update(); S.render.filepath = f'{out}/_{k}.png'; bpy.ops.render.render(write_still=True); os.replace(f'{out}/_{k}.png', f'{out}/{f:04d}.png'); print('FRAME', f, round(time.time() - t1, 1), flush=True)
