"""arm2d: mushakli, bo'g'imli 2D qo'l (yelka-tirsak-bilak-barmoqlar). Har kadrda chiziladi: barmoqlar bukiladi, mushak taranglashadi, yorug'lik doim tepadan-chapdan.
arm(cv, STYLE, wrist, hand_ang, elbow, shoulder, pose, s, flip, flex, layer)   layer: 'all' | 'under' (faqat barmoqlar) -> buyum -> 'over' (kaft orqasi+bosh barmoq) | 'base' (kaft tomoni) -> buyum -> wrap()
Holatlar: POSE[...], oraliq holat: mixp('open','grip',k)."""
from reel2d import *
from shapely.ops import unary_union as UU
from scipy.interpolate import PchipInterpolator as PCH
def V(x, y): return np.array([x, y], float)
def rotv(v, a): c, s = math.cos(a), math.sin(a); return np.array([v[0]*c-v[1]*s, v[0]*s+v[1]*c])
def hexmix(a, b, k): return '#'+''.join('%02x' % int(int(a[i:i+2], 16)*(1-k)+int(b[i:i+2], 16)*k) for i in (1, 3, 5))
# ---------- teri va kiyim
SOLDIER = dict(skin=dict(deep='#5d2a1c', shadow='#a45a3a', base='#d98e62', light='#f4b98a', spec='#ffe3c2', rim='#8fb3a0'), ink='#2a0f0a', cloth=dict(deep='#1f2a1a', shadow='#36472b', base='#566b3e', light='#7f9559', spec='#b9c98d'), gear='glove', hair=0, blot='#3e5230')
TANKER = dict(skin=dict(deep='#43200f', shadow='#7d4524', base='#b06c3d', light='#d6975f', spec='#ffd9a4', rim='#6fa3c8'), ink='#200c05', cloth=dict(deep='#0e1a26', shadow='#1b3143', base='#2f5068', light='#55809a', spec='#a9cbd8'), gear='oil', hair=.5, blot='#e8edf0')
COWBOY = dict(skin=dict(deep='#6e2412', shadow='#b4532f', base='#e08a58', light='#fbb983', spec='#fff0cf', rim='#ff8d4a'), ink='#350d06', cloth=dict(deep='#4a0f12', shadow='#7d1d1c', base='#b2352b', light='#dc6448', spec='#ffb58c'), gear='cuff', hair=1, blot='#7d1d1c')
LEATH = dict(deep='#2f150a', shadow='#5a2c14', base='#8a4a22', light='#bd7a3d', spec='#f2c27f'); GLOVE = dict(deep='#12170f', shadow='#242d1c', base='#3d4a2c', light='#64744a', spec='#a7b782')
# ---------- barmoq holatlari. f: [(asos x,y), (3 burchak), (3 uzunlik ko'paytmasi), tirnoq] ko'rsatkich..jimjiloq; t: bosh barmoq
L3 = [(40, 27, 22), (44, 30, 23), (41, 28, 22), (33, 22, 19)]; R4 = [(14.5, 13, 11.6, 9.6), (15, 13.4, 12, 10), (14.3, 12.8, 11.4, 9.5), (12.5, 11, 9.8, 8.2)]
def P_(f, t, palm=1., back=1): return dict(f=f, t=t, palm=palm, back=back)
POSE = dict(
    open=P_([((96, -36), (-14, -10, -6), (1, 1, 1), 1), ((102, -12), (-3, 0, 2), (1, 1, 1), 1), ((98, 13), (6, 9, 10), (1, 1, 1), 1), ((88, 36), (18, 22, 22), (1, 1, 1), 1)], ((34, -40), (-62, -40, -28), (1, 1, 1), 1)),
    relax=P_([((94, -34), (2, 26, 40), (1, 1, 1), 1), ((101, -11), (10, 36, 52), (1, 1, 1), 1), ((96, 13), (18, 46, 62), (1, 1, 1), 1), ((85, 34), (28, 56, 70), (1, 1, 1), 1)], ((32, -38), (-40, -8, 12), (1, 1, 1), 1)),
    # musht: qo'l orqasi ko'rinadi, barmoqlar pastga bukilgan
    fist=P_([((92, -34), (8, 96, 176), (.95, .8, .5), 0), ((99, -11), (10, 100, 178), (1, .82, .5), 0), ((95, 12), (12, 104, 180), (.98, .82, .5), 0), ((84, 33), (16, 108, 184), (1, .82, .5), 0)], ((36, -34), (-14, 34, 62), (1, 1, .95), 1)),
    # chimchilash: ko'rsatkich va bosh barmoq uchi uchrashadi (~ (150,-20))
    pinch=P_([((92, -28), (-16, 28, 66), (1, 1, 1), 1), ((97, -6), (4, 66, 128), (1, 1, .9), 0), ((92, 14), (14, 82, 146), (1, 1, .85), 0), ((81, 32), (24, 94, 156), (1, 1, .85), 0)], ((40, -22), (22, 8, -14), (1.2, 1.35, 1.2), 1)),
    # ko'rsatkich cho'zilgan
    point=P_([((94, -32), (-4, 2, 4), (1.05, 1.05, 1.05), 1), ((98, -8), (10, 92, 170), (.95, .85, .6), 0), ((93, 14), (14, 98, 174), (.95, .85, .6), 0), ((82, 33), (18, 104, 178), (.95, .85, .6), 0)], ((38, -28), (6, 38, 60), (1.05, 1.05, 1), 1)),
    # buyumni o'rab ushlash: barmoqlar buyum ustidan chiqadi (front qatlam)
    grip=P_([((88, -40), (4, 62, 120), (1, 1.02, .9), 1), ((96, -16), (2, 60, 118), (1.05, 1.05, .9), 1), ((93, 9), (0, 58, 116), (1.02, 1.05, .9), 1), ((82, 32), (0, 56, 112), (1, 1.05, .9), 1)], ((34, -42), (-34, 14, 44), (1.1, 1.1, 1.05), 1)),
)
def mixp(a, b, k):
    a = POSE[a] if isinstance(a, str) else a; b = POSE[b] if isinstance(b, str) else b; k = cl(k); m = lambda p, q: tuple(x+(y-x)*k for x, y in zip(p, q))
    g = lambda u, v: (m(u[0], v[0]), m(u[1], v[1]), m(u[2], v[2]), (u if k < .5 else v)[3])
    return dict(f=[g(u, v) for u, v in zip(a['f'], b['f'])], t=g(a['t'], b['t']), palm=1, back=(a if k < .5 else b)['back'])
