"""What the coins see: a panorama of the room at the bucket, projected from the footage.  python3 env.py work_dir"""
import sys, cv2, numpy as np, plate
O = sys.argv[1]; W, H = 1024, 512; lin = lambda s: np.where(s <= .04045, s / 12.92, ((s + .055) / 1.055) ** 2.4)
ph = (np.arange(W) + .5) / W * 2 * np.pi - np.pi; th = np.pi / 2 - (np.arange(H) + .5) / H * np.pi; P, T = np.meshgrid(ph, th)
# blender equirect: u = .5 - atan2(y, x) / 2pi
d = np.stack([np.cos(P) * np.cos(T), -np.sin(P) * np.cos(T), np.sin(T)], -1); o = np.array([0, -10, 12.]); best = np.full((H, W), 1e9)
for n, k in (((0, 0, 1.), 0), ((0, 1, 0.), 44), ((-1, 0, 0.), -43), ((1, 0, 0.), -60), ((0, 0, -1.), -260), ((0, -1, 0.), -300)):
    n = np.array(n); s = (k - o @ n) / np.where(abs(d @ n) < 1e-6, 1e-6, d @ n); s[s <= 0] = 1e9; best = np.minimum(best, s)
X = o + d * best[..., None]; L = np.zeros((H, W, 3), np.float32); w = np.zeros((H, W), np.float32)
for i in (330, 222, 160, 500):
    im = cv2.GaussianBlur(cv2.imread(f'{O}/room.png') if i == 330 else plate.rd(i), (0, 0), 1.2).astype(np.float32) / 255; R, t = plate.cam(i); Y = X @ R.T + t; z = Y[..., 2]; u = (plate.K[0, 0] * Y[..., 0] / z + 360).astype(np.float32); v = (plate.K[1, 1] * Y[..., 1] / z + 640).astype(np.float32)
    e = np.minimum(np.minimum(u - 12, 706 - u), np.minimum(v - 12, 1266 - v)); m = np.clip(e / 60, 0, 1) * (z > 5); m = np.minimum(m, 1 - w); s = cv2.remap(im, u, v, cv2.INTER_LINEAR); L += lin(s) * m[..., None]; w += m
hot = np.clip((L.max(-1, keepdims=True) - .62) / .3, 0, 1); L = L * (1 + 6. * hot)                 # the sky side of the door is clipped in the phone picture
fill = np.ones((H, W, 3)) * np.array([.29, .30, .315]) * (.30 + .75 * np.clip(1 - d[..., 2:], 0, 1))      # BGR; the unseen rest of the room: the ceiling is dim, so that metal has something dark to mirror
q = np.array([-.45, -.62, .64]); q /= np.linalg.norm(q); r_ = np.cross(q, [0, 0, 1.]); r_ /= np.linalg.norm(r_); u_ = np.cross(r_, q); c_ = d @ q; a_, b_ = d @ r_ / np.maximum(c_, 1e-3), d @ u_ / np.maximum(c_, 1e-3)      # window behind the phone: four panes
pane = lambda v, h: np.clip((h - np.abs(np.abs(v) - h - .035)) / .02, 0, 1); fill = fill + (5.2 * pane(a_, .17) * pane(b_, .20) * (c_ > .3))[..., None]
bl = lambda a, s: cv2.GaussianBlur(np.concatenate([a, a, a], 1), (0, 0), s)[:, W:2 * W]
w = np.clip(w, 0, 1)[..., None]; E = L + (1 - w) * fill; E = E * w + bl(E, 1.5) * (1 - w); cv2.imwrite(O + '/env.hdr', E.astype(np.float32)); cv2.imwrite(O + '/env.jpg', np.clip(E, 0, 1) ** (1 / 2.2) * 255); print(E.mean(), E.max())
