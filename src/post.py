"""Grade: filmic contrast, warm highlights / cool shadows, bloom, vignette, fine grain."""
import cv2, numpy as np, sys, glob, os
def grade(I, seed=0, sharp=.35):
    x = I.astype(np.float32) / 255; h, w = x.shape[:2]; y = x @ np.array([.114, .587, .299], np.float32); b = cv2.GaussianBlur(x * np.clip((y - .72) / .28, 0, 1)[..., None], (0, 0), w * .018); x = 1 - (1 - x) * (1 - b * .22)
    x = np.clip(x, 0, 1); c = x * x * (3 - 2 * x); x = x * .52 + c * .48; y = (x @ np.array([.114, .587, .299], np.float32))[..., None]; x = y + (x - y) * 1.10; t = np.clip(y, 0, 1); x = x + (t ** 2) * np.array([-.022, .003, .016]) + (1 - t) ** 3 * np.array([.020, .004, -.006])
    yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx / w - .5) * 1.0, (yy / h - .46) * 1.05); x *= (1 - .42 * np.clip(r - .32, 0, 1) ** 1.4 * 1.6)[..., None]
    x = x + sharp * (x - cv2.GaussianBlur(x, (0, 0), 1.0 * w / 900)); x += np.random.default_rng(seed).normal(0, .006, (h, w, 1)); return (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8)
if __name__ == '__main__':
    src, dst = sys.argv[1:3]
    if os.path.isdir(src):
        os.makedirs(dst, exist_ok=True)
        for i, f in enumerate(sorted(glob.glob(src + '/[0-9][0-9][0-9][0-9].png'))): cv2.imwrite(f'{dst}/{os.path.basename(f)}', grade(cv2.imread(f), i))
    else: cv2.imwrite(dst, grade(cv2.imread(src)))
