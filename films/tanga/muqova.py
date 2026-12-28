"""Cover from finished frames, nothing is rendered.  python3 muqova.py hand_frame.png(1440x2560, tiniq.py of frame 60) burst_frame.png out.jpg"""
import sys, os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920; R = os.path.dirname(os.path.abspath(__file__)) + '/../../src/fonts/'; I = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
a = cv2.resize(cv2.imread(sys.argv[1]), (W, H), interpolation=cv2.INTER_AREA); s = cv2.resize(a, (540, 960)); y = cv2.cvtColor(cv2.bilateralFilter(s, 9, 30, 9), cv2.COLOR_BGR2YCrCb).astype(int)
q = (y[..., 1] - y[..., 2] > 19).astype(np.uint8); cv2.ellipse(q, (278, 378), (156, 120), 4, 0, 360, 1, -1); P = lambda L: (np.array(L) * 540 / 660).astype(np.int32)
cv2.fillPoly(q, [P([(60, 330), (140, 375), (160, 400), (340, 330), (430, 320), (520, 420), (560, 400), (640, 400), (660, 420), (660, 650), (630, 700), (610, 720), (640, 780), (600, 940), (300, 940), (0, 900), (0, 340)])], 1)
cv2.fillPoly(q, [P([(470, 582), (425, 612), (385, 645), (350, 690), (326, 728), (345, 733), (372, 705), (440, 650), (462, 625)])], 0)
n, l, st, _ = cv2.connectedComponentsWithStats(q); q = np.uint8(l == 1 + st[1:, 4].argmax()) * 255; q = cv2.GaussianBlur(cv2.resize(cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((5, 5))), (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 4); q = np.clip((q.astype(np.float32) - 145) / 70, 0, 1)
DY = 600; hand = np.zeros((H, W, 3), np.float32); m = np.zeros((H, W), np.float32); hand[DY:] = a[:H - DY]; m[DY:] = q[:H - DY]
b = cv2.imread(sys.argv[2]); Z = 1.2; b = cv2.copyMakeBorder(b, 0, 300, 0, 0, cv2.BORDER_REFLECT); b = cv2.warpAffine(b, np.float32([[Z, 0, 540 - 600 * Z], [0, Z, 930 - 1220 * Z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
yy, xx = np.mgrid[:H, :W].astype(np.float32); g = b.mean(2, keepdims=True); raw = b.copy()
b = 255 * np.clip((b * .8 + g * .2) / 255, 0, 1) ** 1.35 * np.float32([1.08, .98, .90]); b *= 1.12 - .5 * np.clip(np.hypot((xx - 540) / 760, (yy - 930) / 1100), 0, 1.2)[..., None] ** 1.6; b *= 1 - .50 * np.exp(-((yy - 470) / 250) ** 4)[..., None]
b += np.float32([60, 120, 190]) * .5 * np.exp(-((xx - 540) / 330) ** 2 - ((yy - 900) / 260) ** 2)[..., None]      # warm glow out of the bucket
def text(rows):
    t = Image.new('L', (W, H)); d = ImageDraw.Draw(t); out = []
    for s, f, size, y, wmax in rows:
        while True:
            F = ImageFont.truetype(f, size)
            if d.textlength(s, F) <= wmax: break
            size -= 2
        d.text((540, y), s, font=F, fill=255, anchor='ms', stroke_width=int('sign' in f))
    return np.asarray(t, np.float32) / 255
def lay(b, t, top, bot, y0, y1):
    sh = cv2.GaussianBlur(t, (0, 0), 16); b = b * (1 - .85 * np.clip(sh * 1.5, 0, 1))[..., None]; k = np.clip((yy - y0) / (y1 - y0), 0, 1)[..., None]; c = np.float32(top)[::-1] * (1 - k) + np.float32(bot)[::-1] * k
    e = np.clip(t - np.roll(t, 3, 0), 0, 1)[..., None]; return b * (1 - t[..., None]) + (c + 60 * e) * t[..., None]
b = lay(b, text([('1 TA TANGA TASHLADIM', I, 92, 395, 900)]), (255, 255, 255), (225, 228, 232), 320, 395)
b = lay(b, text([('11 000 TA', I, 230, 590, 930)]), (255, 236, 150), (238, 150, 28), 430, 590)
b = lay(b, text([('QAYTIB CHIQDI', I, 130, 710, 900)]), (255, 236, 150), (238, 150, 28), 610, 710)
sh = cv2.GaussianBlur(m, (0, 0), 28); b *= (1 - .6 * sh)[..., None]; h = 255 * np.clip(hand / 255 * 1.04, 0, 1) ** 1.18; gm = (gl := np.clip(1.5 - 1.5 * np.hypot((xx - 556) / 440, (yy - 1356) / 345) ** 4, 0, 1))[..., None]; dt = hand - cv2.GaussianBlur(hand, (0, 0), 12); hc = 255 * (hand / 255) ** 1.9 * np.float32([.86, .9, .93]) + 1.1 * dt; h = h * (1 - gm) + np.clip(hc, 0, 250) * gm; h *= (1 - .45 * np.clip((yy - 1500) / 420, 0, 1))[..., None]; b = b * (1 - m[..., None]) + h * m[..., None]
b = lay(b, text([('X. Jasurbek Egamberdiyevich', R + 'sign.ttf', 72, 1650, 640)]), (255, 240, 205), (255, 225, 170), 1600, 1670)
bl = cv2.GaussianBlur(np.maximum(b - 200, 0), (0, 0), 14); b = np.clip(b + (.5 - .35 * m[..., None]) * bl, 0, 255).astype(np.uint8); cv2.imwrite(sys.argv[3], b, [1, 95])