def tweak(p, i, da=(0, 0, 0), k=1.):   # bitta barmoqni qimirlatish; i=4 bosh barmoq
    p = POSE[p] if isinstance(p, str) else p; q = dict(p); q['f'] = list(p['f']); u = p['t'] if i == 4 else p['f'][i]; w = (u[0], tuple(x+y*k for x, y in zip(u[1], da)), u[2], u[3])
    if i == 4: q['t'] = w
    else: q['f'][i] = w
    return q
# ---------- chizish (skia, tez)
def _cel(cv, g, p, ink, w, s, low=5, top=2.2, deep=0, rim=0, outline=True, base=None):
    """tush kontur (soyada qalin) + 5 tonli cel"""
    if g.is_empty: return
    P = pathof(g)
    if outline: cv.save(); cv.translate(.18*w, .42*w); cv.drawPath(P, pt(ink, 1, w*1.7)); cv.restore(); cv.drawPath(P, pt(ink, 1, w*1.35))
    cv.drawPath(P, pt(base or p['base'])); cv.save(); cv.clipPath(P, True)
    def band(dx, dy, c, a=1.): cv.save(); Q = skia.Path(P); Q.offset(dx, dy); cv.clipPath(Q, skia.ClipOp.kDifference, True); cv.drawPath(P, pt(c, a)); cv.restore()
    if low: band(-low*.35*s, -low*s, p['shadow'])
    if deep: band(-deep*.35*s, -deep*s, p['deep'], .8)
    if rim: band(-rim*.8*s, -rim*.55*s, p['rim'], .75)
    if top: band(top*.45*s, top*s, p['light'])
    cv.restore()
