"""Qahramonlar: antropomorfik hayvonlar rigi. Mahalliy koordinata: (0,0) oyoq osti, tepaga manfiy."""
import math, skia
from kit import *

# poza parametrlari (hammasi son: keyingi pozaga silliq o'tadi). Qo'l: yelkaga nisbatan, qo'l uzunligida; +x = oldinga.
DEF = dict(lean=0., bob=0., sq=0., hr=0., hx=0., hy=0., turn=.55,
           anx=.18, any=.92, afx=-.12, afy=.92, fnx=0., fny=0., ffx=0., ffy=0.,
           eo=1., happy=0., gx=.25, gy=0., br=0., bt=0., mo=0., ms=.35, mw=1., ear=0., tail=0.,
           blush=0., sweat=0., tear=0., dizzy=0., sleep=0., fan=0., rot=0.)

SP = dict(
 puppy=dict(L=44, T=68, Wb=80, Wc=58, R=62, A=68, aw=25, lw_=28, hand=16, foot=30, fur='#e8b878', belly='#fbe8c4', ear='floppy', earc='#9a5a34', muz='dog', tail='stub', cloth='scarf', cc='#d8423a', patch='#a8663a'),
 peacock=dict(L=76, T=92, Wb=92, Wc=62, R=48, A=82, aw=22, lw_=17, hand=14, foot=28, fur='#2577a8', belly='#35a8a0', ear='none', earc='#2577a8', muz='beak', tail='fan', cloth='vest', cc='#d9a520', legc='#d99a50'),
 fox=dict(L=84, T=92, Wb=72, Wc=62, R=54, A=92, aw=21, lw_=24, hand=14, foot=30, fur='#e8702a', belly='#fdf0dc', ear='point', earc='#e8702a', muz='fox', tail='bushy', cloth='vest', cc='#3f7a52', paw='#4a2a26'),
 wolf=dict(L=92, T=112, Wb=82, Wc=96, R=60, A=112, aw=27, lw_=30, hand=19, foot=40, fur='#8b92a6', belly='#d9dbe2', ear='point', earc='#8b92a6', muz='wolf', tail='bushy', cloth='overalls', cc='#7a5a9a'),
 tiger=dict(L=124, T=148, Wb=104, Wc=132, R=70, A=146, aw=36, lw_=40, hand=25, foot=48, fur='#f0962c', belly='#fff0d4', ear='round', earc='#f0962c', muz='cat', tail='long', cloth='chapan', cc='#24508c', stripes='#4a2420'),
 bear=dict(L=82, T=186, Wb=196, Wc=170, R=66, A=146, aw=54, lw_=58, hand=34, foot=58, fur='#8a5230', belly='#c99468', ear='round', earc='#8a5230', muz='bear', tail='dot', cloth='belt', cc='#c0392b'),
 turtle=dict(L=34, T=84, Wb=84, Wc=62, R=40, A=62, aw=23, lw_=30, hand=15, foot=34, fur='#7fae5a', belly='#e6d9a0', ear='none', earc='#7fae5a', muz='turtle', tail='dot', cloth='shell', cc='#7a5232'),
 rabbit=dict(L=78, T=78, Wb=66, Wc=48, R=50, A=74, aw=16, lw_=20, hand=11, foot=38, fur='#f6efe8', belly='#ffffff', ear='long', earc='#f6efe8', muz='rabbit', tail='puff', cloth='dress', cc='#c77bc0'),
 sloth=dict(L=56, T=108, Wb=100, Wc=80, R=54, A=150, aw=28, lw_=32, hand=18, foot=34, fur='#a38b6c', belly='#d8c6a4', ear='none', earc='#a38b6c', muz='sloth', tail='dot', cloth='cap', cc='#5a7ac0'),
 squirrel=dict(L=40, T=58, Wb=62, Wc=46, R=46, A=58, aw=16, lw_=20, hand=11, foot=30, fur='#c05a2c', belly='#f8dcb0', ear='tuft', earc='#c05a2c', muz='squirrel', tail='squirrel', cloth='toolbelt', cc='#3a8a8a'),
)
def height(sp): s = SP[sp]; return s['L']+s['T']+s['R']*1.8

def ik(sx, sy, tx, ty, l, bend):
    dx, dy = tx-sx, ty-sy; d = math.hypot(dx, dy) or 1e-3
    d2 = min(d, l*.999); ux, uy = dx/d, dy/d
    hx, hy = sx+ux*d2, sy+uy*d2
    h = math.sqrt(max((l/2)**2-(d2/2)**2, 0))
    mx, my = sx+ux*d2/2, sy+uy*d2/2
    return (mx - uy*h*bend, my + ux*h*bend), (hx, hy)

def limb(cv, a, b, c, w0, w1, color, line, shade=.2):
    pts = [a, ((a[0]+b[0]*3)/4, (a[1]+b[1]*3)/4)] if False else None
    pts = bez(a, (2*b[0]-(a[0]+c[0])/2, 2*b[1]-(a[1]+c[1])/2), c, 9)
    ws = [lerp(w0, w1, i/8) for i in range(9)]
    shape(cv, tube(pts, ws), color, line, 2.8, shade, off=w1*.28)

