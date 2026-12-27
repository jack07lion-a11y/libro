"""reel2d: 9:16 Reels uchun umumiy asbob: gaz, tutun, olov, teg, hisoblagich, subtitr, Ilm Afzo, yakuniy rang, kadr/render.
Film fayli: from reel2d import *; ... run(frame, N, HERE, T)"""
import sys, os, json, math, subprocess, time, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sk2d import *
AK = os.path.dirname(os.path.abspath(__file__))+'/../films/ak47'; FONTS = AK+'/fonts'; INK = '#0f131d'; W, H, FPS = 1080, 1920, 30
SAM = skia.SamplingOptions(skia.CubicResampler.Mitchell()); LINS = skia.SamplingOptions(skia.FilterMode.kLinear)
def put(cv, p, x=0, y=0, r=0, s=1, sy=None): cv.save(); cv.translate(x, y); cv.rotate(r); cv.scale(s, sy if sy is not None else s); cv.drawPicture(p); cv.restore()
FT = {w: skia.Typeface.MakeFromFile(f'{FONTS}/M{w}.ttf') for w in (700, 800, 900)}
def font(w, s): f = skia.Font(FT[w], s); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def text(cv, s, x, y, size, c='#ffffff', w=800, al='c', a=1., out=None, ow=0):
    f = font(w, size); L = f.measureText(s); x = x-L/2 if al == 'c' else x-L if al == 'r' else x
    if out: q = pt(out, a, ow); cv.drawString(s, x, y, f, q)
    cv.drawString(s, x, y, f, pt(c, a)); return L
def rr(cv, x0, y0, x1, y1, r, p): cv.drawRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r, p)
def blob(cv, L, pal, inkc=None, w=1., dx=-.18, dy=-.25, a=1.):
    """multfilm bulut: doiralar uyumi, tush kontur, ikki qatlam soya. L: (x,y,r)"""
    L = [l for l in L if l[2] > .05]
    if not L: return
    if a < 1: cv.saveLayerAlpha(BIG, int(255*a))
    if inkc:
        for x, y, r in L: cv.drawCircle(x, y, r+w, pt(inkc))
    for x, y, r in L: cv.drawCircle(x, y, r, pt(pal[0]))
    for x, y, r in L: cv.drawCircle(x+r*dx, y+r*dy, r*.74, pt(pal[1]))
    if len(pal) > 2:
        for x, y, r in L: cv.drawCircle(x+r*dx*1.6, y+r*dy*1.6, r*.42, pt(pal[2]))
    if a < 1: cv.restore()
SMK = ('#8d9aa6', '#c3ccd2', '#eef1ee'); HOT = ('#f0702a', '#ffb23e', '#fff2b8'); WARM = ('#d98a4a', '#f3bf7c', '#fff0cf')
def rnd(i, k=0): return (math.sin(i*127.1+k*311.7)*43758.5453) % 1
def gasfill(cv, x0, x1, y0, y1, t, hot=1., a=1., flow=-14, n=None):
    """yopiq joyni to'ldirgan issiq gaz"""
    if x1 <= x0 or a <= .01: return
    cv.saveLayerAlpha(BIG, int(255*a)); cv.save(); cv.clipRect(skia.Rect.MakeLTRB(x0, y0-1, x1, y1+1)); pal = [tuple(sum((int(h[1+2*i:3+2*i], 16)*q for h, q in ((A_, hot), (B_, 1-hot)))) for i in range(3)) for A_, B_ in zip(HOT, WARM)]; hx = ['#%02x%02x%02x' % tuple(int(v) for v in p) for p in pal]
    cv.drawRect(skia.Rect.MakeLTRB(x0, y0-1, x1, y1+1), pt(hx[0])); H = y1-y0; n = n or int((x1-x0)/H*5)+5; L = x1-x0
    for k, (c, r) in enumerate(((hx[1], .30), (hx[2], .15))):
        for i in range(n):
            x = x0+((rnd(i, k)*L+t*flow*(.6+rnd(i, 7))) % (L+H))-H/2; y = y0+H*(.5+.42*math.sin(t*(3+4*rnd(i, 3))+i*2.4+k)); cv.drawOval(skia.Rect.MakeLTRB(x-H*r*2.1, y-H*r, x+H*r*2.1, y+H*r), pt(c))
    cv.restore(); cv.restore()
