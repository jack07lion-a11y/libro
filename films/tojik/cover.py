"""Muqova: python3 cover.py OUTDIR  (layers/ tayyor bo'lsin) -> 9x16 va 16x9"""
import os, sys, math, random
import numpy as np, cv2, skia
from PIL import Image
from art import C, P, fill, stroke, glow
import edit2 as E

HERE = os.path.dirname(os.path.abspath(__file__))


def cut(path, box=None):
    a = np.array(Image.open(os.path.join(HERE, path)).convert('RGBA').resize((1920, 1080), Image.LANCZOS))
    if box:
        a = a[box[1]:box[3], box[0]:box[2]]
    ys, xs = np.where(a[..., 3] > 40)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def place(cv, a, cx, top, height, flip=False, rim=(255, 214, 130), fade=0.0, tone=None, shadow=.45):
    """kesmani cv (RGB float) ustiga qo'yadi: soya, oltin hoshiya, pastki so'nish"""
    H, W = cv.shape[:2]
    k = height / a.shape[0]
    a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4)
    if flip:
        a = a[:, ::-1]
    lay = np.zeros((H, W, 4), np.float32)
    x0, y0 = int(cx - a.shape[1] / 2), int(top)
    sx, sy = max(0, -x0), max(0, -y0)
    w, h = min(a.shape[1] - sx, W - max(0, x0)), min(a.shape[0] - sy, H - max(0, y0))
    lay[max(0, y0):max(0, y0) + h, max(0, x0):max(0, x0) + w] = a[sy:sy + h, sx:sx + w]
    al = np.clip(lay[..., 3] / 255, 0, 1)
    rgb = lay[..., :3]
    if fade:
        yy = np.arange(H, dtype=np.float32)[:, None]
        al = al * np.clip((top + height - yy) / (height * fade), 0, 1)
    if tone:
        col, amt = tone
        rgb = rgb * (1 - amt) + np.array(col, np.float32) * amt
    s = cv2.GaussianBlur(al, (0, 0), 28)
    cv *= (1 - shadow * s)[..., None]
    halo = np.clip(cv2.GaussianBlur(al, (0, 0), 9) * 1.5 - al, 0, 1)[..., None]
    cv += halo * np.array(rim, np.float32) * .75
    inner = np.clip(al - cv2.erode(al, np.ones((9, 9))), 0, 1)[..., None]
    rgb = rgb + inner * np.array(rim, np.float32) * .55
    cv[:] = np.clip(rgb, 0, 255) * al[..., None] + cv * (1 - al[..., None])


def draw(cv, fn):
    a = np.zeros((*cv.shape[:2], 4), np.uint8)
    s = skia.Surface(a); fn(s.getCanvas()); s.flushAndSubmit()
    cv[:] = a[..., :3] + cv * (1 - a[..., 3:].astype(np.float32) / 255)


def light(cv, fn):
    """nur: qora qatlamga chizib, ekran usulida qo'shiladi"""
    a = np.zeros((*cv.shape[:2], 4), np.uint8); a[..., 3] = 255
    s = skia.Surface(a); fn(s.getCanvas()); s.flushAndSubmit()
    cv[:] = 255 - (255 - np.clip(cv, 0, 255)) * (1 - a[..., :3].astype(np.float32) / 255)


def waving(a, amp):
    """bayroq kesmasini hilpiratadi, chetini yumshatadi"""
    h, w = a.shape[:2]
    pad = amp * 2
    a = cv2.copyMakeBorder(a, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=0)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
    k = np.clip((xx - pad) / w, 0, 1)
    dy = amp * (.35 + .65 * k) * np.sin(k * 8.5 + .4)
    a = cv2.remap(a, xx, (yy + dy).astype(np.float32), cv2.INTER_CUBIC)
    shade_ = 1 + .2 * np.cos(k * 8.5 + .9)
    a = a.astype(np.float32)
    a[..., :3] = np.clip(a[..., :3] * shade_[..., None], 0, 255)
    a[..., 3] = cv2.GaussianBlur(a[..., 3], (0, 0), 1.5)
    return a.astype(np.uint8)


def background(W, H, num, sun):
    b = np.array(Image.open(os.path.join(HERE, f'layers/k{num:02d}_bg.jpg')))
    k = max(W / b.shape[1], H / b.shape[0])
    b = cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4)
    x = (b.shape[1] - W) // 2
    cv = cv2.GaussianBlur(b[:H, x:x + W], (0, 0), 2.2).astype(np.float32)

    def rays(c):
        rnd = random.Random(4)
        p = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(sun, max(W, H) * .85, [C('#fff2c0', .2), C('#ffd060', 0)]))
        for i in range(22):
            an = i / 22 * 6.283 + rnd.uniform(-.06, .06); w = rnd.uniform(.035, .075)
            c.drawPath(P([sun, (sun[0] + 2800 * math.cos(an - w), sun[1] + 2800 * math.sin(an - w)), (sun[0] + 2800 * math.cos(an + w), sun[1] + 2800 * math.sin(an + w))], smooth=False), p)
        glow(c, sun[0], sun[1], 520, '#ffc860', .45)
    light(cv, rays)
    return cv


