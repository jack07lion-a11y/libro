import sys, numpy as np, preview as pv, bpy, cv2, rig, time
from coat import Horse
from dress import Rider
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'; t0 = time.time()
def pst(): s = rig.portrait(); s.update(chest_yaw=.16, rhead_yaw=.80, rhead_pitch=.04, gaze=(.08, 0)); return s
V = dict(full=((2.6, 6.6, 1.55), (.05, 0, 1.36), 72, 800, 1130), face=((1.05, 1.35, 2.46), (.04, .0, 2.40), 85, 800, 900), torso=((1.9, 2.9, 2.2), (.12, 0, 1.95), 80, 900, 900), hhead=((2.45, 1.9, 1.95), (1.15, 0, 1.83), 90, 900, 900), leg=((1.2, 3.2, 1.3), (.2, .2, 1.15), 80, 900, 900), back=((-4.5, 3.6, 2.1), (-.2, 0, 1.45), 72, 900, 900))
if __name__ == '__main__':
    pv.reset(); pv.studio(); h = Horse(sys.argv[1], int(sys.argv[2])); st = pst(); h.update(st, .3); r = Rider(h); print('T built', time.time() - t0)
    B, ch, _, _ = r.mats(st)
    for i in range(75): r.ck.step((ch, B), 1 / 30, np.array([-4.0, .35, .35]), i / 30)
    r.update(st, .3); print('T cloth', time.time() - t0); bpy.context.scene.cycles_curves.shape = 'RIBBONS'
    for k in sys.argv[3].split(','): l, t, z, w, hh = V[k]; pv.cam(l, t, z); pv.render(O + f'a_{k}.jpg', w, hh, 24, 6); print('T', k, time.time() - t0)
