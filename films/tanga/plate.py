"""Clean plate, mattes and the projected room texture.  python3 plate.py plates_dir work_dir"""
import sys, cv2, numpy as np, os
P, O = os.environ.get('PLATES', sys.argv[1] if len(sys.argv) > 2 else ''), sys.argv[2] if len(sys.argv) > 2 else '/tmp/x'; D = os.path.dirname(os.path.abspath(__file__)); c = np.load(D + '/assets/camera.npz'); K, k = c['K'], float(c['k']); DC = np.array([k, 0, 0, 0.]); id0 = int(c['id'][0])
rd = lambda i: cv2.undistort(cv2.imread(f'{P}/{i:04d}.png'), K, DC)
cam = lambda i: (c['R'][i - id0], c['t'][i - id0])
def floorH(i, s=8., x0=-40., y1=42.):   # floor texture pixel (s px per cm) -> image
    R, t = cam(i); return K @ np.c_[R[:, 0], R[:, 1], t] @ np.array([[1 / s, 0, x0], [0, -1 / s, y1], [0, 0, 1.]])
W, H = 80 * 8, 75 * 8
if __name__ == '__main__':
    os.makedirs(O, exist_ok=True)
    # floor seen from above, averaged; the bucket and its shadow replaced by floor from the right hand side, so the crack stays unbroken
    A = np.mean([cv2.warpPerspective(rd(i), floorH(i), (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP).astype(np.float32) for i in range(212, 262, 2)], 0); sharp = cv2.warpPerspective(rd(222), floorH(222), (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP).astype(np.float32); A = sharp
    px = lambda x, y: (int((x + 40) * 8), int((42 - y) * 8)); x0, y0 = px(-13, 38); x1, y1 = px(11, -16); d = int(24.5 * 8); src = A.copy(); B = A.copy(); B[y0:y1, x0:x1] = A[y0:y1, x0 + d:x1 + d]
    lo = lambda a: cv2.GaussianBlur(a, (0, 0), 26); m = np.zeros((H, W), np.float32); e = [px(*q) for q in [(-11, 30), (10, 30), (8, 4), (6.2, -1.5), (4, -4.6), (0, -5.6), (-4, -4.6), (-6.2, -1.5), (-9, 4)]]; cv2.fillPoly(m, [np.array(e)], 1.); m = cv2.GaussianBlur(m, (0, 0), 3.5)
    # keep the broad light of the place: interpolate it across the hole
    m2 = cv2.GaussianBlur(m, (0, 0), 9); v = np.clip((np.arange(H)[:, None] - px(0, 8)[1]) / 40, 0, 1).astype(np.float32); m = m2 * (1 - v) + m * v; bad = (cv2.dilate(m, np.ones((7, 7))) > .02).astype(np.float32)
    nb = lambda a, w: cv2.GaussianBlur(a * w[..., None], (0, 0), 10) / (cv2.GaussianBlur(w, (0, 0), 10) + 1e-4)[..., None]
    q = 4; sm = np.clip(nb(A, 1 - bad), 0, 255); base = cv2.inpaint(cv2.resize(sm, None, fx=1 / q, fy=1 / q, interpolation=3).astype(np.uint8), (cv2.resize(bad, None, fx=1 / q, fy=1 / q, interpolation=3) > .3).astype(np.uint8), 5, cv2.INPAINT_NS); base = cv2.GaussianBlur(cv2.resize(base, (W, H), interpolation=1).astype(np.float32), (0, 0), 6)
    one = np.ones((H, W), np.float32); C = np.clip(base + (B - nb(B, one)), 0, 255); T = A * (1 - m[..., None]) + C * m[..., None]
    cv2.imwrite(O + '/floor.png', T); cv2.imwrite(O + '/floor_m.png', m * 255); cv2.imwrite(O + '/floor_a.png', A)
def clean(i, a=1.):
    """frame i without lens curve; a = how much of the real bucket is removed"""
    im = rd(i).astype(np.float32)
    if a <= 0: return im
    O_ = clean.O; T = clean.T; m = clean.m; Hm = floorH(i); t = cv2.warpPerspective(T, Hm, (720, 1280), flags=cv2.INTER_AREA); w = cv2.warpPerspective(m, Hm, (720, 1280)); r = (w > .001) & (w < .35); g = im[r].mean(0) / t[r].mean(0) if r.sum() > 50 else 1.
    return im * (1 - a * w[..., None]) + np.clip(t * g, 0, 255) * a * w[..., None]
def init(O): clean.O = O; clean.T = cv2.imread(O + '/floor.png').astype(np.float32); clean.m = cv2.imread(O + '/floor_m.png', 0).astype(np.float32) / 255
if __name__ == '__main__':
    init(O); v = [clean(i) for i in (222, 300, 520)]; cv2.imwrite(O + '/chk.jpg', np.hstack([v[0], rd(222).astype(np.float32), v[2]])); cv2.imwrite(O + '/room.png', clean(330)); cv2.imwrite(O + '/room2.png', clean(222))
