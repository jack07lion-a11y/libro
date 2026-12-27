"""AK-47 qanday ishlaydi: 1080x1920, 30 kadr. python3 film.py still 3.2 10 ... | render W i"""
from fx import *
import cv2, subprocess
W, H, FPS = 1080, 1920, 30; AXS, AYS = 500, 690
G1, G2 = 42.1, 77.1
def T(v): return v+.25+(.9 if v > G1 else 0)+(1.6 if v > G2 else 0)
END = T(82.3)+1.15
def KV(t, ks): return K(t, [(T(k[0]) if not isinstance(k[0], str) else float(k[0]), *k[1:]) for k in ks])
BANG = T(G1)+.02; BURST = [T(G2)+.25+.1*i for i in range(5)]
BGI = skia.Image.open(HERE+'/out/bg.png')
_b = cv2.imread(HERE+'/out/bg.png'); _q = cv2.resize(_b, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
def _sk(a): return skia.Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2BGRA), colorType=skia.kBGRA_8888_ColorType)
BG1, BG2 = _sk(cv2.GaussianBlur(_q, (0, 0), 3.2)), _sk(cv2.GaussianBlur(_q, (0, 0), 11))
SAM = skia.SamplingOptions(skia.CubicResampler.Mitchell()); LINS = skia.SamplingOptions(skia.FilterMode.kLinear)
PWIN = pathof(WIN)
# ---------- mexanizm yo'llari
def carrier(t):
    for i, b in enumerate(BURST):
        if b <= t < b+.1: return [0, 74, 34][min(2, int((t-b)*30+.3))]
    return KV(t, [(51.55, 0), (51.75, 2.4, eout), (53.9, 2.4), (54.8, 4.6), (62.9, 4.6), (64.35, 11), (64.7, 11), (65.9, 84, lambda x: x**1.25), (69.25, 84), (70.6, 58), (71.2, 55), (72.35, 9, lambda x: x**1.4), (72.62, 0, ein)])
def boff(t):   # o'qning stvoldagi yo'li
    return KV(t, [(31.75, 0), (32.4, 2, ein), (33.4, 17, lin), (35.95, 118, lin), (38.55, 150), (42.05, 352, lambda x: x**1.7), (42.1, 362, lin)]) if t < T(46.4) else KV(t, [(46.4, 262), (47.4, 268, lin), (50.6, 288, lin), (51, 420, ein)])
TEJ = T(65.42)
def cam(t):
    x, y, z, r = KV(t, [(0, (462, 150, 1.10, 54)), (1.0, (462, 150, 1.14, 50)), (2.95, (456, 148, 1.2, 46)), (3.45, (552, 162, 4.5, 0)), (4.25, (549, 160, 4.9, 0)), (4.75, (352, 142, 1.94, 0)), (6.6, (354, 140, 1.98, 0)), (7.15, (552, 96, 3.7, 0)), (8.5, (560, 95, 4.5, 0)),
        (9.05, (428, 205, 2.8, 0)), (10.7, (424, 212, 3.0, 0)), (11.7, (398, 268, 3.05, 0)), (13.4, (392, 292, 3.7, 0)), (14.1, (408, 262, 3.5, 0)), (15.2, (412, 246, 3.6, 0)), (15.95, (500, 130, 3.0, 0)), (16.9, (512, 104, 3.2, 0)), (17.7, (524, 128, 4.4, 0)), (18.9, (532, 136, 5.0, 0)), (20.4, (520, 122, 6.4, 0)), (21.5, (512, 116, 7.0, 0)), (22.9, (446, 111, 8.6, 0)),
        (23.7, (430, 110, 9.4, 0)), (25.2, (408, 110, 15.5, 0)), (27.6, (411, 110, 17.6, 0)), (30.0, (405, 110, 16.4, 0)), (31.7, (402, 110, 17.4, 0))])
    if T(31.75) <= t < T(35.98):
        bx = 430.4-44-boff(t); k = smooth((t-T(31.75))/.9); x = x*(1-k)+(bx+1)*k; z = KV(t, [(31.75, 17.4), (33.4, 21), (35.9, 24)]); y = 110
    elif T(35.98) <= t < T(G1): bx = 430.4-44-boff(t); x = bx+KV(t, [(38.5, 6), (41, 16), (42.05, 34)]); y = 108; z = KV(t, [(38.5, 15), (40.2, 10.5), (42.05, 7)])
    elif T(G1) <= t < T(44.2): x, y, z, r = K(t, [(BANG, (96, 122, 2.7, 0)), (BANG+1.2, (90, 120, 2.95, 0))])
    elif T(44.2) <= t: x, y, z, r = KV(t, [(44.2, (92, 112, 3.3, 0)), (46.35, (104, 108, 4.3, 0)), (46.95, (158, 102, 11.0, 0), lambda q: smooth(q**.8)), (50.0, (160, 100, 12.4, 0)), (50.9, (172, 95, 11.6, 0)), (51.7, (182, 92, 10.6, 0)), (52.5, (312, 98, 2.55, 0)), (53.8, (322, 98, 2.7, 0)), (54.75, (352, 98, 2.9, 0)), (55.5, (412, 109, 11.8, 0)), (58.2, (413, 109, 13.4, 0)), (59.0, (458, 107, 7.4, 0)), (62.6, (460, 107, 8.0, 0)), (63.4, (456, 106, 6.8, 0)), (64.6, (456, 105, 6.6, 0)), (65.4, (486, 98, 4.3, 0)), (66.45, (492, 92, 4.3, 0)), (67.2, (556, 96, 5.2, 0)), (69.1, (562, 95, 5.7, 0)), (70.6, (520, 102, 4.6, 0)), (72.6, (458, 109, 5.6, 0)), (73.5, (440, 140, 1.5, 38)), (75.1, (455, 146, 1.36, 47)), (76.3, (440, 146, 1.42, 40)), (77.0, (268, 122, 1.72, 0)), (77.75, (272, 122, 1.76, 0)), (78.6, (312, 108, 2.42, 0)), (80.5, (312, 104, 2.62, 0)), (82.6, (330, 110, 2.2, 0))])
    if T(G2) <= t < T(G2+.01): x, y, z, r = 268, 122, 1.72, 0
    s = .9/z; x += s*3*wn(t*.55, 1); y += s*3*wn(t*.5, 2); r += .25*wn(t*.4, 4)
    sh = 0
    for b, a in [(BANG, 30), (T(21.55), 7), (T(51.55), 13), (T(66.0), 8), (T(72.62), 15), (T(16.12), 5), (T(46.95), 6)]+[(q, 11) for q in BURST]: sh += a*math.exp(-(t-b)/.13) if t >= b and t-b < 1 else 0
    return x, y, z, r, sh*math.sin(t*95), sh*math.cos(t*83)