def star(cv, x, y, R, n, seed, c, ink=None, w=1., k=.42, rot=0):
    P = skia.Path(); q = []
    for i in range(2*n): a = rot+math.pi*i/n; r = R*((.8+.45*rnd(i, seed)) if i % 2 == 0 else k*(.8+.4*rnd(i, seed+1))); q.append(skia.Point(x+r*math.cos(a), y+r*math.sin(a)))
    P.addPoly(q, True)
    if ink: cv.drawPath(P, pt(ink, 1, w*2))
    cv.drawPath(P, pt(c))
def flash(cv, x, y, s, k, seed):
    """og'iz olovi, chapga cho'zilgan"""
    if k >= 1: return
    m = s*(1-k*.5); cv.save(); cv.translate(x, y); cv.drawCircle(-m*.4, 0, m*1.5, pt('#ffcf5a', .55*(1-k), 0, m*.5)); cv.scale(1.7, 1); cv.translate(-m*.42, 0)
    star(cv, 0, 0, m, 9, seed, '#e8481c', '#3a0d06', m*.03); star(cv, m*.08, 0, m*.76, 9, seed, '#ffa12e'); star(cv, m*.14, 0, m*.5, 8, seed+3, '#fff3b4'); cv.restore()
def smoke(cv, x, y, age, s=1., seed=0, vx=-14, vy=-16, n=9, life=2.2, pal=SMK):
    f = age/life
    if f <= 0 or f >= 1: return
    L = []
    for i in range(n): d = eout(f)*(.4+rnd(i, seed)); L.append((x+vx*s*d*1.6+math.sin(age*2+i)*2*s*f, y+vy*s*d*1.5+(rnd(i, seed+2)-.5)*13*s*eout(f), s*(2.4+6*rnd(i, seed+4))*(eout(f*2.2))*(1-ein(f))))
    blob(cv, L, pal, '#26303c', .55*s, a=min(1, 1.6*(1-f)))
def sparks(cv, x, y, age, R=16, n=10, seed=1, c='#fff0a8', w=.7):
    f = age/.35
    if f < 0 or f > 1: return
    for i in range(n): a = 6.283*(i+rnd(i, seed)*.6)/n; r0 = R*(.25+.75*eout(f)); r1 = r0+R*.5*(1-f); cv.drawLine(x+r0*math.cos(a), y+r0*math.sin(a), x+r1*math.cos(a), y+r1*math.sin(a), pt(INK, 1, w*2.1)); cv.drawLine(x+r0*math.cos(a), y+r0*math.sin(a), x+r1*math.cos(a), y+r1*math.sin(a), pt(c, 1, w))
# ---------- teg (qog'oz yorliq)
def tag(cv, s, x, y, t, t0, t1, target, num=None, size=62):
    if t < t0 or t > t1: return
    a = back((t-t0)/.38, 2.2); b = 1-ein((t-(t1-.22))/.22); k = a*b
    if k <= .01: return
    f = font(900, size); L = f.measureText(s); wd = L+64+(76 if num else 0); h = size*1.72; sw = 2.2*math.sin((t-t0)*2.3)-1.5
    if target: g = eout((t-t0-.1)/.35)*b; x2, y2 = x+(target[0]-x)*g, y+(target[1]-y)*g; cv.drawLine(x, y, x2, y2, pt(INK, 1, 12)); cv.drawLine(x, y, x2, y2, pt('#fff1c9', 1, 5.5)); cv.drawCircle(x2, y2, 15*g, pt(INK)); cv.drawCircle(x2, y2, 10*g, pt('#ff8a2a')); cv.drawCircle(x2-3, y2-3, 3.4*g, pt('#fff1c9'))
    cv.save(); cv.translate(x, y); cv.rotate(sw); cv.scale(k, k); R = (-wd/2, -h/2, wd/2, h/2)
    rr(cv, R[0]+9, R[1]+14, R[2]+9, R[3]+14, 16, pt('#05080e', .5)); rr(cv, *R, 16, pt('#f6e3b6')); cv.save(); cv.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*R), 16, 16), True); cv.drawRect(skia.Rect.MakeLTRB(R[0], R[3]-13, R[2], R[3]), pt('#d3b277')); cv.drawRect(skia.Rect.MakeLTRB(R[0], R[1], R[2], R[1]+7), pt('#fff8e0'))
    for i in range(9): yy = R[1]+rnd(i, 5)*h; xx = R[0]+rnd(i, 6)*wd; cv.drawLine(xx, yy, xx+40+60*rnd(i, 8), yy+1, pt('#dcc08a', .7, 2))
    cv.restore(); rr(cv, *R, 16, pt(INK, 1, 6)); x0 = R[0]+32
    if num: cv.drawCircle(x0+26, 0, 34, pt(INK)); cv.drawCircle(x0+26, 0, 28, pt('#d23a26')); text(cv, str(num), x0+26, 15, 43, '#fff6dd', 900); x0 += 76
    cv.drawString(s, x0, size*.36, f, pt('#1c2230')); cv.restore()
