"""python3 post.py frames audio.wav out.mp4 : poses held on twos, slow push per shot, soft bloom, grade, 24 fps, sound"""
import sys, subprocess, cv2, numpy as np
fr, wav, out = sys.argv[1:4]; W, H, FPS = 1920, 1080, 24; SH = [(0, 64, 1.000, 1.045, .50, .40), (64, 112, 1.000, 1.040, .47, .50), (112, 152, 1.000, 1.030, .50, .42), (152, 240, 1.000, 1.070, .43, .45)]
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'slow', '-crf', '13', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', '10', out], stdin=subprocess.PIPE)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vig = (1 - .10 * np.clip(((xx / W - .5) ** 2 + (yy / H - .5) ** 2) * 2 - .15, 0, 1))[..., None]; g = np.random.default_rng(1); last = None
for f in range(240):
    if f % 2 == 0:
        a = cv2.imread(f'{fr}/{f:04d}.png', -1)[..., :3].astype(np.float32) / 65535
        s = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(s - .62, 0, 1), (0, 0), 14); a = a + .22 * cv2.resize(b, (W, H))                            # light spills a little
        l = a @ np.array([.0722, .7152, .2126], np.float32); a = l[..., None] + (a - l[..., None]) * 1.05; a = a * np.array([.975, 1.0, 1.022], np.float32); a = np.clip(a, 0, 1); a = a + .10 * (a * a * (3 - 2 * a) - a); last = a * vig
    k = next(q for q in SH if q[0] <= f < q[1]); u = (f - k[0]) / (k[1] - 1 - k[0]); u = u * u * (3 - 2 * u); z = k[2] + (k[3] - k[2]) * u; cx, cy = k[4] * W, k[5] * H; M = np.float32([[z, 0, cx - z * cx], [0, z, cy - z * cy]])
    o = cv2.warpAffine(last, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    if f >= 234: o = o * (1 - (f - 233) / 9)
    p.stdin.write((np.clip(o, 0, 1) * 255 + g.uniform(0, 1, (H, W, 1))).clip(0, 255).astype(np.uint8).tobytes())
p.stdin.close(); sys.exit(p.wait())
