"""Gaz, olov, tutun, yozuv, teg, hisoblagich va ekran sahnalari."""
from hands import *
FT = {w: skia.Typeface.MakeFromFile(f'{HERE}/fonts/M{w}.ttf') for w in (700, 800, 900)}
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
# ---------- 6 qadam hisoblagichi
def counter(cv, t, on, off, act):
    """act: [(vaqt)] 6 ta; hozirgi bosqich yonadi"""
    a = smooth((t-on)/.4)*(1-smooth((t-off)/.3))
    if a <= .01: return
    n = sum(t >= x for x in act); y = 306-40*(1-a); cv.saveLayerAlpha(None, int(255*a)); rr(cv, 172, y-49, 828, y+49, 49, pt('#0a111c', .8))
    if n > 1: cv.drawLine(230, y, 230+108*(n-1), y, pt('#38a09a', 1, 9))
    cv.drawLine(230+108*max(0, n-1), y, 770, y, pt('#46566a', .9, 6))
    for i in range(6):
        x = 230+108*i; cur = i == n-1; r = 30*(1+(.22*math.exp(-(t-act[i])/.25)*math.cos((t-act[i])*14)+.16+.03*math.sin(t*5) if cur else 0)); cv.drawCircle(x, y, r+4.5, pt(INK)); c = '#ff8a2a' if cur else '#38a09a' if i < n else '#33435a'
        if i == 5 and n < 6: c = '#7d2a2a'
        cv.drawCircle(x, y, r, pt(c)); cv.drawArc(skia.Rect.MakeLTRB(x-r+6, y-r+6, x+r-6, y+r-6), 200, 70, False, pt('#ffffff', .45, 4)); text(cv, '?' if i == 5 and n < 6 else str(i+1), x, y+14, 40, '#ffffff' if i < n or i == 5 else '#9fb0c2', 900)
    cv.restore()
# ---------- karaoke
import json
SUBS = json.load(open(HERE+'/audio/subs.json'))
YORD = ('ва', 'дар', 'ки', 'то', 'аз', 'ба', 'чӣ', 'ин', 'он', 'як', 'ду', 'агар', 'вале', 'дохили', 'гилзаи', 'фишанги', 'қуттии', 'фанари', 'даҳяки', 'саволи', 'хатҳои', 'сӯрохии', 'асои')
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
CH = [c[:-1]+[list(c[-1])+[True]] for c in _chunks()]; LN = [_lines(c) for c in CH]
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
_IA = skia.Image.fromarray(__import__('cv2').cvtColor(__import__('cv2').imread(os.path.dirname(os.path.abspath(__file__))+'/assets/ilmafzo_white.png', -1), __import__('cv2').COLOR_BGRA2RGBA), skia.kRGBA_8888_ColorType)
IAX, IAY, IAK = 62, 800, .40
def ilmafzo(cv):
    cv.saveLayerAlpha(None, int(255*IAK)); w = 196; h = w*372/800; R = skia.Rect.MakeXYWH(IAX, IAY, w, h); so = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
    sh = skia.Paint(ColorFilter=skia.ColorFilters.Blend(col('#0a0e16', .55), skia.BlendMode.kSrcIn), MaskFilter=None, ImageFilter=skia.ImageFilters.Blur(4, 4)); cv.drawImageRect(_IA, R.makeOffset(0, 2), so, sh); cv.drawImageRect(_IA, R, so)
    for k, s in enumerate(('Дар Чин таҳсил кардан мехоҳӣ?', 'Ба Ilm Afzo муроҷиат кун', '@ilmafzo')):
        y = IAY+h+34+31*k; f = font(700, 24); cv.drawString(s, IAX, y+1, f, pt('#0a0e16', .6, 0, 4)); cv.drawString(s, IAX, y, f, pt('#ffffff'))
    cv.restore()
