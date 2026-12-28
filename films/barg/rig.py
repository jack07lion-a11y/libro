"""Personajlar: hamma holat uzluksiz sonlar bilan beriladi (sakrash bo'lmaydi)."""
import math, numpy as np, skia
from engine.toon import *

INKC = '#2a1a14'
LW = 6.0

def pt(x, y): return np.array([x, y], float)

def shade(cv, path, c, dark=.20, lw=LW, light=None):
    """to'ldirish + yumshoq soya (chap-past) + qo'lda chizilgandek kontur"""
    cv.drawPath(path, fillp(c))
    b = path.getBounds()
    w, h = max(b.width(), 1), max(b.height(), 1)
    cv.save(); cv.clipPath(path, True)
    q = skia.Path(path); q.offset(w * .16, -h * .13)
    try: rest = skia.Op(path, q, skia.PathOp.kDifference_PathOp)
    except Exception: rest = None
    if rest: cv.drawPath(rest, fillp(mix(c, '#3a2350', dark + .12), .75, blur=3))
    q2 = skia.Path(path); q2.offset(-w * .07, h * .08)
    try: hi = skia.Op(path, q2, skia.PathOp.kDifference_PathOp)
    except Exception: hi = None
    if hi: cv.drawPath(hi, fillp(light or mix(c, '#fff2d0', .55), .65, blur=2))
    cv.restore()
    if lw:
        cv.drawPath(path, strokep(lw, INKC))
        cv.save(); cv.translate(.9, .7); cv.drawPath(path, strokep(lw * .35, INKC, .45)); cv.restore()

def line(cv, pts, w=LW * .8, c=INKC, a=1.):
    cv.drawPath(curve(pts, False), strokep(w, c, a))

def ik(S, T, l1, l2, bend):
    d = T - S; L = float(np.hypot(*d))
    L2 = min(max(L, abs(l1 - l2) + 1), l1 + l2 - .5)
    u = d / max(L, 1e-6)
    a = (l1 * l1 - l2 * l2 + L2 * L2) / (2 * L2)
    h = math.sqrt(max(l1 * l1 - a * a, 0))
    E = S + u * a + np.array([-u[1], u[0]]) * h * bend
    return E, S + u * L2

def tube_limb(cv, A, B, C, w0, w1, c, lw=LW):
    P, _ = limb(A, B * 2 - (A + C) / 2, C, w0, w1, 18)
    shade(cv, P, c, lw=lw)

# ---------------------------------------------------------------- turlar
SPEC = dict(
    momiq=dict(fur='#f4ead9', fur2='#fffaf0', inner='#f0a7a0', top='#c8605a', top2='#e8b06a', leg='#f4ead9', shoe='#6b3a46',
               hr=92, body=1.0, legl=86, arm=(62, 60), tail='cat', ears='cat', eye='#2e6a63', nose='#e07f7c'),
    ohu=dict(fur='#c98c56', fur2='#f7e6cc', inner='#e9b597', top='#4f8272', top2='#e7d9a8', leg='#c98c56', shoe='#4a2f24',
             hr=86, body=1.06, legl=124, arm=(72, 68), tail='deer', ears='deer', eye='#4a2a18', nose='#3a231b'),
    bobo=dict(fur='#8e8f99', fur2='#f1eee6', inner='#b9a7a7', top='#8a6a45', top2='#5a6b7c', leg='#4c4650', shoe='#2c2228',
              hr=100, body=1.25, legl=78, arm=(70, 64), tail='badger', ears='badger', eye='#2b1d16', nose='#241a18'),
    hakim=dict(fur='#8b6848', fur2='#e9d3ae', inner='#caa37a', top='#3f5570', top2='#b9c4d0', leg='#3b3340', shoe='#231c22',
               hr=96, body=1.08, legl=78, arm=(60, 58), tail='none', ears='owl', eye='#d99a2b', nose='#e0a13a'))