def hand(cv, x, y, ang, r, color, line, kind='paw'):
    cv.save(); cv.translate(x, y); cv.rotate(ang)
    p = smooth([(-r*.8, -r*.75), (r*.35, -r*.95), (r*1.05, -r*.3), (r*1.05, r*.4), (r*.3, r*.95), (-r*.8, r*.7)])
    th = oval(r*.05, -r*.9, r*.34, r*.46, 40)
    shape(cv, th, color, line, 2.6, .15)
    shape(cv, p, color, line, 2.8, .2)
    for k in (-.25, .3): cv.drawLine(r*.55, r*k, r*1.0, r*k*1.1, stroke(line, 2.2, .7))
    cv.restore()

def foot(cv, x, y, r, color, line, lift=0):
    p = smooth([(x-r*.55, y-r*.45), (x+r*.2, y-r*.58), (x+r*.95, y-r*.3), (x+r*1.0, y), (x, y+r*.04), (x-r*.6, y-r*.02)])
    shape(cv, p, color, line, 2.8, .22)
    for k in (.45, .72): cv.drawLine(x+r*k, y-r*.04, x+r*(k+.07), y-r*.2, stroke(line, 2.2, .7))

# ---------------------------------------------------------------- dum
def tail(cv, sp, s, P, hx, hy, t):
    k = s['tail']; fur = s['fur']; line = dark(fur, .55); w = P['tail']
    if k == 'stub':
        a = math.radians(-135 - w*25)
        pts = bez((hx-20, hy-6), (hx-48+math.cos(a)*10, hy-20), (hx-30+math.cos(a)*52, hy-6+math.sin(a)*52), 8)
        shape(cv, tube(pts, [24, 25, 24, 22, 20, 17, 13, 9]), fur, line, 2.8)
    elif k in ('bushy',):
        sw = w*26
        pts = bez((hx-16, hy), (hx-135, hy+30), (hx-150+sw, hy-95-abs(sw)*.3), 11)
        ws = [22, 34, 48, 62, 70, 72, 66, 54, 40, 24, 8]
        path = tube(pts, ws)
        def tip(c): c.drawPath(oval(pts[-1][0], pts[-1][1]+6, 46, 40), fill(s['belly']))
        shape(cv, path, fur, line, 3, inside=tip)
    elif k == 'long':
        sw = w*34
        pts = bez((hx-26, hy), (hx-170, hy+80), (hx-160+sw, hy-105), 12)
        path = tube(pts, [34, 33, 31, 29, 28, 27, 26, 25, 25, 26, 27, 22])
        def st(c):
            for i in (3, 5, 7, 9): c.drawCircle(pts[i][0], pts[i][1], 9, stroke(s['stripes'], 9))
        shape(cv, path, fur, line, 3, inside=st)
    elif k == 'squirrel':
        sw = w*22
        pts = [(hx-16, hy+2), (hx-62, hy+4), (hx-92, hy-34), (hx-88+sw*.3, hy-88), (hx-66+sw*.6, hy-128), (hx-84+sw, hy-162), (hx-124+sw*1.2, hy-156), (hx-134+sw*1.3, hy-128)]
        path = tube(pts, [18, 40, 62, 74, 76, 62, 44, 22])
        def st(c): c.drawPath(smooth(pts, False), stroke(lite(fur, .45), 15, .9))
        shape(cv, path, fur, line, 3, inside=st)
    elif k == 'puff':
        shape(cv, oval(hx-s['Wb']*.48, hy-6+w*3, 21, 20), '#ffffff', dark('#c8b8b8', .3), 2.6)
    elif k == 'dot':
        shape(cv, oval(hx-s['Wb']*.47, hy-4, 14+w*2, 12), dark(fur, .1), line, 2.6)

def fan(cv, s, P, cx, cy, t):
    """tovus dumi: fan=0 yig'iq (orqada sudraladi), fan=1 yoyiq"""
    f = P['fan']; R = 190
    n = 13
    for i in range(n):
        u = i/(n-1)
        ang = lerp(lerp(158, 196, u), lerp(172, 368, u), f) + math.sin(t*2.2+i)*1.2 + P['tail']*6
        a = math.radians(ang); ln = lerp(150 + 20*math.sin(i*2.1), R+40*math.sin(u*math.pi), f)
        ex, ey = cx+math.cos(a)*ln, cy+math.sin(a)*ln
        pts = bez((cx, cy), (cx+math.cos(a)*ln*.5, cy+math.sin(a)*ln*.5+lerp(24, 0, f)), (ex, ey), 7)
        shape(cv, tube(pts, [6, 14, 22, 30, 40, 46, 34]), mix('#1f8a78', '#2a9a5c', (i % 3)/2), '#0e4444', 2.2, .15)
        x, y = pts[5]
        cv.drawPath(oval(x, y, 17, 20, ang-90), fill('#e8b830'))
        cv.drawPath(oval(x, y+1, 11, 13, ang-90), fill('#18a0b0'))
        cv.drawPath(oval(x, y+3, 6, 7, ang-90), fill('#1c2a70'))

