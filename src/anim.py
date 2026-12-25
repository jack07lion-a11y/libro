"""Six-second living-statue loop: python3 anim.py <mesh> <hairs> <w> <h> <spp> <outdir> <first> <last> [step]"""
import sys, os, time, numpy as np, bpy, rig, env, preview as pv
from rig import ss, rot, about
from scipy.interpolate import PchipInterpolator, CubicSpline
FPS, T = 24, 6.; NF = int(FPS * T); S = lambda n, t, p=0.: np.sin(2 * np.pi * n * t / T + p)
def K(t, *kv): a = np.array(kv, float); return PchipInterpolator(a[:, 0], a[:, 1:])(t)
def state(t):
    st = rig.portrait(); dn = float(K(t, (0, 0), (.55, 0), (1.45, 1), (3.55, 1), (4.75, 0), (6, 0))[0])                 # weight on the near fore
    br = S(2, t); B = about(np.array([-.2, 0, 1.2]), rot('y', -.010 * dn + .004 * S(1, t, 1.)) @ rot('x', .012 * (1 - dn) + .004 * S(1, t))); B[:3, 3] += [.022 * dn + .006 * S(1, t, .5), -.010 * (1 - dn), -.020 + .004 * br]; st['body'] = B
    toss = float(K(t, (0, 0), (1.5, 0), (1.85, 1), (2.15, -.55), (2.5, .5), (2.85, -.15), (3.3, 0), (6, 0))[0])
    st['neck'] = .0 + .02 * S(1, t, .4) + .11 * toss - .035 * dn; st['head'] = -.04 + .03 * S(2, t, .9) + .16 * float(K(t, (0, 0), (1.6, 0), (1.97, 1), (2.27, -.5), (2.62, .4), (3.0, 0), (6, 0))[0]); st['neck_yaw'] = .27 + .05 * S(1, t, 2.); st['head_yaw'] = .27 + .06 * S(1, t, 1.4); st['head_roll'] = .03 * S(1, t, .3) + .05 * toss
    fl = lambda t0, w=.16: np.exp(-((t - t0) / w) ** 2); st['ears'] = (.05 - .75 * fl(.9) + .5 * fl(3.9, .3), .05 + .45 * fl(2.0, .3) - .7 * fl(4.6))
    # near fore: hold -> reach -> plant -> lift again (toe position, hoof pitch, pastern pitch, shoulder swing)
    x, z, p0, p1, up = K(t, (0, .74, .40, -1.15, -1.00, .42), (.50, .745, .405, -1.17, -1.05, .43), (.95, .90, .26, -.20, -.45, .40), (1.22, .86, .075, .16, -.05, .26), (1.42, .775, .0, .0, .0, .165), (1.6, .775, 0, 0, .06, .16), (3.5, .775, 0, 0, .0, .16), (3.78, .768, .055, -.62, -.42, .17), (4.2, .70, .29, -1.40, -1.25, .32), (4.75, .735, .405, -1.17, -1.02, .43), (6, .74, .40, -1.15, -1.0, .42))
    z += .008 * S(3, t) * (1 - dn) * ss((abs(t - 3) - 1.6) / .5); st['legs']['FL'] = (np.array([x, .155, max(z, 0)]), (p0, p1), up)
    lk = float(K(t, (0, 0), (1.9, 0), (2.9, 1), (4.7, 1), (5.7, 0), (6, 0))[0]); bl = max(np.exp(-((t - a) / .055) ** 4) for a in (.7, 2.25, 4.95))
    st.update(chest_yaw=.13 + .07 * lk + .012 * S(1, t), chest_pitch=.012 * br - .02 * toss * .5 + .02 * dn, chest_roll=-.010 * S(1, t), rhead_yaw=.55 + .27 * lk, rhead_pitch=.02 - .02 * br * .4 + .02 * S(1, t, 1.), gaze=(.10 + .12 * (np.exp(-((t - 2.1) / .22) ** 2)) - .05 * lk, .0), blink=bl); return st
def camera(t):
    a = .5 - .5 * np.cos(2 * np.pi * t / T); az = np.radians(78.5 - 27 * a); r = 7.75 - 1.15 * a; tg = np.array([-.03 + .12 * a, 0, 1.13 + .14 * a]); return np.array([tg[0] + r * np.cos(az), r * np.sin(az), .62 + .38 * a]), tg, 68
def cloaks(r, horse):
    p = f'{env.sky.C}/cloak_loop.npy'
    if os.path.exists(p): return np.load(p, mmap_mode='r')
    X = []
    for f in range(-60, 2 * NF):
        st = state((f % NF) / FPS); horse.P = rig.pose(st); B, ch, _, _ = r.mats(st); x = r.ck.step((ch, B), 1 / FPS, np.array([-2.15 - .25 * S(2, f / FPS), .1 + .2 * S(1, f / FPS), .10 * S(2, f / FPS, 1.)]), f / FPS, horse.tail_col(horse.P[0], (f % NF) / FPS))
        if f >= NF - 24: X.append(x.astype(np.float32).copy())
    X = np.array(X); L = X[24:].copy()                                           # last second melts into the frames that led into frame 0
    for i in range(24): w = ss((i + 1) / 24.); L[NF - 24 + i] = L[NF - 24 + i] * (1 - w) + X[i] * w
    np.save(p, L); return L
if __name__ == '__main__':
    from coat import Horse; from dress import Rider
    tag, nh, w, h, spp, out, a, b = sys.argv[1], int(sys.argv[2]), *map(int, sys.argv[3:6]), sys.argv[6], int(sys.argv[7]), int(sys.argv[8]); step = int(sys.argv[9]) if len(sys.argv) > 9 else 1; os.makedirs(out, exist_ok=True)
    pv.reset(); env.build(); H = Horse(tag, nh); H.update(state(0), 0); R = Rider(H); t0 = time.time(); L = cloaks(R, H); env.look(); print('T cloak', time.time() - t0, flush=True); s = bpy.context.scene; s.render.use_persistent_data = True; cam = pv.cam((0, 5, 1), (0, 0, 1), 68)
    from mathutils import Vector
    for f in range(a, b, step):
        p = f'{out}/{f:04d}.png'
        if os.path.exists(p): continue
        t0 = time.time(); t = f / FPS; st = state(t); H.update(st, t); R.update(st, t, L[f]); env.sway(t); l, tg, ln = camera(t); cam.location = l; cam.rotation_euler = (Vector(tg) - Vector(l)).to_track_quat('-Z', 'Y').to_euler(); cam.data.dof.use_dof = True; cam.data.dof.focus_distance = float(np.linalg.norm(l - tg)); cam.data.dof.aperture_fstop = 28
        t1 = time.time(); pv.render(p + '.tmp.png', w, h, spp, 7); os.replace(p + '.tmp.png', p); print('T', f, round(t1 - t0, 1), round(time.time() - t1, 1), {k: round(float(v), 3) for k, v in st['reach'].items()}, 'tail hairs through cloak', R.poke, flush=True)