# ---------- narezli stvol ichi (o'q ortidan qarash)
def tunnel(cv, t, u):
    """u 0..1"""
    cv.drawColor(col('#0b0f18')); cx, cy = 500+14*math.sin(t*3), 700+12*math.cos(t*2.3); cv.save(); cv.translate(cx, cy); fl = t*2.4; tw = t*1.9
    Rm = 1500; cv.drawCircle(0, 0, Rm, pt('#46566e'))
    for i in range(26, -1, -1):
        f = ((i+fl) % 27)/27; r = 60*math.exp(f*3.4); g = int(38+120*f**1.2); cv.drawCircle(0, 0, r, pt('#%02x%02x%02x' % (g, int(g*1.15), min(255, int(g*1.4))), .5, 4+16*f))
    rr_ = np.exp(np.linspace(math.log(46), math.log(1500), 60))
    for k in range(4):
        th = k*math.pi/2+tw; A_ = th+1.05*np.log(rr_/46); hw = .30
        def band(o0, o1): q = np.r_[np.c_[rr_*np.cos(A_+o0), rr_*np.sin(A_+o0)], np.c_[rr_*np.cos(A_+o1), rr_*np.sin(A_+o1)][::-1]]; P = skia.Path(); P.addPoly([skia.Point(float(x), float(y)) for x, y in q], True); return P
        cv.drawPath(band(-hw, hw), pt('#1d2638')); cv.drawPath(band(-hw, -hw+.13), pt('#0c111b')); cv.drawPath(band(hw-.06, hw), pt('#8fa5bd')); cv.drawPath(band(hw, hw+.045), pt('#eaf5fa')); cv.drawPath(band(-hw-.03, -hw), pt(INK))
        cv.drawPath(band(-hw+.22, -hw+.27), pt('#33415c'))
    G_ = 60+90*u; cv.drawCircle(0, 0, G_*2.6, pt('#ffe9b0', .35, 0, 60)); cv.drawCircle(0, 0, 62, pt('#fff8e2')); cv.drawCircle(0, 0, 62, pt(INK, 1, 7))
    for i in range(16):
        f = (rnd(i)+t*(1.1+rnd(i, 2))) % 1; a = 6.283*rnd(i, 3)+f*1.2; r = 90*math.exp(f*2.7); cv.drawLine(r*math.cos(a), r*math.sin(a), r*1.22*math.cos(a+.1), r*1.22*math.sin(a+.1), pt('#ffd27a', .85*(1-f*.3), 3+9*f))
    # o'q (orqasidan), aylanadi
    s = 1+.05*math.sin(t*6); cv.scale(s, s); R = 172; cv.drawCircle(10, 18, R+18, pt('#05080e', .45, 0, 16)); cv.drawCircle(0, 0, R+9, pt('#2c1109')); cv.drawCircle(0, 0, R, pt(CU['shadow'])); cv.drawCircle(-10, -14, R-20, pt(CU['base'])); cv.save(); cv.rotate(math.degrees(t*9))
    for k in range(4): cv.save(); cv.rotate(90*k); cv.drawArc(skia.Rect.MakeLTRB(-R+9, -R+9, R-9, R-9), -13, 26, False, pt(CU['deep'], 1, 17)); cv.restore()
    cv.drawArc(skia.Rect.MakeLTRB(-128, -128, 128, 128), 10, 80, False, pt(CU['light'], 1, 15)); cv.drawArc(skia.Rect.MakeLTRB(-128, -128, 128, 128), 200, 50, False, pt(CU['deep'], 1, 11)); cv.drawLine(0, 0, 96, 0, pt('#2c1109', 1, 12)); cv.restore()
    cv.drawCircle(0, 0, 100, pt('#2c1109')); cv.drawCircle(0, 0, 92, pt('#8d95a2')); cv.drawCircle(-9, -12, 74, pt('#b9c2cc')); cv.drawArc(skia.Rect.MakeLTRB(-66, -70, 50, 46), 195, 70, False, pt('#ffffff', .95, 11)); cv.save(); cv.rotate(math.degrees(t*9)); cv.drawLine(-52, 0, 52, 0, pt('#596273', 1, 11)); cv.drawLine(0, -52, 0, 52, pt('#596273', 1, 11)); cv.restore(); cv.restore()
    for k in (0, 180):   # aylanish o'qlari
        cv.save(); cv.translate(cx, cy); cv.rotate(k+math.degrees(t*2.2)); cv.drawArc(skia.Rect.MakeLTRB(-262, -262, 262, 262), 0, 95, False, pt(INK, 1, 32)); cv.drawArc(skia.Rect.MakeLTRB(-262, -262, 262, 262), 0, 95, False, pt('#ff8a2a', 1, 19)); cv.rotate(95); P = skia.Path(); P.addPoly([skia.Point(262-44, -8), skia.Point(262+44, -8), skia.Point(262, 56)], True); cv.drawPath(P, pt(INK, 1, 12)); cv.drawPath(P, pt('#ff8a2a')); cv.restore()