# ---------------------------------------------------------------- yuz
def eye(cv, x, y, rx, ry, P, skin, line, far=False):
    eo = clamp(P['eo']); hp = P['happy']
    if P['dizzy'] > .5:
        p = skia.Path(); p.moveTo(x, y)
        for i in range(40):
            a = i*.42 + P['_t']*9; r = i/40*rx*1.15
            p.lineTo(x+math.cos(a)*r, y+math.sin(a)*r)
        cv.drawPath(oval(x, y, rx*1.15, ry), fill('#ffffff')); cv.drawPath(p, stroke(line, 2.6)); return
    if hp > .55:
        p = skia.Path(); p.moveTo(x-rx, y+ry*.25); p.quadTo(x, y-ry*.9, x+rx, y+ry*.25)
        cv.drawPath(p, stroke(line, max(3.4, rx*.34))); return
    if eo < .12:
        p = skia.Path(); p.moveTo(x-rx, y); p.quadTo(x, y+ry*(.55 if P['bt'] >= -.3 else -.1), x+rx, y)
        cv.drawPath(p, stroke(line, max(3.2, rx*.3))); return
    big = max(1.0, P['eo'])
    rx *= (1+(big-1)*.5); ry *= (1+(big-1)*.7)
    e = oval(x, y, rx, ry)
    cv.drawPath(e, fill('#fffdf6'))
    cv.save(); cv.clipPath(e, doAntiAlias=True)
    pr = min(rx, ry)*(.68 if big < 1.15 else .5)
    px, py = x+P['gx']*(rx-pr*.75), y+P['gy']*(ry-pr*.75)+ry*.08
    cv.drawCircle(px, py, pr, fill('#3a1f18'))
    cv.drawCircle(px, py+pr*.3, pr*.62, fill('#7a4424', .8))
    cv.drawCircle(px, py, pr*.55, fill('#140a0c'))
    cv.drawCircle(px+pr*.34, py-pr*.38, pr*.32, fill('#ffffff'))
    cv.drawCircle(px-pr*.34, py+pr*.36, pr*.15, fill('#ffffff', .8))
    if P['tear'] > .1: cv.drawPath(oval(x, y+ry*.85, rx*1.1, ry*.3*P['tear']), fill('#8fd4ff', .75))
    # qovoq
    if eo < .99 or abs(P['bt']) > .15:
        top = y-ry + 2*ry*(1-min(eo, 1))*.92
        tilt = P['bt']*ry*.55*(1 if not far else -1)
        lid = poly([(x-rx*2, y-ry*3), (x+rx*2, y-ry*3), (x+rx*1.2, top+tilt), (x-rx*1.2, top-tilt)])
        cv.drawPath(lid, fill(skin))
        cv.drawLine(x-rx*1.2, top-tilt, x+rx*1.2, top+tilt, stroke(line, 3))
    if hp > .1:
        cv.drawPath(oval(x, y+ry*(2.1-hp*1.9), rx*1.5, ry), fill(skin))
    cv.restore()
    cv.drawPath(e, stroke(line, 2.6))

def mouth(cv, x, y, w, P, line, buck=False):
    mo, ms = clamp(P['mo']), P['ms']; w *= P['mw']
    if mo < .08:
        p = skia.Path(); p.moveTo(x-w, y-ms*w*.45); p.quadTo(x, y+ms*w*.95, x+w, y-ms*w*.45)
        cv.drawPath(p, stroke(line, 3.4))
    else:
        h = w*(.35+mo*1.25)
        p = skia.Path(); top = y-ms*w*.35
        p.moveTo(x-w*(1-mo*.15), top)
        p.quadTo(x, top+ms*w*.45, x+w*(1-mo*.15), top)
        p.cubicTo(x+w*.85, top+h*(.95+.2*ms), x-w*.85, top+h*(.95+.2*ms), x-w*(1-mo*.15), top); p.close()
        cv.drawPath(p, fill('#5a1f30'))
        cv.save(); cv.clipPath(p, doAntiAlias=True)
        cv.drawPath(oval(x, top+h*.98, w*.62, h*.42), fill('#ee7080'))
        if ms > .1: cv.drawRect(skia.Rect(x-w, top-4, x+w, top+h*.18), fill('#fffaf0'))
        cv.restore()
        cv.drawPath(p, stroke(line, 3))
    if buck:
        r = skia.Rect(x-w*.34, y+ms*w*.25, x+w*.34, y+ms*w*.25+w*.55)
        cv.drawRoundRect(r, 3, 3, fill('#ffffff')); cv.drawRoundRect(r, 3, 3, stroke(line, 2))
        cv.drawLine(x, r.top(), x, r.bottom(), stroke(line, 1.6))

def ears(cv, s, P, R, front, t):
    k = s['ear']; fur = s['earc']; line = dark(fur, .55); e = P['ear']; tn = P['turn']
    for side in (-1, 1):
        is_near = side < 0
        if k == 'floppy':
            if not front: continue
            bx, by = side*R*.74 - tn*R*.12, -R*.55
            a = side*(10 + e*-42) + (side*5 if e else 0)
            cv.save(); cv.translate(bx, by); cv.rotate(-a)
            p = smooth([(-R*.2, -R*.2), (R*.24, -R*.16), (side*R*.12+R*.34, R*.52), (side*R*.14+R*.06, R*.92), (side*R*.1-R*.3, R*.66), (-R*.34, R*.12)])
            shape(cv, p, fur, line, 3)
            cv.restore()
        elif front: continue
        elif k in ('point', 'tuft', 'round'):
            bx, by = side*R*.62 - tn*R*.16, -R*.68
            cv.save(); cv.translate(bx, by); cv.rotate(side*(16 - e*38) - tn*6)
            if k == 'round':
                shape(cv, oval(0, -R*.12, R*.34, R*.36), fur, line, 3)
                cv.drawPath(oval(0, -R*.08, R*.19, R*.21), fill(mix(s['belly'], '#e8808a', .35)))
            else:
                h = R*(.98 if k == 'point' else .72)
                p = smooth([(-R*.34, R*.12), (-R*.2, -h*.55), (0, -h), (R*.22, -h*.5), (R*.34, R*.12)], True, 1/9)
                shape(cv, p, fur, line, 3)
                cv.drawPath(smooth([(-R*.18, R*.02), (-R*.02, -h*.68), (R*.18, R*.02)]), fill(mix(s['belly'], '#d86a70', .3)))
                if k == 'tuft':
                    for d in (-10, 0, 10): cv.drawLine(0, -h+4, d, -h-R*.3, stroke(line, 3.5))
            cv.restore()
        elif k == 'long':
            bx, by = side*R*.34 - tn*R*.1, -R*.8
            cv.save(); cv.translate(bx, by)
            cv.rotate(side*9 - e*side*26 - max(0, -e)*44 - tn*8)
            bend = max(0, -e)*R*.7 + (R*.34 if side > 0 else 0)*clamp(.5-e)
            pts = bez((0, R*.2), (-bend*.2, -R*1.3), (bend, -R*1.95+bend*.6), 9)
            ws = [R*.34, R*.46, R*.56, R*.6, R*.6, R*.56, R*.48, R*.36, R*.18]
            shape(cv, tube(pts, ws), fur, dark('#c9b0b4', .35), 3)
            cv.drawPath(tube(pts[1:-1], [x*.45 for x in ws[1:-1]]), fill('#f0a0ae', .85))
            cv.restore()