def tap(cv, q, w, c, a=1., e0=.05, e1=.05, mid=.5):
    """uchi ingichka mo'yqalam chizig'i"""
    q = np.asarray(q, float); n = len(q); t = np.linspace(0, 1, n); e = np.where(t < mid, e0+(1-e0)*np.sin(np.clip(t/mid, 0, 1)*math.pi/2), e1+(1-e1)*np.sin(np.clip((1-t)/(1-mid), 0, 1)*math.pi/2))*w/2; d = np.gradient(q, axis=0); m = np.c_[-d[:, 1], d[:, 0]]; m /= np.hypot(*m.T)[:, None]+1e-9
    P = skia.Path(); P.addPoly([skia.Point(float(x), float(y)) for x, y in np.r_[q+m*e[:, None], (q-m*e[:, None])[::-1]]], True); cv.drawPath(P, pt(c, a))
def bez(a, b, c, n=12): t = np.linspace(0, 1, n)[:, None]; return (1-t)**2*np.asarray(a)+2*t*(1-t)*np.asarray(b)+t*t*np.asarray(c)
def _caps(ps, rs): return UU([UU([Point(*a).buffer(ra, 10), Point(*b).buffer(rb, 10)]).convex_hull for a, b, ra, rb in zip(ps, ps[1:], rs, rs[1:])])
def _finger(cv, X, st, f, L, R, s, w, first=0, thumb=False, flip=1, skin=None):
    p = st['skin'] if skin is None else skin; b, an, k, nail = f; q = [V(*b)]; A_ = [math.radians(a) for a in an]
    for a, l, m in zip(A_, L, k): q.append(q[-1]+l*m*V(math.cos(a), math.sin(a)))
    ps = [X(v) for v in q]; r = [x*s for x in R]; i0 = first
    g = _caps(ps[i0:], r[i0:]); [g := g.union(Point(*ps[i]).buffer(r[i]*1.07, 10)) for i in range(max(1, i0), 3)]; g = g.buffer(2*s, 6).buffer(-2*s, 6); _cel(cv, g, p, st['ink'], w, s, 5.4, 2.6, 2.4, 1.4)
    cv.save(); cv.clipPath(pathof(g), True)
    for i in range(max(1, i0), 3):   # bo'g'im burmalari
        d = ps[i]-ps[i-1]; d /= np.hypot(*d)+1e-9; e = ps[i+1]-ps[i]; e /= np.hypot(*e)+1e-9; u = d+e; u /= np.hypot(*u)+1e-9; m = V(-u[1], u[0]); rr_ = r[i]
        for o in (-.22, .12): c = ps[i]+u*rr_*o; tap(cv, bez(c-m*rr_*.62, c+u*rr_*.22, c+m*rr_*.62), 1.9*s, p['deep'], .75)
        cv.drawCircle(*map(float, ps[i]-V(.12, .34)*rr_), rr_*.30, pt(p['spec'], .55, 0, rr_*.12))
    if nail:   # tirnoq: uchki bo'g'im ustida
        d = ps[3]-ps[2]; a = math.degrees(math.atan2(d[1], d[0])); n = V(-d[1], d[0])/(np.hypot(*d)+1e-9); n = n if n[1] < 0 else -n; c = ps[3]+n*r[3]*.30+d/(np.hypot(*d)+1e-9)*r[3]*.22
        N = translate(rotate(sscale(Point(0, 0).buffer(1, 10), r[3]*.72, r[3]*.52), a, origin=(0, 0)), *c); cv.drawPath(pathof(N), pt(p['deep'], .9, 2*s)); cv.drawPath(pathof(N), pt(hexmix(p['spec'], '#e8a48a', .35))); cv.save(); cv.clipPath(pathof(N), True); cv.drawPath(pathof(translate(N, -r[3]*.12, -r[3]*.22)), pt('#fff4e2', .85)); cv.restore()
    cv.restore(); return ps
