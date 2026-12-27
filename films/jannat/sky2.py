"""Abadiy tong osmoni: oltin ufq, feruza-binafsha tepa, bulutlar pastdan yoritilgan."""
import numpy as np, sys, time, clouds as C
from lib import W
def color(O, E, A, D):
    c = np.array; e = np.degrees(E)[..., None]; az = np.degrees(A)[..., None]; xs = [-90, -2, 0, 3, 8, 15, 27, 45, 90]; cs = c([(.30, .24, .26), (.95, .58, .34), (1.25, .76, .42), (1.15, .66, .40), (.78, .44, .42), (.38, .30, .48), (.13, .20, .44), (.045, .10, .31), (.02, .05, .20)]); sky = np.stack([np.interp(e[..., 0], xs, cs[:, i]) for i in range(3)], -1)
    g = np.exp(-(az / 26) ** 2 - ((e - 13) / 17) ** 2); g2 = np.exp(-(az / 60) ** 2 - ((e - 5) / 13) ** 2); sky = sky + g * c([1.35, .78, .36]) + g2 * c([.45, .20, .08]); O = O.reshape(*E.shape, 4); lt, am, T = O[..., :1], O[..., 1:2], O[..., 3:]
    warm = c([2.3, 1.18, .62]) * (.45 + 1.5 * g + .8 * g2); cl = lt * warm * 1.5 + am * c([.22, .20, .42]) * .5 + (1 - np.abs(2 * T - 1)) * g * c([1.4, .9, .5]) * .5; f = np.clip(1 - np.exp(-np.clip(e, 0, 90) / 7.), 0, 1); cl = cl * f + (1 - T) * (1 - f) * sky; return (sky * T + cl).astype('f4')
def make(q=1.):
    V = C.vol(128, 21); L = np.array([.05, .93, .36]); L /= np.linalg.norm(L); R = {}
    for k, (a0, a1, e0, e1, w, h) in dict(win=(*C.WIN, int(2880 * q), int(1296 * q)), full=(-180, 180, -90, 90, 1024, 512)).items(): D, E, A = C.dirs(a0, a1, e0, e1, w, h); O = C.march(V, D, L, 900., 1400., .50, 150 if k == 'win' else 60); R[k] = color(O, E, A, D)
    np.savez(W + '/sky2.npz', **R); return R
if __name__ == '__main__':
    import cv2; R = make(float(sys.argv[1])); x = R['win'] * .6; cv2.imwrite(W + '/sky2.jpg', (np.clip((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0, 1) ** (1 / 2.2) * 255).astype('u1')[..., ::-1])
