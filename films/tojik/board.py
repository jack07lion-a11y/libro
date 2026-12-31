"""Storibord va animatik.
  python3 board.py board OUTDIR          -> storibord.pdf + sahifalar
  python3 board.py anim OUTDIR song.mp3  -> animatik.mp4 (bitga mos sinov)
"""
import os, subprocess, sys, tempfile
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
import film

HERE = os.path.dirname(os.path.abspath(__file__))
TR = dict(cut='кесиш', flash='оқ чақнаш', zoom='зум-ўтиш', whip='шиддатли сурилиш', shake='силкиниш', spin='айланиб ўтиш',
          slice='қилич кесими', water='сув ўтиши', page='саҳифа', light='нур', fade='қоронғидан')


def font(n, f='M900.ttf'):
    return ImageFont.truetype(os.path.join(HERE, 'fonts', f), n)


def still(i):
    a, b = film.shot_times(i)
    # yozuv to'liq chiqqan payt
    t = a + min((b - a) * .75, .6)
    for s, e, *_ in film.LINES:
        lo, hi = max(a, s + .45), min(b, e) - .04
        if lo <= hi:
            t = min(b - .03, max(lo, a + .3)); break
    return i, Image.fromarray(film.render(t, .5, i)[..., :3])


def wrap(d, txt, f, w):
    out, line = [], ''
    for word in txt.split():
        if d.textlength(line + ' ' + word, font=f) > w and line:
            out.append(line); line = word
        else:
            line = (line + ' ' + word).strip()
    return out + [line]


def board(outdir):
    os.makedirs(outdir, exist_ok=True)
    with Pool(4) as p:
        imgs = dict(p.map(still, range(len(film.SHOTS))))
    cw, ch, cols, rows = 960, 710, 2, 3
    per = cols * rows
    pages = []
    total = (len(film.SHOTS) + per - 1) // per
    for pg in range(total):
        page = Image.new('RGB', (cw * cols + 60, ch * rows + 130), '#14121c')
        d = ImageDraw.Draw(page)
        d.text((30, 24), '«МАН ТОҶИКАМ!»  ·  СТОРИБОРД', font=font(46), fill='#ffd46a')
        d.text((page.width - 30, 34), f'{len(film.SHOTS)} кадр · 117,5 BPM · 52 с · саҳифа {pg + 1}/{total}', font=font(26, 'Oswald.ttf'), fill='#c8c4d8', anchor='ra')
        for k in range(per):
            i = pg * per + k
            if i >= len(film.SHOTS):
                break
            bn, fn, cam, tr, what, move = film.SHOTS[i]
            a, b = film.shot_times(i)
            x, y = 30 + (k % cols) * cw, 100 + (k // cols) * ch
            page.paste(imgs[i].resize((936, 526), Image.LANCZOS), (x + 8, y + 8))
            d.rectangle([x + 8, y + 8, x + 943, y + 533], outline='#f4efe4', width=3)
            d.rectangle([x + 8, y + 8, x + 100, y + 62], fill='#d4152c')
            d.text((x + 54, y + 35), str(i + 1), font=font(32), fill='white', anchor='mm')
            beats = (b - a) / film.BP
            d.text((x + 10, y + 546), f'{a:05.2f} – {b:05.2f} с   ·   {beats:.0f} бит', font=font(26, 'Oswald.ttf'), fill='#ffd46a')
            d.text((x + 940, y + 546), f'ўтиш: {TR[tr]}', font=font(26, 'Oswald.ttf'), fill='#7ae0ff', anchor='ra')
            yy = y + 586
            for ln in wrap(d, what, font(27), 920)[:2]:
                d.text((x + 10, yy), ln, font=font(27), fill='#f4efe4'); yy += 34
            d.text((x + 10, yy + 2), 'Камера: ' + move, font=font(24, 'Oswald.ttf'), fill='#a8a4bc')
        page.save(os.path.join(outdir, f'storibord_{pg + 1:02d}.jpg'), quality=88)
        pages.append(page)
    pages[0].save(os.path.join(outdir, 'storibord.pdf'), save_all=True, append_images=pages[1:], quality=86, resolution=150)
    print(len(film.SHOTS), 'kadr', total, 'sahifa')


FPS = 30


def frame(a):
    n, d = a
    Image.fromarray(film.render(n / FPS, 2 / 3)[..., :3]).save(f'{d}/f{n:05d}.jpg', quality=90)


def anim(outdir, song):
    os.makedirs(outdir, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        with Pool(4) as p:
            p.map(frame, [(n, d) for n in range(int(film.END * FPS))], chunksize=8)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{d}/f%05d.jpg', '-i', song,
                        '-c:v', 'libx264', '-crf', '21', '-maxrate', '3.6M', '-bufsize', '7M', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{outdir}/animatik.mp4'], check=True)


if __name__ == '__main__':
    if sys.argv[1] == 'board':
        board(sys.argv[2])
    else:
        anim(sys.argv[2], sys.argv[3])
