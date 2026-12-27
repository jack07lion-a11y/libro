import numpy as np
def wob(t):
    """bucket shake: lift, tilt(x,y), slide - rattles before the first gush, kicks at every blast"""
    a = np.interp(t, [-1.5, -1.4, -1.15, -1.0, -.7, -.2, 0, .1, .7, 1.2, 1.45, 1.52, 1.9, 2.3, 4.2, 4.27, 4.75, 5.2, 5.95, 6.05, 6.6, 7.1], [0, .30, .25, .12, .75, 1.2, 1.25, 1., .45, .12, .2, 1., .7, .1, .1, 1., .75, .1, .1, 1.1, .8, 0])
    s = lambda f, p: np.sin(2 * np.pi * f * t + p) * .65 + np.sin(2 * np.pi * f * 1.73 * t + p * 2.1) * .35
    tx, ty = a * .085 * s(6.3, .4), a * .10 * s(7.1, 1.9); lift = 4.6 * np.hypot(tx, ty) * .85 + a * .35 * max(0, s(5.2, 2.7)) ** 2; return lift, tx, ty, a * .12 * s(3.1, .9), a * .22 * s(4.3, 0.), a * .22 * s(3.7, 2.)
def bmat(t, k=1.):      # same as in render.py, plain numpy
    l, tx, ty, tz, x, y = [k * q for q in wob(t)]; c, s = np.cos, np.sin; X = np.array([[1, 0, 0], [0, c(tx), -s(tx)], [0, s(tx), c(tx)]]); Y = np.array([[c(ty), 0, s(ty)], [0, 1, 0], [-s(ty), 0, c(ty)]]); Z = np.array([[c(tz), -s(tz), 0], [s(tz), c(tz), 0], [0, 0, 1]]); return X @ Y @ Z, np.array([x, y, l])