def winopen(t):
    """(markaz, radius) kesma oynasi irisi"""
    if BANG <= t < T(46.45): return (0, 0), 0
    for a, b, c in ((4.35, 8.62, (420, 110)), (16.9, 42.6, (520, 118)), (46.45, 73.2, (150, 104)), (76.55, 99, (330, 105))):
        A_, B_ = T(a), T(b)
        if A_ <= t < B_: return c, 640*smooth((t-A_)/.75)*(1-smooth((t-(B_-.42))/.42)) if a != 46.45 else 640*smooth((t-A_)/.6)*(1-smooth((t-(B_-.42))/.42))
    return (0, 0), 0
def magxf(t):   # magazinni qo'lda chiqarish
    if t < T(9.4) or t > T(16.3): return 0, 0, 0
    k = KV(t, [(10.35, (0, 0, 0)), (10.75, (0, 2, 13)), (11.55, (-34, 82, -14)), (15.3, (-34, 82, -14)), (15.85, (0, 9, 11)), (16.1, (0, 0, 0), ein)]); return k[0]+.0, k[1]+(1.2*wn(t, 3) if T(11.4) < t < T(15.4) else 0), k[2]+(.8*wn(t*.8, 5) if T(11.4) < t < T(15.4) else 0)
def ammo(t):
    """patron yo'lagidagi narsa"""
    def f(cv):
        c = carrier(t); b = max(0, c-11); v0 = T(24.05)
        if T(G2) <= t < T(G2)+1.0: put(cv, P_CASE if c else P_ROUND, 430.4+b, 110) if c < 60 else None; return
        if t < v0 or t >= T(72.7): put(cv, P_ROUND, 430.4, 110); return
        if t < T(47):
            op = smooth((t-v0)/.9); off = boff(t); burn = KV(t, [(27.5, 0), (29.9, 1, lin)]); cv.save(); cv.translate(430.4, 110)
            vb = .12*math.sin(t*70)*smooth((t-T(30))/1.2)*(1-smooth((t-T(31.9))/.6)); cv.translate(0, vb)
            if op < 1: cv.drawPicture(P_CASE)
            cv.save(); cv.clipPath(skia.Path().addCircle(-18, 0, 30*op), True); cv.drawPicture(P_CASEIN); fx = -4.6-26.4*burn; cv.save(); cv.clipPath(pathof(CASEIN), True)
            for x, y, r, s, k in GRAINS:
                q = cl((x-fx)/4.2) if burn > 0 else 0
                if q >= 1: continue
                ji = .10*math.sin(t*40+x*9)*(burn > 0); put(cv, P_GR[k], x-(q*1.2), y+ji+(.05*math.sin(t*2+x)), r+q*160, s*(1-q*.8))
                if q > .02: cv.drawCircle(x-q, y, .75*(1-q*.4), pt('#ff7a1e', .85)); cv.drawCircle(x-q, y, .4, pt('#fff0b0'))
            if burn > 0:
                gasfill(cv, fx+1.4, -4.4 if off < 1 else -4.4, -4.1, 4.1, t, 1-.35*smooth((t-T(30))/2), 1, -9, 34); n = 9
                if burn < 1:
                    for k, (cc, dx) in enumerate((('#e8481c', 0), ('#ffa12e', 1.1), ('#fff3b4', 2.3))):
                        P = skia.Path(); P.moveTo(fx+6, -5); [P.lineTo(fx+dx+1.3*math.sin(i*2.1+t*23+k)*(.6+.4*math.sin(t*31+i)), -4.4+8.8*i/n) for i in range(n+1)]; P.lineTo(fx+6, 5); P.close(); cv.drawPath(P, pt(cc))
            cv.restore(); 
            if off < 6: put(cv, P_BUL, -off+vb*2, 0)
            cv.drawPicture(P_CASECUT); cv.restore(); cv.restore()
            if off >= 6 and off < 400: put(cv, P_BUL, 430.4-off, 110)
            pr = smooth((t-T(29.9))/.5)*(1-smooth((t-T(32.0))/.4))   # bosim: devorni itaradigan strelkalar
            if pr > .01:
                for i, (x, y, r) in enumerate(((-12, -2.4, -90), (-22, -2.2, -90), (-12, 2.4, 90), (-22, 2.2, 90), (-31.2, 0, 180))):
                    q = 1+.5*math.sin(t*11+i); cv.save(); cv.translate(430.4+x, 110+y); cv.rotate(r); P = skia.Path(); P.addPoly([skia.Point(-1.6, -.45), skia.Point(.2+q*.5, -.45), skia.Point(.2+q*.5, -1.1), skia.Point(1.8+q*.5, 0), skia.Point(.2+q*.5, 1.1), skia.Point(.2+q*.5, .45), skia.Point(-1.6, .45)], True); cv.drawPath(P, pt(INK, pr, .55)); cv.drawPath(P, pt('#ffffff', pr)); cv.restore()
            return
        if t < TEJ: put(cv, P_CASE, 430.4+b, 110); return
        if t > T(69.2):
            bf = 430.4+b
            if bf < 487: k = smooth((487-bf)/24); put(cv, P_ROUND, min(487, bf), 122.4+(110-122.4)*k-2.2*math.sin(k*math.pi), 6*math.sin(k*math.pi))
    return f
