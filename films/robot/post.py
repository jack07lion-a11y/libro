"""Rang, nur, chang zarralari, yig'ish. python3 post.py kadrlar film.wav chiqish.mp4 [eni]"""
import cv2, numpy as np, sys, subprocess, math, anim
from concurrent.futures import ThreadPoolExecutor
src, wav, out = sys.argv[1:4]; W = int(sys.argv[4]) if len(sys.argv) > 4 else 1920; H = W * 9 // 16; k = W / 1920; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); u, v = xx / W, yy / H
VIG = (1 - .30 * np.clip(np.hypot((u - .5) * 1.05, (v - .48) * .9) - .30, 0, 1) ** 1.3 * 1.9)[..., None]
q = (u * .82 + v * .57); SH = sum(a * np.exp(-((q - c) / w) ** 2) for c, w, a in ((.30, .055, .8), (.46, .04, .6), (.60, .07, .7))) * np.clip(1.15 - u * .9 - v * .55, 0, 1); SH = cv2.GaussianBlur(SH.astype(np.float32), (0, 0), 24 * k)[..., None]
rg = np.random.default_rng(12); D = [dict(x=rg.uniform(-.1, 1.1), y=rg.uniform(-.1, 1.05), vx=rg.normal(.004, .006), vy=rg.normal(-.004, .005), r=rg.choice([1.3, 1.8, 2.6, 5.5, 9], p=[.35, .3, .2, .1, .05]), p=rg.uniform(0, 6), s=rg.uniform(.5, 1.6)) for _ in range(95)]
def dust(t, sh):
    L = np.zeros((H, W), np.float32); s = t / 24
    for i, d in enumerate(D):
        x = (d['x'] + sh * .37 + d['vx'] * s * 2.2 + .006 * math.sin(s * d['s'] + d['p'])) % 1.2 - .1; y = (d['y'] + sh * .23 + d['vy'] * s * 2.2 + .006 * math.cos(s * d['s'] * .8 + d['p'])) % 1.15 - .08; r = d['r'] * k; a = (.55 + .45 * math.sin(s * 1.7 * d['s'] + d['p'])) * (.85 if d['r'] < 3 else .16) * (.35 + .9 * math.exp(-((x * .82 + y * .57 - .5) / .28) ** 2)); R = int(r * 3 + 2); cx, cy = x * W, y * H; x0, x1, y0, y1 = max(0, int(cx) - R), min(W, int(cx) + R), max(0, int(cy) - R), min(H, int(cy) + R)
        if x1 <= x0 or y1 <= y0: continue
        e = np.hypot(xx[y0:y1, x0:x1] - cx, yy[y0:y1, x0:x1] - cy) / r; L[y0:y1, x0:x1] += a * np.clip(1.4 - e, 0, 1) if d['r'] > 3 else a * np.exp(-e * e)
    return L[..., None]
def one(t):
    I = cv2.imread(f'{src}/{t:04d}.png', -1).astype(np.float32) / 65535; I = cv2.resize(I, (W, H), interpolation=cv2.INTER_LANCZOS4) if I.shape[1] != W else I; sh = next(i for i, (a, b) in enumerate(anim.SHOTS) if a <= t < b); I = np.clip(I, 0, 1); I = I + .30 * (I - cv2.GaussianBlur(I, (0, 0), 1.2 * k)); I = np.clip(I, 0, 1)
    y = I @ np.array([.114, .587, .299], np.float32); hi = I * np.clip((y - .68) / .32, 0, 1)[..., None]; b = cv2.GaussianBlur(hi, (0, 0), 9 * k) * .35 + cv2.GaussianBlur(cv2.resize(hi, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 14 * k).repeat(4, 0).repeat(4, 1)[:H, :W] * .45; x = 1 - (1 - I) * (1 - np.clip(b, 0, 1) * .55); warm = np.array([.50, .80, 1.], np.float32); x = 1 - (1 - x) * (1 - SH * warm * .115); x = 1 - (1 - x) * (1 - np.clip(dust(t, sh), 0, 1) * warm * .42)
    y = (x @ np.array([.114, .587, .299], np.float32))[..., None]; x = y + (x - y) * 1.10; c = x * x * (3 - 2 * x); x = x * .72 + c * .28; tn = np.clip(y, 0, 1); x = x + tn ** 2 * np.array([-.022, .002, .014], np.float32) + (1 - tn) ** 3 * np.array([.012, .004, -.004], np.float32); x = x * VIG; x = x + np.random.default_rng(t).normal(0, .0055, (H, W, 1)).astype(np.float32); f = min(1, (t + 1) / 6) * (1 if t < 236 else 1 - (t - 235) / 5 * .0); x = x * f; return (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8).tobytes()
if __name__ == '__main__':
    fr = 24; p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fr), '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-maxrate', '30M', '-bufsize', '45M', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-vf', 'scale=out_color_matrix=bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(4) as ex:
        for a in range(0, anim.N, 8): [p.stdin.write(b) for b in ex.map(one, range(a, min(anim.N, a + 8)))]
    p.stdin.close(); print('ffmpeg', p.wait())
