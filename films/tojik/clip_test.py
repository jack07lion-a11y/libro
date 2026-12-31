import sys, math, random, subprocess
sys.path.insert(0, '.')
import skia
from art import *
import film
S = sys.argv[1]
img = skia.Image.open(f'{S}/gen/kurush.png')
T0, DUR, FPS = 23.75, 2.2, 30
for n in range(int(DUR * FPS)):
    a = n / FPS; t = T0 + a
    s = skia.Surface(1280, 720); c = s.getCanvas(); c.scale(2/3, 2/3)
    k = max(0, 1 - a / .28)
    z = 1.06 + .09 * (1 - (1 - a / DUR) ** 2) + .35 * k ** 2 + .018 * math.exp(-((t - film.B0) % film.BP) * 12)
    sh = 18 * math.exp(-a * 7)
    c.save(); c.translate(960 + sh * math.sin(a * 90), 540 + sh * math.cos(a * 70)); c.scale(z, z); c.translate(-960 + 50 * (a / DUR - .5), -540)
    c.drawImageRect(img, skia.Rect(0, 0, 1920, 1080), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    c.restore()
    for i in range(70):
        r = random.Random(i)
        x = (r.uniform(0, 1920) + a * r.uniform(30, 130)) % 1920; y = (r.uniform(0, 1080) - a * r.uniform(40, 170)) % 1080
        glow(c, x, y, r.uniform(7, 20), '#ffd27a', .8)
    for row, (word, y, size) in enumerate((('ВОРИСИ', 350, 190), ('КУРУШАМ', 540, 170))):
        glyphs, total = film._text_path(word, 'black', size, 1490, y)
        for g, (p, px, py, w) in enumerate(glyphs):
            kk = min(1, max(0, (a - .2 - row * .3 - g * .045) / .2))
            if not kk:
                continue
            e = film._ease(kk)
            c.save(); c.translate(px + w / 2, py - size * .35); c.scale(1 + (1 - e) * 1.6, 1 + (1 - e) * 1.6); c.translate(-w / 2, size * .35)
            c.drawPath(p, stroke('#1a0604', 22, kk))
            for d in range(12, 0, -3):
                c.save(); c.translate(d, d); c.drawPath(p, fill('#6a1004', kk)); c.restore()
            sh_ = skia.GradientShader.MakeLinear([(0, -size * .75), (0, 0)], [C('#fff8c8'), C('#ffc53a'), C('#c2720c')])
            c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh_, Alphaf=kk)); c.drawPath(p, stroke('#fff8d0', 2.5, kk))
            c.restore()
    if a < .25:
        c.drawRect(skia.Rect(0, 0, 1920, 1080), fill('#fff6e0', (1 - a / .25) * .9))
    s.makeImageSnapshot().save(f'{S}/clip/f{n:03d}.png', skia.kPNG)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{S}/clip/f%03d.png', '-ss', str(T0), '-t', str(DUR), '-i', f'{S}/song/song.mp3',
                '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', f'{S}/out/kurush_sinov.mp4'], check=True)
