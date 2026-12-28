"""python3 render.py sheet [nom...] | still nom t | video out.mp4 [nom]"""
import sys, os, subprocess, math, numpy as np, skia, cv2
from multiprocessing import Pool
from engine.toon import col
from film import build, BUILD, FPS

W, H = 1920, 1080
OUT = '/tmp/claude-0/s/122577292310/scratchpad'
SHOTS = None

def paper_tex():
    n = np.random.default_rng(1)
    g = cv2.resize(n.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (W, H))
    b = cv2.resize(cv2.GaussianBlur(n.normal(0, 1, (H // 16, W // 16)).astype(np.float32), (0, 0), 2), (W, H))
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.hypot((x - W / 2) / (W * .62), (y - H * .48) / (H * .66))
    vig = 1 - np.clip(d - .55, 0, 1) ** 1.4 * .55
    return ((1 + .016 * g / g.std() + .022 * b / b.std()) * vig)[..., None].astype(np.float32)
TEX = paper_tex()

def frame(sh, t):
    sf = skia.Surface(W, H); cv = sf.getCanvas(); cv.clear(col('#000000'))
    sh.frame(cv, t)
    im = sf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]
    return np.clip(im * TEX, 0, 255).astype(np.uint8)

def chunk(job):
    i, a, b, path = job
    idx = []
    for k, sh in enumerate(SHOTS):
        for f in range(int(round(sh.dur * FPS))): idx.append((k, f))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-threads', '1', path], stdin=subprocess.PIPE)
    for k, f in idx[a:b]:
        p.stdin.write(frame(SHOTS[k], f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    return path

if __name__ == '__main__':
    mode = sys.argv[1]
    SHOTS = build()
    by = {s.name: s for s in SHOTS}
    if mode == 'sheet':
        names = sys.argv[2:] or [s.name for s in SHOTS]
        rows = []
        for n in names:
            sh = by[n]
            cells = []
            for i in range(6):
                t = sh.dur * (i + .55) / 6.05
                q = cv2.resize(frame(sh, t), (480, 270), interpolation=cv2.INTER_AREA)
                cv2.putText(q, f'{n} {t:.1f}', (6, 262), 0, .5, (0, 255, 255), 1)
                cells.append(q)
            rows.append(np.hstack(cells[:3])); rows.append(np.hstack(cells[3:]))
        for k in range(0, len(rows), 8):
            cv2.imwrite(f'{OUT}/sheet{k // 8}.png', np.vstack(rows[k:k + 8]))
            print(f'{OUT}/sheet{k // 8}.png')
    elif mode == 'still':
        for t in sys.argv[3:]:
            cv2.imwrite(f'{OUT}/still_{sys.argv[2]}_{t}.png', frame(by[sys.argv[2]], float(t)))
            print(f'{OUT}/still_{sys.argv[2]}_{t}.png')
    else:
        out = sys.argv[2]
        total = sum(int(round(s.dur * FPS)) for s in SHOTS)
        n = 24
        os.makedirs(out + '.parts', exist_ok=True)
        jobs = [(i, total * i // n, total * (i + 1) // n, f'{out}.parts/{i:03d}.mp4') for i in range(n)]
        with Pool(4) as pool: parts = pool.map(chunk, jobs, chunksize=1)
        with open(out + '.parts/list.txt', 'w') as f:
            for p in parts: f.write(f"file '{os.path.abspath(p)}'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', out + '.parts/list.txt', '-c', 'copy', out], check=True)
        print('ok', total, total / FPS)
