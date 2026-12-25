import numpy as np, preview as pv, rider as R, mats, cloth, cv2, bpy, sys
from multiprocessing import Pool
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'
W = [(-2.6, .2, 0), (-3.4, .2, 0), (-4.2, .4, 0), (-3.4, .9, .2)]
def sim(w):
    c = cloth.Cloak(); M = np.eye(4)
    for i in range(90): c.step((M, M), 1 / 30, np.array(w), i / 30)
    return c.x
if __name__ == '__main__':
    with Pool(4) as p: X = p.map(sim, W)
    I = []; c = cloth.Cloak(); q = c.r.reshape(-1, 2); d = np.load(f'{R.C}/horse_md.npz')
    for x in X:
        pv.reset(); pv.studio(False); m = mats.silk(); o = pv.mesh('c', x, c.faces(), m); pv.attr(o, 'uvm', np.c_[q, 0 * q[:, 0]]); pv.attr(o, 'uv01', np.c_[q[:, 0] / 2. + .5, q[:, 1] / 2. + .05, 0 * q[:, 0]]); wd = np.repeat(np.abs(c.r[:, -1, 0] * 2), cloth.NU); pv.attr(o, 'trimd', np.minimum(np.minimum(wd / 2 - np.abs(q[:, 0]), q[:, 1].max() - q[:, 1]), 1))
        g = pv.flat('g', (.2, .1, .06)); pv.mesh('h', d['v'], d['f'], g)
        for n in ('tunic', 'pants', 'robe'): e = np.load(f'{R.C}/r_{n}.npz'); pv.mesh(n, e['v'], e['f'], g)
        pv.cam((1.3, 7.6, 1.2), (-.45, 0, 1.5), 95); pv.render(O + 'c.jpg', 520, 560, 6, 2); I.append(cv2.imread(O + 'c.jpg'))
    cv2.imwrite(O + 'cloak.jpg', np.hstack(I))
