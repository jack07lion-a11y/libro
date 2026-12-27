"""EXR -> rangli kadr -> harakatga moslangan vaqt tozalash -> 1080p video."""
import sys, glob, subprocess, numpy as np, cv2, grade
from multiprocessing import Pool
def g1(p):
    I, z = grade.load(p); return (grade.grade(I, z)[..., ::-1] * 255).astype('f4')
def work(a):
    ps, i, W, H = a; F = {j: g1(ps[j]) for j in range(max(0, i - 2), min(len(ps), i + 3))}; A = F[i]; gr = lambda x: cv2.cvtColor(x.astype('u1'), cv2.COLOR_BGR2GRAY); D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); h, w = A.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype='f4'), np.arange(h, dtype='f4')); S, N = A.copy(), np.ones((h, w, 1), 'f4')
    for j, B in F.items():
        if j == i: continue
        f = D.calc(gr(A), gr(B), None); C = cv2.remap(B, X + f[..., 0], Y + f[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); d = cv2.GaussianBlur(np.abs(A - C).mean(2), (0, 0), 1.5); m = np.exp(-(d / 11.) ** 2)[..., None] * (.9 if abs(i - j) == 1 else .7); S += C * m; N += m
    o = cv2.resize(S / N, (W, H), interpolation=cv2.INTER_LANCZOS4); o = o + .45 * (o - cv2.GaussianBlur(o, (0, 0), 1.3)); return np.clip(o + np.random.default_rng(i).normal(0, 1.1, (H, W, 1)), 0, 255).round().astype('u1')
if __name__ == '__main__':
    ps = sorted(glob.glob(sys.argv[1] + '/*.exr')); W, H = 1920, 1080; q = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -movflags +faststart {sys.argv[2]}'.split(), stdin=subprocess.PIPE); cv2.setNumThreads(1)
    with Pool(4) as P:
        for o in P.imap(work, [(ps, i, W, H) for i in range(len(ps))]): q.stdin.write(o.tobytes())
    q.stdin.close(); q.wait(); print(len(ps), 'kadr', sys.argv[2])
