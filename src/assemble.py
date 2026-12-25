"""python3 assemble.py print <framesdir> | film <out.mp4> : grades every finished shot into ../seg, then joins head + shots + title with the mix (2560x1440, 24 fps, 15 Mbit CBR)"""
import sys, os, glob, subprocess as sp, numpy as np, cv2, count, sign
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); S = D + '/../seg'; os.makedirs(S, exist_ok=True); W, H = 2560, 1440; ss = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1))
def pipe(out): return sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '11', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', out + '.part.mp4'], stdin=sp.PIPE)
def close(p, out): p.stdin.close(); assert p.wait() == 0; os.replace(out + '.part.mp4', out)
def dith(x, f): return (np.clip(x, 0, 1) * 255 + np.random.default_rng(f).random(x.shape, np.float32)).clip(0, 255).astype(np.uint8)
def head(out, only=None):
    """black, a breath of storm light, and the storyteller's first words"""
    f = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf', 92); m = Image.new('L', (W, H)); ImageDraw.Draw(m).text((W / 2, H * .5), 'Rivoyat qilurlarki...', font=f, fill=255, anchor='mm'); m = np.asarray(m, np.float32) / 255; g = cv2.GaussianBlur(m, (0, 0), 26); xx = np.linspace(0, 1, W, dtype=np.float32)[None]; yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    p = None if only is not None else pipe(out)
    for i in range(count.HEAD) if only is None else [only]:
        t = i / 24; a = float(ss(t / .8) * ss((2.42 - t) / .5)); sweep = np.exp(-((xx - .2 - .28 * t) / .16) ** 2); k = 1 + .012 * t; A = np.float32([[k, 0, W / 2 * (1 - k)], [0, k, H / 2 * (1 - k)]]); M = cv2.warpAffine(m, A, (W, H), flags=cv2.INTER_CUBIC) * (.62 + .38 * sweep); G = cv2.warpAffine(g, A, (W, H))
        haze = .020 * np.exp(-((xx - .5) / .42) ** 2 - ((yy - .5) / .30) ** 2) * ss(t / 1.2) * float(ss((2.5 - t) / .3)); x = (M * a)[..., None] * np.float32([.60, .76, .90]) + (G * a * .30)[..., None] * np.float32([.20, .42, .75]) + haze[..., None] * np.float32([1.3, .9, .7]); x = sign.sign(dith(x, i), .75)
        if only is not None: cv2.imwrite(out, x); return
        p.stdin.write(x.tobytes())
    close(p, out)
def title(fd, out, only=None):
    import print as pr, board
    P = sorted(glob.glob(fd + '/title/????.png')); C = {}; p = None if only is not None else pipe(out)
    for i in range(len(P)) if only is None else [only]:
        x = pr.up(pr.clean(P, i, C), W); x = board.finish((np.clip(x, 0, 1) * 255).astype(np.uint8), i); x = x if x.dtype == np.uint8 else dith(x, i); x = x.astype(np.float32) / 255 * float(ss(i / 10) * ss((len(P) - 1 - i) / 14)); x = dith(x, i)
        if only is not None: cv2.imwrite(out, x); return
        p.stdin.write(x.tobytes())
    close(p, out)
if __name__ == '__main__':
    if sys.argv[1] == 'print':
        fd = sys.argv[2]
        if not os.path.exists(S + '/head.mp4'): head(S + '/head.mp4')
        for k, n in count.N.items():
            if os.path.exists(f'{S}/{k}.mp4') or len(glob.glob(f'{fd}/{k}/????.png')) < n: continue
            if k == 'title': title(fd, f'{S}/title.mp4')
            else: sp.run(['nice', '-n', '10', sys.executable, D + '/print.py', fd, k, f'{S}/{k}.mp4'], check=True)
            print('printed', k, flush=True)
    else:
        o = ['head'] + list(count.N); open(S + '/list.txt', 'w').write(''.join(f"file '{k}.mp4'\n" for k in o))
        sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', S + '/list.txt', '-i', D + '/../audio/final.flac', '-map', '0:v', '-map', '1:a', '-r', '24', '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high', '-b:v', '15M', '-minrate', '15M', '-maxrate', '15M', '-bufsize', '15M', '-x264-params', 'nal-hrd=cbr:force-cfr=1:keyint=48', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-t', '114', '-movflags', '+faststart', sys.argv[2]], check=True)
