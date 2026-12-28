"""Kadrlarni chizish.  python3 render.py sheet [sahna...] | still sahna t | video out.mp4"""
import sys, math, os, subprocess, numpy as np, skia
from multiprocessing import Pool
from kit import *
import film

SH = None
def shots():
    global SH
    if SH is None: SH = film.build()
    return SH

_post = None
def post():
    global _post
    if _post is None:
        rng = np.random.default_rng(3)
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.hypot((x-W/2)/(W*.62), (y-H/2)/(H*.72))
        v = 1-np.clip(d-.55, 0, 1)**1.6*.55
        n = rng.normal(0, 1, (H//2, W//2)).astype(np.float32)
        n = np.repeat(np.repeat(n, 2, 0), 2, 1)
        low = rng.normal(0, 1, (H//24+1, W//24+1)).astype(np.float32)
        yy = np.linspace(0, low.shape[0]-1.001, H); xx = np.linspace(0, low.shape[1]-1.001, W)
        yi, xi = yy.astype(int), xx.astype(int); fy, fx = (yy-yi)[:, None], (xx-xi)[None, :]
        lo = (low[yi][:, xi]*(1-fy)*(1-fx)+low[yi+1][:, xi]*fy*(1-fx)+low[yi][:, xi+1]*(1-fy)*fx+low[yi+1][:, xi+1]*fy*fx)
        _post = ((v*(1+.018*n+.016*lo))*256).astype(np.int32)[..., None]
    return _post

def raw(sh, t, sf):
    cv = sf.getCanvas(); cv.clear(skia.ColorBLACK); sh.render(cv, t)
    return sf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].copy()

def frame(n, sf=None, sf2=None):
    """butun filmning n-kadri (o'tishlar bilan)"""
    S = shots(); T = n/FPS
    i = max(k for k, s in enumerate(S) if s.start <= T+1e-6)
    sh = S[i]; t = T-sh.start
    t_in = t*sh.k
    sf = sf or skia.Surface(W, H)
    a = raw(sh, t_in, sf).astype(np.int32)
    TR = .9
    if sh.trans == 'dissolve' and i > 0 and t < TR:
        p = S[i-1]; b = raw(p, p.dur-.001, sf).astype(np.int32)
        k = int(sm(t/TR)*256); a = (b*(256-k)+a*k) >> 8
    a = np.clip((a*post()) >> 8, 0, 255)
    fade = 1.0
    if sh.trans == 'fade' and t < .7: fade = sm(t/.7)
    if i+1 < len(S) and S[i+1].trans == 'fade' and sh.len-t < .5: fade = min(fade, sm((sh.len-t)/.5))
    if i == len(S)-1 and sh.len-t < 1.6: fade = min(fade, sm((sh.len-t)/1.6))
    if fade < 1: a = (a*int(fade*256)) >> 8
    return a.astype(np.uint8)

def chunk(args):
    k, a, b, out = args
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-threads', '1', out], stdin=subprocess.PIPE)
    sf = skia.Surface(W, H)
    for n in range(a, b): p.stdin.write(frame(n, sf).tobytes())
    p.stdin.close(); assert p.wait() == 0
    return out

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    cmd = sys.argv[1]; S = shots()
    total = sum(s.len for s in S)
    if cmd == 'info':
        for s in S: print(f'{s.name:12s} {s.start:6.1f} {s.len:.2f}')
        print('total', total)
    elif cmd == 'sheet':
        names = sys.argv[3:] or [s.name for s in S]
        k = int(sys.argv[2]); sel = [s for s in S if s.name in names]
        img = Image.new('RGB', (384*k, 216*len(sel)))
        for r, s in enumerate(sel):
            for c in range(k):
                t = s.len*(c+.5)/k
                im = Image.fromarray(frame(int((s.start+t)*FPS))).resize((384, 216), Image.LANCZOS)
                ImageDraw.Draw(im).text((5, 3), f'{s.name} {t*s.k:.1f}', fill=(255, 255, 255))
                img.paste(im, (384*c, 216*r))
        img.save('/tmp/claude-0/s/122577292310/scratchpad/sheet.png')
    elif cmd == 'still':
        s = [x for x in S if x.name == sys.argv[2]][0]
        Image.fromarray(frame(int((s.start+float(sys.argv[3])/s.k)*FPS))).save('/tmp/claude-0/s/122577292310/scratchpad/still.png')
    elif cmd == 'video':
        out = sys.argv[2]; N = int(total*FPS); d = os.path.dirname(os.path.abspath(out))+'/parts'; os.makedirs(d, exist_ok=True)
        step = 240
        jobs = [(k, a, min(a+step, N), f'{d}/p{k:03d}.mp4') for k, a in enumerate(range(0, N, step))]
        with Pool(4) as pool:
            for i, o in enumerate(pool.imap(chunk, jobs)): print(f'{i+1}/{len(jobs)}', flush=True)
        open(d+'/list.txt', 'w').write(''.join(f"file '{j[3]}'\n" for j in jobs))
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', d+'/list.txt', '-c', 'copy', out], check=True)
