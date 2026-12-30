"""Bitta kadrni chizadi: python3 kadr.py out_dir [raqamlar]"""
import sys, time, json
from olam import *
from kadrlar import SHOTS
import warnings; warnings.filterwarnings('ignore')
def tinted(cv, f, amb):
    if amb == (1, 1, 1): return f()
    m = [0.]*20; m[0], m[6], m[12], m[18] = *amb, 1.; cv.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m))); f(); cv.restore()
def mk_par(p):
    p = dict(p); at = M(p.pop('at', (.6, 0, 1.05))); return Parrot(at, p.pop('rz', 0), p.pop('sc', .8), **p)
def mk_mer(m):
    m = dict(m); at = M(m.pop('at', (-.5, .15, 0))); rz = m.pop('rz', 55); y = math.radians(rz); L = V(math.cos(y), 0, -math.sin(y)); h = [M(m.pop(k)) for k in ('rh', 'lh') if m.get(k) is not None]; h.sort(key=lambda q: np.dot(q-at, L)); a = {}
    if len(h) == 2: a = dict(rh=h[0], lh=h[1])
    elif h: a = {'lh' if np.dot(h[0]-at, L) > 0 else 'rh': h[0]}
    return Merchant(at, rz, **a, **m)
class ShCam(Cam):
    """devorga tushgan soya: chiroq L dan z=Z devorga proyeksiya"""
    def __init__(s, c, L, Z): s.__dict__.update(c.__dict__); s.L, s.Z = L, Z
    def v(s, P): P = np.atleast_2d(np.asarray(P, float)); u = (s.Z-s.L[2])/np.minimum(P[:, 2:]-s.L[2], -5); return Cam.v(s, s.L+(P-s.L)*u)
    def k(s, P): P = np.atleast_2d(np.asarray(P, float)); u = (s.Z-s.L[2])/np.minimum(P[:, 2]-s.L[2], -5); return Cam.k(s, P)*u