# ---------- qadam hisoblagichi (n ta)
def counter(cv, t, on, off, act, secret=None):
    """act: [vaqt] n ta; hozirgi bosqich yonadi. secret: '?' bilan yashirilgan bosqich"""
    a = smooth((t-on)/.4)*(1-smooth((t-off)/.3)); N_ = len(act)
    if a <= .01: return
    n = sum(t >= x for x in act); y = 306-40*(1-a); st = 108; x0 = 500-st*(N_-1)/2; cv.saveLayerAlpha(None, int(255*a)); rr(cv, x0-58, y-49, x0+st*(N_-1)+58, y+49, 49, pt('#0a111c', .8))
    if n > 1: cv.drawLine(x0, y, x0+st*(n-1), y, pt('#38a09a', 1, 9))
    cv.drawLine(x0+st*max(0, n-1), y, x0+st*(N_-1), y, pt('#46566a', .9, 6))
    for i in range(N_):
        x = x0+st*i; cur = i == n-1; r = 30*(1+(.22*math.exp(-(t-act[i])/.25)*math.cos((t-act[i])*14)+.16+.03*math.sin(t*5) if cur else 0)); cv.drawCircle(x, y, r+4.5, pt(INK)); c = '#ff8a2a' if cur else '#38a09a' if i < n else '#33435a'; q = i == secret and i >= n
        cv.drawCircle(x, y, r, pt('#7d2a2a' if q else c)); cv.drawArc(skia.Rect.MakeLTRB(x-r+6, y-r+6, x+r-6, y+r-6), 200, 70, False, pt('#ffffff', .45, 4)); text(cv, '?' if q else str(i+1), x, y+14, 40, '#ffffff' if i < n or q else '#9fb0c2', 900)
    cv.restore()
# ---------- karaoke
SUBS, CH, LN = [], [], []
YORD = ('ва', 'дар', 'ки', 'то', 'аз', 'ба', 'чӣ', 'ин', 'он', 'як', 'ду', 'агар', 'вале', 'дохили', 'яъне', 'мисли', 'гилзаи', 'фишанги', 'қуттии', 'фанари', 'даҳяки', 'саволи', 'хатҳои', 'сӯрохии', 'асои')
SF, SS, SY, SMAX, LH = 900, 74, 1425, 800, 88   # subtitr: vazn, o'lcham, markaz y, eng katta en, qator balandligi
def _w(s): return font(SF, SS).measureText(s)
def _wd(w): return w[0].rstrip('.:' if not w[-1] is True else '.,:')
def _dp(W, cost):
    from functools import lru_cache
    @lru_cache(None)
    def best(i):
        if i == len(W): return 0, ()
        r = (1e9, ())
        for j in range(i+1, len(W)+1):
            c = cost(i, j)
            if c is None: break
            q = best(j)
            if c+q[0] < r[0]: r = (c+q[0], (j,)+q[1])
        return r
    o = []; i = 0
    for j in best(0)[1]: o.append(W[i:j]); i = j
    return o
def _lines(c):
    """bir yoki ikki teng qator"""
    if _w(' '.join(map(_wd, c))) <= SMAX*.92: return [c]
    m = min(range(1, len(c)), key=lambda k: max(_w(' '.join(map(_wd, c[:k]))), _w(' '.join(map(_wd, c[k:]))))+(170 if _wd(c[k-1]).lower() in YORD else 0)) if len(c) > 1 else 1
    return [c[:m], c[m:]] if m < len(c) else [c]