# ---------- o'q va tovush poygasi
def race(cv, t, u):
    cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1300)], [col(c) for c in ('#13233a', '#1f3d5c', '#3a6480', '#7c9f97', '#e8b873', '#e08a4e')], [0, .25, .5, .7, .88, 1.0])))
    for i, (cx_, cy_, s_) in enumerate(((180, 900, 1.2), (760, 1010, 1.6), (420, 380, .8))): cx_ = (cx_+t*60*s_) % 1400-160; blob(cv, [(cx_+k*46*s_, cy_-abs(2-k)*-9*s_, (54-9*abs(2-k))*s_) for k in range(5)], ('#8fa9a4', '#b9c9b4', '#dcdcc0'), None, a=.55)
    for i in range(40): cv.drawCircle(1080*rnd(i), 760*rnd(i, 2), 1.5+2.6*rnd(i, 3), pt('#fff3cf', .35+.4*abs(math.sin(t*3+i))))
    for k, (c, h0, sp, y0) in enumerate((('#4b5a62', 90, 120, 1240), ('#35414b', 130, 260, 1330), ('#1f262e', 100, 620, 1450))):
        P = skia.Path(); P.moveTo(0, 1920); [P.lineTo(x, y0-h0*abs(math.sin((x-t*sp)*.0052*(1+k*.35)+k))-h0*.35*math.sin((x-t*sp)*.017+k*3)) for x in range(0, 1100, 12)]; P.lineTo(1080, 1920); P.close(); cv.drawPath(P, pt(c)); cv.drawPath(P, pt(INK, 1, 6))
    for i in range(26): y = 420+rnd(i)*560; x = 1300-((rnd(i, 4)*1500+t*(2600+1200*rnd(i, 5))) % 1700); L = 120+240*rnd(i, 6); cv.drawLine(1080-x, y, 1080-x+L, y, pt('#fff4d6', .16+.25*rnd(i, 7), 3+4*rnd(i, 8)))
    D = 60+760*eout(u*1.0)**.9 if u < 1 else 820; ox, oy = 960, 700; r = D*.485
    cv.drawCircle(ox, oy, 26, pt('#ffcf5a', .8, 0, 20))
    for k in range(5):
        q = r-k*58
        if q > 12:
            for w, c in ((20, INK), (11, '#7fe0d2')): cv.drawArc(skia.Rect.MakeLTRB(ox-q, oy-q, ox+q, oy+q), 138, 84, False, pt(c, 1-k*.17, w-k*1.4))
    bx = ox-D; cv.save(); cv.translate(bx, oy); cv.scale(13.5, 13.5); cv.rotate(1.2*math.sin(t*20))
    for i in range(5): cv.drawLine(20, -3+i*1.5, 24+9*rnd(i, int(t*15)), -3+i*1.5, pt('#fff0c0', .9, .55))
    for s_ in (-1, 1): P = skia.Path(); P.moveTo(-3, 0); P.quadTo(4, s_*5, 26, s_*15); cv.drawPath(P, pt('#ffffff', .55, .7))
    cv.translate(52, 0); cv.drawPicture(P_BUL); cv.restore()
    a = back((t-race.t0-.1)/.3); cv.save(); cv.translate(max(250, bx+60), 520); cv.scale(a, a); text(cv, 'ТИР', 0, 0, 84, '#ffb23e', 900, out=INK, ow=16); text(cv, '700 м/сония', 0, 58, 50, '#ffffff', 800, out=INK, ow=12); cv.restore()
    a = back((t-race.t0-.45)/.3)
    if a > 0: cv.save(); cv.translate(ox-r+110, 960); cv.scale(a, a); text(cv, 'САДО', 0, 0, 84, '#7fe0d2', 900, out=INK, ow=16); text(cv, '340 м/сония', 0, 58, 50, '#ffffff', 800, out=INK, ow=12); cv.restore()
