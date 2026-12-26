"""python3 cover.py <outdir> : YouTube 16:9 and Instagram 9:16 covers, composed from finished film frames (no new render)"""
import sys, os, glob, json, numpy as np, cv2, sign
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); O = sys.argv[1]; os.makedirs(O, exist_ok=True); ss = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1)).astype(np.float32); G = lambda x, s: cv2.GaussianBlur(x, (0, 0), s)
def still(k, i):
    f = f'{O}/_{k}_{i}.png'
    if not os.path.exists(f):
        import print as pr; real = sign.sign; sign.sign = lambda I, k=1.: I; P = sorted(glob.glob(f'{D}/../frames/{k}/????.png')); o = json.load(open(f'{D}/../frames/{k}/post.json')); cv2.imwrite(f, pr.finish(pr.clean(P, i, {}), k, i, o, 2560)); sign.sign = real
    return cv2.imread(f).astype(np.float32) / 255
def place(im, w, h, s, x, y):
    A = np.float32([[s, 0, x], [0, s, y]]); z = im if s >= 1 else G(im, .35 / s); return cv2.warpAffine(z, A, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).clip(0, 1)
def gold(im, txt, size, cx, cy, space=.04, depth=1., font='title'):
    """struck gold: height from the distance to the edge, lit from the upper left, with a cast shadow"""
    h, w = im.shape[:2]; f = ImageFont.truetype(f'{D}/fonts/{font}.ttf', size); sp = space * size; ws = [f.getlength(c) for c in txt]; X = cx - (sum(ws) + sp * (len(txt) - 1)) / 2; m = Image.new('L', (w, h)); d = ImageDraw.Draw(m)
    for c, q in zip(txt, ws): d.text((X, cy), c, font=f, fill=255, anchor='ls'); X += q + sp
    m = np.asarray(m, np.float32) / 255; r = size * .045; H = np.minimum(cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5), r) / r; H = G(np.sqrt(1 - (1 - H) ** 2), size * .006) * r; gx, gy = cv2.Sobel(H, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(H, cv2.CV_32F, 0, 1) / 8; n = np.dstack([-gx, -gy, np.full_like(gx, .75)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    l = np.float32([-.45, -.72, .53]); dif = np.clip(n @ l, 0, 1); spec = np.clip(n @ np.float32([-.25, -.45, .86]), 0, 1) ** 26; yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]; v = np.clip((yy * h - (cy - size * .72)) / (size * .72), 0, 1); nz = G(np.random.default_rng(4).normal(0, 1, (h, w)).astype(np.float32), 2.2) * .10
    env = .5 + .5 * np.sin(n[..., 1] * 5.2 + 1.1 + v * 1.6); c = np.float32([.20, .56, .92]) * (.16 + 1.05 * dif + .22 * env + nz * .5)[..., None] + np.float32([.62, .90, 1.]) * (spec * .85)[..., None]; c *= (1.12 - .42 * v)[..., None]
    k = size * depth; sh = np.clip(G(np.roll(m, (int(k * .045), int(k * .03)), (0, 1)), k * .03) * .95 + G(m, k * .16) * .75, 0, 1)[..., None]; im = im * (1 - .90 * sh); return im * (1 - m[..., None]) + np.clip(c, 0, 1) * m[..., None]
def plain(im, txt, size, cx, cy, col, space=.16):
    h, w = im.shape[:2]; f = ImageFont.truetype(f'{D}/fonts/title.ttf', size); sp = space * size; ws = [f.getlength(c) for c in txt]; X = cx - (sum(ws) + sp * (len(txt) - 1)) / 2; x0, x1 = X, 2 * cx - X; m = Image.new('L', (w, h)); d = ImageDraw.Draw(m)
    for c, q in zip(txt, ws): d.text((X, cy), c, font=f, fill=255, anchor='ls', stroke_width=max(1, size // 45), stroke_fill=255); X += q + sp
    m = np.asarray(m, np.float32)[..., None] / 255; im = im * (1 - .85 * np.clip(G(m[..., 0], size * .22) * 1.6, 0, 1)[..., None]); return im * (1 - m) + np.float32(col) * m, x0, x1
def sparks(im, n, seed):
    h, w = im.shape[:2]; r = np.random.default_rng(seed); E = np.zeros_like(im)
    for a, b, c, d in r.random((n, 4)): s = .7 + 4.5 * c ** 5; L = (4 + 16 * c) * w / 2560; t = -1.2 + .8 * d; cv2.line(E, (int(a * w * 16), int(b ** .7 * h * 16)), (int((a * w + L * np.cos(t)) * 16), int((b ** .7 * h + L * np.sin(t)) * 16)), tuple(float(q * (.3 + .7 * d)) for q in (.10, .45, 1.)), max(1, int(s)), cv2.LINE_AA, 4)
    E += 1.6 * G(E, w * .004); return 1 - (1 - im.clip(0, 1)) * (1 - E.clip(0, 1))
def save(im, name, w, h, q):
    y = im @ np.float32([.114, .587, .299]); im = y[..., None] + (im - y[..., None]) * 1.10; b = G(np.clip(im - .72, 0, 1), im.shape[1] * .010); im = 1 - (1 - im.clip(0, 1)) * (1 - (b * .5).clip(0, 1)); im = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA); im = (im + .35 * (im - G(im, 1.1))).clip(0, 1); cv2.imwrite(f'{O}/{name}', (im * 255 + .5).astype(np.uint8), [1, q])
CREAM = (.76, .90, .98); T = still('s29', 12); A = still('s20', 103); PT = 700
def warm(x):
    """lift the shadows a little and calm the red of the fire on the skin"""
    y = (x @ np.float32([.114, .587, .299]))[..., None]; x = y + (x - y) * .80; return (x.clip(0, 1) ** .86 * np.float32([.94, 1.02, 1.07]) * 1.14).clip(0, 1)
def tall(im):
    """sky added above the frame; the cut plume is closed by its own mirrored taper"""
    k = 120; a = cv2.copyMakeBorder(im, k, 0, 0, 0, cv2.BORDER_REFLECT); r = im[2:60].mean(0); r[1120:1430] = np.linspace(r[1115], r[1435], 310); r = G(r[None], 60)[0]; n = PT - k; g = np.random.default_rng(1).normal(0, .006, (n, im.shape[1], 1)).astype(np.float32); q = np.vstack([np.repeat(r[None], n, 0) + g, a]); z = ss((np.arange(PT + 60) - n) / 60.)[:, None, None]; u = np.clip((np.arange(PT + 60) - n - 6) / 120., 0, 1)[:, None]; wd = np.abs(np.arange(im.shape[1])[None] - 1276.) ; wd = np.where(wd < 260, 1 - ss((wd - (4 + 92 * u ** .55)) / 26), 1 - ss((260 - wd) / 1.) * 0)[..., None].astype(np.float32); wd = np.where(u[..., None] >= 1, 1, wd); q[:PT + 60] = (r + (q[:PT + 60] - r) * z * wd); return q.clip(0, 1).astype(np.float32)
def script(im, size, cx, cy, a):
    h, w = im.shape[:2]; m = Image.new('L', (w, h)); ImageDraw.Draw(m).text((cx, cy), sign.TXT, font=ImageFont.truetype(D + '/fonts/sign.ttf', size), fill=255, anchor='mm', stroke_width=1, stroke_fill=255); m = np.asarray(m, np.float32)[..., None] / 255 * a; return im * (1 - m) + np.float32([.45, .72, .95]) * m
def youtube():
    w, h = 2560, 1440; x = np.linspace(0, 1, w, dtype=np.float32)[None, :, None]; y = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    a = place(A, w, h, .92, -330, -20); t = warm(place(T, w, h, 1.18, 470, -40)); m = ss((x - .50 - .10 * (y - .4)) / .16); im = a * (1 - m) + t * m
    im *= 1 - .86 * ss((y - .66) / .16) * (1 - ss((x - .52) / .22)); im = sparks(im, 90, 7)
    im = gold(im, 'AMIR TEMUR', 208, 850, 1235); im, *_ = plain(im, 'CHUMOLI O‘RGATGAN SABOQ', 78, 850, 1358, CREAM, .05); im = script(im, 46, 2325, 66, .9); save(im, 'Amir_Temur_YouTube_16x9.jpg', 1920, 1080, 93)
def insta():
    w, h = 2160, 3840; y = np.linspace(0, 1, h, dtype=np.float32)[:, None, None] * h
    s = 1.24; t = warm(place(tall(T), w, h, s, w / 2 - 1282 * s, 320 - PT * s)); t *= 1 - ss((y - 1800) / 290); t *= .35 + .65 * ss(y / 700)
    top, k = 1935, .83; X = w / 2 - 1215 * k; B = cv2.copyMakeBorder(A, 128, 0, 0, 0, cv2.BORDER_REFLECT); qy, qx = np.mgrid[0:260, 0:2560].astype(np.float32); c = ss((542.6 - np.hypot(qx - 1247.4, qy - 128 - 464.9)) / 6) * (1 - ss((qy - 128) / 70)); fill = B[150:200, 1050:1450].mean((0, 1)); lum = B[:260].mean(2); hole = c * (1 - ss((lum - .5) / .3)); hole = G(hole, 3); B[:260] = B[:260] * (1 - hole[..., None]) + fill * hole[..., None]; a = place(B, w, h, k, X, top - 128 * k); xx = np.arange(w, dtype=np.float32)[None, :, None]; d = np.hypot(xx - (X + 1247.4 * k), y - (top + 464.9 * k)); disc = (1 - ss((d - 531.6 * k) / 26)) ; halo = np.exp(-np.clip(d - 531.6 * k, 0, None) / 130) * ss((y - top + 200) / 500)
    m = np.maximum(disc, ss((y - 2010) / 330)); im = t * (1 - m) + a * m; im = 1 - (1 - im.clip(0, 1)) * (1 - halo * (1 - disc) * np.float32([.30, .24, .20]) * .55)
    im *= 1 - ss((y - 2800) / 260); im = im + np.float32([.010, .012, .018]) * ss((y - 2800) / 260); im = sparks(im, 130, 9)
    im = gold(im, 'AMIR TEMUR', 262, w / 2, 3050); im, *_ = plain(im, 'CHUMOLI O‘RGATGAN SABOQ', 96, w / 2, 3205, CREAM, .05); im = script(im, 120, w / 2, 3330, .75); save(im, 'Amir_Temur_Instagram_9x16.jpg', 1080, 1920, 95)
youtube(); insta()
