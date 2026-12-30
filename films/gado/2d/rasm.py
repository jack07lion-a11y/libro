"""Bitta kadrni chizadi: python3 rasm.py papka [raqamlar]"""
import sys, time, warnings; warnings.filterwarnings('ignore')
from shahar import *
import qum
def kam(pos, tgt, lens=35): G.cam = Cam(pos, tgt, 30); G.cam.f = 1920*lens/36; return G.cam
def yuzga(a, az=12, el=2, sz=60, lens=85, dx=0, dy=0, p=None):
    """aktyor yuziga nisbatan kamera: az yon burchak, el balandlik, sz ko'rinadigan balandlik (sm), dx/dy siljish (kadr ulushi)"""
    t = a.hc if p is None else np.array(p, float); f = 1920*lens/36; d = f*sz/1080; y = math.atan2(a.hf[0], a.hf[2])+math.radians(az); e = math.radians(el); D_ = V(math.sin(y)*math.cos(e), math.sin(e), math.cos(y)*math.cos(e)); c = Cam(t+D_*d, t, 30); o = -c.r*dx*sz*16/9-c.u*dy*sz; return kam(t+D_*d+o, t+o, lens)
def xona(cv, mood='warm', op=False, blur=0): blur_layer(cv, lambda c: (house(c, mood, op, 0), beams(c, mood)), blur)
def yorug(cv, p, r, col=(255, 190, 90), a=.6):
    p = V(*p)
    if -G.cam.v(p)[0, 2] > 10: glow(cv, P2(p)[0], r*float(G.cam.k(p)[0]), col, a)
class B:
    """buyum: chuqurlik nuqtasi va chizish"""
    def __init__(s, p, f, soya=None): s.p = V(*p); s.f = f; s.O = None if soya is None else V(p[0], 0, p[2]); s.soya = soya
    def depth(s): return G.cam.d(s.p)
    def draw(s, cv): s.f(cv)
def chiz(fn, i):
    W, H = 1920, 1080; S = skia.Surface(W, H); cv = S.getCanvas(); LW[0] = 2.2; BOIL[0] = i; W_.clear(); W_['amb'] = (1, 1, 1); d = fn(); F = d.get('fas'); gr = FAS[F][5] if F in FAS else d.get('gr', (1, 1, 1)); roll = d.get('roll', 0)
    if roll: cv.translate(960, 540); cv.rotate(roll); z = 1+abs(roll)*.028; cv.scale(z, z); cv.translate(-960, -540)
    d['bg'](cv); A = [a for a in d.get('A', []) if a is not None]
    if d.get('soya', 1):
        for a in A:
            O = getattr(a, 'O', None)
            if O is None or O[1] > 5 or -G.cam.v(O)[0, 2] < 30: continue
            r = a.soya if hasattr(a, 'soya') else (30*a.sc, 14*a.sc) if isinstance(a, It4) else (52, 30) if a.p.get('h', 91) < 60 else (34, 20); cshadow(cv, O[0], O[2], *r, .45)
    for a in sorted(A, key=lambda a: -a.depth()): a.draw(cv)
    if d.get('old'): d['old'](cv)
    if min(gr) < 1: cv.drawRect(skia.Rect(-400, -400, W+400, H+400), paint([255*min(1, q) for q in gr], mode=MUL))
    if d.get('fx'): d['fx'](cv)
    if d.get('memo'): cv.drawRect(skia.Rect(0, 0, W, H), shp(skia.GradientShader.MakeRadial(skia.Point(960, 540), 1150, [C((255, 246, 214), 0), C((255, 246, 214), .12), C((255, 246, 214), .9)], [0, .55, 1])))
    for t, x, y, z, it, col in d.get('txt', []): f = skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/freefont/FreeSerif%s.ttf' % ('Italic' if it else 'Bold')), z); cv.drawString(t, x-f.measureText(t)/2, y, f, paint(col))
    a = S.toarray(colorType=skia.kRGB_888x_ColorType)[..., :3].copy()
    if d.get('sat', 1) != 1: g = a.mean(2, keepdims=True); a = np.clip(g+(a-g)*d['sat'], 0, 255).astype('u1')
    a = qum.post_fx(a, i*.7, 0, 540, .28, d.get('vig', 1.), tuple(max(1., q) for q in gr))
    if d.get('orzu'):      # xayol kadr ichida: yumshoq qo'shiladi
        fn2, cx, cy, rx, ry, al = d['orzu']; b = chiz(fn2, i); yy, xx = np.mgrid[:H, :W]; m = np.clip(1.35-np.hypot((xx-cx*W)/(rx*W), (yy-cy*H)/(ry*H)), 0, 1); m = (m*m*(3-2*m)*al)[..., None]; a = (a*(1-m)+b*m).astype('u1')
    return a
def frame(i):
    from sahna import SHOTS
    return chiz(SHOTS[i-1]['fn'], i)
if __name__ == '__main__':
    from sahna import SHOTS
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for i in [int(x) for x in sys.argv[2:]] or range(1, len(SHOTS)+1):
        try: cv2.imwrite(f'{out}/{i:02d}.jpg', frame(i)[..., ::-1], [1, 94])
        except Exception:
            import traceback; print('XATO', i, traceback.format_exc()[-700:], flush=True)