def _limb(cv, st, A, B, prof, s, w, muscles, veins=(), pal=None, sepw=2.6):
    """A->B a'zo. prof: [(t, tepa, past)], muscles: [(t0, t1, v0, v1, bo'rtish)] v - eniga -1..1"""
    p = pal or st['skin']; A, B = V(*A), V(*B); d = B-A; Ln = np.hypot(*d); d = d/Ln; n = V(-d[1], d[0]); n = n if n[1] > 0 else -n   # n doim pastga
    ts = [q[0] for q in prof]; fu, fd = PCH(ts, [q[1] for q in prof]), PCH(ts, [q[2] for q in prof]); up = lambda t: float(fu(cl(t)))*s; dn = lambda t: float(fd(cl(t)))*s; tt = np.linspace(0, 1, 26)
    pt_ = lambda t, v: A+d*Ln*t+n*(v*(dn(t) if v > 0 else up(t)))
    g = Polygon([pt_(t, -1) for t in tt]+[pt_(t, 1) for t in tt[::-1]]).buffer(0).union(Point(*A).buffer(min(up(0), dn(0)), 16)); g = g.buffer(-3*s).buffer(8*s).buffer(-5*s)
    _cel(cv, g, p, st['ink'], w, s, 15, 5, 6, 3.4); cv.save(); cv.clipPath(pathof(g), True)
    for t0, t1, v0, v1, b in muscles:   # har mushak alohida bo'rtiq
        u = np.linspace(0, 1, 18); c = (v0+v1)/2; h = abs(v1-v0)/2*np.sin(np.pi*u**.8)**.75; T_ = t0+(t1-t0)*u; M = Polygon([pt_(t, c-x) for t, x in zip(T_, h)]+[pt_(t, c+x) for t, x in zip(T_[::-1], h[::-1])]).buffer(0)
        if M.is_empty: continue
        P = pathof(M); cv.save(); cv.clipPath(P, True); cv.drawPath(P, pt(hexmix(p['base'], p['light'], .28*b))); cv.save(); Q = skia.Path(P); Q.offset(-2*s, -8*s*b); cv.clipPath(Q, skia.ClipOp.kDifference, True); cv.drawPath(P, pt(p['shadow'])); cv.restore(); cv.save(); Q = skia.Path(P); Q.offset(2*s, 6*s*b); cv.clipPath(Q, skia.ClipOp.kDifference, True); cv.drawPath(P, pt(p['light'])); cv.restore(); cv.restore()
        lo = np.array([pt_(t, c+x*(1 if n[1] > 0 else -1)) for t, x in zip(T_, h)]); tap(cv, lo[1:-3], sepw*s*(.7+.5*b), st['ink'], .82, .02, .02, .45)
        hi = np.array([pt_(t, c-x*.55) for t, x in zip(T_, h)]); tap(cv, hi[4:11], 4.2*s*b, p['spec'], .5)
    for V_ in veins:
        q = np.array([pt_(a, b) for a, b in V_]); q = resample(np.r_[[q[0]], [(q[i]+q[i+1])/2 for i in range(len(q)-1)], [q[-1]]], 4*s) if len(q) > 1 else q; q = np.apply_along_axis(lambda c: np.convolve(np.r_[[c[0]]*3, c, [c[-1]]*3], np.ones(7)/7, 'valid'), 0, q)
        tap(cv, q+[.8*s, 2.2*s], 3.8*s, p['shadow'], .95); tap(cv, q, 3*s, p['light'], .8)
    if st['hair']:
        for i in range(int(46*st['hair'])):
            t = .08+.84*rnd(i, 1); v = -.95+1.6*rnd(i, 2); a = pt_(t, v); tap(cv, bez(a, a+d*6*s+n*1.5*s, a+d*(10+7*rnd(i, 3))*s+n*(5+4*rnd(i, 4))*s, 5), 1.15*s, st['ink'], .42, .6, .02, .2)
    cv.restore(); return g, pt_, d, n, Ln