def gasfx(t):
    def f(cv):
        off = boff(t); bx = 430.4-off-31
        if T(31.8) < t < T(43): h = 1-.45*smooth((t-T(34))/6); gasfill(cv, max(30, bx-.5), 395, 105.9, 114.1, t, h, smooth((t-T(31.8))/.5), -34, 60 if off > 100 else 40)
        if T(46.4) < t < T(56.5):
            a = 1-smooth((t-T(54.6))/1.5); gasfill(cv, max(30, bx), 396, 105.9, 114.1, t, .45, a, -26, 90); u = KV(t, [(48.15, 0), (49.3, 1, lin), (50.7, 1.0), (51.5, 1.5)])
            if u > 0:   # teshikdan yuqoriga
                cv.save(); cv.clipPath(pathof(port.union(gascyl)), True); L = []
                for i in range(46):
                    q = (rnd(i)+t*(1.1+.5*rnd(i, 2))) % 1; s_ = q*1.9
                    if s_ > u*1.9: continue
                    if s_ < 1: x, y = 148.2+(162.2-148.2)*s_, 107+(92.6-107)*s_; r = 1.25+.5*rnd(i, 3)
                    else: w_ = (s_-1)/.9; x = 164+7.5*w_*rnd(i, 4)*1.3; y = 92-(9*rnd(i, 5))*w_; r = 1.8+2.2*w_*smooth((t-T(49.6))/1.4)
                    L.append((x+.4*math.sin(t*9+i), y, r))
                blob(cv, L, HOT if t < T(51.6) else WARM, '#6b2410', .28, a=a); cv.restore()
            if t > T(51.55): gasfill(cv, 163, 171+carrier(t), 81, 95, t, .5, a, 10, 26)
        if T(54.9) < t < T(65.6): # gilza ichidagi tutun
            blob(cv, [(392-((rnd(i)*26+t*5) % 26), 110+2.4*math.sin(t*2+i*2), 1.1+1.5*rnd(i, 3)) for i in range(13)], SMK, '#26303c', .2, a=.85*smooth((t-T(54.9))/.6)*(1-smooth((t-T(63.5))/2)))
    return f
