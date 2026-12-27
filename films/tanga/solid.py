"""Real things in the room as one solid (distance field), from the points measured in the footage.  python3 solid.py pts.npz plate400.png check.jpg"""
import numpy as np, cv2, sys, os
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
D = os.path.dirname(os.path.abspath(__file__)); Y = np.load(sys.argv[1])['Y']; c = np.load(D + '/assets/camera.npz'); i = 400 - int(c['id'][0]); R, t, K, k = c['R'][i], c['t'][i], c['K'], float(c['k']); DC = np.array([k, 0, 0, 0.]); f = K[0, 0]
ray = lambda uv: cv2.undistortPoints(np.float64(uv).reshape(-1, 1, 2), K, DC)[:, 0]          # -> x/z, y/z
q = Y @ R.T + t; q = q[q[:, 2] > 20]; uv = cv2.projectPoints(q, np.zeros(3), np.zeros(3), K, DC)[0][:, 0]; C = -R.T @ t
def floor(uv): n = ray(uv); d = np.c_[n, np.ones(len(n))] @ R; s = -C[2] / d[:, 2]; return np.where(d[:, 2] < 0, s, 1e4)
# outline in frame 400, back thickness, where it stands on the floor, depth range of good points
OBJ = {'sariq': ([(-90, 735), (0, 752), (34, 748), (36, 712), (48, 702), (66, 703), (84, 728), (103, 738), (140, 757), (168, 774), (180, 770), (194, 773), (214, 795), (231, 815), (240, 828), (241, 860), (232, 890), (222, 930), (223, 985), (217, 1006), (205, 1018), (150, 1028), (100, 1034), (-90, 1060)], 34, [(205, 1018), (150, 1028), (100, 1034), (217, 1006)], (134, 182)),
       'qizil': ([(-90, 925), (4, 928), (28, 945), (56, 1000), (72, 985), (79, 977), (84, 969), (99, 972), (100, 985), (94, 995), (96, 1040), (88, 1075), (108, 1076), (120, 1098), (126, 1130), (133, 1180), (126, 1225), (112, 1280), (105, 1340), (60, 1420), (-90, 1420)], 26, [(112, 1280), (105, 1340)], (100, 135)),
       'korobka': ([(20, 740), (40, 715), (88, 692), (96, 686), (150, 703), (181, 699), (181, 770), (168, 790), (104, 790), (20, 790)], 20, [], (188, 222))}
h = 1.; O = np.array([-80., -150., 0]); N = (62, 200, 56); g = np.stack(np.meshgrid(*[np.arange(n) * h for n in N], indexing='ij'), -1) + O; G = g.reshape(-1, 3); gq = G @ R.T + t; gz = np.maximum(gq[:, 2], 1); guv = cv2.projectPoints(gq * [1, 1, 1] + 0, np.zeros(3), np.zeros(3), K, DC)[0][:, 0]
solid = np.zeros(len(G), bool); im = cv2.imread(sys.argv[2]).astype(np.float32); vis = im.copy()
for n, (P, th, base, (a, b)) in OBJ.items():
    P = np.array(P, np.float32); m = np.array([cv2.pointPolygonTest(P, (float(x), float(y)), False) > 0 for x, y in uv]) & (q[:, 2] > a) & (q[:, 2] < b); p, d = uv[m], q[m, 2]
    if base: b0 = np.array(base, float); p = np.r_[p, b0, b0]; d = np.r_[d, floor(b0), floor(b0)]
    if len(p) > 700: s = np.random.default_rng(0).choice(len(p) - 8, 600, False); p, d = np.r_[p[s], p[-8:]], np.r_[d[s], d[-8:]]
    for _ in range(2): fn = RBFInterpolator(p / 100, d, smoothing=.6, kernel='thin_plate_spline', degree=1); e = abs(fn(p / 100) - d); ok = e < 3 * np.median(e) + 1.5; p, d = p[ok], d[ok]
    print(n, 'points', len(p), 'residual cm %.2f' % np.median(abs(fn(p / 100) - d)))
    lo, hi = p.min(0) - 25, p.max(0) + 25; F = lambda w: np.clip(fn(np.clip(w, lo, hi) / 100), a - 4, b + 4)     # no wild guess far from the points
    ins = np.array([gz[j] > 40 and cv2.pointPolygonTest(P, (float(guv[j, 0]), float(guv[j, 1])), False) > 0 for j in range(len(G))]); J = np.where(ins)[0]; dep = F(guv[J]); solid[J[(gz[J] > dep) & (gz[J] < dep + th)]] = True
o = solid.reshape(N); o[:, :, 0] |= o[:, :, 3]; o[:, :, 1] |= o[:, :, 3]; s = edt(~o) - edt(o); s = gf(s, .9).astype(np.float32) * h; s += .35
np.savez_compressed(D + '/assets/solid.npz', sdf=s, o=O, h=h)
from skimage.measure import marching_cubes
V, T, nn, _ = marching_cubes(s, 0); V = V * h + O; a = V[T]; nr = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]); nr /= np.linalg.norm(nr, axis=1)[:, None] + 1e-9; w = V @ R.T + t; p2 = cv2.projectPoints(w, np.zeros(3), np.zeros(3), K, DC)[0][:, 0]; od = np.argsort(-w[T][:, :, 2].mean(1)); print('mesh', len(V), len(T))
for j in od: l = abs(nr[j] @ np.array([.3, -.8, .5])); cv2.fillPoly(vis, [p2[T[j]].astype(np.int32)], (70 + 150 * l, 90 + 60 * l, 90 + 140 * l))
cv2.imwrite(sys.argv[3], np.hstack([im, im * .45 + vis * .55])[660:, :1100])