def _chunks():
    out = []; sent = []
    def cost_(W):
        def cost(i, j):
            L = len(' '.join(w[0] for w in W[i:j])); c = (26-L)**2*(1 if L < 26 else .5)+120
            if L > 34 and j > i+1: return None
            if j < len(W): c += 400 if _wd(W[j-1]).lower() in YORD else -160 if W[j-1][0][-1] == ',' else 60
            return c
        return cost
    for w in SUBS:
        sent.append(w)
        if w[0][-1] in '.?!:': out += _dp(sent, cost_(sent)); sent = []
    return out
def load_subs(p): SUBS[:] = json.load(open(p)); CH[:] = [c[:-1]+[list(c[-1])+[True]] for c in _chunks()]; LN[:] = [_lines(c) for c in CH]
def karaoke(cv, t, T):
    """qutisiz multfilm subtitri: so'z aytilganda sakrab chiqadi, aytilayotgani sariq, qolgani oq"""
    for i, c in enumerate(CH):
        a = T(c[0][1])-.07; nx = T(CH[i+1][0][1])-.07 if i+1 < len(CH) else 1e9; b = min(T(c[-1][2])+.45, nx)
        if not a <= t < b: continue
        q = cl((b-t)/.10); L = LN[i]; fw = font(SF, SS); sp = fw.measureText(' ')*1.4
        W = [[fw.measureText(_wd(w)) for w in l] for l in L]; tot = [sum(x)+sp*(len(x)-1) for x in W]; k = min(1, SMAX/max(tot)); vis = smooth((t-a)/.15)*q
        cv.save(); cv.translate(540, SY-10*(1-q)); cv.scale(k, k); hw = max(tot)/2+40; hh = LH*len(L)/2+6
        cv.drawRoundRect(skia.Rect.MakeLTRB(-hw, -hh, hw, hh), 60, 60, pt('#060a12', .50*vis, 0, 38))
        for ps in (0, 1):   # avval hamma kontur, keyin harflar: qo'shni so'z konturi harfni yopmaydi
            for li, l in enumerate(L):
                u = cl((t-a-.05*li)/.22); e = back(u, 1.5); al = cl(u*3)*q; ln_ = .80+.20*e; x = -tot[li]/2; y = (li-(len(L)-1)/2)*LH
                cv.save(); cv.translate(0, y+26*(1-e)); cv.scale(ln_, ln_)
                for w, ww in zip(l, W[li]):
                    t0, t1 = T(w[1])-.03, max(T(w[2]), T(w[1])+.16); on = cl((t-t0)/.07)*(1-cl((t-t1)/.12)); j = t-t0; z = 1+on*(.07+(.10*math.exp(-j/.07)*math.sin(min(j, .4)*22) if j > 0 else 0)); cc = tuple(int(p+(q_-p)*on) for p, q_ in zip((255, 255, 255), (255, 184, 48)))
                    cv.save(); cv.translate(x+ww/2, -5*on); cv.scale(z, z); st = _wd(w); by = SS*.355
                    if ps == 0: g = pt(INK, al, 20); cv.drawString(st, -ww/2, by+6, fw, g); cv.drawString(st, -ww/2, by, fw, g)
                    else: cv.drawString(st, -ww/2, by, fw, pt('#%02x%02x%02x' % cc, al))
                    cv.restore(); x += ww+sp
                cv.restore()
        cv.restore(); return
# ---------- Ilm Afzo belgisi: butun video davomida, imzodek xira
_IA = skia.Image.fromarray(cv2.cvtColor(cv2.imread(AK+'/assets/ilmafzo_white.png', -1), cv2.COLOR_BGRA2RGBA), skia.kRGBA_8888_ColorType)
IAX, IAY, IAK = 62, 800, .40
def ilmafzo(cv):
    cv.saveLayerAlpha(None, int(255*IAK)); w = 196; h = w*372/800; R = skia.Rect.MakeXYWH(IAX, IAY, w, h); so = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
    sh = skia.Paint(ColorFilter=skia.ColorFilters.Blend(col('#0a0e16', .55), skia.BlendMode.kSrcIn), MaskFilter=None, ImageFilter=skia.ImageFilters.Blur(4, 4)); cv.drawImageRect(_IA, R.makeOffset(0, 2), so, sh); cv.drawImageRect(_IA, R, so)
    for k, s in enumerate(('Дар Чин таҳсил кардан мехоҳӣ?', 'Ба Ilm Afzo муроҷиат кун', '@ilmafzo')):
        y = IAY+h+34+31*k; f = font(700, 24); cv.drawString(s, IAX, y+1, f, pt('#0a0e16', .6, 0, 4)); cv.drawString(s, IAX, y, f, pt('#ffffff'))
    cv.restore()
