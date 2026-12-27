"""Osmon: hajmli bulutlar nur bilan hisoblanadi. Quyosh yo'q, nur ufq va tepadan yumshoq keladi."""
import numpy as np, numba as nb, os, sys, time
from lib import W
def vol(n=128, seed=7):
    r = np.random.default_rng(seed); f = np.fft.fftn(r.normal(size=(n, n, n))); k = np.fft.fftfreq(n) * n; K = np.sqrt(k[:, None, None] ** 2 + k[None, :, None] ** 2 + k[None, None] ** 2); K[0, 0, 0] = 1; a = np.fft.ifftn(f * K ** -2.0 * (K > 1.5)).real; a = a.argsort(None).argsort().reshape(a.shape) / a.size; return a.astype('f4')
@nb.njit(fastmath=True, inline='always')
def smp(V, x, y, z):
    n = V.shape[0]; fx, fy, fz = np.floor(x), np.floor(y), np.floor(z); a, b, c = x - fx, y - fy, z - fz; i, j, k = int(fx) % n, int(fy) % n, int(fz) % n; i1, j1, k1 = (i + 1) % n, (j + 1) % n, (k + 1) % n
    return ((V[i, j, k] * (1 - a) + V[i1, j, k] * a) * (1 - b) + (V[i, j1, k] * (1 - a) + V[i1, j1, k] * a) * b) * (1 - c) + ((V[i, j, k1] * (1 - a) + V[i1, j, k1] * a) * (1 - b) + (V[i, j1, k1] * (1 - a) + V[i1, j1, k1] * a) * b) * c
@nb.njit(fastmath=True, inline='always')
def dens(V, x, y, z, B, H, cov):
    h = (z - B) / H
    if h < 0 or h > 1: return 0.
    m = smp(V, x / 170., y / 170., 3.3); base = min(h / .05, 1.)
    w = 1. - abs(2 * smp(V, x / 26., y / 26., z / 26.) - 1.); w2 = 1. - abs(2 * smp(V, x / 9., y / 9., z / 9.) - 1.)
    a = .55 * m + .75 * (smp(V, x / 75., y / 75., z / 75.) - .5) + .28 - .20 * w - .10 * w2 - .42 * h * h - .10 * h
    return max(a - cov, 0.) * base * 9.

@nb.njit(parallel=True, fastmath=True)
def march(V, D, L, B, H, cov, ns):
    n = D.shape[0]; O = np.zeros((n, 4), np.float32); L2 = L
    for q in nb.prange(n):
        dx, dy, dz = D[q]
        if dz < .015: O[q, 3] = 1.; continue
        t0, t1 = B / dz, min((B + H) / dz, B / dz + 9000.); st = (t1 - t0) / ns; T = 1.; lt = 0.; am = 0.; t = t0 + st * np.random.random()
        for i in range(ns):
            x, y, z = dx * t, dy * t, dz * t; d = dens(V, x, y, z, B, H, cov)
            if d > 0:
                s = 0.; u = 14.
                for j in range(6): s += dens(V, x + L2[0] * u, y + L2[1] * u, z + L2[2] * u, B, H, cov) * u * .55; u *= 1.75
                e = 1 - np.exp(-d * st * .035); mu = dx * L[0] + dy * L[1] + dz * L[2]; ph = .55 + .9 * max(mu, 0.) ** 6; pw = 1 - .6 * np.exp(-d * 1.5)
                lt += T * e * (np.exp(-s * .02) * ph + .32 * np.exp(-s * .004)) * pw; am += T * e * (.35 + .65 * (z - B) / H); T *= 1 - e
                if T < .01: break
            t += st
        O[q, 0] = lt; O[q, 1] = am; O[q, 2] = t; O[q, 3] = T
    return O
def dirs(a0, a1, e0, e1, w, h):
    A, E = np.meshgrid(np.radians(a0 + (np.arange(w) + .5) / w * (a1 - a0)), np.radians(e1 - (np.arange(h) + .5) / h * (e1 - e0))); return np.stack([np.sin(A) * np.cos(E), np.cos(A) * np.cos(E), np.sin(E)], -1).reshape(-1, 3), E, A
def color(O, E, A, D):
    s = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1) ** 1; e = np.degrees(E)[..., None]; az = np.degrees(A)[..., None]; c = np.array
    k = np.concatenate([e] * 3, -1); xs = [-90, -2, 0, 4, 11, 22, 40, 90]; cs = c([(.50, .42, .33), (.95, .66, .44), (1.12, .76, .50), (.90, .64, .54), (.48, .50, .66), (.17, .36, .68), (.05, .19, .52), (.02, .09, .34)]); sky = np.stack([np.interp(e[..., 0], xs, cs[:, i]) for i in range(3)], -1)
    g = np.exp(-(az / 38) ** 2 - ((e - 9) / 17) ** 2); sky = sky + g * c([.80, .46, .20]) * .7; sky += np.exp(-((az + 60) / 45) ** 2 - ((e - 16) / 14) ** 2) * c([.30, .10, .22]) * .7
    O = O.reshape(*E.shape, 4); lt, am, T = O[..., :1], O[..., 1:2], O[..., 3:]; warm = c([1.55, 1.18, .82]) * (1 + .5 * g); cl = lt * warm * 1.7 + am * c([.34, .38, .56]) * .62; cl = cl * c([1.04, .97, .95]); f = np.clip(1 - np.exp(-np.clip(e, 0, 90) / 9.), 0, 1); cl = cl * f + (1 - T) * (1 - f) * sky * 1.05; return (sky * T + cl).astype('f4')
WIN = (-60, 60, -2, 52)
def make(pw=2880, ph=1296, ns=150):
    V = vol(); L = np.array([-.42, .62, .60]); L /= np.linalg.norm(L); R = {}
    for k, (a0, a1, e0, e1, w, h) in dict(win=(*WIN, pw, ph), full=(-180, 180, -90, 90, 1024, 512)).items():
        D, E, A = dirs(a0, a1, e0, e1, w, h); t = time.time(); O = march(V, D, L, 520., 1500., .33, ns if k == 'win' else 60); R[k] = color(O, E, A, D); print(k, round(time.time() - t), 's', flush=True)
    np.savez(W + '/sky.npz', **R); return R
if __name__ == '__main__':
    q = float(sys.argv[1]) if len(sys.argv) > 1 else 1; R = make(int(2880 * q), int(1296 * q)); import cv2
    f = lambda x: (np.clip((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0, 1) ** (1 / 2.2) * 255).astype('u1')[..., ::-1]; cv2.imwrite(W + '/sky.jpg', f(R['win'] * .6)); cv2.imwrite(W + '/skyf.jpg', f(R['full'] * .6))