def head(cv, sp, s, P, t):
    R = s['R']; fur = s['fur']; line = dark(fur, .6); tn = P['turn']; m = s['muz']; bel = s['belly']
    if sp == 'rabbit': line = dark('#c9a8ae', .5)
    ears(cv, s, P, R, False, t)
    fx = tn*R*.34        # yuz markazi siljishi
    if m == 'fox':
        sk = smooth([(0, -R), (R*.72, -R*.76), (R*1.02, -R*.04), (R*.92, R*.34), (R*1.2, R*.5), (R*.46, R*.86), (0, R*.92), (-R*.46, R*.86), (-R*1.2, R*.5), (-R*.92, R*.34), (-R*1.02, -R*.04), (-R*.72, -R*.76)])
    elif m in ('wolf', 'cat'):
        sk = smooth([(0, -R), (R*.74, -R*.74), (R, -R*.02), (R*.96, R*.3), (R*1.16, R*.54), (R*.56, R*.8), (0, R*.94), (-R*.56, R*.8), (-R*1.16, R*.54), (-R*.96, R*.3), (-R, -R*.02), (-R*.74, -R*.74)])
    elif m in ('dog', 'squirrel', 'rabbit'):
        sk = smooth([(0, -R*.98), (R*.76, -R*.72), (R*.98, 0), (R*1.06, R*.46), (R*.56, R*.86), (0, R*.92), (-R*.56, R*.86), (-R*1.06, R*.46), (-R*.98, 0), (-R*.76, -R*.72)])
    elif m == 'turtle':
        sk = smooth([(0, -R), (R*.8, -R*.7), (R*1.04, R*.1), (R*.8, R*.74), (0, R*.94), (-R*.76, R*.7), (-R, 0), (-R*.74, -R*.74)])
    elif m == 'beak':
        sk = oval(0, 0, R*.92, R)
    else:
        sk = oval(0, 0, R*1.04, R*.96)
    def inside(c):
        if m in ('fox', 'wolf', 'cat'):
            c.drawPath(smooth([(-R*1.4, R*.3), (-R*.5, R*.22), (fx-R*.14, R*.34), (fx, R*.05), (fx+R*.14, R*.34), (fx+R*.55, R*.2), (R*1.4, R*.25), (R*1.3, R*1.4), (-R*1.3, R*1.4)]), fill(bel))
            if m == 'cat':
                for sd in (-1, 1):
                    c.drawPath(oval(fx+sd*R*.34, -R*.3, R*.24, R*.13, sd*-14), fill(bel))
                    for k, yy in enumerate((-.06, .22, .46)):
                        c.drawPath(poly([(sd*R*1.25, R*(yy-.08)), (sd*R*(.66+k*.02)+fx*.3, R*(yy+.06)), (sd*R*1.25, R*(yy+.13))]), fill(s['stripes']))
                for dx in (-.24, 0, .24):
                    c.drawPath(poly([(fx*.7+R*(dx-.09), -R*1.1), (fx*.7+R*(dx+.09), -R*1.1), (fx*.7+R*dx*.8, -R*(.56 if dx == 0 else .66))]), fill(s['stripes']))
        if m == 'dog':
            c.drawPath(oval(fx+R*.38, -R*.06, R*.34, R*.4, 18), fill(s['patch']))
            c.drawPath(smooth([(fx-R*.1, -R*.5), (fx+R*.04, -R*.2), (fx+R*.5, R*.5), (fx, R*.9), (fx-R*.55, R*.5), (fx-R*.1, -R*.1)]), fill(bel))
        if m in ('squirrel', 'rabbit'):
            c.drawPath(oval(fx, R*.55, R*.66, R*.46), fill(bel))
        if m == 'bear':
            pass
        if m == 'sloth':
            c.drawPath(oval(fx, R*.06, R*.82, R*.72), fill(bel))
            for sd in (-1, 1):
                c.drawPath(oval(fx+sd*R*.4, R*.02, R*.38, R*.19, sd*24), fill('#6a4e3a'))
        if m == 'beak':
            c.drawPath(oval(fx, -R*.02, R*.5, R*.3), fill('#f4f1e4', .0))
            for sd in (-1, 1): c.drawPath(oval(fx+sd*R*.3, -R*.1, R*.3, R*.34), fill('#f6f3e6'))
        if m == 'turtle':
            for dx, dy in ((-.4, -.62), (-.1, -.74), (-.6, -.35)):
                c.drawCircle(R*dx, R*dy, R*.09, fill(dark(fur, .22)))
    shape(cv, sk, fur, line, 3.2, inside=inside)
    ears(cv, s, P, R, True, t)
    if sp == 'puppy':   # tepa kokil
        cv.drawPath(smooth([(fx*.4-R*.2, -R*.96), (fx*.4-R*.06, -R*1.28), (fx*.4+R*.02, -R*1.04), (fx*.4+R*.2, -R*1.2), (fx*.4+R*.18, -R*.94)], True, 1/8), fill(fur))
    if sp == 'peacock':
        for i, d in enumerate((-.34, -.08, .2)):
            a = math.sin(t*3+i)*.04 + d
            ex, ey = a*R*1.5 - R*.06, -R*1.62 - (R*.14 if i == 1 else 0)
            cv.drawLine(d*R*.5, -R*.9, ex, ey, stroke(line, 3))
            cv.drawCircle(ex, ey, R*.14, fill('#18a0b0')); cv.drawCircle(ex, ey, R*.14, stroke('#e8b830', 3.5))
    # ko'z joylari
    ey = -R*.1; dx = R*.34; ex0 = R*.2; ey0 = R*.26
    if m in ('cat', 'wolf', 'fox'): ex0, ey0, ey = R*.17, R*.19, -R*.08
    if m == 'bear': ex0, ey0, dx, ey = R*.12, R*.14, R*.32, -R*.14
    if m == 'sloth': ex0, ey0, dx, ey = R*.13, R*.14, R*.38, R*.02
    if m == 'turtle': ex0, ey0 = R*.2, R*.25
    if sp == 'wolf': ex0 *= 1.05
    eskin = '#6a4e3a' if m == 'sloth' else ('#f6f3e6' if m == 'beak' else fur)
    if sp == 'puppy': eskin = fur
    Pn = dict(P)
    if sp == 'wolf' and P['dizzy'] < .5 and P['happy'] < .5: Pn['gy'] = P['gy']
    eye(cv, fx-dx, ey, ex0, ey0, Pn, eskin, line)
    P2 = dict(Pn)
    if sp == 'wolf': P2['gx'] = P['gx']*.3+.25; P2['gy'] = P['gy']-.25   # g'ilayroq, anqov
    eye(cv, fx+dx, ey, ex0*.92, ey0*.95, P2, s['patch'] if sp == 'puppy' else eskin, line, True)
    # qoshlar
    for sd in (-1, 1):
        bx, by = fx+sd*dx, ey-ey0-R*.14-P['br']*R*.17
        tilt = -P['bt']*R*.15*sd
        p = skia.Path(); p.moveTo(bx-ex0*.95, by-tilt); p.quadTo(bx, by-R*.09, bx+ex0*.95, by+tilt)
        cv.drawPath(p, stroke(dark(fur, .62) if sp != 'rabbit' else '#8a6a70', R*.075 if sp not in ('bear', 'wolf', 'tiger') else R*.11))
    nose = '#3a1c24'
    # tumshuq va og'iz
    if m in ('dog', 'wolf', 'bear', 'cat'):
        mw, mh, my = dict(dog=(.5, .34, .42), wolf=(.56, .4, .46), bear=(.58, .46, .4), cat=(.54, .34, .44))[m]
        mx = fx*1.34
        if m == 'wolf':
            mp = smooth([(mx-R*.46, R*.14), (mx+R*.3, R*.1), (mx+R*.86, R*.26), (mx+R*.82, R*.62), (mx+R*.2, R*.86), (mx-R*.42, R*.66)])
        else:
            mp = oval(mx, R*my, R*mw, R*mh)
        shape(cv, mp, bel if m != 'wolf' else mix(bel, fur, .15), line, 2.6, .16, hi=.1)
        if m == 'cat':
            for sd in (-1, 1):
                for k in (-1, 0, 1):
                    cv.drawLine(mx+sd*R*.34, R*(.46+k*.08), mx+sd*R*1.16, R*(.4+k*.2), stroke('#fffaf0', 2, .9))
        nx = mx + (R*.62 if m == 'wolf' else tn*R*.08); ny = R*(my-mh*.62) if m != 'wolf' else R*.3
        nr = dict(dog=.2, wolf=.2, bear=.23, cat=.17)[m]*R
        shape(cv, smooth([(nx-nr, ny-nr*.5), (nx, ny-nr*.72), (nx+nr, ny-nr*.5), (nx+nr*.3, ny+nr*.55), (nx-nr*.3, ny+nr*.55)]), nose if m != 'cat' else '#b04a50', line, 2, .1, hi=.3)
        cv.drawCircle(nx-nr*.3, ny-nr*.3, nr*.2, fill('#ffffff', .75))
        cv.drawLine(nx, ny+nr*.55, nx-R*.01, R*(my+.04), stroke(line, 2.6))
        mouth(cv, mx + (R*.12 if m == 'wolf' else 0), R*(my+.14), R*(.27 if m != 'wolf' else .42), P, line, False)
        if m == 'wolf' and P['mo'] < .1:   # osilgan til
            tx = mx+R*.34
            shape(cv, smooth([(tx-R*.12, R*.66), (tx+R*.14, R*.66), (tx+R*.14, R*.94), (tx, R*1.02), (tx-R*.12, R*.92)]), '#ee7080', line, 2.4)
        if sp == 'puppy' and P['mo'] < .08 and P['ms'] > .45:
            shape(cv, oval(mx+R*.04, R*(my+.29), R*.1, R*.11), '#ee7080', line, 2.2)
    elif m == 'fox':
        mx = fx
        p = smooth([(mx-R*.3, R*.12), (mx+R*.3, R*.1), (mx+R*1.06, R*.36), (mx+R*1.12, R*.48), (mx+R*.5, R*.7), (mx-R*.2, R*.62)])
        shape(cv, p, fur, line, 2.6, inside=lambda c: c.drawPath(oval(mx+R*.4, R*.72, R*.82, R*.34), fill(bel)))
        shape(cv, oval(mx+R*1.08, R*.36, R*.13, R*.11), nose, line, 1.5, hi=.3)
        mouth(cv, mx+R*.46, R*.52, R*.28, P, line)
    elif m in ('squirrel', 'rabbit'):
        mx = fx*1.2
        shape(cv, smooth([(mx-R*.11, R*.24), (mx+R*.11, R*.24), (mx, R*.37)]), '#c05868' if m == 'rabbit' else nose, line, 2)
        cv.drawLine(mx, R*.36, mx, R*.46, stroke(line, 2.4))
        mouth(cv, mx, R*.48, R*.22, P, line, buck=(m == 'squirrel' or P['mo'] < .1))
        for sd in (-1, 1):
            for k in (-1, 1): cv.drawLine(mx+sd*R*.2, R*(.4+k*.04), mx+sd*R*.78, R*(.36+k*.14), stroke(line, 1.6, .6))
    elif m == 'sloth':
        mx = fx*1.15
        shape(cv, oval(mx, R*.24, R*.2, R*.13), nose, line, 1.5, hi=.3)
        mouth(cv, mx, R*.52, R*.3, P, line)
    elif m == 'turtle':
        mx = fx*1.15
        for sd in (-1, 1): cv.drawCircle(mx+sd*R*.08, R*.22, R*.04, fill(line))
        mouth(cv, mx, R*.52, R*.44, P, line)
        # ko'zoynak
        for sd in (-1, 1): cv.drawCircle(fx+sd*dx, ey+R*.02, R*.31, stroke('#c9952a', 3.4))
        cv.drawLine(fx-R*.04, ey, fx+R*.04, ey, stroke('#c9952a', 3.4))
    elif m == 'beak':
        mx = fx*1.2; mo = P['mo']
        cv.drawPath(smooth([(mx-R*.18, R*.34), (mx+R*.2, R*.34+mo*R*.1), (mx+R*.56, R*.48+mo*R*.34), (mx, R*.6+mo*R*.3)]), fill('#c07a18'))
        shape(cv, smooth([(mx-R*.28, R*.16), (mx+R*.16, R*.1), (mx+R*.8, R*(.36-P['ms']*.02)), (mx+R*.2, R*.46), (mx-R*.22, R*.4)]), '#f2b030', line, 2.6)
    if P['blush'] > .05:
        for sd in (-1, 1):
            cv.drawPath(oval(fx+sd*R*.62, R*.3, R*.2, R*.12), fill('#ff5a6e', .45*P['blush'], blur=6))
    if s['cloth'] == 'cap':   # tungi qalpoq
        sw = math.sin(t*1.3)*4
        p = smooth([(-R*.78, -R*.6), (0, -R*1.14), (R*.7, -R*.72), (R*.2, -R*1.36), (-R*.8, -R*1.5+sw), (-R*1.36, -R*.9+sw), (-R*1.14, -R*.82+sw), (-R*.9, -R*1.1)])
        shape(cv, p, s['cc'], dark(s['cc'], .5), 3)
        shape(cv, oval(-R*1.28, -R*.82+sw, R*.17, R*.17), '#fff6e0', dark('#c8b080', .4), 2.4)
    if P['sweat'] > .1:
        for i in range(2):
            u = (t*1.4+i*.5) % 1
            x, y = -R*(.8+i*.2), -R*.6+u*R*.9
            d = smooth([(x, y-R*.22), (x+R*.11, y), (x, y+R*.1), (x-R*.11, y)])
            cv.drawPath(d, fill('#bfe8ff', P['sweat']*(1-u*u))); cv.drawPath(d, stroke('#3a78b0', 2, P['sweat']*(1-u*u)))
    if P['tear'] > .5:
        u = (t*.9) % 1
        x, y = fx-dx-R*.06, ey+ey0+u*R*.8
        d = smooth([(x, y-R*.18), (x+R*.09, y), (x, y+R*.09), (x-R*.09, y)])
        cv.drawPath(d, fill('#bfe8ff', 1-u*u)); cv.drawPath(d, stroke('#3a78b0', 2, 1-u*u))

