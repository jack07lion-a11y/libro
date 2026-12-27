"""ink2d: qo'lda chizilgan klassik 2D uslub dvigateli (tush chiziq + cel soya + guash fon).
Har narsa shapely shakli; soya va yorug'lik shaklning o'zidan qirqiladi, chiziq qalinligi yorug'likka qarab o'zgaradi."""
import math, re, random
import numpy as np
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.affinity import translate, rotate, scale as sscale
from shapely.ops import unary_union
from shapely.geometry.polygon import orient

def polys(g):
    if g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    return [p for p in getattr(g, 'geoms', []) for p in polys(p)] if hasattr(g, 'geoms') else []

def pts(d, n=18):
    """'M x y L .. Q .. C .. Z' -> nuqtalar"""
    tok = re.findall(r'[MLQC]|-?[\d.]+', d); out = []; i = 0; cmd = 'L'
    def rd(k):
        nonlocal i
        v = [float(t) for t in tok[i:i+2*k]]; i += 2*k
        return [np.array(v[j:j+2]) for j in range(0, 2*k, 2)]
    while i < len(tok):
        if tok[i] in 'MLQC': cmd = tok[i]; i += 1
        if cmd in 'ML': out += rd(1)
        elif cmd == 'Q':
            a = out[-1]; b, c = rd(2)
            out += [(1-t)**2*a+2*t*(1-t)*b+t*t*c for t in np.linspace(0, 1, n)[1:]]
        else:
            a = out[-1]; b, c, e = rd(3)
            out += [(1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*e for t in np.linspace(0, 1, n)[1:]]
    return np.array(out)

def shape(d, r=0):
    p = Polygon(pts(d)).buffer(0)
    return soft(p, r) if r else p
def soft(p, r): return p.buffer(-r).buffer(2*r).buffer(-r)
def rect(x0, y0, x1, y1, r=0):
    b = box(x0, y0, x1, y1)
    return b.buffer(-r).buffer(r) if r else b
def circ(x, y, r): return Point(x, y).buffer(r, 24)
def ell(x, y, a, b, rot=0): return rotate(sscale(Point(0, 0).buffer(1, 24), a, b), rot).__class__(
    rotate(translate(sscale(Point(0, 0).buffer(1, 24), a, b), x, y), rot, origin=(x, y)).exterior.coords)

def noise1(n, rng, step):
    k = max(4, int(n/step)+3); v = np.array([rng.uniform(-1, 1) for _ in range(k)])
    x = np.linspace(0, k-1.001, n); i = x.astype(int); f = x-i; f = f*f*(3-2*f)
    return v[i]*(1-f)+v[i+1]*f

def resample(c, ds):
    c = np.asarray(c, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]
    n = max(3, int(s[-1]/ds)+1); t = np.linspace(0, s[-1], n)
    return np.c_[np.interp(t, s, c[:, 0]), np.interp(t, s, c[:, 1])]

def dpath(g):
    out = []
    for p in polys(g):
        for r in [p.exterior, *p.interiors]:
            out.append('M'+'L'.join(f'{x:.2f} {y:.2f}' for x, y in list(r.coords)[:-1])+'Z')
    return ''.join(out)

class Art:
    def __init__(s, seed=1, u=1.0):
        s.o = []; s.defs = []; s.rng = random.Random(seed); s.k = 0; s.u = u   # u: chiziq birligi
    def raw(s, t): s.o.append(t)
    def fill(s, g, c, op=1, extra=''):
        if g.is_empty: return
        s.o.append(f'<path d="{dpath(g)}" fill="{c}" fill-rule="evenodd"'+(f' opacity="{op}"' if op != 1 else '')+f' {extra}/>')
    def grad(s, stops, x1=0, y1=0, x2=0, y2=1, radial=None, user=False):
        s.k += 1; i = f'g{id(s)%9999}_{s.k}'
        st = ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in [(*t, 1)[:3] if len(t) == 2 else t for t in stops])
        un = ' gradientUnits="userSpaceOnUse"' if user or radial else ''
        s.defs.append(f'<radialGradient id="{i}" cx="{radial[0]}" cy="{radial[1]}" r="{radial[2]}"{un}>{st}</radialGradient>' if radial
                      else f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{un}>{st}</linearGradient>')
        return f'url(#{i})'
    def _runs(s, p, w, c, op=1, extra=''):
        q = np.round(w/(s.u*.11)).astype(int); q = np.maximum(q, 1); i = 0; n = len(p); buf = []
        while i < n-1:
            j = i+1
            while j < n-1 and q[j] == q[i]: j += 1
            buf.append(f'<path d="M'+'L'.join(f'{x:.2f} {y:.2f}' for x, y in p[i:j+1])+f'" stroke-width="{q[i]*s.u*.11:.2f}"/>'); i = j
        s.o.append(f'<g fill="none" stroke="{c}" stroke-linecap="round" stroke-linejoin="round"'+(f' opacity="{op}"' if op != 1 else '')+f' {extra}>'+''.join(buf)+'</g>')
    def ink(s, g, w=1.3, c='#141823', light=(-.25, -.97)):
        """Yopiq kontur: yorug' tomonda ingichka, soya tomonda qalin."""
        for p in polys(g):
            p = orient(p)
            for r in [p.exterior, *p.interiors]:
                q = resample(r.coords, .8*s.u); d = np.roll(q, -1, 0)-np.roll(q, 1, 0)
                nrm = np.c_[d[:, 1], -d[:, 0]]; nrm /= np.hypot(*nrm.T)[:, None]+1e-9
                f = -(nrm@np.array(light)); k = 7
                f = np.convolve(np.r_[f[-k:], f, f[:k]], np.ones(2*k+1)/(2*k+1), 'valid')
                s._runs(q, w*s.u*(.86+.42*f+.13*noise1(len(q), s.rng, 25)), c)
    def stroke(s, d, w=1, c='#141823', a=.0, b=.0, wob=0, op=1, mid=.5, extra=''):
        """Mo'yqalam: a, b - uchlaridagi qalinlik ulushi."""
        q = resample(pts(d) if isinstance(d, str) else d, .8*s.u); n = len(q); t = np.linspace(0, 1, n)
        e = np.where(t < mid, a+(1-a)*np.sin(np.clip(t/mid, 0, 1)*math.pi/2), b+(1-b)*np.sin(np.clip((1-t)/(1-mid), 0, 1)*math.pi/2))
        if wob: q = q+np.c_[noise1(n, s.rng, 18), noise1(n, s.rng, 18)]*wob
        s._runs(q, w*s.u*e*(1+.12*noise1(n, s.rng, 14)), c, op, extra)
    def clip(s, g):
        s.k += 1; i = f'c{id(s)%9999}_{s.k}'
        s.defs.append(f'<clipPath id="{i}"><path d="{dpath(g)}" clip-rule="evenodd"/></clipPath>')
        s.o.append(f'<g clip-path="url(#{i})">')
    def end(s): s.o.append('</g>')
    def cel(s, g, pal, top=1.2, low=3, deep=0, rim=0, dx=0):
        """Asos + yuqori yorug'lik + pastki soya, hammasi shaklning o'zidan qirqilgan."""
        s.fill(g, pal['base'])
        if low: s.fill(g.difference(translate(g, -dx, -low)), pal['shadow'])
        if deep: s.fill(g.difference(translate(g, -dx*.5, -deep)), pal['deep'])
        if top: s.fill(g.difference(translate(g, dx, top)), pal['light'])
        if rim: s.fill(g.difference(translate(g, dx*.4, rim)), pal['spec'])
    def scuffs(s, g, n, c, l=(2, 9), w=.35, op=.6, ang=0):
        x0, y0, x1, y1 = g.bounds
        for _ in range(n):
            x, y = s.rng.uniform(x0, x1), s.rng.uniform(y0, y1); L = s.rng.uniform(*l); a = math.radians(ang+s.rng.gauss(0, 5))
            s.stroke(np.array([[x, y], [x+L*math.cos(a), y+L*math.sin(a)]]), w*s.rng.uniform(.6, 1.4), c, op=op)
    def grain(s, x0, x1, axis, half, n, dark, light, knots=()):
        """Yog'och tomiri: o'q chizig'i bo'ylab oqadi, ko'z atrofida egiladi."""
        for i in range(n):
            v = -half+2*half*(i+s.rng.uniform(.1, .9))/n; a = s.rng.uniform(x0-10, x1-15); b = min(x1+5, a+s.rng.uniform(18, 95))
            xs = np.linspace(a, b, 40); ph = s.rng.uniform(0, 6)
            ys = np.array([axis(x) for x in xs])+v+.7*np.sin(xs*.07+ph)+.35*np.sin(xs*.19+ph*2)
            for kx, kv, kr in knots:
                ky = np.array([axis(x) for x in xs])+kv; dd = ys-ky
                ys = ys+np.where(dd >= 0, 1, -1)*kr*np.exp(-((xs-kx)/(kr*2.6))**2)*np.exp(-np.abs(dd)/(kr*1.7))
            s.stroke(np.c_[xs, ys], s.rng.uniform(.35, 1.0), dark if s.rng.random() < .68 else light, op=s.rng.uniform(.35, .8))
        for kx, kv, kr in knots:
            for f in (.85, .5, .2): s.fill(ell(kx, axis(kx)+kv, kr*1.6*f, kr*.75*f), dark if f != .5 else light, .6)

def svg(w, h, defs, body, filters=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{filters}{"".join(defs)}</defs>{"".join(body)}</svg>'
