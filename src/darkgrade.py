"""Film grade for the night scenes: crushed blacks, teal shadows, halation, embers, scope bars: python3 darkgrade.py <src> <dst> [frame]"""
import cv2, numpy as np, sys
def grade(I, f=0, embers=70):
    x = I.astype(np.float32) / 255; h, w = x.shape[:2]; L = np.array([.114, .587, .299], np.float32); rng = np.random.default_rng(7); E = np.zeros_like(x); t = f / 24.
    for i in range(embers):                                  # sparks from the off-screen fire, drifting back with the wind
        a, b, s, p, z = rng.random(5); X = ((1 - a - (.05 + .10 * z) * t + .012 * np.sin(5 * t + 40 * p)) % 1.1) * w; Y = ((b - (.05 + .12 * s) * t) % 1.1) * h; r = max(.6, (.4 + 1.5 * z ** 3) * w / 900); k = .35 + .65 * np.abs(np.sin(3 * t + 9 * p)); cv2.line(E, (int(X * 16), int(Y * 16)), (int((X + r * 2.5) * 16), int((Y + r * 1.3) * 16)), tuple(float(q * k) for q in (.10, .42, 1.)), max(1, int(r)), cv2.LINE_AA, 4)
    E = E + 1.6 * cv2.GaussianBlur(E, (0, 0), w * .004); y = (x @ L)[..., None]; x = np.clip((x - .035) / .93, 0, 1); x = x ** 1.12; c = x * x * (3 - 2 * x); x = .45 * x + .55 * c; y = (x @ L)[..., None]; x = y + (x - y) * 1.08; x += (1 - np.clip(y * 3, 0, 1)) * y * np.array([.25, .06, -.12], np.float32)
    b = cv2.GaussianBlur(x * np.clip((y - .5) / .4, 0, 1), (0, 0), w * .02); x = 1 - (1 - np.clip(x, 0, 1)) * (1 - b * np.array([.25, .3, .55], np.float32)); x = 1 - (1 - x) * (1 - np.clip(E, 0, 1))
    yy, xx = np.mgrid[0:h, 0:w]; x *= (1 - .75 * np.clip(np.hypot(xx / w - .5, (yy / h - .5) * .7) - .25, 0, 1) ** 1.3 * 1.6)[..., None]; x += np.random.default_rng(f).normal(0, .010, (h, w, 1)); return (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8)
if __name__ == '__main__': cv2.imwrite(sys.argv[2], grade(cv2.imread(sys.argv[1]), int(sys.argv[3]) if len(sys.argv) > 3 else 0))