def shade(cv, y0, y1, col=(24, 6, 20), amt=.8):
    H = cv.shape[0]
    g = np.clip((np.arange(H, dtype=np.float32) - y0) / (y1 - y0), 0, 1)[:, None, None] * amt
    cv[:] = cv * (1 - g) + np.array(col, np.float32) * g


def sparks(cv, n, seed):
    H, W = cv.shape[:2]

    def f(c):
        rnd = random.Random(seed)
        for i in range(n):
            x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 4.5)
            glow(c, x, y, r * 4, '#ffb040', .45); c.drawCircle(x, y, r * .6, fill('#ffe9b0'))
    light(cv, f)


def title(cv, cx, cy, small, big, maxw, sub=None):
    k = min(1.0, maxw / E.Word('ТОҶИКАМ!', 'tegh', big).w)
    small, big = small * k, big * k

    def f(c):
        w1 = E.Word('МАН', 'tegh', small); w2 = E.Word('ТОҶИКАМ!', 'tegh', big)
        h1, h2 = small, big
        gap = big * .2
        c.save(); c.translate(cx, cy - h2 / 2 - gap - h1 / 2); E.draw_word(c, w1, 'ruby', 'write', 9, 0, 1.1, 1); c.restore()
        # ikki yonida oltin chiziq va romb
        for s in (-1, 1):
            x0 = cx + s * (w1.w / 2 + 34); y = cy - h2 / 2 - gap - h1 / 2
            path = P([(x0, y - 9), (x0 + s * small * 1.7, y), (x0, y + 9)], smooth=False)
            c.drawPath(path, stroke('#2a1002', 9)); c.drawPath(path, fill('#ffc93a'))
        c.save(); c.translate(cx, cy); E.draw_word(c, w2, 'gold', 'write', 9, 0, .7, 2); c.restore()
        E.swash(c, cx, cy + h2 / 2 + 30, w2.w * .44, 'gold', 9, 0)
        if sub:
            w3 = E.Word(sub, 'qalam', small * .56)
            c.save(); c.translate(cx, cy + h2 / 2 + 30 + small * .9); E.draw_word(c, w3, 'ruby', 'write', 9, 0, .4, 3); c.restore()
    draw(cv, f)


def finish(cv, path):
    H, W = cv.shape[:2]
    x = np.clip(cv / 255, 0, 1).astype(np.float32)
    l = (x @ np.array([.2126, .7152, .0722], np.float32))[..., None]
    x = x + .25 * (x * x * (3 - 2 * x) - x); x = l + (x - l) * 1.1
    x = x + (x - cv2.GaussianBlur(x, (0, 0), 1.2)) * .55
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    x *= (1 - .3 * np.clip((xx / W * 2 - 1) ** 2 * .55 + (yy / H * 2 - 1) ** 2 * .6, 0, 1.3) ** 1.7)[..., None]
    Image.fromarray((np.clip(x, 0, 1) * 255 + .5).astype(np.uint8)).save(path, quality=95, subsampling=0)


out = sys.argv[1]
hero = cut('layers/k04_fg.png')
flg = waving(cut('cut/k21.png', (1228, 0, 1920, 520)), 22)
cyrus = cut('layers/k11_fg.png', (0, 0, 1920, 640))
rostam = cut('layers/k03_fg.png', (430, 0, 1300, 700))
king = cut('layers/k02_fg.png')
sino = cut('layers/k14_fg.png')

# 9:16  (muhim narsalar y 240..1680 ichida)
W, H = 1080, 1920
cv = background(W, H, 6, (540, 820))
HAZE = ((255, 182, 128), .2)
place(cv, flg, 540, 90, 640, shadow=.3, fade=.25)
place(cv, king, 200, 440, 500, fade=.45, tone=HAZE)
place(cv, cyrus, 890, 430, 700, fade=.45, tone=((255, 190, 125), .14))
place(cv, rostam, 160, 800, 520, fade=.45, tone=((255, 190, 125), .14))
place(cv, hero, 520, 640, 1290, shadow=.55)
shade(cv, 1230, 1640)
sparks(cv, 70, 7)
title(cv, W / 2, 1480, 120, 220, 940, 'ТОҶИКИСТОН')
finish(cv, f'{out}/muqova_9x16.jpg')

# 16:9
W, H = 1920, 1080
cv = background(W, H, 6, (560, 420))
place(cv, king, 170, 190, 540, fade=.45, tone=HAZE)
place(cv, rostam, 180, 540, 600, fade=.35, tone=((255, 190, 125), .14))
place(cv, cyrus, 1060, 90, 760, fade=.45, tone=((255, 190, 125), .14))
place(cv, hero, 610, 120, 1000, shadow=.55)
g = np.clip((np.arange(W, dtype=np.float32) - 800) / 500, 0, 1)[None, :, None] * .62
cv[:] = cv * (1 - g) + np.array((34, 8, 30), np.float32) * g
place(cv, flg, 1500, 30, 390, shadow=.3)
sparks(cv, 60, 11)
title(cv, 1415, 600, 140, 200, 890, 'ТОҶИКИСТОН')
finish(cv, f'{out}/muqova_16x9.jpg')