SEEN = {}
def world(cv, t):
    x, y, z, r, sx, sy = cam(t); wc, wr = winopen(t); lit = 1.
    rise = 1-back((t+.24)/.95, 1.1) if t < 1.2 else 0
    # --- fon
    k = 1920/2160; s = k*(1+.16*math.log(max(z, 1))); fx_ = 1920+max(-560, min(560, (x-440)*1.1)); d = smooth((z-1.6)/2.2); cv.save(); cv.translate(540+sx*.5, 860+sy*.5); cv.rotate(r*.0+.4*wn(t*.3)); cv.scale(s, s); cv.translate(-fx_, -1010)
    if d < 1: cv.drawImage(BGI, 0, 0, SAM)
    if d > 0: P = skia.Paint(Alphaf=d); cv.save(); cv.scale(4, 4); cv.drawImage(BG1 if z < 6 else BG2, 0, 0, LINS, P); cv.restore()
    cv.restore()
    for i in range(34):   # chang
        px = (rnd(i)*1300+t*(9+16*rnd(i, 2))+25*math.sin(t*.7+i)-(x-440)*z*.12) % 1200-60; py = (rnd(i, 3)*1500-t*(12+14*rnd(i, 4))) % 1500; cv.drawCircle(px, py, 2+3.4*rnd(i, 5), pt('#fff0bf', .16+.4*abs(math.sin(t*1.3+i*2)), 0, 1.2))
    dk = .46*cl(wr/300)+.34*KV(t, [(44.9, 0), (45.8, 1), (46.4, 1), (46.8, 0)])
    if dk > 0: cv.drawColor(col('#060c16', dk))
    cv.save(); cv.translate(AXS+sx, AYS+sy+rise*1500+150*KV(t, [(2.95, 1), (3.45, 0)])); cv.rotate(r+rise*9); cv.scale(z, z); cv.translate(-x, -y); rec_ = 0
    for b in [BANG]+BURST: rec_ += 5*math.exp(-(t-b)/.09) if 0 <= t-b < .6 else 0
    cv.translate(rec_, 0); hs = .5*wn(t, 1), .6*wn(t, 2)
    c = carrier(t); trig = KV(t, [(3.45, 0), (3.95, 1), (4.3, 1), (4.7, 0), (17.85, 0), (18.95, 1), (66, 1), (73, 0)])
    if BURST[0]-.12 < t < BURST[-1]+.3: trig = 1
    mx, my, mr = magxf(t)
    full = z < 9
    if full: put(cv, H_GRIP_B, *hs)
    co = KV(t, [(16.35, 0), (16.55, -3), (17.25, -230, ein)]) if t < T(40) else -230
    if t > T(72.8): co = KV(t, [(72.95, -230), (73.65, 0, eout)])
    if t < T(16.3) : co = 0
    if T(43.0) > t > T(G1): co = 0
    if T(44.1) < t < T(46.6): co = 0
    for n, p in EXT.items():
        if n == 'bolt_cover' : continue
        if n == 'magazine':
            mw = smooth((t-T(11.75))/.8)*(1-smooth((t-T(15.15))/.4))
            if wr > 0: mw = max(mw, cl(wr/640)*1.0)
            feed = KV(t, [(14.0, 0), (14.75, 1, lambda q: back(q, 1.3)), (15.0, 1), (15.35, 0)]); sq = KV(t, [(12.85, 0), (13.25, 1.6), (13.75, 0, lambda q: back(q, 3)), (14.0, .5), (14.2, 0)])
            if t > T(60): feed = KV(t, [(72.1, 0), (72.55, 1, lambda q: back(q, 2))]) if t < T(73.3) else 0
            pop = t > T(14.05) and t < T(15.35); st = dict(feed=feed, squash=sq, n=11, top_gone=pop or (T(69.2) < t < T(73.3) and max(0, c-11) < 56.6), mh=KV(t, [(12.75, 0), (13.1, 1), (14.4, 1), (15, 0)]))
            cv.save(); cv.translate(mx, my); cv.translate(430, 140); cv.rotate(mr); cv.translate(-430, -140); SEEN['mag'] = cv.getTotalMatrix()
            if T(10.4) < t < T(16.12):
                nw = .5 < mw; cv.drawPicture(P_NECKB); cv.save(); cv.clipPath(pathof(box(425, 60, 495, 119.4) if not nw else NECKC.union(box(425, 60, 495, 119.4))), True)
                for i in (3, 2, 1, 0):
                    if i == 0 and pop: continue
                    put(cv, P_ROUND, *mag_slot((i-feed)+sq*.3))
                cv.restore(); cv.drawPicture(P_NECKF if nw else P_NECK)
            magazine(cv, st, mw)
            if pop: h = KV(t, [(14.05, 0), (14.75, 1, eout), (15.0, .95), (15.35, 0, ein)]); q = mag_slot(0); put(cv, P_ROUND, q[0], q[1]-46*h, q[2]-14*h+3*wn(t*2))
            ha = KV(t, [(9.35, 170), (10.1, 0, eout), (16.05, 0), (16.5, 190, ein)]) if T(9.3) < t < T(16.55) else None
            if ha is not None: g_ = KV(t, [(11.6, (442, 226, -22)), (12.05, (394, 288, -10)), (15.1, (394, 288, -10)), (15.5, (442, 226, -22))]); put(cv, H_SUP, g_[0]+ha*.9+hs[0], g_[1]+ha*.8+hs[1], g_[2])
            cv.restore(); continue
        if n == 'trigger': cv.save(); cv.translate(545, 142); cv.rotate(-11*trig); cv.translate(-545, -142); cv.drawPicture(p); cv.restore(); continue
        if n == 'trigger_guard' and full: put(cv, H_INDEX, 3.4*trig+hs[0]*.3+(-1.6)*(1-trig), hs[1]*.3)
        cv.drawPicture(p)
    # --- kesma
    if wr > 1:
        cv.save(); cv.clipPath(PWIN, True); cv.clipPath(skia.Path().addCircle(*map(float, wc), float(wr)), True)
        hl = lambda a, b: smooth((t-T(a))/.25)*(1-smooth((t-T(b))/.3))*(.72+.28*math.sin(t*7))
        ham = KV(t, [(19.25, 66), (19.6, 63), (20.7, 44), (21.55, 0, lambda q: q**2.6)]) if t < T(47) else 0
        if t > T(60): ham = 76*smooth((c-20)/42) if t < T(65.95) else KV(t, [(65.95, 76), (68, 76), (71.5, 66)])
        if t < T(8.8): ham = 66
        if t > T(76): ham = 66 if not (BURST[0] <= t < BURST[-1]+.1) else (0 if c == 0 else 72)
        qn = t > T(78); pv = 1-smooth((t-T(78.95))/.45) if qn else 1
        st = dict(c=c, ham=ham, trig=trig, pin=KV(t, [(21.53, 0), (21.62, 1, eout), (62.8, 1), (63.5, 0)]) if t > T(9) and t < T(73) else 0, ammo=ammo(t), gasfx=gasfx(t), piston=pv, feed=feed, top_gone=st['top_gone'] and t > T(60), mag=not (T(10.7) < t < T(16.0)),
            H=dict(ham=hl(16.95, 21.4), pin=hl(21.2, 22.9)*.8, piston=hl(51.0, 54.7), bolt=max(hl(59.3, 60.9), hl(71.0, 71.6)), spring=max(hl(67.6, 69.3), hl(7.0, 8.4)), carr=0), pinpulse=KV(t, [(21.6, 504), (22.85, 434)]) if T(21.6) < t < T(22.9) else None)
        mech(cv, st)
        if qn and pv < 1: q = pt('#ff5a3c', (1-pv)*(.7+.3*math.sin(t*8)), 1.5); q.setPathEffect(skia.DashPathEffect.Make([7, 5], -t*14)); cv.drawPath(pathof(S_HEAD.union(S_ROD)), q)
        if T(55.0) < t < T(62.0): a = hl(56.0, 58.4); halo(cv, translate(S_CASE, 430.4, 110), a, '#ff3a22', 1.6)
        cv.restore()
        if wr < 630: cv.save(); cv.clipPath(PWIN, True); cv.drawCircle(*map(float, wc), float(wr), pt('#fff1c9', .9, 5/z)); cv.restore()
    # --- qopqoq
    if co > -229 and not (wr > 1 and t > T(16.9) and t < T(72.9)) or (T(16.3) < t < T(17.3)) or (T(72.9) < t < T(73.8)):
        cv.save(); cv.translate(-co*.12, co); cv.rotate(co*.02)
        if co != 0 or not wr > 1: cv.drawPicture(EXT['bolt_cover'])
        cv.restore()
    if full: put(cv, H_GRIP_F, *hs)
    hh = None
    if T(15.95) < t < T(17.4): hh = KV(t, [(15.95, -190), (16.35, 0, eout), (17.4, 0)])+co
    if T(72.9) < t < T(74.4): hh = co+KV(t, [(73.75, 0), (74.3, -230, ein)])
    if hh is not None and z > 1.2: put(cv, H_TOP, 524-co*.12-(hh-co)*.4, 92+hh, 0)
    ls = T(1.0) if 0 else None
    if t < T(3.3): put(cv, H_SUP, 300+hs[0], 146+hs[1])
    elif t > T(73.0): q = KV(t, [(73.0, 260), (73.7, 0, eout), (75.9, 0), (76.6, 420, ein)]); put(cv, H_SUP, 300+hs[0]+q*.5, 146+hs[1]+q) if q < 419 else None
    # --- zarbalar, uchqun, og'iz olovi
    sparks(cv, 506, 110, t-T(21.55), 11, 11, 1, w=.55); sparks(cv, 432, 110, t-T(22.9), 8, 10, 2, '#ffb23e', .42); sparks(cv, 171, 88, t-T(51.55), 11, 12, 3, w=.5); sparks(cv, 602, 92, t-T(65.95), 14, 9, 4); sparks(cv, 437, 107, t-T(72.62), 16, 12, 5, w=.8); sparks(cv, 440, 150, t-T(16.12), 16, 9, 6)
    for b, S_ in [(BANG, 34)]+[(q, 30) for q in BURST]:
        if 0 <= t-b < .24: flash(cv, 35, 110, S_, (t-b)/(.24 if b == BANG else .07), int(b*30) % 97+int((t-b)*30)*3)
        smoke(cv, 20, 108, t-b-.05, 2.3 if b == BANG else 1.7, int(b*10), -16, -10, 11, 1.7)
        if b in BURST and 0 <= t-b-.05 < .9: a = t-b-.05; i = BURST.index(b); put(cv, P_CASE, 470+(60+20*rnd(i))*a*2, 92-(230+60*rnd(i, 2))*a+520*a*a, 1300*a+i*40, 1.25)
    if BANG <= t < BANG+.7: a = t-BANG; cv.save(); put(cv, P_BUL, 60-a*150-1200*max(0, a-.3)**1.6, 110, 0, 1.15); cv.restore(); [cv.drawLine(72-a*150-1200*max(0, a-.3)**1.6, 110+i*2, 100-a*90-900*max(0, a-.3)**1.6, 110+i*2.4, pt('#fff0c0', .7, .8)) for i in (-1, 0, 1)]
    if T(44.2) <= t < T(46.9):
        for i in range(9): smoke(cv, 33-1.5*i, 107, (t-T(43.7)-i*.33), 1.5, i*3, -7, -21, 6, 1.9)
    if t > BURST[-1]+.3:
        for i in range(12): smoke(cv, 33, 107, (t-BURST[-1]-.2-i*.42), 1.6, i*5+1, -6, -21, 6, 1.9)
    if TEJ <= t < TEJ+1.5:   # gilza uchib chiqadi
        a = t-TEJ; q = a/1.15; s_ = 1+2.4*q*q; px = 474-46*q-30*q*q; py = 108-118*q+92*q*q
        for i in range(5): smoke(cv, 474-46*max(0, q-.05*i), 104-118*max(0, q-.05*i)+92*max(0, q-.05*i)**2, a-.06*i, .9, i, -5, -8, 5, .8)
        cv.save(); cv.translate(px, py); cv.rotate(-560*q); cv.scale(s_, s_); cv.translate(18, 0); cv.drawPicture(P_CASE); cv.restore()
    M = cv.getTotalMatrix(); cv.restore(); SEEN['M'] = M; SEEN['z'] = z
