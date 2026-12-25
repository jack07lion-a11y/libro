import sys, numpy as np, preview as pv, bpy, rig, time, env, os
from coat import Horse
from dress import Rider
from look_all import pst, V
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'
CAM = dict(hero=((1.55, 7.6, .62), (-.03, 0, 1.13), 68, 40), face=((1.25, 1.75, 2.36), (.02, .0, 2.385), 80, 6.5), bust=((1.55, 2.5, 2.25), (.05, 0, 2.22), 80, 9), front=((4.6, 5.0, .9), (.1, 0, 1.25), 62, 30), torso=((2.0, 3.2, 1.9), (.12, 0, 1.85), 75, 11), hhead=((2.9, 2.3, 1.75), (1.12, 0, 1.80), 88, 9), wide=((1.0, 13, 1.6), (0, 0, 1.6), 45, 40))
def scene(tag, nh, n=70, grass=True):
    t0 = time.time(); pv.reset(); env.build(grass); print('T env', time.time() - t0); h = Horse(tag, nh); st = pst(); h.update(st, .3); print('T horse', time.time() - t0); r = Rider(h); B, ch, _, _ = r.mats(st)
    for i in range(n): r.ck.step((ch, B), 1 / 30, np.array([-2.1, .1, .0]), i / 30, h.tail_col(h.P[0], .3))
    r.update(st, .3); env.look(); print('T rider', time.time() - t0, flush=True); return h, r, st
if __name__ == '__main__':
    tag, nh, cams, w, hh, spp, pre = sys.argv[1], int(sys.argv[2]), sys.argv[3].split(','), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]; scene(tag, nh); t0 = time.time()
    for k in cams: l, t, z, f = CAM[k]; pv.cam(l, t, z, f); pv.render(f'{pre}_{k}.png', w, hh, spp, 7); print('T', k, time.time() - t0, flush=True)