def frame(i):
    s = SHOTS[i-1]; kind, *o = s['set'].split(':'); o = o[0] if o else ''; G.cam = c = cam_from(s['cam'], s.get('roll', 0)); LW[0] = 2.2; BOIL[0] = i; W, H = 1920, 1080; S = skia.Surface(W, H); cv = S.getCanvas(); cv_[0] = cv; W_.clear(); W_['amb'] = (1, 1, 1); lens = s['cam'][2]; near = c.d(np.array([c.tg])); close = c.f/near > 15
    if s.get('roll'): cv.translate(960, 540); cv.rotate(s['roll']); cv.scale(1.29, 1.29); cv.translate(-960, -540)
    ex = s['extra']() if s.get('extra') else None; ex = [q for q in (ex if isinstance(ex, list) else [ex]) if q]; pars = [mk_par(p) for p in s.get('p', [])]; allp = list(pars); birds = sum(q[0] == 'parrot' for q in ex); mers = [mk_mer(m) for m in s.get('m', [])]; cg = s.get('cage', {}); tint = (1., 1., 1.); mood = dict(night='night', cold='cold').get(o, 'warm'); op = bool(cg is None or cg.get('door', 0) >= 1) and not birds; heat = 0; blur = (3.2 if close else 0)
    if s.get('dof') and lens >= 60: blur = 4.5
    def bg(f):
        if not blur: return f(cv)
        S2 = skia.Surface(W, H); c2 = S2.getCanvas(); cv_[0] = c2; f(c2); cv_[0] = cv; cv.drawImage(S2.makeImageSnapshot(), 0, 0, skia.SamplingOptions(), skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur, blur, skia.TileMode.kClamp)))
    I = []; amb = (1, 1, 1); pal = None
    if kind == 'black':
        cv.clear(C((10, 10, 16))); glow(cv, (1180, 330), 1100, (70, 60, 92), .55, skia.BlendMode.kPlus); glow(cv, (1250, 250), 620, (255, 196, 110), .22); G.shc, G.rimc, G.sun, G.shade, G.rim = (20, 16, 50), (255, 226, 160), nz(V(.6, .6, .4)), .62, .55; r = np.random.default_rng(4)
        for _ in range(70): cv.drawPath(circ((r.uniform(300, 1900), r.uniform(0, 1080)), r.uniform(.8, 3.2)), paint((255, 224, 170), r.uniform(.06, .5), blur=1))
    elif kind == 'house':
        bg(lambda v: (house(v, mood, op, birds), beams(v, mood)) ); amb = PH[mood]['amb']; tint = PH[mood]['tint']
        for q in ((-262, 215, -160), (158, 240, -180)): 
            if -c.v(V(*q))[0, 2] > 20: I.append((c.d(V(*q)), lambda q=q: lamp(cv, V(*q), 1. if mood == 'night' else .35 if mood == 'warm' else 0)))
        if o == 'night':
            lp = V(40, 95, 230); sc = ShCam(c, lp, BZ+3); G.cam = sc; G.sil = []; dm = skia.Surface(4, 4).getCanvas(); [q.draw(dm) for q in mers]; sil = G.sil; G.sil = None; G.cam = c; cv.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(5, 5), BlendMode=MUL, Alphaf=.62)); [cv.drawPath(q, paint((60, 36, 84))) for q in sil]; cv.restore(); glow(cv, (700, 640), 900, (255, 170, 80), .30)
        I.append((c.d(V(60, 40, 0))+1, lambda: stand(cv, 60, 0)))
        cshadow(cv, 60, 0, 48, 30)
        if cg is not None:
            at = V(60, 86, 0); C_ = Cage(at, cg.get('door', 0)); 
            for p in pars: p.span = .62 if np.linalg.norm((p.at-at)[[0, 2]]) < 30 and p.at[1] < 130 else 1.
            ins = [p for p in pars if np.linalg.norm((p.at-at)[[0, 2]]) < 30 and p.at[1] < 130]; pars = [p for p in pars if p not in ins]
            def cage():
                C_.part(cv, False); C_.inside(cv); [tinted(cv, lambda p=p: p.draw(cv), amb) for p in ins]; [lone(cv, M(f[0]), f[1], f[2]) for f in s.get('feathers', []) if np.linalg.norm((M(f[0])-at)[[0, 2]]) < 32]
                if close: cv.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(5, 5), Alphaf=.50))
                C_.part(cv, True)
                if close: cv.restore()
            I.append((c.d(at+UP*35), cage))
    elif kind == 'desert':
        pal = qum.EVE if o == 'dusk' else qum.NOON; G.shc, G.rimc, G.sun, G.shade, G.rim = pal['shc'], pal['rimc'], pal['sun'], pal['sh'], .36; W_['shc'] = pal['shc']; far = c.pos[1] > 60; bg(lambda v: (qum.sky(v, pal, i), qum.ground(v, pal, i), qum.ripples(v, pal))); [qum.tuft(cv, x, z, q, i) for x, z, q in qum.TUFT if z < -100]; amb = (.86, .74, .80) if o == 'dusk' else (1, 1, 1); W_['amb'] = amb; heat = .4 if not o else 0; tint = (1.02, 1, .97)
    elif kind == 'india':
        def ib(v): india_back(v); its = india_items(); its = its if not blur else its; [f() for _, f in sorted(its, key=lambda q: -q[0])]
        if blur: bg(ib); it = india_items(); I.append((c.d(V(-20, 195, 0))+8, lambda: bark(cv, [V(*q) for q in BR], [22, 13, 9, 8, 7, 4], 9)))
        else: india_back(cv); I += india_items()
        tint = (1.0, 1.02, .97); W_['amb'] = (1, 1, 1)
    elif kind == 'court': bg(court)
    elif kind == 'sky': bg(lambda v: sky(v, o == 'sunset')); amb = W_['amb']
    # soyalar
    if kind in ('house', 'court', 'desert', 'india'):
        for m in mers: cshadow(cv, m.O[0], m.O[2], 46 if m.sit else 34, 26 if m.sit else 20, .45)
        for p in pars:
            if p.at[1] < 12: cshadow(cv, p.at[0], p.at[2], 27, 12, .5, 4)
            elif kind == 'house' and p.lie and abs(p.at[2]+205) < 30: cshadow(cv, p.at[0], p.at[2], 24, 8, .5, 3, 76)
    for q in s.get('camels', []): a = M(q['loc']); rz, sc_ = q.get('rz', 0), q.get('sc', 1); camshadow(cv, a, rz, sc_); I.append((c.d(a+UP*100), lambda a=a, rz=rz, sc_=sc_, j=len(I): camel(cv, a, rz, sc_, ph=(j*.27+.1) if kind == 'desert' else .25, seed=j)))
    for m in mers: I.append((m.depth()-2, lambda m=m: tinted(cv, lambda: m.draw(cv), amb)))
    for p in pars: I.append((p.depth(), lambda p=p: tinted(cv, lambda: p.draw(cv), amb)))
    if s.get('hold') and mers: hs = [mers[0].hand(g) for g in (-1, 1)]; ft = s['feathers']; o_ = M(ft[0][0]); h_ = min(hs, key=lambda q: np.linalg.norm(q-o_))+G.cam.b*6; s['feathers'] = [((h_[0]/100, -h_[2]/100, h_[1]/100), *ft[0][1:])]
    if s.get('beakhold'): q = allp[0]; h_ = q.hc+q.hf*11.5*q.sc-q.hu*3*q.sc; s['feathers'] = [((h_[0]/100, -h_[2]/100, h_[1]/100), *s['feathers'][0][1:])]
    incg = lambda f: kind == 'house' and cg is not None and np.linalg.norm((M(f[0])-V(60, 86, 0))[[0, 2]]) < 32
    for f in s.get('feathers', []):
        if not incg(f): I.append((c.d(M(f[0]))-(14 if mers else 0), lambda f=f: tinted(cv, lambda: lone(cv, M(f[0]), f[1], f[2]), amb)))
    for q in ex:
        if q[0] == 'beam': P = [M(a) for a in q[1]]; I.append((c.d(np.array([lerp(P[0], P[1], .5)]))+6, lambda P=P: fill(cv, tube([P[0], lerp(P[0], P[1], .5), P[1]], [6.5, 6.5, 6.5]), lum(WOOD), float(c.k(lerp(P[0], P[1], .5))[0]), 1., deco=lambda v: [ln(v, [lerp(P[0], P[1], a)+UP*b, lerp(P[0], P[1], a+.12)+UP*(b+.6)], .8, a=.55) for a in np.arange(0, .9, .09) for b in (-3, .5, 3)])))
        if q[0] == 'archwall':
            def aw():
                A = arch(0, -30, 190, 290, -70); g = face([V(-900, -300, -70), V(-900, 600, -70), V(900, 600, -70), V(900, -300, -70)]); g = D(g, face(A)); cv.drawPath(g, shp(grad((0, 0), (0, 1080), [hx('4a2c3c'), hx('6b4048')]))); dabs(cv, g, hx('6b4048'), 90, 3, 90, .2); seg(cv, A, 17, INK); seg(cv, A, 15, dk(TEAL, .6)); seg(cv, A, 6, BRASS); seg(cv, A-V(7, 0, 0)*0, 2, hx('fff3c8'))
            I.append((c.d(V(0, 100, -70)), aw))
    for _, f in sorted(I, key=lambda q: -q[0]): f()
    if kind == 'house': (rays(cv, PH[mood]['beam'], .10, 100, 4) if mood != 'night' and c.b[2] > .3 else 0)
    if kind == 'india' and lens < 70: rays(cv, (255, 250, 190), .30, 60, 6); (india_front(cv) if lens <= 45 else 0)
    if kind == 'desert' and not o: qum.dust(cv, V(float(c.tg[0])+100, 0, 30), 40, .12, i)
    if s.get('white'): cv.drawPaint(paint((255, 255, 255), s['white']))
    if s.get('memo'): cv.drawRect(skia.Rect(0, 0, W, H), shp(skia.GradientShader.MakeRadial(skia.Point(960, 540), 1150, [C((255, 250, 224), 0), C((255, 250, 224), .15), C((255, 250, 224), .95)], [0, .55, 1])))
    if s.get('txt'):
        for t, y, z, it in s['txt']: f = skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/freefont/FreeSerif%s.ttf' % ('Italic' if it else 'Bold')), z); w = f.measureText(t); cv.drawString(t, 560-w/2 if s.get('txl') else 960-w/2, y, f, paint((244, 222, 170)))
    a = S.toarray(colorType=skia.kRGB_888x_ColorType)[..., :3]; return qum.post_fx(a, i*.7, heat, c.hor(), .30, 1., tint)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for i in [int(x) for x in sys.argv[2:]] or range(1, len(SHOTS)+1):
        t = time.time(); 
        try: cv2.imwrite(f'{out}/{i:02d}.jpg', frame(i)[..., ::-1], [1, 94]); print(i, round(time.time()-t, 1), flush=True)
        except Exception as e:
            import traceback; print('XATO', i, traceback.format_exc()[-500:], flush=True)