_rg = np.random.default_rng(3)
GR_ = [cv2.resize(cv2.GaussianBlur(_rg.normal(0, 1, (H//2+8, W//2+8)).astype(np.float32), (0, 0), .6), (W, H), interpolation=cv2.INTER_LINEAR)*9+_rg.normal(0, 2.0, (H, W)).astype(np.float32) for _ in range(6)]
yy, xx = np.mgrid[0:H, 0:W]; VIG = (1-.40*np.clip((((xx-540)/760)**2+((yy-860)/1250)**2), 0, 1.6)**1.7).clip(.3, 1).astype(np.float32)[..., None]
def post(a, i):
    s = cv2.resize(a, (W//8, H//8), interpolation=cv2.INTER_AREA).astype(np.float32)/255; g = cv2.GaussianBlur(np.clip(s-.62, 0, 1), (0, 0), 6)*.55; g = cv2.resize(g, (W, H))
    f = a.astype(np.float32); f = 255-(255-f)*(1-g); f *= VIG; f += (GR_[(i//2) % 6]*(.45+f.mean(2)/420))[..., None]; return np.clip(f, 0, 255).astype(np.uint8)

def timemap(gaps, lead=.25):
    """gaps: [(ovoz vaqti, qo'shimcha soniya)] -> T(v)"""
    return lambda v: v+lead+sum(g for a, g in gaps if v > a)
def run(frame, N, HERE, T):
    s = skia.Surface(W, H); c = s.getCanvas()
    def shoot(i): c.resetMatrix(); c.clear(skia.ColorBLACK); c.save(); frame(c, i/FPS); c.restore(); return post(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], i)
    if sys.argv[1] in ('still', 'big'):
        ims = []; bg = sys.argv[1] == 'big'
        for q in sys.argv[3:]:
            tt = T(float(q[1:])) if q[0] == 'v' else float(q); a = shoot(int(tt*FPS)); a = a if bg else cv2.resize(a, (360, 640), interpolation=cv2.INTER_AREA); cv2.putText(a, q, (6, 20), 0, .6, (0, 255, 255), 2); ims.append(a)
        while len(ims) % 6 and not bg: ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2], np.hstack(ims) if bg else np.vstack([np.hstack(ims[i:i+6]) for i in range(0, len(ims), 6)]))
    else:
        n, k = int(sys.argv[2]), int(sys.argv[3]); a, b = N*k//n, N*(k+1)//n; os.makedirs(HERE+'/out/frames', exist_ok=True)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10', '-pix_fmt', 'yuv420p', '-threads', '1', f'{HERE}/out/frames/p{k}.mp4'], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(shoot(i).tobytes())
        p.stdin.close(); p.wait(); print(k, a, b)
# ---------- sahna yordamchilari (2-avlod)
def raster(pic, w, h, k=1., blur=0):
    """Picture -> rasm (fon qatlami, har kadrda tez)"""
    s = skia.Surface(int(w*k), int(h*k)); c = s.getCanvas(); c.scale(k, k); c.drawPicture(pic); a = s.makeImageSnapshot()
    if blur: b = skia.Surface(int(w*k), int(h*k)); b.getCanvas().drawImage(a, 0, 0, LINS, skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur*k, blur*k, skia.TileMode.kClamp))); a = b.makeImageSnapshot()
    return a
def layer(cv, im, w, h, x=0, y=0, z=1., cx=540, cy=960, a=1.):
    """fon qatlami markaz atrofida z marta kattalashadi, (x,y) - parallaks siljish"""
    cv.save(); cv.translate(540, 960); cv.scale(z, z); cv.translate(-cx+x, -cy+y); cv.drawImageRect(im, skia.Rect.MakeXYWH(540-w/2, 960-h/2, w, h), LINS, skia.Paint(Alphaf=a)); cv.restore()
def camera(cv, x, y, z, r=0, ax=540, ay=830): cv.translate(ax, ay); cv.rotate(r); cv.scale(z, z); cv.translate(-x, -y)
def shake(t, L):
    """L: [(vaqt, kuch)]"""
    a = sum(k*math.exp(-(t-b)/.16) for b, k in L if 0 <= t-b < 1.2); return a*math.sin(t*97), a*math.cos(t*83)
def play(cv, t, S):
    """S: [(t0, fn)]; fn(cv, t, lt). Kesishda yengil zarb-zum."""
    i = max(k for k, s in enumerate(S) if t >= s[0]); t0, fn = S[i][:2]; lt = t-t0; z = 1+.07*(1-eout(lt/.32))*(i > 0) if len(S[i]) < 3 else 1; cv.save(); cv.translate(540, 900); cv.scale(z, z); cv.translate(-540, -900); fn(cv, t, lt); cv.restore()
    if i > 0 and lt < .10 and len(S[i]) < 3: cv.drawColor(col('#fff4dc', .30*(1-lt/.10)))
def inset(cv, x, y, r, k, draw, ring='#ffd27a'):
    """yumaloq qo'shimcha oyna (komiks panel)"""
    if k <= .01: return
    r *= back(k, 1.6); cv.drawCircle(x+8, y+16, r+14, pt('#04070c', .5, 0, 12)); cv.drawCircle(x, y, r+16, pt(INK)); cv.drawCircle(x, y, r+9, pt(ring)); cv.save(); cv.clipPath(skia.Path().addCircle(x, y, r), True); draw(cv); cv.restore(); cv.drawCircle(x, y, r, pt(INK, 1, 6))
def coil(cv, x, y0, y1, r, n, w, p=('#1b2130', '#8b9fb5', '#e3f1f5'), horiz=False):
    """prujina: orqa va old o'ramlar"""
    d = (y1-y0)/n; q = (lambda a, b: (b, a)) if horiz else (lambda a, b: (a, b))
    for i in range(n): cv.drawLine(*q(x+r, y0+d*(i+.5)), *q(x-r, y0+d*(i+1)), pt(p[0], 1, w*1.35)); cv.drawLine(*q(x+r, y0+d*(i+.5)), *q(x-r, y0+d*(i+1)), pt('#46546b', 1, w*.7))
    for i in range(n): a, b = q(x-r, y0+d*i), q(x+r, y0+d*(i+.5)); cv.drawLine(*a, *b, pt(p[0], 1, w*1.6)); cv.drawLine(*a, *b, pt(p[1], 1, w)); cv.drawLine(a[0]*.8+b[0]*.2, a[1]*.8+b[1]*.2-(.2*w), a[0]*.45+b[0]*.55, a[1]*.45+b[1]*.55-(.2*w), pt(p[2], 1, w*.35))
def arrow(cv, x, y, r, L, w, c='#ffffff', a=1., ow=6):
    cv.save(); cv.translate(x, y); cv.rotate(r); P = skia.Path(); P.addPoly([skia.Point(*q) for q in ((0, -w/2), (L-w*1.3, -w/2), (L-w*1.3, -w*1.15), (L, 0), (L-w*1.3, w*1.15), (L-w*1.3, w/2), (0, w/2))], True); cv.drawPath(P, pt(INK, a, ow*2)); cv.drawPath(P, pt(c, a)); cv.restore()
def stamp(cv, s, x, y, size, k, c='#ff4a30', r=-7):
    if k <= 0: return
    z = 1+1.2*(1-eout(k*1.4)); cv.save(); cv.translate(x, y); cv.rotate(r); cv.scale(z, z); text(cv, s, 0, size*.36, size, c, 900, a=cl(k*3), out=INK, ow=size*.16); cv.restore()
def cloud_ring(cv, x, y, R, f, seed, pal, inkc, n=26, s=1.):
    """kengayuvchi portlash buluti"""
    if f <= 0 or f >= 1: return
    L = []
    for i in range(n): a = 6.283*rnd(i, seed); d = R*eout(f*1.3)*(.25+.75*rnd(i, seed+1)); L.append((x+d*math.cos(a), y+d*math.sin(a)*.82-R*.25*f, R*(.20+.22*rnd(i, seed+2))*min(1, f*7)*(1-ein(f))*s))
    blob(cv, L, pal, inkc, R*.014, a=min(1, 2.2*(1-f)))