# hamma poza parametrlari (standart)
DEF = dict(
    x=0., y=0., lean=0., crouch=0., hop=0., breath=0., turn=.25, tilt=0., nod=0.,
    # yuz
    eo=1.0, lid=0., squint=0., gx=0., gy=0., brow=0., browy=0., mc=.25, mo=0., mw=1.0, tear=0., pale=0., blush=.35, pupil=1.0,
    ear=0., tail=0.,
    # qo'l nishonlari: yelkaga nisbatan (x, y); o'ng = tomoshabinning o'ng tomoni
    lx=-34., ly=104., rx=34., ry=104., lb=1., rb=-1.,
    # oyoq (tanaga nisbatan), ko'tarilish
    fl=-30., fr=30., flz=0., frz=0.,
    pl=0., pr=0., hatoff=0.)   # panja ochiqligi 0..1

class Body:
    """bitta kadr chizmasi"""
    def __init__(s, cv, kind, P, seed=0):
        s.cv, s.k, s.P, s.sp = cv, kind, P, SPEC[kind]
        sp = s.sp
        br = P['breath']
        s.hipY = -sp['legl'] - 14 + P['crouch'] + P['hop']
        ch = 108 * (1 + br * .025)
        s.hip = pt(0, s.hipY)
        a = P['lean']
        s.up = pt(math.sin(a), -math.cos(a))
        s.side = pt(math.cos(a), math.sin(a))
        s.sh = s.hip + s.up * ch
        s.neck = s.hip + s.up * (ch + 14)
        s.hc = s.neck + pt(math.sin(a + P['tilt']), -math.cos(a + P['tilt'])) * sp['hr'] * .80 + pt(P['turn'] * 6, P['nod'] * 14)

    def T(s, x, y):  # tana koordinatasi: x yon, y tepaga
        return s.hip + s.side * x + s.up * y

    def shoulder(s, sg):
        return s.T(sg * 40 * s.sp['body'], 92)

    def handpos(s, sg):
        P = s.P
        S = s.shoulder(sg)
        T = S + pt(P['lx' if sg < 0 else 'rx'], P['ly' if sg < 0 else 'ry'])
        l1, l2 = s.sp['arm']
        E, W_ = ik(S, T, l1, l2, P['lb' if sg < 0 else 'rb'])
        return S, E, W_

    # ------------------------------------------------ tana
    def tail(s):
        sp, P, cv = s.sp, s.P, s.cv
        t = P['tail']
        if sp['tail'] == 'cat':
            b = s.T(-28, 16)
            mid = b + pt(-78, 14 - 8 * t)
            tip = b + pt(-92 + 26 * t, -78 - 18 * t)
            p, C = limb(b, mid, tip, 34, 22, 22)
            shade(cv, p, sp['fur'])
        elif sp['tail'] == 'deer':
            b = s.T(-40, 8)
            shade(cv, blob([b + pt(-34, -30 - t * 14), b + pt(-6, -24), b + pt(4, 4), b + pt(-24, 4)]), sp['fur2'])
        elif sp['tail'] == 'badger':
            b = s.T(-52, 4)
            shade(cv, blob([b, b + pt(-52, -6 + t * 8), b + pt(-64, 26 + t * 8), b + pt(-22, 34)]), sp['fur'])

    def foot(s, sg, x, z):
        sp, cv = s.sp, s.cv
        hipj = s.T(sg * 22 * sp['body'], 8)
        ankle = pt(x, -14 - z)
        L = sp['legl'] * .56
        K, A = ik(hipj, ankle, L + 2, L + 2, (-1 if s.P['turn'] > 0 else 1) * min(1, abs(s.P['turn']) * 1.6) - sg * .12 * (1 - min(1, abs(s.P['turn']) * 3)))
        w = 40 * min(sp['body'], 1.15)
        tube_limb(cv, hipj, K, A, w, w * .66, sp['leg'])
        d = 1 if s.P['turn'] >= 0 else -1
        ang = -.35 * min(z / 40, 1) * d
        o = A + pt(10 * d * min(abs(s.P['turn']) * 3, 1), 6)
        q = [(-22, -4), (-10, -13), (14, -11), (30, 0), (26, 10), (-20, 10)]
        pts = []
        for (u, v) in q:
            u *= d
            pts.append(o + pt(u * math.cos(ang) - v * math.sin(ang), u * math.sin(ang) + v * math.cos(ang)))
        shade(cv, blob(pts), sp['shoe'])

    def legs(s):
        P = s.P
        order = [(-1, P['fl'], P['flz']), (1, P['fr'], P['frz'])]
        if P['turn'] < 0: order = order[::-1]
        for sg, x, z in order: s.foot(sg, x, z)

    def torso(s):
        sp, cv, k = s.sp, s.cv, s.k
        B = sp['body']
        T = s.T
        br = 1 + s.P['breath'] * .03
        body = blob([T(-30 * B, 112), T(0, 124), T(30 * B, 112), T(48 * B * br, 66), T(56 * B, 14), T(46 * B, -10),
                     T(0, -18), T(-46 * B, -10), T(-56 * B, 14), T(-48 * B * br, 66)])
        shade(cv, body, sp['top'])
        cv.save(); cv.clipPath(body, True)
        tr = s.P['turn'] * 14
        if k == 'momiq':       # ko'ylak: yoqa va tugma
            cv.drawPath(blob([T(-36, 122), T(tr - 2, 106), T(tr, 88), T(tr - 26, 92)]), fillp(sp['top2']))
            cv.drawPath(blob([T(36, 122), T(tr + 2, 106), T(tr, 88), T(tr + 26, 92)]), fillp(sp['top2']))
            line(cv, [T(-60, 16), T(tr, 8), T(60, 16)], 9, sp['top2'])
            for y in (66, 42): cv.drawCircle(*T(tr, y), 5, fillp(sp['top2']))
        elif k == 'ohu':       # kofta
            cv.drawPath(blob([T(-20, 126), T(tr, 70), T(20, 126)]), fillp(sp['top2']))
            line(cv, [T(-22, 122), T(tr - 3, 68), T(tr - 4, -18)], 7, mix(sp['top'], '#10241c', .45))
            line(cv, [T(22, 122), T(tr + 3, 68), T(tr + 4, -18)], 7, mix(sp['top'], '#10241c', .45))
            for y in (48, 22): cv.drawCircle(*T(tr + 10, y), 5, fillp(sp['top2']))
        elif k == 'bobo':      # fartuk, bo'yoq dog'lari
            cv.drawPath(blob([T(-30 + tr, 96), T(30 + tr, 96), T(46 + tr, 40), T(48 + tr, -22), T(-48 + tr, -22), T(-46 + tr, 40)], .6), fillp('#6d5a48'))
            line(cv, [T(-28 + tr, 94), T(-36, 124)], 9, '#4a3a2e'); line(cv, [T(28 + tr, 94), T(36, 124)], 9, '#4a3a2e')
            r = np.random.default_rng(5)
            for c in ('#d8a93a', '#4d8f6a', '#c44f3a', '#3f6fa8', '#d8a93a', '#e9e2cf'):
                x, y = r.uniform(-32, 32), r.uniform(0, 60)
                cv.drawPath(blob([T(x + tr - 8, y), T(x + tr, y + 6), T(x + tr + 9, y - 1), T(x + tr, y - 8)]), fillp(c, .95))
        elif k == 'hakim':     # palto va stetoskop
            cv.drawPath(blob([T(-18, 130), T(tr, 54), T(18, 130)]), fillp(sp['top2']))
            line(cv, [T(-26, 112), T(tr - 20, 66), T(tr, 46), T(tr + 20, 66), T(26, 112)], 6, '#23252b')
            cv.drawCircle(*T(tr, 40), 11, fillp('#c9ced6')); cv.drawCircle(*T(tr, 40), 11, strokep(4, INKC))
        cv.restore()
        cv.drawPath(body, strokep(LW, INKC))

    def paw(s, W_, E, open_):
        sp, cv = s.sp, s.cv
        d = W_ - E; d = d / max(np.hypot(*d), 1e-6)
        n = pt(-d[1], d[0])
        o = open_
        c = W_ + d * 12
        col_ = sp['fur2'] if s.k == 'momiq' else (mix(sp['fur'], '#2a1a10', .25) if s.k == 'ohu' else sp['fur'])
        base = blob([c - d * 18 - n * 13, c - n * 19, c + d * (15 + 4 * o) - n * 13, c + d * (19 + 7 * o),
                     c + d * (15 + 4 * o) + n * 13, c + n * 19, c - d * 18 + n * 13])
        th = capsule(c - d * 4 - n * 12, c + d * (4 + 6 * o) - n * (22 + 12 * o), 14, 12)
        shade(cv, union(base, th), col_, lw=LW * .85)
        for k in (-1, 1):
            line(cv, [c + d * (18 + 6 * o) + n * k * 6, c + d * (7 + 2 * o) + n * k * 6], 3.6)

    def arm(s, sg):
        S, E, W_ = s.handpos(sg)
        sp, cv = s.sp, s.cv
        w = 36 * min(sp['body'], 1.2)
        tube_limb(cv, S, E, W_, w, w * .68, sp['top'])
        d = W_ - E; d = d / max(np.hypot(*d), 1e-6); n = pt(-d[1], d[0])
        line(cv, [W_ - d * 6 - n * w * .34, W_ - d * 3, W_ - d * 6 + n * w * .34], 5, mix(sp['top'], '#140c10', .5))
        s.paw(W_, E, s.P['pl' if sg < 0 else 'pr'])
        return W_

    # ------------------------------------------------ bosh
    def ears(s, back=True):
        sp, P, cv = s.sp, s.P, s.cv
        r = sp['hr']; t = P['turn']; e = P['ear']   # e: 1 = shalvillagan
        hc = s.hc
        def rot(v, a): return pt(v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))
        for sg in (-1, 1):
            base = hc + pt(sg * r * (.62 - .10 * sg * t) - t * 16, -r * .55)
            a = sg * (e * 1.0) + P['tilt'] * .5
            Q = lambda pts: [base + rot(pt(sg * u, v), a) for u, v in pts]
            k = sp['ears']
            if k == 'cat':
                shade(cv, blob(Q([(-r * .34, 4), (-r * .06, -r * .55), (r * .24, -r * .82), (r * .42, -r * .34), (r * .32, r * .18)]), .7), sp['fur'])
                cv.drawPath(blob(Q([(-r * .10, -r * .06), (r * .14, -r * .56), (r * .27, -r * .22), (r * .2, r * .05)]), .7), fillp(sp['inner']))
            elif k == 'deer':
                shade(cv, blob(Q([(-r * .08, -r * .02), (r * .34, -r * .50), (r * .95, -r * .72), (r * .72, -r * .24), (r * .16, r * .18)])), sp['fur'])
                cv.drawPath(blob(Q([(r * .12, -r * .10), (r * .46, -r * .44), (r * .76, -r * .56), (r * .5, -r * .22), (r * .2, 0)])), fillp(sp['inner']))
            elif k == 'badger':
                shade(cv, blob(Q([(-r * .2, 0), (-r * .08, -r * .36), (r * .22, -r * .40), (r * .36, -r * .10), (r * .18, r * .12)])), '#3c3b45')
                cv.drawPath(blob(Q([(-r * .04, -r * .06), (r * .02, -r * .24), (r * .18, -r * .26), (r * .22, -r * .08)])), fillp(sp['inner']))
            elif k == 'owl':
                shade(cv, blob(Q([(-r * .3, r * .05), (r * .05, -r * .35), (r * .42, -r * .62), (r * .36, -r * .14), (r * .2, r * .2)]), .6), sp['fur'])

    def antlers(s):
        r = s.sp['hr']; t = s.P['turn']
        for sg in (-1, 1):
            b = s.hc + pt(sg * r * .24 - t * 10, -r * .82)
            for a_, b_, c_ in (((0, 0), (sg * 6, -24), (sg * 18, -44)), ((sg * 5, -20), (sg * -2, -34), (sg * -4, -44))):
                p, _ = limb(b + a_, b + b_, b + c_, 13, 8, 10)
                shade(s.cv, p, '#8a6440', lw=LW * .7)

    def head(s):
        sp, P, cv, k = s.sp, s.P, s.cv, s.k
        r = sp['hr']; t = P['turn']; hc = s.hc
        cv.save()
        cv.translate(*hc); cv.rotate(math.degrees(P['tilt'] * .6 + P['lean'] * .55)); cv.translate(-hc[0], -hc[1])
        fur = mix(sp['fur'], '#a9b4c4', P['pale'] * .45)
        fur2 = mix(sp['fur2'], '#c3ccd8', P['pale'] * .45)
        s.ears()
        if k == 'ohu': s.antlers()
        Q = lambda pts: [hc + pt(u * r, v * r) for u, v in pts]
        if k == 'momiq':
            H_ = blob(Q([(0, -.94), (.66, -.78), (.98, -.24), (1.02, .24), (1.16, .42), (.86, .52), (.72, .78), (0, .94), (-.72, .78), (-.86, .52), (-1.16, .42), (-1.02, .24), (-.98, -.24), (-.66, -.78)]))
        elif k == 'ohu':
            H_ = blob(Q([(0, -.98), (.62, -.82), (.90, -.28), (.80, .30), (.54 + t * .1, .84), (t * .16, 1.04), (-.54 + t * .1, .84), (-.80, .30), (-.90, -.28), (-.62, -.82)]))
        elif k == 'bobo':
            H_ = blob(Q([(0, -.92), (.64, -.78), (.98, -.18), (1.04, .34), (.70, .74), (0, .90), (-.70, .74), (-1.04, .34), (-.98, -.18), (-.64, -.78)]))
        else:
            H_ = blob(Q([(0, -.92), (.72, -.76), (1.04, -.08), (.92, .60), (.42, .92), (0, .96), (-.42, .92), (-.92, .60), (-1.04, -.08), (-.72, -.76)]))
        shade(cv, H_, fur)
        cv.save(); cv.clipPath(H_, True)
        fx = t * r * .34
        if k == 'momiq':
            cv.drawPath(blob(Q([(t * .34 - .58, .50), (t * .34, .18), (t * .34 + .58, .50), (t * .34 + .34, .9), (t * .34 - .34, .9)])), fillp(fur2, blur=3))
            cv.drawPath(blob(Q([(-.34 + t * .2, -.98), (-.12 + t * .2, -.62), (t * .2, -.96), (.14 + t * .2, -.6), (.3 + t * .2, -.98)]), .4), fillp('#e3b37c', .9))
        elif k == 'ohu':
            cv.drawPath(blob(Q([(t * .36 - .44, .48), (t * .36, .14), (t * .36 + .44, .48), (t * .36 + .3, 1.1), (t * .36 - .3, 1.1)])), fillp(fur2))
            for u, v, z in ((-.34, -.66, 6), (-.16, -.74, 4.5), (.36, -.64, 5.5)): cv.drawCircle(*(hc + pt(u * r + fx * .5, v * r)), z, fillp('#f7e6cc', .9))
        elif k == 'bobo':
            cv.drawPath(blob(Q([(t * .34 - .12, -.98), (t * .34 + .12, -.98), (t * .34 + .34, .2), (t * .34 + .86, .56), (t * .34, 1.06), (t * .34 - .86, .56), (t * .34 - .34, .2)])), fillp(fur2))
            for sg in (-1, 1):
                cv.drawPath(blob(Q([(t * .34 + sg * .22, -.80), (t * .34 + sg * .58, -.62), (t * .34 + sg * .80, .24), (t * .34 + sg * .46, .30), (t * .34 + sg * .24, -.12)])), fillp('#34323c'))
        else:
            for sg in (-1, 1):
                cv.drawCircle(*(hc + pt(sg * r * .40 + fx * .8, -r * .06)), r * .47, fillp(fur2))
        cv.restore()
        cv.drawPath(H_, strokep(LW, INKC))
        s.face(fur, fur2)
        if k == 'bobo' and s.P.get('hatoff', 0) < .5: s.beret()
        if k == 'hakim' and s.P.get('hatoff', 0) < .5: s.hat()
        if k == 'momiq': s.ribbon()
        cv.restore()

    def ribbon(s):
        r = s.sp['hr']; c = s.hc + pt(-r * .62 - s.P['turn'] * 14, -r * .72)
        for sg in (-1, 1): shade(s.cv, blob([c, c + pt(sg * 30, -20), c + pt(sg * 34, 14)], .6), '#d9635a', lw=LW * .7)
        s.cv.drawCircle(*c, 9, fillp('#b84b48')); s.cv.drawCircle(*c, 9, strokep(3.5, INKC))

    def beret(s):
        r = s.sp['hr']; t = s.P['turn']
        c = s.hc + pt(-t * 8, -r * .76)
        shade(s.cv, blob([c + pt(-r * .78, 8), c + pt(-r * .62, -r * .28), c + pt(r * .05, -r * .46), c + pt(r * .9, -r * .22), c + pt(r * .72, 6), c + pt(0, -4)]), '#7c2f3b')
        line(s.cv, [c + pt(6, -r * .44), c + pt(12, -r * .60)], 7)

    def hat(s):
        r = s.sp['hr']; c = s.hc + pt(-s.P['turn'] * 8, -r * .86)
        shade(s.cv, blob([c + pt(-r * .5, 4), c + pt(-r * .44, -r * .5), c + pt(0, -r * .58), c + pt(r * .44, -r * .5), c + pt(r * .5, 4)], .6), '#2f3442')
        shade(s.cv, blob([c + pt(-r * .84, 2), c + pt(0, -10), c + pt(r * .84, 2), c + pt(0, 14)], .7), '#2f3442')

    def face(s, fur, fur2):
        sp, P, cv, k = s.sp, s.P, s.cv, s.k
        r = sp['hr']; t = P['turn']; hc = s.hc
        fx = t * r * .34
        ey = -r * .04 + P['nod'] * 8
        dx = r * (.40 if k != 'hakim' else .40)
        ew = r * (.19 if k != 'hakim' else .25); eh = r * (.25 if k != 'hakim' else .27)
        if k == 'bobo': ew, eh = r * .13, r * .15
        eo = max(P['eo'], 0.)
        for sg in (-1, 1):
            fs = 1 - .16 * max(0, -sg * t)         # uzoqdagi ko'z torroq
            c = hc + pt(fx + sg * dx * (1 - .1 * abs(t)), ey)
            a, b = ew * fs, eh * (.55 + .45 * min(eo, 1)) * max(eo, 1) ** .6
            op = min(eo, 1.0)
            squ = P['squint']
            top = c[1] - b + (1 - op) * b * 1.55 + P['lid'] * b * .7
            bot = c[1] + b - (1 - op) * b * .45 - squ * b * 1.05
            if bot - top > 4:
                eye = skia.Path(); eye.addOval(skia.Rect.MakeLTRB(c[0] - a, c[1] - b, c[0] + a, c[1] + b))
                cut = skia.Path(); m = (top + bot) / 2
                cut.moveTo(c[0] - a - 6, m)
                cut.quadTo(c[0], 2 * top - m - sg * 0, c[0] + a + 6, m)
                cut.quadTo(c[0], 2 * bot - m - squ * 10, c[0] - a - 6, m); cut.close()
                vis = skia.Op(eye, cut, skia.PathOp.kIntersect_PathOp)
                if vis:
                    cv.drawPath(vis, fillp('#fffdf6'))
                    cv.save(); cv.clipPath(vis, True)
                    pc = c + pt(P['gx'] * a * .42 + t * 3, P['gy'] * b * .36 + 2)
                    pr = a * .72 * P['pupil']
                    cv.drawCircle(*pc, pr, fillp(sp['eye'])); cv.drawCircle(*pc, pr * .62, fillp('#160e0c'))
                    cv.drawCircle(pc[0] - pr * .34, pc[1] - pr * .40, pr * .30, fillp('#ffffff'))
                    cv.drawCircle(pc[0] + pr * .34, pc[1] + pr * .34, pr * .13, fillp('#ffffff', .85))
                    if P['tear'] > .01:
                        cv.drawRect(skia.Rect.MakeLTRB(c[0] - a, bot - b * .42 * P['tear'], c[0] + a, bot + 4), fillp('#bfe3f5', .7))
                    cv.restore()
                    cv.drawPath(vis, strokep(LW * .7, INKC))
                    lidp = skia.Path(); lidp.moveTo(c[0] - a * .98, m - 1); lidp.quadTo(c[0], 2 * top - m - 2, c[0] + a * .98, m - 1)
                    cv.save(); cv.clipPath(eye, True)
                    if top > c[1] - b + 3: cv.drawPath(lidp, strokep(LW * 1.1, INKC))
                    cv.restore()
                    up = skia.Path(); up.addArc(skia.Rect.MakeLTRB(c[0] - a, c[1] - b, c[0] + a, c[1] + b), 205, 130)
                    if top <= c[1] - b + 3: cv.drawPath(up, strokep(LW * 1.15, INKC))
            else:    # yumuq ko'z: yoy (xursand bo'lsa tepaga)
                m = c[1] + b * .22; arc = (1 - 2 * min(squ, 1)) * b * .38
                line(cv, [(c[0] - a, m), (c[0], m + arc), (c[0] + a, m)], LW * .95)
            # qosh
            by = c[1] - eh * 1.34 - P['browy'] * r * .14
            br = P['brow']   # + = xavotir (ichki uchi tepada), - = jahl
            line(cv, [(c[0] - sg * a * .95, by - br * r * .15), (c[0], by - r * .045), (c[0] + sg * a * .95, by + br * r * .10)],
                 LW * (1.9 if k == 'bobo' else .95), '#f4f2ee' if k == 'bobo' else INKC)
            if k in ('bobo', 'hakim'):
                cv.drawCircle(*c, max(ew, eh) * 1.28, strokep(3.5, '#5a4a30', .95))
            if P['tear'] > .55:
                u = P['tear'] - .55
                d = c + pt(sg * a * .2, b + 6 + u * r * 1.0)
                cv.drawPath(blob([d + pt(0, -13), d + pt(7, 2), d + pt(0, 9), d + pt(-7, 2)]), fillp('#bfe6fa', .95))
        if k in ('bobo', 'hakim'):
            line(cv, [hc + pt(fx - dx + max(ew, eh) * 1.28, ey), hc + pt(fx, ey - 7), hc + pt(fx + dx - max(ew, eh) * 1.28, ey)], 3.5, '#5a4a30')
        if P['blush'] > .02:
            for sg in (-1, 1):
                cv.drawCircle(*(hc + pt(fx + sg * r * .66, r * .34)), r * .15, fillp('#f07c6c', .38 * P['blush'] * (1 - P['pale']), blur=8))
        if P['pale'] > .3:
            for sg in (-1, 1):
                line(cv, [hc + pt(fx + sg * dx - 16, ey + eh * 1.25), hc + pt(fx + sg * dx, ey + eh * 1.45), hc + pt(fx + sg * dx + 16, ey + eh * 1.25)], 3.5, '#7d6a8f', (P['pale'] - .3))
        mc, mo, mw = P['mc'], max(P['mo'], 0), P['mw']
        nx = fx * 1.22
        if k == 'hakim':     # tumshuq: og'iz ochilsa pastki qismi tushadi
            n = hc + pt(nx, r * .22)
            if mo > .02: shade(cv, blob([n + pt(-14, 14), n + pt(0, 30 + mo * 26), n + pt(14, 14)], .5), '#c4842c', lw=LW * .6)
            shade(cv, blob([n + pt(-20, -8), n + pt(0, -16), n + pt(20, -8), n + pt(4, 20), n + pt(0, 28), n + pt(-4, 20)], .7), sp['nose'], lw=LW * .7)
            return
        n = hc + pt(nx, r * (.34 if k != 'ohu' else .46))
        nw = r * (.12 if k != 'bobo' else .19)
        shade(cv, blob([n + pt(-nw, -nw * .3), n + pt(0, -nw * .65), n + pt(nw, -nw * .3), n + pt(0, nw * .7)], .8), sp['nose'], lw=LW * .5)
        cv.drawCircle(*(n + pt(-nw * .35, -nw * .25)), nw * .18, fillp('#ffffff', .8))
        my = n[1] + r * .20
        hw = r * .24 * mw
        L = pt(n[0] - hw, my - mc * r * .12); R = pt(n[0] + hw, my - mc * r * .12)
        line(cv, [n + pt(0, nw * .7), pt(n[0], my - r * .03 + mc * 2)], 4)
        if mo > .03:
            p = skia.Path(); p.moveTo(*L)
            p.quadTo(n[0], my + mc * r * .12 - mo * r * .06, *R)
            p.quadTo(n[0], my + mc * r * .16 + mo * r * .52, *L); p.close()
            cv.drawPath(p, fillp('#5c1f27'))
            cv.save(); cv.clipPath(p, True)
            cv.drawCircle(n[0], my + mc * r * .1 + mo * r * .36, r * .17, fillp('#e2736f')); cv.restore()
            cv.drawPath(p, strokep(LW * .7, INKC))
        else:
            p = skia.Path(); p.moveTo(*L); p.quadTo(n[0], my + mc * r * .15, *R)
            cv.drawPath(p, strokep(LW * .8, INKC))
        if k == 'momiq':
            for sg in (-1, 1):
                for j in (-1, 1):
                    a_ = hc + pt(nx + sg * r * .46, r * .40 + j * 6)
                    line(cv, [a_, a_ + pt(sg * r * .34, j * 5 - 4), a_ + pt(sg * r * .66, j * 12)], 2.4, '#8a6f63', .8)
        if k == 'bobo':     # soqol-mo'ylov
            for sg in (-1, 1):
                b = pt(n[0], n[1] + 8)
                shade(cv, blob([b, b + pt(sg * r * .34, -2), b + pt(sg * r * .68, r * .22), b + pt(sg * r * .74, r * .46), b + pt(sg * r * .34, r * .28)]), '#f3f0ea', dark=.08, lw=LW * .7)

    def draw(s, legs=True, arms=True):
        sp = s.sp
        if legs:
            s.tail()
            s.legs()
        back = -1 if s.P['turn'] >= 0 else 1
        hb = s.handpos(back)
        behind = hb[2][1] > hb[0][1] + 40 and abs(s.P['turn']) > .5
        if behind and arms: s.arm(back)
        s.torso()
        s.head()
        if arms: s.front_arms(behind)

    def front_arms(s, behind=False):
        back = -1 if s.P['turn'] >= 0 else 1
        if not behind: s.arm(back)
        s.arm(-back)

def shadow(cv, x, y, w, a=.28):
    cv.drawOval(skia.Rect.MakeLTRB(x - w, y - w * .16, x + w, y + w * .16), fillp('#12070f', a, blur=10))
