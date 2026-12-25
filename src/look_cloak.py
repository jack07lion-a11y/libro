import numpy as np, preview as pv, rider as R, mats, cloth, cv2, bpy, sys, coat, time
from multiprocessing import Pool
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'; W = [(-2.0, .1, 0), (-3.0, .1, 0)]
class T(coat.Horse):
    def __init__(s): pass
def sim(w):
    c = cloth.Cloak(); M = np.eye(4); h = T(); t0 = time.time()
    for i in range(75): c.step((M, M), 1 / 30, np.array(w), i / 30, h.tail_col(M, .3))
    e = cloth.eval_pts(c.x, *c.col); print('T', w, time.time() - t0, 'inside', (e < -.002).sum(), 'min', e.min()); return c.x
if __name__ == '__main__':
    with Pool(2) as p: X = p.map(sim, W)
    np.save(O + 'cx.npy', X); I = []; c = cloth.Cloak(); q = c.r.reshape(-1, 2); d = np.load(f'{R.C}/horse_lo.npz')
    for x in X:
        pv.reset(); pv.studio(False); m = mats.silk(); o = pv.mesh('c', x, c.faces(), m); pv.attr(o, 'uvm', np.c_[q, 0 * q[:, 0]]); pv.attr(o, 'uv01', np.c_[q[:, 0] / 2. + .5, q[:, 1] / 2. + .05, 0 * q[:, 0]]); wd = np.repeat(np.abs(c.r[:, -1, 0] * 2), cloth.NU); pv.attr(o, 'trimd', np.minimum(np.minimum(wd / 2 - np.abs(q[:, 0]), q[:, 1].max() - q[:, 1]), 1))
        g = pv.flat('g', (.2, .1, .06)); pv.mesh('h', d['v'], d['f'], g); C, A, r = T().tail_col(np.eye(4), .3); [bpy.ops.mesh.primitive_uv_sphere_add(radius=r[k] - .03, location=C[k]) for k in range(0, len(C), 2)]
        for n, cc in (('tunic', (.02, .03, .07)), ('pants', (.02, .03, .07)), ('robe', (.3, .02, .02)), ('hands', (.5, .3, .2))): e = np.load(f'{R.C}/r_{n}.npz'); pv.mesh(n, e['v'], e['f'], pv.flat(n, cc))
        e = np.load(f'{R.C}/r_head.npz'); pv.mesh('hd', e['v'] @ R.HF[:3, :3].T + R.HF[:3, 3], e['f'], pv.flat('hd', (.5, .3, .2)))
        for l, t, z in (((1.3, 7.6, 1.5), (-.25, 0, 1.65), 88), ((3.6, 4.4, 2.1), (.05, 0, 1.95), 120)): pv.cam(l, t, z); pv.render(O + 'c.jpg', 480, 560, 8, 2); I.append(cv2.imread(O + 'c.jpg'))
    cv2.imwrite(O + 'cloak.jpg', np.hstack(I))
