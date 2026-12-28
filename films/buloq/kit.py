"""Chizish yordamchilari: rang, shakl, soya, kontur (hikoya kitobi uslubi, hammasi vektor)."""
import skia, math, random
W, H, FPS = 1920, 1080, 24

def col(h, a=1.0):
    if isinstance(h, int): return h
    if isinstance(h, str):
        h = rgb(h)
    return skia.Color(int(h[0]), int(h[1]), int(h[2]), max(0, min(255, int(a*255))))
def rgb(h):
    h = h.lstrip('#')
    if len(h) == 3: h = ''.join(c*2 for c in h)
    return (int(h[0:2],16), int(h[2:4],16), int(h[4:6],16))
def mix(a, b, t):
    a = rgb(a) if isinstance(a, str) else a; b = rgb(b) if isinstance(b, str) else b
    t = max(0, min(1, t))
    return '#%02x%02x%02x' % tuple(int(x+(y-x)*t) for x, y in zip(a, b))
def dark(c, k=.3): return mix(c, '#2a1430', k)
def lite(c, k=.3): return mix(c, '#fff3d0', k)

def fill(c, a=1.0, blur=0, blend=None, shader=None):
    p = skia.Paint(AntiAlias=True, Color=col(c, a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if blend is not None: p.setBlendMode(blend)
    if shader is not None: p.setShader(shader)
    return p
def stroke(c, w, a=1.0, blur=0, blend=None):
    p = fill(c, a, blur, blend); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
def lin(p0, p1, cols, pos=None, alphas=None):
    cs = [col(c, 1 if alphas is None else alphas[i]) for i, c in enumerate(cols)]
    return skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], cs, pos)
def rad(c, r, cols, pos=None, alphas=None):
    cs = [col(x, 1 if alphas is None else alphas[i]) for i, x in enumerate(cols)]
    return skia.GradientShader.MakeRadial(skia.Point(*c), max(r, .1), cs, pos)

def oval(x, y, rx, ry, rot=0):
    p = skia.Path(); p.addOval(skia.Rect(x-rx, y-ry, x+rx, y+ry))
    if rot:
        m = skia.Matrix(); m.setRotate(rot, x, y); p.transform(m)
    return p
def smooth(pts, closed=True, k=1/6):
    """nuqtalardan silliq (Catmull-Rom) yo'l"""
    p = skia.Path(); n = len(pts)
    p.moveTo(*pts[0])
    last = n if closed else n-1
    for i in range(last):
        p0 = pts[(i-1) % n] if (closed or i > 0) else pts[0]
        p1 = pts[i]; p2 = pts[(i+1) % n]
        p3 = pts[(i+2) % n] if (closed or i+2 < n) else pts[-1]
        p.cubicTo(p1[0]+(p2[0]-p0[0])*k, p1[1]+(p2[1]-p0[1])*k,
                  p2[0]-(p3[0]-p1[0])*k, p2[1]-(p3[1]-p1[1])*k, p2[0], p2[1])
    if closed: p.close()
    return p
def poly(pts, closed=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if closed: p.close()
    return p
def tube(pts, widths, caps=True):
    """o'zgaruvchan qalinlikdagi a'zo (qo'l, oyoq, dum): markaz chizig'i + qalinliklar"""
    n = len(pts); L, R = [], []
    for i in range(n):
        a = pts[max(i-1, 0)]; b = pts[min(i+1, n-1)]
        dx, dy = b[0]-a[0], b[1]-a[1]; d = math.hypot(dx, dy) or 1
        nx, ny = -dy/d, dx/d; w = widths[i]/2
        L.append((pts[i][0]+nx*w, pts[i][1]+ny*w)); R.append((pts[i][0]-nx*w, pts[i][1]-ny*w))
    path = smooth(L + R[::-1], True, 1/7)
    if caps:
        for i in (0, n-1):
            c = skia.Path(); c.addCircle(pts[i][0], pts[i][1], widths[i]/2*.96)
            r = skia.Op(path, c, skia.PathOp.kUnion_PathOp)
            if r is not None: path = r
    return path
def bez(p0, p1, p2, n=9):
    out = []
    for i in range(n):
        t = i/(n-1); u = 1-t
        out.append((u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0], u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1]))
    return out

LIGHT = [1.0, 1.0]   # yorug'lik yo'nalishi (soya ofseti belgisi)
def shape(cv, path, base, line=None, lw=3.0, shade=.22, off=None, hi=.16, inside=None):
    """rangli shakl: to'ldirish + ichki soya (cel) + yorug' chet + rangli kontur. inside(cv): shakl ichidagi naqsh"""
    b = path.computeTightBounds()
    s = off if off is not None else max(3, min(b.width(), b.height())*.14)
    cv.drawPath(path, fill(base))
    cv.save(); cv.clipPath(path, doAntiAlias=True)
    if inside: inside(cv)
    if shade:
        q = skia.Path(); path.offset(-s*.75*LIGHT[0], -s*LIGHT[1], q)
        sh = skia.Op(path, q, skia.PathOp.kDifference_PathOp)
        if sh is not None: cv.drawPath(sh, fill('#3a1a4e', shade, blur=s*.18))
    if hi:
        q = skia.Path(); path.offset(s*.4*LIGHT[0], s*.5*LIGHT[1], q)
        hl = skia.Op(path, q, skia.PathOp.kDifference_PathOp)
        if hl is not None: cv.drawPath(hl, fill('#fff1c4', hi*1.8, blur=s*.14))
    cv.restore()
    if lw: cv.drawPath(path, stroke(line or dark(base, .55), lw))

def rnd(seed): return random.Random(seed)
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def lerp(a, b, t): return a+(b-a)*t
def sm(t): t = clamp(t); return t*t*(3-2*t)
def seg(t, a, b): return clamp((t-a)/max(b-a, 1e-6))
