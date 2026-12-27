"""Rigid coins (position based, sub-stepped).  A hidden column under the bucket pushes them out, exactly the trick of the reference clip.
python3 sim.py out.npz [scale of the count]     cm, seconds; t=0 is the first gush"""
import numpy as np, sys, time, os, subprocess
R, H = 1.35, .092                      # radius, half thickness used for contact (a hair thicker than the drawn coin)
RI = R - H; FPS = 30; SUB = 36; DT = 1 / FPS / SUB; G = 981.
T0, T1 = -1.5, 8.75                    # simulated span
ZREL = 7.0; DS = .5; PER = 7           # release height inside the bucket, layer pitch, coins per layer
# ejection speed (cm/s) of the column over time: gush, three blasts, slow refill between
KEY = [(-1.5, 0), (-1.45, 5.2), (-.32, 5.2), (-.22, 0), (-.02, 0), (.02, 330), (.055, 300), (.10, 60), (.60, 50), (.95, 26), (1.15, 5), (1.45, 5),
       (1.50, 140), (1.56, 545), (1.64, 530), (1.72, 380), (1.80, 140), (1.92, 12), (2.6, 5), (4.20, 4),
       (4.26, 160), (4.33, 690), (4.47, 670), (4.60, 480), (4.73, 150), (4.86, 12), (5.4, 5), (5.98, 4),
       (6.04, 160), (6.11, 740), (6.27, 710), (6.42, 500), (6.56, 160), (6.70, 12), (7.2, 4), (7.8, 0), (9, 0)]
KT, KU = np.array([k[0] for k in KEY], float), np.array([k[1] for k in KEY], float)
def lattice(n, seed=5):
    g = np.random.default_rng(seed); L = int(np.ceil(n / PER)); P = []; Q = []; S = []
    for l in range(L):
        a = g.uniform(0, 6.28)
        for k in range(PER):
            r = 0. if k == 0 else 2.92; b = a + k * 2 * np.pi / 6; P.append((r * np.cos(b) + g.normal(0, .1), r * np.sin(b) + g.normal(0, .1), 0)); S.append((l + g.uniform(-.3, .3)) * DS)
            tl = np.abs(g.normal(0, .17)); d = g.uniform(0, 6.28); y = g.uniform(0, 6.28); fl = g.random() < .5; q1 = np.array([np.cos(tl / 2), np.sin(tl / 2) * np.cos(d), np.sin(tl / 2) * np.sin(d), 0]); 
            if fl: q1 = np.array([-q1[1], q1[0], -q1[3], q1[2]])       # turn over about x
            q2 = np.array([np.cos(y / 2), 0, 0, np.sin(y / 2)]); w1, x1, y1, z1 = q1; w2, x2, y2, z2 = q2; Q.append((w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2, w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2, w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2))
    return np.array(P), np.array(Q), np.array(S)
def calm(X, Q, S):
    """coins that only tremble in the heap are smoothed over time; real movement is left alone"""
    from scipy.ndimage import gaussian_filter1d as g, maximum_filter1d as mx
    X = X.copy(); Q = Q.copy()
    for f in range(1, len(Q)): Q[f] *= np.where((Q[f] * Q[f - 1]).sum(-1, keepdims=True) < 0, -1, 1)
    G = g(X, 5, axis=0, mode='nearest'); v = np.linalg.norm(np.gradient(G, axis=0), axis=-1); e = np.linalg.norm(X - G, axis=-1); live = np.maximum(np.clip((v - .07) / .2, 0, 1), np.clip((e - .35) / .6, 0, 1)); live[S == 0] = 1
    live = g(mx(live, 5, axis=0), 1.5, axis=0)[..., None]; q = g(Q, 5, axis=0, mode='nearest'); X = X * live + G * (1 - live); Q = Q * live + q * (1 - live); return X, Q / np.linalg.norm(Q, axis=-1, keepdims=True)
if __name__ == '__main__':
    A = np.trapezoid(KU, KT); S0 = 0.; M = int(np.ceil((A - (ZREL - .6)) / DS)) * PER; print('coins', M, 'column', round(A))
    X, Q, S = lattice(M); S = S - S.min() + (ZREL - .6)
    nf = int((T1 - T0) * FPS) if len(sys.argv) < 3 else int(float(sys.argv[2]) * FPS); D = os.path.dirname(os.path.abspath(__file__)); w = sys.argv[1] + '.tmp'
    if not os.path.exists('/tmp/coinsim') or os.path.getmtime('/tmp/coinsim') < os.path.getmtime(D + '/sim.cpp'): subprocess.check_call(['g++', '-O3', '-march=native', '-ffast-math', '-o', '/tmp/coinsim', D + '/sim.cpp'])
    with open(w, 'wb') as f: np.array([M, nf, SUB, len(KT)], np.int32).tofile(f); np.array([FPS, T0, ZREL], float).tofile(f); KT.tofile(f); KU.tofile(f); np.c_[X, Q, S].astype(float).tofile(f)
    q = np.load(D + '/assets/solid.npz')
    with open(w + 's', 'wb') as f: np.array(q['sdf'].shape, np.int32).tofile(f); q['o'].astype(float).tofile(f); q['sdf'].astype(np.float32).tofile(f)
    t = time.time(); subprocess.check_call(['/tmp/coinsim', w, w + 'o', w + 's']); print('time', round(time.time() - t))
    r = np.fromfile(w + 'o', np.float32).reshape(nf, -1); top = r[:, 0]; r = r[:, 1:].reshape(nf, M, 16); os.remove(w); os.remove(w + 'o'); os.remove(w + 's')
    X, Q = calm(r[..., :3], r[..., 3:7], r[..., 13]); r[..., :3], r[..., 3:7] = X, Q
    np.savez(sys.argv[1], X=r[..., :3], Q=r[..., 3:7], V=r[..., 7:10], W=r[..., 10:13], S=r[..., 13].astype(np.int8), C=r[..., 14], hit=r[..., 15], top=top, t0=T0, fps=FPS)
