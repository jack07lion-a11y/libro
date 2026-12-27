"""Chameleon signature: it has no colour of its own. Each letter takes the picture beneath it and stands a hair lighter (dark ground) or darker (bright ground).
python3 sign.py in.jpg out.jpg"""
import cv2, numpy as np, os, functools
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); TXT = 'X. Jasurbek Egamberdiyevich'
@functools.lru_cache(4)
def mask(w, h, cx=.615, cy=.865, width=.19):
    S = 4; f = ImageFont.truetype(D + '/fonts/sign.ttf', 400); a, b, c, d = f.getbbox(TXT); f = ImageFont.truetype(D + '/fonts/sign.ttf', int(400 * width * w * S / (c - a))); a, b, c, d = f.getbbox(TXT)
    m = Image.new('L', (w * S, h * S)); ImageDraw.Draw(m).text((cx * w * S - (a + c) / 2, cy * h * S - (b + d) / 2), TXT, font=f, fill=255, stroke_width=max(1, int(w * S / 4200)), stroke_fill=255)
    m = np.asarray(m.resize((w, h), Image.LANCZOS), np.float32) / 255; e = np.roll(cv2.GaussianBlur(m, (0, 0), w / 1400), (max(1, w // 1100),) * 2, (0, 1)); ys, xs = np.where(e + m > .01); p = int(w * .03); return m, e, (max(ys.min() - p, 0), min(ys.max() + p, h), max(xs.min() - p, 0), min(xs.max() + p, w))
def sign(I, k=1., **pos):
    """I: uint8 BGR frame"""
    h, w = I.shape[:2]; m, e, (y0, y1, x0, x1) = mask(w, h, **pos); x = I[y0:y1, x0:x1].astype(np.float32) / 255; m, e = m[y0:y1, x0:x1, None], e[y0:y1, x0:x1, None]
    loc = cv2.GaussianBlur(x, (0, 0), w * .010, borderType=cv2.BORDER_REFLECT); L = (loc @ np.array([.114, .587, .299], np.float32))[..., None]; hue = loc / np.maximum(L, .02); hue = .45 + .55 * np.clip(hue, .3, 2.)
    s = np.clip((.70 - L) / .04, -1, 1)                                      # lighter on dark ground, darker on bright
    busy = cv2.GaussianBlur(np.abs(x - loc).mean(2), (0, 0), w * .010)[..., None]
    a = (.052 + .13 * L * (1 - L) + .55 * np.minimum(busy, .10)) * k; y = x - (e * (1 - m)) * a * .45 * s + m * a * s * hue
    o = I.copy(); o[y0:y1, x0:x1] = (np.clip(y, 0, 1) * 255 + .5).astype(np.uint8); return o
if __name__ == '__main__':
    import sys; cv2.imwrite(sys.argv[2], sign(cv2.imread(sys.argv[1])), [1, 96])