# ---------------------------------------------------------------- gavda
def shell(cv, s, P, cx, cy):
    p = smooth([(cx-78, cy+38), (cx-86, cy-16), (cx-48, cy-60), (cx+4, cy-58), (cx+30, cy-18), (cx+24, cy+40), (cx-30, cy+54)])
    def ins(c):
        for dx, dy, r in ((-38, -16, 27), (6, -34, 19), (-66, 10, 18), (-20, 26, 23), (12, 12, 17), (-42, -52, 16)):
            hexa = poly([(cx+dx+r*math.cos(i*math.pi/3+.3), cy+dy+r*math.sin(i*math.pi/3+.3)) for i in range(6)])
            c.drawPath(hexa, fill(lite(s['cc'], .22))); c.drawPath(hexa, stroke(dark(s['cc'], .45), 3.5))
    shape(cv, p, s['cc'], dark(s['cc'], .6), 4, inside=ins)

def torso(cv, sp, s, P, t):
    T, Wb, Wc = s['T'], s['Wb'], s['Wc']; fur = s['fur']; line = dark(fur, .6)
    if sp == 'rabbit': line = dark('#c9a8ae', .5)
    br = math.sin(t*2.4)*.012
    wb, wc = Wb*(1+br), Wc*(1+br*2)
    body = smooth([(-wc*.42, -T-6), (wc*.42, -T-6), (wc*.56, -T*.72), (wb*.54, -T*.22), (wb*.38, T*.12), (0, T*.17), (-wb*.38, T*.12), (-wb*.54, -T*.22), (-wc*.56, -T*.72)])
    cl = s['cloth']; cc = s['cc']; tn = P['turn']; bx = tn*wc*.14
    def ins(c):
        c.drawPath(oval(bx, -T*.3, wb*.3, T*.46), fill(s['belly']))
        if 'stripes' in s:
            for sd in (-1, 1):
                for yy in (-.62, -.4, -.18):
                    c.drawPath(poly([(sd*wb*.7, T*(yy-.07)), (sd*wb*.2, T*(yy+.03)), (sd*wb*.7, T*(yy+.08))]), fill(s['stripes']))
    shape(cv, body, fur, line, 3.4, inside=ins)
    if cl in ('vest', 'chapan'):
        long = cl == 'chapan'
        bot = T*.12 if not long else T*.12 + s['L']*.66
        for sd in (-1, 1):
            p = smooth([(sd*wc*.2+bx*.6, -T-4), (sd*wc*.52, -T*.86), (sd*wb*(.6 if long else .55), -T*.2), (sd*wb*(.68 if long else .42), bot), (sd*wb*.14+bx*.6, bot-4 if long else T*.13), (sd*wc*.1+bx, -T*.4)], True, 1/8)
            def trim(c, sd=sd):
                if long:
                    for i in range(4):
                        x = sd*wb*(.2+.14*i)+bx*.3; c.drawLine(x, -T, x+sd*14, bot, stroke(lite(cc, .25), 7, .75))
            shape(cv, p, cc, dark(cc, .55), 3.2, inside=trim)
            q = skia.Path(); q.moveTo(sd*wc*.2+bx*.6, -T-4); q.quadTo(sd*wc*.12+bx, -T*.66, sd*wc*.1+bx, -T*.4)
            q.lineTo(sd*wb*.14+bx*.6, bot-4 if long else T*.12)
            cv.drawPath(q, stroke('#f2c544', 7 if long else 5))
        if long:
            belt = smooth([(-wb*.56, -T*.2), (0, -T*.12), (wb*.56, -T*.2), (wb*.56, -T*.04), (0, T*.05), (-wb*.56, -T*.04)], True, 1/8)
            shape(cv, belt, '#c23b30', dark('#c23b30', .5), 3)
            shape(cv, oval(bx, -T*.05, 15, 15), '#f2c544', '#8a6010', 2.6)
        else:
            for k in (.55, .38, .22): cv.drawCircle(bx+wc*.02, -T*k, 4.6, fill('#fff0b0'))
    elif cl == 'overalls':
        p = smooth([(-wb*.54, -T*.34), (-wb*.22, -T*.42), (-wb*.2, -T*.7), (wb*.22+bx, -T*.7), (wb*.24+bx, -T*.42), (wb*.54, -T*.34), (wb*.4, T*.12), (0, T*.17), (-wb*.4, T*.12)], True, 1/10)
        shape(cv, p, cc, dark(cc, .5), 3)
        cv.drawLine(-wb*.2, -T*.68, -wc*.36, -T, stroke(cc, 13)); cv.drawLine(wb*.22+bx, -T*.68, wc*.36, -T*.96, stroke(cc, 13))
        for x in (-wb*.14, wb*.16+bx): cv.drawCircle(x, -T*.62, 6, fill('#f2c544'))
        cv.drawRect(skia.Rect(bx-22, -T*.3, bx+24, -T*.08), stroke(dark(cc, .45), 3))
    elif cl == 'belt':
        belt = smooth([(-wb*.55, -T*.17), (0, -T*.07), (wb*.55, -T*.17), (wb*.52, T*.01), (0, T*.08), (-wb*.52, T*.01)], True, 1/8)
        shape(cv, belt, cc, dark(cc, .5), 3)
        shape(cv, oval(bx, -T*.0, 20, 17), '#f2c544', '#8a6010', 3)
    elif cl == 'dress':
        sw = P['tail']*8
        p = smooth([(-wc*.4, -T*.86), (wc*.4, -T*.86), (wc*.4, -T*.45), (wb*.92+sw, T*.34), (wb*.3+sw*.6, T*.46), (-wb*.3+sw*.6, T*.4), (-wb*.92+sw, T*.34), (-wc*.4, -T*.45)], True, 1/8)
        def dots(c):
            for i in range(14):
                x = ((i*47) % 120-60)*wb/70; y = -T*.3+((i*31) % 70)/70*T*.66
                c.drawCircle(x, y, 4, fill('#ffe6fa', .85))
        shape(cv, p, cc, dark(cc, .5), 3, inside=dots)
        cv.drawLine(-wc*.44, -T*.42, wc*.44, -T*.42, stroke('#fff0a0', 8))
    elif cl == 'toolbelt':
        cv.drawLine(-wb*.52, -T*.16, wb*.52, -T*.16, stroke(cc, 13))
        for x in (-wb*.22, wb*.2+bx*.5):
            r = skia.Rect(x-10, -T*.16, x+10, T*.08); cv.drawRoundRect(r, 5, 5, fill(dark(cc, .2))); cv.drawRoundRect(r, 5, 5, stroke(line, 2.4))
    elif cl == 'scarf':
        sw = P['tail']*14
        y = -T*.98
        tailp = smooth([(-wc*.3, y), (-wc*.66-abs(sw), y+T*.3+sw), (-wc*.88-abs(sw), y+T*.52+sw), (-wc*.5-abs(sw), y+T*.56+sw), (-wc*.14, y+T*.14)])
        shape(cv, tailp, cc, dark(cc, .5), 3)
        p = smooth([(-wc*.55, y-10), (0, y+2), (wc*.55, y-10), (wc*.56, y+14), (bx, y+34), (-wc*.56, y+14)], True, 1/7)
        shape(cv, p, cc, dark(cc, .5), 3)