def scr(x, y): p = SEEN['M'].mapXY(x, y); return p.x(), p.y()
ACT = [T(9.02), T(15.98), T(25.85), T(47.35), T(58.72), T(67.0)]
def frame(cv, t):
    v35, v38 = T(35.98), T(38.55)
    if v35 <= t < v38: tunnel(cv, t, (t-v35)/(v38-v35))
    elif T(42.24)+.12 <= t < T(44.2): race.t0 = T(42.24)+.12; race(cv, t, (t-race.t0)/(T(44.2)-race.t0))
    else: world(cv, t)
    # yorug'lik: lampa yonishi, chaqnash
    if t < .3: cv.drawColor(col('#04070d', .82*(1-smooth(t/.22))*(.6+.4*math.cos(t*90))))
    if t > END-.35: cv.drawColor(col('#04070d', .8*smooth((t-END+.35)/.3)))
    for b, a, d in [(BANG, .85, .1), (T(22.9), .3, .12)]+[(q, .28, .05) for q in BURST]:
        if 0 <= t-b < .5: cv.drawColor(col('#fff4d0', a*math.exp(-(t-b)/d)))
    if abs(t-v35) < .1 or abs(t-v38) < .1 or abs(t-T(42.24)-.12) < .08: cv.drawColor(col('#fff4d0', .5*(1-min(abs(t-v35), abs(t-v38), abs(t-T(42.24)-.12))/.1)))
    # sarlavha
    if t < T(3.1):
        a = back((t-.28)/.4); b = 1-ein((t-T(2.85))/.22); cv.save(); cv.translate(500, 356); cv.scale(a*b, a*b); cv.rotate(-2)
        if a*b > .02: text(cv, 'АК-47', 0, 0, 186, '#ffb23e', 900, out=INK, ow=30); text(cv, 'чӣ тавр кор мекунад?', 0, 84, 66, '#ffffff', 900, out=INK, ow=18)
        cv.restore()
    # oltita ish: raqamlar
    if T(4.6) < t < T(8.9):
        for i, (px, py, w) in enumerate(((432, 205, 4.85), (520, 128, 5.1), (404, 110, 5.35), (158, 96, 5.6), (462, 98, 5.85), (570, 92, 6.1))):
            a = back((t-T(w))/.3, 2.5); b = 1-smooth((t-T(6.75))/.25) if i < 5 else 1-smooth((t-T(8.5))/.25); q = a*b
            if q > .02:
                X, Y = scr(px, py); R = 46*q*(1 if i < 5 else 1+.75*smooth((t-T(6.9))/.5)+.08*math.sin(t*8)*(t > T(7))); cv.drawCircle(X+5, Y+8, R+6, pt('#05080e', .5)); cv.drawCircle(X, Y, R+7, pt(INK)); cv.drawCircle(X, Y, R, pt('#ff8a2a' if i < 5 else '#d23a26')); cv.drawCircle(X, Y, R, pt('#fff1c9', 1, 4)); text(cv, str(i+1), X, Y+R*.42, R*1.2, '#ffffff', 900)
    counter(cv, t, T(8.9), T(73.35), ACT)
    # teglar
    tg = lambda s, x, y, a, b, w, n=None, sz=62: tag(cv, s, x, y, t, T(a), T(b), scr(*w) if w else None, n, sz)
    tg('ТИРДОН', 640, 440, 9.7, 12.3, (438, 175), 1) if t < T(10.6) or 1 else None
    tag(cv, 'ФАНАР', 790, 770, t, T(12.8), T(14.3), (lambda p: (p.x(), p.y()))(SEEN['mag'].mapXY(412, 222)) if 'mag' in SEEN else None); tg('БОЛҒАЧА', 640, 450, 16.95, 20.2, (531, 124), 2); tg('СӮЗАН', 330, 430, 21.0, 23.2, (478, 110))
    tg('БОРУТ', 500, 470, 26.3, 28.3, (414, 108), 3); tg('ГАЗ', 720, 450, 28.7, 31.0, (418, 109)); tg('ТИР', 260, 450, 31.0, 32.7, (384.5-boff(t), 109)); tg('ХАТҲОИ ПЕЧДОР', 500, 455, 34.2, 35.9, (430.4-boff(t)-24, 108.4), None, 56)
    tg('СӮРОХИИ ГАЗ', 560, 1010, 48.1, 50.7, (153, 101), 4, 56); tg('ПОРШЕН', 520, 440, 51.2 if t < T(52) else 51.2, 54.9, (182+carrier(t) if t < T(52.3) else 260, 88)); tg('ГИЛЗАИ ХОЛӢ', 520, 450, 55.6, 58.4, (416, 108), None, 58)
    tg('ҚУЛФАК', 500, 440, 59.3, 62.6, (470, 107), 5); tg('ФАНАРИ КАЛОН', 500, 470, 67.7, 70.4, (560+carrier(t)*.3, 92), 6, 56); tg('ФИШАНГИ НАВ', 480, 1010, 71.4, 72.9, (min(487, 430+max(0, carrier(t)-11))-22, 112), None, 56)
    # tashqariga chiqib ketgan gilza: "yo'l yopiq" belgisi
    if T(57.15) < t < T(58.5): a = back((t-T(57.15))/.3)*(1-smooth((t-T(58.25))/.2)); X, Y = scr(384, 110); cv.save(); cv.translate(X, Y); cv.scale(a, a); [cv.drawLine(-62, -62*s_, 62, 62*s_, pt(cc, 1, w_)) for w_, cc in ((44, INK), (28, '#e8301c')) for s_ in (1, -1)]; cv.restore()
    dk = back((t-T(60.55))/.35, 1.4)*(1-smooth((t-T(64.75))/.25)) if T(60.5) < t < T(65.1) else 0; door(cv, 500, 962, dk, smooth((t-T(63.4))/.8), smooth((t-T(61.7))/.35)*(1-smooth((t-T(62.95))/.35)))
    speedo(cv, t, 700*KV(t, [(38.75, 0), (42.0, 1, lambda x: x**1.45)]), smooth((t-T(38.6))/.2)*(1-smooth((t-T(42.05))/.08)))
    if T(45.2) < t < T(46.6): a = smooth((t-T(45.3))/.3)*(1-smooth((t-T(46.35))/.2)); text(cv, '?', 640, 640+10*math.sin(t*4), 380*max(.01, a), '#ffb23e', 900, out=INK, ow=34)
    if T(74.9) < t < T(77.3):
        a = back((t-T(75.05))/.4)*(1-smooth((t-T(76.75))/.25))
        if a > .02: cv.drawColor(col('#060c16', .45*min(1, a))); watch(cv, 500, 700, max(.01, a), KV(t, [(75.7, 0), (76.55, 1, lin)])); text(cv, 'СОНИЯ', 500, 1062, 84*max(.01, a), '#ffb23e', 900, out=INK, ow=20)
    if t > T(77.35):
        a = back((t-T(77.5))/.4)*(1-smooth((t-T(80.75))/.25))
        if a > .02: cv.save(); cv.translate(500, 470); cv.scale(a, a); cv.rotate(4*math.sin(t*3)); text(cv, '?', 0, 60, 330, '#ffb23e', 900, out=INK, ow=34); cv.restore()
        tag(cv, 'БЕ ПОРШЕН', 500, 985, t, T(79.0), T(80.95), scr(300, 90), None, 58); a = back((t-T(80.95))/.4, 1.5)
        if a > .02:
            cv.save(); cv.translate(500, 455); cv.scale(a, a); cv.rotate(1.5*math.sin(t*3)); P = skia.Path(); P.addRoundRect(skia.Rect.MakeLTRB(-330, -150, 330, 120), 60, 60); Q = skia.Path(); Q.addPoly([skia.Point(-190, 100), skia.Point(-90, 100), skia.Point(-215, 205)], True); P = skia.Op(P, Q, skia.kUnion_PathOp); cv.save(); cv.translate(10, 16); cv.drawPath(P, pt('#05080e', .5)); cv.restore(); cv.drawPath(P, pt(INK, 1, 16)); cv.drawPath(P, pt('#f8efd2')); text(cv, 'ДАР ШАРҲҲО', 0, -44, 76, '#1c2230', 900); text(cv, 'НАВИС', 0, 44, 76, '#d23a26', 900)
            for i in range(3): cv.drawCircle(-46+46*i, 84-9*max(0, math.sin(t*7-i*.8)), 12, pt('#30567d'))
            cv.restore()
    ilmafzo(cv); karaoke(cv, t, T)