race.t0 = 0
# ---------- eshik (qiyos)
def door(cv, x, y, k, op, lock):
    """op 0 yopiq .. 1 ochiq; lock 0..1 tamba surilgan"""
    if k <= .01: return
    cv.save(); cv.translate(x, y); cv.scale(k, k); cv.drawCircle(8, 14, 205, pt('#05080e', .5, 0, 9)); cv.drawCircle(0, 0, 203, pt(INK)); cv.drawCircle(0, 0, 194, pt('#f6e3b6')); cv.save(); cv.clipPath(skia.Path().addCircle(0, 0, 186), True); cv.drawColor(col('#5c7f86')); cv.drawRect(skia.Rect.MakeLTRB(-200, 128, 200, 200), pt('#7a4a2c')); cv.drawRect(skia.Rect.MakeLTRB(-200, 128, 200, 136), pt(INK))
    cv.drawRect(skia.Rect.MakeLTRB(-98, -140, 98, 130), pt(INK)); cv.drawRect(skia.Rect.MakeLTRB(-90, -132, 90, 130), pt('#5b2f1c')); cv.drawRect(skia.Rect.MakeLTRB(-76, -118, 76, 130), pt('#ffdf8f'))
    if op > 0: cv.save(); cv.translate(20, 60); cv.scale(3, 3); cv.rotate(-90); cv.translate(26, 0); cv.drawPicture(P_CASE); cv.restore()
    w = 152*math.cos(op*1.25); sk = 34*math.sin(op*1.25); P = skia.Path(); P.addPoly([skia.Point(-76, -118), skia.Point(-76+w, -118-sk), skia.Point(-76+w, 130+sk*.4), skia.Point(-76, 130)], True); cv.drawPath(P, pt('#c65f26')); cv.save(); cv.clipPath(P, True)
    for i in range(1, 4): cv.drawLine(-76+w*i/4, -160, -76+w*i/4, 170, pt('#8a3315', 1, 6))
    cv.drawRect(skia.Rect.MakeLTRB(-76, -160, -76+w*.09, 170), pt('#ea9245')); cv.restore(); cv.drawPath(P, pt(INK, 1, 7))
    kx = -76+w*.84; cv.drawCircle(kx, 14, 13, pt(INK)); cv.drawCircle(kx, 14, 8, pt('#ffd56b'))
    if op < .05: bx = -30+62*lock; rr(cv, bx, -40, bx+104, -14, 9, pt(INK)); rr(cv, bx+6, -34, bx+98, -20, 6, pt('#98a2b6')); rr(cv, 82, -50, 104, -4, 5, pt(INK)); rr(cv, 87, -45, 99, -9, 3, pt('#596980'))
    cv.restore(); cv.restore()
# ---------- sekundomer
def watch(cv, x, y, k, p):
    cv.save(); cv.translate(x, y); cv.scale(k, k); cv.drawCircle(12, 20, 250, pt('#05080e', .5, 0, 12)); rr(cv, -34, -318, 34, -236, 12, pt(INK)); rr(cv, -25, -309, 25, -236, 8, pt('#dfa236')); cv.save(); cv.rotate(38); rr(cv, -24, -292, 24, -236, 8, pt(INK)); rr(cv, -16, -284, 16, -236, 6, pt('#a8681c')); cv.restore()
    cv.drawCircle(0, 0, 252, pt(INK)); cv.drawCircle(0, 0, 243, pt('#a8681c')); cv.drawCircle(-5, -7, 233, pt('#dfa236')); cv.drawCircle(-8, -11, 220, pt('#ffd56b')); cv.drawCircle(0, 0, 207, pt(INK)); cv.drawCircle(0, 0, 200, pt('#f8efd2')); cv.drawArc(skia.Rect.MakeLTRB(-190, -190, 190, 190), 20, 130, True, pt('#e8d8ac'))
    if p > 0: cv.drawArc(skia.Rect.MakeLTRB(-190, -190, 190, 190), -90, 36*p, True, pt('#ff8a2a'))
    for i in range(50): a = math.radians(i*7.2-90); r = 162 if i % 5 == 0 else 176; cv.drawLine(r*math.cos(a), r*math.sin(a), 190*math.cos(a), 190*math.sin(a), pt('#1c2230', 1, 7 if i % 5 == 0 else 3))
    cv.save(); cv.rotate(36*p); cv.drawLine(0, 40, 0, -172, pt(INK, 1, 15)); cv.drawLine(0, 38, 0, -168, pt('#d23a26', 1, 8)); cv.restore(); cv.drawCircle(0, 0, 18, pt(INK)); cv.drawCircle(0, 0, 11, pt('#ffd56b')); text(cv, '0,1', 0, 128, 96, '#1c2230', 900); cv.restore()
# ---------- tezlik o'lchagich
def speedo(cv, t, val, a):
    if a <= .01: return
    cv.saveLayerAlpha(None, int(255*a)); s = f'{int(round(val))}'; j = 3*math.sin(t*50)*(val/700); rr(cv, 130, 402, 870, 604, 38, pt('#0a111c', .74)); text(cv, s, 480+j, 542, 146, '#ffb23e' if val > 340 else '#ffffff', 900, 'r'); text(cv, 'метр дар', 500, 488, 48, '#dfe6ee', 800, 'l'); text(cv, 'як сония', 500, 543, 48, '#dfe6ee', 800, 'l')
    rr(cv, 190, 565, 810, 585, 10, pt('#33435a')); rr(cv, 190, 565, 190+620*val/700, 585, 10, pt('#ff8a2a')); cv.restore()