def draw(cv, sp, P, t):
    """bitta qahramon; qaytaradi: ikki qo'lning mahalliy koordinatasi (buyum ushlash uchun)"""
    s = SP[sp]; P = dict(DEF, **P); P['_t'] = t
    L, T, A = s['L'], s['T'], s['A']; fur = s['fur']; line = dark(fur, .6)
    if sp == 'rabbit': line = dark('#c9a8ae', .5)
    limbc = s.get('paw', fur); legc = s.get('legc', s.get('paw', fur))
    cv.save()
    if P['rot']:
        cv.translate(0, -height(sp)*.45); cv.rotate(P['rot']); cv.translate(0, height(sp)*.45)
    sq = P['sq']; cv.scale(1+sq*.7, 1-sq)
    hipy = -L + P['bob']
    lean = math.radians(P['lean'])
    def up(x, y):   # tana koordinatasi -> dunyo
        return (x*math.cos(lean) - y*math.sin(lean), hipy + x*math.sin(lean) + y*math.cos(lean))
    hipx = s['Wb']*.2
    if sp == 'peacock':
        fan(cv, s, P, -16, hipy-T*.2, t)
    tail(cv, sp, s, P, -s['Wb']*.12, hipy-2, t)
    if s['cloth'] == 'shell': shell(cv, s, P, *up(-12, -T*.5))
    sw = s['Wc']*.47
    sF, sN = up(sw*.62, -T*.8), up(-sw*.86, -T*.76)
    hands = {}
    def arm(which, sh, ax, ay, far):
        tx, ty = sh[0]+ax*A, sh[1]+ay*A
        bend = 1 if which == 'n' else (1 if ax < .45 else -1)
        if ay < -.3: bend = 1 if which == 'n' else -1
        el, hd = ik(sh[0], sh[1], tx, ty, A, bend)
        c = dark(fur, .14) if far else fur
        limb(cv, sh, el, hd, s['aw']*1.22, s['aw']*.86, c, line)
        if s['cloth'] == 'chapan' or (s['cloth'] == 'vest' and sp == 'peacock'):
            mid = ((sh[0]+el[0])/2, (sh[1]+el[1])/2)
            limb(cv, sh, mid, ((mid[0]+el[0])/2, (mid[1]+el[1])/2), s['aw']*1.5, s['aw']*1.3, s['cc'], dark(s['cc'], .5))
        if 'stripes' in s:
            for u in (.25, .55):
                x, y = lerp(el[0], hd[0], u), lerp(el[1], hd[1], u)
                d = math.atan2(hd[1]-el[1], hd[0]-el[0])+math.pi/2; w = s['aw']*.34
                cv.drawLine(x-math.cos(d)*w, y-math.sin(d)*w, x+math.cos(d)*w*.2, y+math.sin(d)*w*.2, stroke(s['stripes'], 8))
        ang = math.degrees(math.atan2(hd[1]-el[1], hd[0]-el[0]))
        hc = dark(limbc, .14) if far else limbc
        hand(cv, hd[0], hd[1], ang, s['hand'], hc, line)
        hands[which] = hd
    def leg(sd, dx, dy, far):
        h = up(sd*hipx, -L*.06)
        tx, ty = sd*hipx*1.15 + dx*L, -dy*L
        kn, ft = ik(h[0], h[1], tx, ty-6, max(L*1.04, 30), -1)
        c = dark(legc, .14) if far else legc
        limb(cv, h, kn, ft, s['lw_']*1.2, s['lw_']*.82, c, line)
        foot(cv, ft[0]-s['foot']*.12, ft[1]+8, s['foot'], c, line)
    arm('f', sF, P['afx'], P['afy'], True)
    leg(1, P['ffx'], P['ffy'], True)
    leg(-1, P['fnx'], P['fny'], False)
    cv.save(); cv.translate(0, hipy); cv.rotate(P['lean']); torso(cv, sp, s, P, t); cv.restore()
    nx, ny = up(0, -T)
    cv.save()
    cv.translate(nx + P['hx'] + P['turn']*s['R']*.1, ny - s['R']*(.62 if sp != 'turtle' else .8) + P['hy'])
    cv.rotate(P['hr'] + P['lean']*.35)
    head(cv, sp, s, P, t)
    cv.restore()
    arm('n', sN, P['anx'], P['any'], False)
    cv.restore()
    return hands