_rg = np.random.default_rng(3)
GR_ = [cv2.resize(cv2.GaussianBlur(_rg.normal(0, 1, (H//2+8, W//2+8)).astype(np.float32), (0, 0), .6), (W, H), interpolation=cv2.INTER_LINEAR)*9+_rg.normal(0, 2.0, (H, W)).astype(np.float32) for _ in range(6)]
yy, xx = np.mgrid[0:H, 0:W]; VIG = (1-.40*np.clip((((xx-540)/760)**2+((yy-860)/1250)**2), 0, 1.6)**1.7).clip(.3, 1).astype(np.float32)[..., None]
def post(a, i):
    s = cv2.resize(a, (W//8, H//8), interpolation=cv2.INTER_AREA).astype(np.float32)/255; g = cv2.GaussianBlur(np.clip(s-.62, 0, 1), (0, 0), 6)*.55; g = cv2.resize(g, (W, H))
    f = a.astype(np.float32); f = 255-(255-f)*(1-g); f *= VIG; f += (GR_[(i//2) % 6]*(.45+f.mean(2)/420))[..., None]; return np.clip(f, 0, 255).astype(np.uint8)
def shoot(i, raw=False):
    s = shoot.s; c = s.getCanvas(); c.clear(skia.ColorBLACK); c.save(); frame(c, i/FPS); c.restore(); a = s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]; return a if raw else post(a, i)
shoot.s = skia.Surface(W, H)
N = int(END*FPS)
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        import time; ims = []
        for q in sys.argv[3:]:
            tt = T(float(q[1:])) if q[0] == 'v' else float(q); t0 = time.time(); a = cv2.resize(shoot(int(tt*FPS)), (360, 640), interpolation=cv2.INTER_AREA); print(q, round(tt, 2), round(time.time()-t0, 2)); cv2.putText(a, q, (6, 20), 0, .6, (0, 255, 255), 2); ims.append(a)
        while len(ims) % 6: ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(ims[i:i+6]) for i in range(0, len(ims), 6)]))
    else:
        n, k = int(sys.argv[2]), int(sys.argv[3]); a, b = N*k//n, N*(k+1)//n; os.makedirs(HERE+'/out/frames', exist_ok=True); o = f'{HERE}/out/frames/'+(sys.argv[4] if len(sys.argv) > 4 else 'p')+f'{k}.mp4'
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10', '-pix_fmt', 'yuv420p', '-threads', '1', o], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(shoot(i).tobytes())
        p.stdin.close(); p.wait(); print(k, a, b)