def arm(cv, st, wrist, ang, elbow, shoulder, pose='open', s=1., flip=1, flex=.5, layer='all', sleeve=.42, first=1):
    """flip=-1: qo'l ko'zgudagidek (bosh barmoq pastda). ang - kaft yo'nalishi (gradus)"""
    po = POSE[pose] if isinstance(pose, str) else pose; W_, E, S = V(*wrist), V(*elbow), V(*shoulder); a = math.radians(ang); w = 4.6*s; p = st['skin']
    X = lambda v: W_+rotv(V(v[0], v[1]*flip)*s, a)
    gl = st['gear'] == 'glove'; TL, TR = (38, 30, 24), (17, 14.5, 13.2, 10.6)
    if layer == 'under':   # faqat barmoqlar: buyum ustidan emas, orqasidan ushlaydi
        for i in (3, 2, 1, 0): _finger(cv, X, st, po['f'][i], L3[i], R4[i], s, w)
        return X
    f = 1+.22*flex
    # yelka-tirsak
    if np.hypot(*(S-E)) > 5:
        _limb(cv, st, S, E, [(0, 70, 66), (.25, 78*f, 66), (.5, 84*f, 64*f), (.72, 70*f, 58), (.9, 50, 50), (1, 45, 46)], s, w, [(.10, .92, -.92, .10, 1.1*f), (.12, .9, .18, .96, .9)], [((.35, -.5), (.5, -.35), (.66, -.5), (.85, -.3))])
        d = (E-S)/np.hypot(*(E-S)); n = V(-d[1], d[0]); q = S+(E-S)*sleeve; c = st['cloth']; k = lambda t, v: S+(E-S)*t+n*v*s
        sl = Polygon([k(-1.4, -112), k(sleeve*.6, -106), k(sleeve, -98), k(sleeve+.02, 0), k(sleeve, 96), k(sleeve*.6, 104), k(-1.4, 112)]).buffer(-4*s).buffer(8*s); _cel(cv, sl, c, '#0e1016', w*1.1, s, 20, 7, 9); cv.save(); cv.clipPath(pathof(sl), True)
        if gl:
            for i in range(26): z = k(-1.3+1.75*rnd(i, 1), -90+180*rnd(i, 2)); cv.drawPath(pathof(UU([Point(*(z+V(rnd(i, 3+j)-.5, rnd(i, 7+j)-.5)*46*s)).buffer((10+16*rnd(i, 11+j))*s, 6) for j in range(3)])), pt((c['deep'], st['blot'], '#8a8a55', c['shadow'])[i % 4], .62))
        elif st['gear'] == 'cuff':
            for i in range(-8, 9): tap(cv, np.array([k(-1.4, i*24), k(sleeve+.1, i*24)]), 7*s, c['deep'], .55, 1, 1); 
            for i in range(24): tap(cv, np.array([k(-1.4+i*.09, -95), k(-1.4+i*.09, 95)]), 6*s, c['deep'], .45, 1, 1)
            for i in range(-8, 9): tap(cv, np.array([k(-1.4, i*24+9), k(sleeve+.1, i*24+9)]), 2*s, c['spec'], .45, 1, 1)
        else:   # tilnyashka chiziqlari
            for i in range(14): cv.drawPath(pathof(Polygon([k(-1.4+i*.15, -100), k(-1.4+i*.15+.075, -100), k(-1.4+i*.15+.075, 100), k(-1.4+i*.15, 100)])), pt(st['blot'], .92))
            cv.save(); Q = pathof(sl); Q.offset(-6*s, -20*s); cv.clipPath(Q, skia.ClipOp.kDifference, True); cv.drawPath(pathof(sl), pt(c['deep'], .5)); cv.restore()
        for i in range(5): z = k(sleeve-.10-.16*i, -70+30*(i % 3)); tap(cv, bez(z, z+n*30*s+d*16*s, z+n*(64+8*i)*s-d*4*s), 5*s, c['deep'], .7)
        cv.restore()
        hem = Polygon([k(sleeve-.10, -106), k(sleeve+.03, -102), k(sleeve+.05, 0), k(sleeve+.03, 100), k(sleeve-.10, 104), k(sleeve-.08, 0)]).buffer(-2*s).buffer(5*s); _cel(cv, hem, c, '#0e1016', w, s, 14, 6, 7); [tap(cv, bez(k(sleeve-.07, v), k(sleeve-.02, v+4), k(sleeve+.03, v+2)), 2.6*s, c['deep'], .7) for v in (-52, -18, 20, 50)]
    # bilak
    g, P, d, n, Ln = _limb(cv, st, E, W_, [(0, 46, 48), (.16, 60*f, 56*f), (.34, 62*f, 58*f), (.58, 50*f, 47), (.82, 36, 35), (1, 31, 31)], s, w, [(.0, .80, -.98, -.18, 1.15*f), (.05, .74, -.12, .42, .95), (.04, .88, .46, 1.0, .9)], [((.30, .05), (.45, -.15), (.6, .05), (.78, -.2), (.96, -.05)), ((.55, .0), (.66, .3), (.82, .25)), ((.1, -.5), (.22, -.35), (.36, -.55), (.5, -.4))])
    cv.save(); cv.clipPath(pathof(g), True); [tap(cv, bez(P(t, -.8), P(t+.012, 0), P(t, .8)), 2*s, p['deep'], .7) for t in (.955, .985)]; cv.restore()
    if st['gear'] == 'oil':
        cv.save(); cv.clipPath(pathof(g), True)
        for i, (t, v) in enumerate(((.24, -.2), (.33, .5), (.7, -.4), (.62, .4))): z = P(t, v); cv.drawPath(pathof(UU([Point(*(z+V((rnd(i, j)-.5)*34, (rnd(i, j+5)-.5)*18)*s)).buffer((4+9*rnd(i, j+9))*s, 8) for j in range(5)])), pt('#1a1210', .55))
        cv.restore(); b = Polygon([P(.80, -1.12), P(.93, -1.16), P(.93, 1.16), P(.80, 1.12)]).buffer(-1.5*s).buffer(3*s); _cel(cv, b, dict(deep='#8c8272', shadow='#c2b7a2', base='#ece2cd', light='#fffaf0', spec='#ffffff'), st['ink'], w*.8, s, 10, 4); [tap(cv, bez(P(t, -1.1), P(t+.03, 0), P(t-.01, 1.1)), 2*s, '#8c8272', .9) for t in (.83, .865, .9)]
    if st['gear'] == 'cuff':
        b = Polygon([P(.66, -1.12), P(.92, -1.18), P(.92, 1.18), P(.66, 1.12)]).buffer(-2*s).buffer(4*s); _cel(cv, b, LEATH, st['ink'], w, s, 13, 5, 6); [tap(cv, bez(P(t, -1.08), P(t+.012, 0), P(t, 1.08)), 1.8*s, LEATH['spec'], .75, 1, 1) for t in (.69, .895)]
        for v in (-.62, 0, .62): z = P(.79, v); cv.drawCircle(*map(float, z), 6.4*s, pt(st['ink'])); cv.drawCircle(*map(float, z), 4.8*s, pt('#c9962f')); cv.drawCircle(*map(float, z-V(1.4, 1.6)*s), 1.9*s, pt('#fff2b0'))
    if gl:   # soat
        b = Polygon([P(.72, -1.12), P(.80, -1.12), P(.80, 1.12), P(.72, 1.12)]).buffer(2*s); _cel(cv, b, GLOVE, st['ink'], w*.8, s, 8, 3)
        z = P(.76, -.1); cv.drawCircle(*map(float, z), 23*s, pt(st['ink'])); cv.drawCircle(*map(float, z), 19.5*s, pt('#59655a')); cv.drawCircle(*map(float, z), 14.5*s, pt('#10211c')); tap(cv, [z, z+V(6, -8)*s], 2.4*s, '#9dffb8', 1, 1, 1); tap(cv, [z, z+V(-8, -2)*s], 2.4*s, '#9dffb8', 1, 1, 1)
    # bosh barmoq orqada bo'lsa avval
    pl = [(2, -30), (26, -44), (60, -48), (92, -47), (108, -26), (113, -8), (109, 16), (97, 40), (80, 48), (40, 42), (2, 30)]; G = Polygon([X(v) for v in pl]).buffer(-6*s).buffer(14*s).buffer(-7*s)
    th = UU([Point(*X((22, -20))).buffer(25*s), Point(*X(po['t'][0])).buffer(18*s)]).convex_hull; G = G.union(th)
    hp = GLOVE if gl else p
    if layer == 'base':   # kaft tomoni: buyum kaft ustida, barmoqlar wrap() bilan old tomondan o'raydi
        _cel(cv, G, hp, st['ink'], w, s, 11, 4.5, 5); cv.save(); cv.clipPath(pathof(G), True); M = Polygon([X(v) for v in ((4, -30), (40, -40), (60, -26), (52, -4), (20, 4))]).buffer(8*s); cv.drawPath(pathof(M), pt(hp['light'], .6)); [tap(cv, bez(X(a_), X(b_), X(c_)), 3*s, hp['deep'], .8) for a_, b_, c_ in (((62, -44), (52, -2), (14, 6)), ((94, -24), (66, 0), (60, 38)), ((98, 0), (80, 10), (74, 42)))]; cv.restore(); return X
    if 1:
        if layer == 'all':
            for i in (3, 2, 1, 0): _finger(cv, X, st, po['f'][i], L3[i], R4[i], s, w)
        _cel(cv, G, hp, st['ink'], w, s, 11, 4.5, 5, 0 if gl else 2.6); cv.save(); cv.clipPath(pathof(G), True)
        for i in range(4):   # bo'g'im bo'rtig'i va paylar
            k = X(V(*po['f'][i][0])-V(3, 0)); r = R4[i][0]*s*1.02; cv.drawCircle(*map(float, k+V(.10, .24)*r), r, pt(hp['shadow'], .9)); cv.drawCircle(*map(float, k), r*.9, pt(hp['base'])); cv.drawCircle(*map(float, k-V(.16, .26)*r), r*.58, pt(hp['light'])); cv.drawCircle(*map(float, k-V(.24, .38)*r), r*.24, pt(hp['spec'], .85))
            q = bez(X(V(*po['f'][i][0])-V(18, 0)), X((48, -24+15*i)), X((16, -10+7*i))); tap(cv, q+[.6*s, 3*s], 4.4*s, hp['shadow'], .8); tap(cv, q, 3.4*s, hp['light'], .75)
        if not gl: tap(cv, resample(bez(X((86, 24)), X((58, -2)), X((20, 14))), 4*s), 3*s, hexmix(p['shadow'], '#4f6f86', .35), .8)
        cv.restore()
        for i in range(3): a_ = V(*po['f'][i][0]); b_ = V(*po['f'][i+1][0]); m = (a_+b_)/2; tap(cv, bez(X(m+V(13, 0)), X(m+V(2, 0)), X(m-V(8, 0))), 3*s, st['ink'], .9, .8, .02, .1)
        if gl:   # qo'lqop: bo'g'im himoyasi va tasma
            kg = Polygon([X(v) for v in ((78, -40), (94, -34), (100, -10), (96, 14), (84, 34), (74, 28), (82, 8), (84, -12))]).buffer(3*s); _cel(cv, kg, dict(deep='#0c0f0b', shadow='#1a2018', base='#2c352a', light='#55624e', spec='#99a88c'), st['ink'], w*.7, s, 6, 3)
            bd = Polygon([X(v) for v in ((-4, -36), (16, -38), (16, 36), (-4, 36))]).buffer(2*s); _cel(cv, bd, GLOVE, st['ink'], w*.8, s, 9, 3.5); [tap(cv, [X((10, v)), X((10, v+7))], 1.6*s, GLOVE['spec'], .8, 1, 1) for v in range(-32, 30, 11)]
        if po.get('tf', 1): _finger(cv, X, st, po['t'], TL, TR, s, w)
        q = bez(X((8, -24)), X((30, -8)), X(V(*po['t'][0])+V(16, 12))); tap(cv, q, 3.2*s, st['ink'], .8)
        if gl:   # kesik barmoqli qo'lqop hoshiyasi
            for i in (3, 2, 1, 0):
                b, an, k, _ = po['f'][i]; a1 = math.radians(an[0]); c0 = V(*b); u = V(math.cos(a1), math.sin(a1)); m = V(-u[1], u[0]); r = R4[i][0]*1.12; h = Polygon([X(c0-u*6-m*r), X(c0+u*22-m*r), X(c0+u*24), X(c0+u*22+m*r), X(c0-u*6+m*r)]).buffer(1.5*s); _cel(cv, h, GLOVE, st['ink'], w*.8, s, 6, 3); tap(cv, [X(c0+u*17-m*r*.8), X(c0+u*17+m*r*.8)], 1.5*s, GLOVE['spec'], .7, 1, 1)
        if st['gear'] == 'cuff':   # kumush uzuk
            b, an, k, _ = po['f'][2]; a1 = math.radians(an[0]); c0 = V(*b)+22*V(math.cos(a1), math.sin(a1)); u = V(math.cos(a1), math.sin(a1)); m = V(-u[1], u[0]); h = Polygon([X(c0-m*15), X(c0+u*8-m*15), X(c0+u*8+m*15), X(c0+m*15)]).buffer(1*s); _cel(cv, h, dict(deep='#4a4f5c', shadow='#7d8696', base='#b9c2cc', light='#eef3f4', spec='#fff'), st['ink'], w*.6, s, 5, 3)
    return X
def wrap(cv, st, L, s=1.):
    """buyumni old tomondan o'ragan barmoqlar. L: [(x, y, gradus, bukilish, uzunlik koef, i, tirnoq)] - i: 0..3 barmoq, 4 bosh barmoq"""
    for x, y, a, b, k, i, nail in L: R = (17, 14.5, 13.2, 10.6) if i == 4 else R4[i]; U = (38, 30, 24) if i == 4 else L3[i]; _finger(cv, lambda v, x=x, y=y: V(x, y)+np.asarray(v)*s, st, ((0, 0), (a, a+b, a+2*b), (k, k, k), nail), U, R, s, 4.6*s)
def ik(S, W_, a, b, side=1):
    """yelka va bilak nuqtasidan tirsak"""
    S, W_ = V(*S), V(*W_); d = W_-S; D = min(np.hypot(*d), (a+b)*.999); u = d/(np.hypot(*d)+1e-9); x = (a*a-b*b+D*D)/(2*D); h = math.sqrt(max(0, a*a-x*x)); return tuple(S+u*x+side*h*V(-u[1], u[0]))
if __name__ == '__main__':
    s = skia.Surface(1800, 1500); cv = s.getCanvas(); cv.clear(col('#3b5560')); t0 = time.time()
    for j, st in enumerate((SOLDIER, TANKER, COWBOY)):
        for i, po in enumerate(('open', 'fist', 'pinch', 'grip')):
            x, y = 250+i*440, 180+j*490; arm(cv, st, (x, y), -20 if i else -35, (x-150, y+190), (x-330, y+20) if i < 1 else (x-120, y+470), po, .85)
    print((time.time()-t0)/12); cv2.imwrite(sys.argv[1], s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3])
