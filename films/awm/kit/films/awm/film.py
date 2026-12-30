"""AWP (Arctic Warfare) чӣ тавр кор мекунад: 1080x1920."""
from board import *
import json
load_subs(HERE+'/audio/subs.json'); W_ = json.load(open(HERE+'/audio/subs.json'))
T = timemap([]); END = T(W_[-1][2])+1.3; N = int(END*FPS)
def w(i): return T(W_[i][1])
def e(i): return T(W_[i][2])
def go(t, a, b, f=smooth): return f((t-a)/max(.05, b-a))
def R(cv, x, y, z, rot=0, **k): cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(z, z); cv.translate(-48, 0); rifle(cv, **k); cv.restore()
def C(cv, x, y, z, fx=0, fy=30, **k): cv.save(); cv.translate(x, y); cv.scale(z, z); cv.translate(-fx, -fy); cut(cv, **k); cv.restore()
def knob(lift, pull): a = math.radians(20+70*(1-lift)); return (-196-26*math.cos(a)-190*pull, 118*(1-lift)+26)
def on(x, y, z, fx, fy, p): return (x+(p[0]-fx)*z, y+(p[1]-fy)*z)
def khand(cv, X, Y, z, fx, fy, lift, pull, s=1.5): P = on(X, Y, z, fx, fy, knob(lift, pull)); hand(cv, (P[0]+4, P[1]+8), -52, (P[0]-500, P[1]+1100), s)
def cbg(cv, t, sx=0, sy=0, d=.35): bg(cv, t, 30*math.sin(t*.3), 0, 1.3, True, d, sx=sx, sy=sy)
def pop(t, a, d=.3, k=2.2): return back((t-a)/d, k) if t > a else 0
def bigq(cv, x, y, k, z=1.):
    if k > 0: cv.save(); cv.translate(x, y); cv.scale(k*z, k*z); text(cv, '?', 0, 130, 370, '#ffb23e', 900, out=I, ow=42); cv.restore()
def check(cv, x, y, k):
    if k > 0: P = skia.Path().moveTo(-90, 0).lineTo(-25, 65).lineTo(100, -75); cv.save(); cv.translate(x, y); cv.scale(k, k); cv.drawPath(P, pt(I, 1, 56)); cv.drawPath(P, pt('#39c46a', 1, 34)); cv.restore()
def bigx(cv, x, y, r, k): [(cv.drawLine(x-r*k, y-r*q*k, x+r*k, y+r*q*k, pt(I, 1, 56)), cv.drawLine(x-r*k, y-r*q*k, x+r*k, y+r*q*k, pt('#f23a26', 1, 34))) for q in (1, -1)] if k > 0 else None
def ring_(cv, x, y, r, t, c='#ffb23e'): r = r*(1+.07*math.sin(t*8)); cv.drawCircle(x, y, r, pt(I, 1, 20)); cv.drawCircle(x, y, r, pt(c, 1, 10))
# ---------- kirish
def s_title(cv, t, lt):
    bg(cv, t, -14*lt, 0, 1.08+.015*lt); k = 1-eout((t+.25)/.9)
    R(cv, 540+700*k+6*wn(t, 1), 850+8*wn(t*.8, 2), 1.0+.025*lt, -38-30*k+1.5*wn(t*.6, 3))
    stamp(cv, 'AWP', 440, 470, 200, (t-w(1))/.25, '#ffb23e', -6)
    if t > w(3): tag(cv, 'COUNTER-STRIKE', 600, 1130, t, w(3), w(8), None, size=66)
    bigq(cv, 880, 900, pop(t, w(5)), .5*(1+.06*math.sin(t*9)))
def s_name(cv, t, lt):
    bg(cv, t, 0, 0, 1.15+.02*lt, True, .1); R(cv, 540+20*math.sin(t*.9), 800, .80+.03*lt, -3+lt*.6)
    tag(cv, 'ARCTIC WARFARE', 540, 470, t, w(10), w(15), None, size=76); stamp(cv, 'ҶАНГИ САРМО', 540, 1120, 108, (t-w(13))/.25, '#bfe6ff', -4)
def frost(cv, t, k, n=26):
    for i in range(n):
        q = cl(k*1.6-rnd(i, 9)*.6)
        if q <= 0: continue
        x = 140+800*rnd(i, 1); y = 620+440*rnd(i, 2); r = (9+18*rnd(i, 3))*back(q, 1.8)
        for j in range(3): a = math.pi*j/3+t*.4+i; cv.drawLine(x-r*math.cos(a), y-r*math.sin(a), x+r*math.cos(a), y+r*math.sin(a), pt('#eaf7ff', .9, 3.4))
def s_sweden(cv, t, lt):
    bg(cv, t*3, 0, 0, 1.3, False, .1+.15*go(t, w(17), w(18))); R(cv, 560-30*lt, 850, 1.1+.03*lt, -10); frost(cv, t, go(t, w(17), e(19)))
    stamp(cv, 'ЯХБАНДӢ', 540, 1140, 108, (t-w(17))/.25, '#bfe6ff', -4); tag(cv, 'ШВЕТСИЯ', 540, 440, t, w(18), w(20), None, size=96)
    for i in range(60): u = (t*1.3*(1+rnd(i, 1))+rnd(i, 2)) % 1; x = 1200-1400*u; y = 250+1100*rnd(i, 3)+120*u; cv.drawLine(x, y, x+46, y-8, pt('#ffffff', .45, 4))
def s_five(cv, t, lt):
    bg(cv, t, 20*lt, 0, 1.12); R(cv, 540, 1060, .8+.02*lt, -4+math.sin(t))
    for i in range(5):
        k = pop(t, w(22)+.16*i)
        if k > 0: x = 160+i*190; cv.save(); cv.translate(x, 600+12*math.sin(t*5+i)); cv.scale(k, k); cv.drawCircle(0, 0, 80, pt(I)); cv.drawCircle(0, 0, 70, pt(('#339ab0', '#3a72c8', '#c3a24a', '#7a4cc0', '#cf3a2a')[i])); text(cv, str(i+1), 0, 36, 104, '#fff6dd', 900); cv.restore()
    bigq(cv, 540, 810, pop(t, w(27)), .75*(1+.05*math.sin(t*9))); stamp(cv, 'ПАНҶ ҚАДАМ', 540, 440, 100, (t-w(22))/.25, '#ffffff', -3) if t < w(27) else stamp(cv, 'ВА ЯК СИР', 540, 440, 110, (t-w(27))/.25, '#ffb23e', -4)
# ---------- 1 тирдон
def s_mag(cv, t, lt):
    bg(cv, t, 0, 0, 1.3, True, .2); z = 1.9+.05*lt; x, y = 700-20*lt, 700; d = 150*go(t, w(29)-.1, w(29)+.7); ox = 400*(1-go(t, w(28), w(29)-.1)) if t < w(29) else 0
    R(cv, x, y, z, mag=(400, 0)); px, py = x-88*z, y+90*z+d*z*1.0
    def mid(c): c.save(); c.translate(x-48*z, y+d*z); c.scale(z, z); put(c, P_MAG); c.restore()
    hand(cv, (px+40+ox, py+20+ox), -80, (420, 2300), 1.7, mid); tag(cv, 'ТИРДОН', 540, 430, t, w(29), w(33), None, 1, 98)
    if t > w(31): arrow(cv, 840, 1020+10*math.sin(t*8), 90, 140, 34, '#ffb23e', go(t, w(31), w(31)+.3))
def s_spring(cv, t, lt):
    cbg(cv, t); u = go(t, w(38), e(41)); z = 2.5+.3*go(t, w(33), e(41)); n = 4; fol = 34*(1-u) if t > w(38) else 34*go(t, w(35), w(36))
    X, Y = 540+4*math.sin(t*2), 780; C(cv, X, Y, z, 60, 70, t=t, mag=n, follow=fol, lock=1)
    num_(cv, 1, '#339ab0', pop(t, w(33))); tag(cv, 'ФАНАР', 290, 470, t, w(35), w(42), on(X, Y, z, 60, 70, (70, 170)), size=70)
    if t > w(38): [arrow(cv, ax, 1140-60*((t*1.6) % 1), -90, 110, 30, '#ffb23e', go(t, w(38), w(39))) for ax in (170, 900)]
def num_(cv, n, c, k):
    if k > 0: cv.save(); cv.translate(880, 1150); cv.scale(k, k); cv.drawCircle(0, 0, 78, pt(I)); cv.drawCircle(0, 0, 66, pt(c)); text(cv, str(n), 0, 34, 98, '#fff6dd', 900); cv.restore()
# ---------- 2 затвор
def s_bolt(cv, t, lt):
    bg(cv, t, 0, 0, 1.3, True, .15); z = 2.0+.5*go(t, w(43), w(47)); x, y = 540+190*z, 760; R(cv, x, y, z, lift=.12*math.sin(max(0, t-w(45))*6))
    P = (x-181*z, y+44*z); a = go(t, w(43), w(43)+.5); hand(cv, (P[0]+600*(1-a), P[1]+600*(1-a)), -52, (P[0]-500, P[1]+1100), 1.6); tag(cv, 'ЗАТВОР', 540, 440, t, w(43), w(47), None, 2, 100)
def s_lift(cv, t, lt):
    cbg(cv, t); L = go(t, w(48)-.1, e(49)); z = 2.3+.1*lt; X, Y, fx, fy = 600, 760, -130, 40; C(cv, X, Y, z, fx, fy, t=t, lift=L, mag=4); khand(cv, X, Y, z, fx, fy, L, 0)
    num_(cv, 2, '#3a72c8', pop(t, w(47))); arrow(cv, 190, 1060-80*L, -90, 160, 36, '#ffb23e', go(t, w(47), w(48))); stamp(cv, 'БОЛО', 540, 450, 130, (t-w(48))/.25, '#ffb23e', -4)
def s_cock(cv, t, lt):
    cbg(cv, t); k = go(t, w(52), e(55)); z = 3.0+1.1*go(t, w(50), w(54)); X, Y, fx, fy = 540, 780, -150, 10; sx, sy = shake(t, [(e(54), 10)]); C(cv, X+sx, Y+sy, z, fx, fy, t=t, lift=1, cock=k, mag=4, sear=0)
    tag(cv, 'ФАНАРИ СӮЗАН', 420, 470, t, w(52), w(56), on(X, Y, z, fx, fy, (-130, -8)), size=68); arrow(cv, 760, 1060, 180, 200*(.4+.6*k), 40, '#f27a54', go(t, w(53), w(54))); stamp(cv, 'ҚАТ ШУД', 540, 1180, 100, (t-w(54))/.25, '#f27a54', -4)
def s_pull(cv, t, lt):
    cbg(cv, t); p = go(t, w(56), w(58)+.5); z = 2.0+.04*lt; X, Y, fx, fy = 640, 760, -110, 20; q = go(t, w(59), e(61), lin)
    em = None if t < w(59) else (320*q, -360*q+260*q*q, -300*q)
    C(cv, X, Y, z, fx, fy, t=t, lift=1, pull=p, cock=1, spent=True, empty=em if em else ((0, 0, 0) if True else None), mag=4); khand(cv, X, Y, z, fx, fy, 1, p, 1.4)
    num_(cv, 2, '#3a72c8', 1); arrow(cv, 640-200*p, 1090, 180, 160, 36, '#ffb23e', go(t, w(56), w(57))); tag(cv, 'ГИЛЗАИ ХОЛӢ', 640, 440, t, w(58), w(62), None, size=70)
    if t > w(59): sparks(cv, *on(X, Y, z, fx, fy, (-190+320*q, -40-200*q)), t-w(59), 60, 8, 2, '#fff0a8', 6)
def s_push(cv, t, lt):
    cbg(cv, t); p = 1-go(t, w(62), w(68)+.3); f = go(t, w(63), w(67)); z = 2.2; X, Y, fx, fy = 600, 760, -90, 40; sx, sy = shake(t, [(w(68)+.3, 12)])
    C(cv, X+sx, Y+sy, z, fx, fy, t=t, lift=1, pull=p, cock=1, fed=f, mag=3); khand(cv, X+sx, Y+sy, z, fx, fy, 1, p, 1.4)
    arrow(cv, 200+180*(1-p), 560, 0, 160, 36, '#ffb23e', go(t, w(62), w(63))); tag(cv, 'ФИШАНГИ НАВ', 540, 430, t, w(65), w(70), None, size=70); num_(cv, 2, '#3a72c8', 1)
    if t > w(69): check(cv, 870, 560, pop(t, w(69)))
# ---------- 3 қулф
def s_down(cv, t, lt):
    cbg(cv, t); L = 1-go(t, w(72), e(73)); z = 2.3+.15*lt; X, Y, fx, fy = 600, 760, -130, 40; sx, sy = shake(t, [(e(73)-.05, 14)]); C(cv, X+sx, Y+sy, z, fx, fy, t=t, lift=L, cock=1, mag=3); khand(cv, X+sx, Y+sy, z, fx, fy, L, 0)
    arrow(cv, 190, 900+80*(1-L), 90, 160, 36, '#ffb23e', go(t, w(71), w(72))); stamp(cv, 'ПОЁН', 540, 450, 130, (t-w(72))/.25, '#ffb23e', -4)
def lugface(cv, x, y, r, ang, lockk, t):
    """qulflash: old tomondan. halqa (tilla) va qulfak boshi (ko'k), 6 tish"""
    cv.drawCircle(x+10, y+18, r*1.34, pt('#000000', .45, 0, 14)); cv.drawCircle(x, y, r*1.34, pt(I)); cv.drawCircle(x, y, r*1.3, pt('#8b97a3')); cv.drawCircle(x, y, r*1.08, pt(I))
    for i in range(6):
        a = 60*i+30; cv.drawArc(skia.Rect.MakeLTRB(x-r*.92, y-r*.92, x+r*.92, y+r*.92), a-90-15, 30, False, pt('#c3a24a', 1, r*.3))
    cv.save(); cv.translate(x, y); cv.rotate(ang)
    for i in range(6):
        cv.save(); cv.rotate(60*i); cel(cv, rect(-r*.22, -r*1.02, r*.22, -r*.6, r*.05), BRASS if lockk >= 1 else PUR, 5); cv.restore()
    cel(cv, circ(0, 0, r*.66), BLU, 6); cv.drawCircle(0, 0, r*.2, pt(I)); cv.drawCircle(0, 0, r*.11, pt(STL['light'])); cv.drawRect(skia.Rect.MakeLTRB(r*.3, -r*.08, r*.56, r*.08), pt(I)); cv.restore()
LOCK = None
def s_lugs(cv, t, lt):
    lk = w(79); a = go(t, w(76), lk, lambda q: cl(q)**2); sx, sy = shake(t, [(lk, 24)]); cbg(cv, t, sx, sy)
    lugface(cv, 540+sx, 820+sy, 270*back(cl(lt/.4), 1.4)+1, -30+60*a if t < lk else 30, 1 if t >= lk else 0, t)
    num_(cv, 3, '#c3a24a', pop(t, w(74))); tag(cv, 'ШАШ ДАНДОН', 540, 430, t, w(74), lk, None, 3, 76)
    if t > w(76) and t < lk: cv.drawArc(skia.Rect.MakeLTRB(540-335, 820-335, 540+335, 820+335), -130+60*a, 80, False, pt(I, 1, 34)); cv.drawArc(skia.Rect.MakeLTRB(540-335, 820-335, 540+335, 820+335), -130+60*a, 80, False, pt('#ffb23e', 1, 20))
    if t > lk:
        stamp(cv, 'ҚУЛФ!', 540, 430, 170, (t-lk)/.2, '#7fdca4', -6); [sparks(cv, 540+290*math.cos(math.radians(60*i)), 820+290*math.sin(math.radians(60*i)), t-lk, 90, 9, i, '#fff0a8', 8) for i in range(6)]
def s_hold(cv, t, lt):
    hit = w(84); sx, sy = shake(t, [(hit, 26), (hit+.45, 18)]); cbg(cv, t, sx, sy); z = 3.0+.1*lt; X, Y, fx, fy = 560, 800, -10, 0; C(cv, X+sx, Y+sy, z, fx, fy, t=t, lift=0, cock=1, mag=3, gas=max(0, 1-abs(t-hit-.5)/1.1))
    if t > w(83): [arrow(cv, on(X, Y, z, fx, fy, (100, 0))[0]+60-30*abs(math.sin(t*14)), yy, 180, 210, 46, '#f27a54', go(t, w(83), hit)) for yy in (700, 900)]
    if t > w(86): ring_(cv, *on(X, Y, z, fx, fy, (-28, 0)), 140*pop(t, w(86)), t, '#7fdca4')
    stamp(cv, 'МАҲКАМ!', 540, 450, 130, (t-w(87))/.25, '#7fdca4', -5)
# ---------- 4 спуск
def s_trig(cv, t, lt):
    cbg(cv, t); z = 3.2+.5*go(t, w(89), w(94)); X, Y, fx, fy = 540, 800, -220, 60; q = .15*go(t, w(91), w(93)); C(cv, X, Y, z, fx, fy, t=t, cock=1, mag=3, sear=q)
    P = on(X, Y, z, fx, fy, (-240, 112)); a = go(t, w(91), w(92)); hand(cv, (P[0]+44+500*(1-a), P[1]+20+200*(1-a)), 205, (1500, 1500), 1.45, pose='point', flip=-1) if a > 0 else None
    num_(cv, 4, '#7a4cc0', pop(t, w(88))); tag(cv, 'СПУСК', 540, 430, t, w(89), w(94), on(X, Y, z, fx, fy, (-236, 85)), 4, 90)
def s_free(cv, t, lt):
    hit = w(98); q = go(t, w(94), w(95)+.3); p = go(t, w(96), hit, lambda k: cl(k)**3); sx, sy = shake(t, [(hit, 22)]); cbg(cv, t, sx, sy); z = 3.3; X, Y, fx, fy = 540, 790, -130, 30
    C(cv, X+sx, Y+sy, z, fx, fy, t=t, cock=1-p, pin=p, sear=q, mag=3)
    tag(cv, 'СӮЗАН', 540, 430, t, w(96), w(99), on(X, Y, z, fx, fy, (-60, -4)), size=80); stamp(cv, 'ОЗОД!', 540, 1180, 130, (t-w(97))/.22, '#ffb23e', -4)
    if t < w(96): ring_(cv, *on(X, Y, z, fx, fy, (-240, 45)), 90, t)
def s_primer(cv, t, lt):
    hit = w(103); p = go(t, w(99), hit, lambda k: cl(k)**4); sx, sy = shake(t, [(hit, 30)]); cbg(cv, t, sx, sy); z = 5.0+1.6*go(t, w(99), hit); X, Y, fx, fy = 540, 800, 2, 0
    C(cv, X+sx, Y+sy, z, fx, fy, t=t, pin=.3+.7*p, mag=3); P = on(X, Y, z, fx, fy, (2, 0)); ring_(cv, P[0]+sx, P[1]+sy, 100, t); tag(cv, 'КАПСЮЛ', 540, 430, t, w(101), e(103), (P[0], P[1]), size=80)
    if t > hit: star(cv, P[0]+20, P[1], 190*(1-cl((t-hit)/.8))+1, 11, 3, '#fff2b8', I, 7); sparks(cv, P[0], P[1], t-hit, 200, 14, 4, '#fff0a8', 9)
def s_gas(cv, t, lt):
    g = go(t, w(104), w(107)); bul = 330*go(t, w(108), e(110), lambda k: cl(k)**1.7); z = 2.9-.6*go(t, w(108), e(110)); X, Y, fx, fy = 540, 790, 100+.6*bul, 0; sx, sy = shake(t, [(w(104), 14), (w(108), 20)]); cbg(cv, t, sx, sy)
    C(cv, X+sx, Y+sy, z, fx, fy, t=t, pin=1, mag=3, gas=max(.01, g), bul=bul, spent=t > w(108))
    tag(cv, 'БОРУТ', 540, 450, t, w(104), w(107), on(X, Y, z, fx, fy, (50, 0)), size=84); tag(cv, 'ГАЗ', 540, 450, t, w(107), w(111), None, size=110); arrow(cv, 500+220*go(t, w(108), e(110)), 1100, 0, 200, 44, '#ffb23e', go(t, w(108), w(109))); num_(cv, 4, '#7a4cc0', 1) if t < w(108) else None
# ---------- 5 мил
def bore(c, x, y, r, rot):
    c.drawCircle(x, y, r*1.33, pt('#2a3240')); c.drawCircle(x, y, r, pt('#0b0f15'))
    for i in range(6):
        P = skia.Path()
        for j in range(30): a = math.radians(60*i+j*3.4+rot); q = r-j*r*.03; (P.moveTo if j == 0 else P.lineTo)(x+q*math.cos(a), y+q*math.sin(a))
        c.drawPath(P, pt('#8ea2bd', 1, r*.1))
    c.drawCircle(x, y, r*.2, pt(COPP['base'])); a = math.radians(rot*2.4); c.drawLine(x, y, x+r*.2*math.cos(a), y+r*.2*math.sin(a), pt(I, 1, 7)); c.drawCircle(x-r*.05, y-r*.05, r*.05, pt(COPP['spec']))
def s_barrel(cv, t, lt):
    bg(cv, t, 0, 0, 1.3, True, .35); k = go(t, w(112), w(114)); z = .84+.8*k; x = 540-330*z*k; R(cv, x, 690, z, scope=k < .5)
    inset(cv, 540, 1010, 235, cl((t-w(114))/.4), lambda c: bore(c, 540, 1010, 175, 60*t)); tag(cv, 'МИЛ', 540, 430, t, w(112), w(115), None, 5, 110); tag(cv, 'ХАТҲОИ ПЕЧДОР', 540, 430, t, w(115), w(118), None, size=68); num_(cv, 5, '#cf3a2a', pop(t, w(111))) if t < w(114) else None
def tube(cv, y, r, x0, x1, bend=0., t=0., c=None):
    P = skia.Path(); n = 60
    ys = [y+bend*math.sin((i/n)*7+t*22)*(i/n)**1.5 for i in range(n+1)]; xs = [x0+(x1-x0)*i/n for i in range(n+1)]
    for i in range(n+1): (P.moveTo if i == 0 else P.lineTo)(xs[i], ys[i])
    cv.drawPath(P, pt(I, 1, 2*r+12)); cv.drawPath(P, pt(BLK['base'], 1, 2*r)); cv.save(); cv.translate(0, -r*.35); cv.drawPath(P, pt(BLK['light'], 1, r*.5)); cv.translate(0, -r*.1); cv.drawPath(P, pt(BLK['spec'], .9, r*.12)); cv.restore()
    return ys[-1]
def s_spin(cv, t, lt):
    cbg(cv, t); u = go(t, w(118), e(123), lin); cv.save(); g = rect(-20, 620, 1100, 980, 10); steel(cv, g); cv.drawRect(skia.Rect.MakeLTRB(-20, 700, 1100, 900), pt('#141922'))
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(-20, 700, 1100, 900))
    for i in range(-3, 14): x = i*120-(t*60) % 120; cv.drawLine(x, 700, x+200, 900, pt('#6d7d92', 1, 16))
    cv.restore(); bx = 80+880*u; cv.save(); cv.translate(bx, 800); g = shape('M -150 -86 L 30 -86 Q 140 -70 190 0 Q 140 70 30 86 L -150 86 Z', 3); cel_(cv, g, COPP, I, 6, 1., 14, 8, 4); cv.clipPath(pathof(g), True)
    for i in range(5): y = -100+((i*48+t*520) % 240)-20; cv.drawLine(-150, y-20, 190, y+20, pt(COPP['deep'], .85, 9))
    cv.restore(); cv.restore()
    for i in range(3): cv.drawLine(bx-200-60*i, 760+40*i, bx-330-60*i, 760+40*i, pt('#ffffff', .7, 9))
    cv.drawArc(skia.Rect.MakeLTRB(bx-70, 550, bx+70, 1050), t*400, 250, False, pt(I, 1, 26)); cv.drawArc(skia.Rect.MakeLTRB(bx-70, 550, bx+70, 1050), t*400, 250, False, pt('#ffb23e', 1, 14))
    stamp(cv, 'МЕЧАРХАД', 540, 450, 110, (t-w(120))/.25, '#ffb23e', -4); stamp(cv, 'РОСТ МЕПАРАД', 540, 1180, 96, (t-w(122))/.25, '#7fdca4', -4)
def fore(cv, y=900):
    g = shape(f'M -40 {y} L 560 {y} Q 610 {y+6} 610 {y+50} L 590 {y+110} L -40 {y+130} Z', 8); cel_(cv, g, GRN, I, 6, 1., 24, 9, 8); [(cv.drawCircle(x, y+60, 13, pt(I)), cv.drawCircle(x, y+60, 9, pt(BLK['base']))) for x in (90, 300, 500)]
def s_float(cv, t, lt):
    cbg(cv, t); z = 1+.05*lt; cv.save(); cv.translate(540, 860); cv.scale(z, z); cv.translate(-540, -860); tube(cv, 830, 42, -40, 1100); fore(cv, 910); cv.restore()
    stamp(cv, 'ДИҚҚАТ!', 540, 450, 150, (t-w(125))/.22, '#ff4a30', -5)
    k = go(t, w(128), w(129))
    if k > 0:
        cv.drawLine(30, 892, 30+580*k, 892, pt('#ffb23e', .55+.45*math.sin(t*9)**2, 24*z)); [arrow(cv, x, y, r, 110, 32, '#ffb23e', k) for x, y, r in ((380, 640, 90), (380, 1150, -90))]; tag(cv, 'РОҒ', 760, 1100, t, w(129), w(131), (560, 894), size=80)
def s_paper(cv, t, lt):
    cbg(cv, t); tube(cv, 830, 42, -40, 1100); fore(cv, 910); u = go(t, w(132), e(135), lin); x = 820-700*u
    cv.save(); cv.translate(x, 892); g = rect(-130, -9, 130, 9, 2); cv.drawPath(pathof(g), pt(I, 1, 8)); cv.drawPath(pathof(g), pt('#fbf6e6')); cv.restore()
    P = skia.Path().moveTo(x+130, 892).quadTo(x+200, 930, x+170, 1150).lineTo(x+320, 1140).quadTo(x+330, 900, x+130, 884); cv.drawPath(P, pt('#fbf6e6')); cv.drawPath(P, pt(I, 1, 7)); [cv.drawLine(x+200, yy, x+290, yy-4, pt('#9db4d8', 1, 6)) for yy in range(960, 1120, 34)]
    tag(cv, 'МИЛ ОЗОД АСТ', 540, 470, t, w(131), w(136), (540, 800), size=72); arrow(cv, x+120, 1190, 180, 180, 36, '#ffb23e', go(t, w(132), w(133))); check(cv, 870, 620, pop(t, w(135)))
def s_touch(cv, t, lt):
    cbg(cv, t); touch = go(t, w(138)-.2, w(138)+.15); amp = 46*go(t, w(139), w(140)); end = tube(cv, 760, 34, 60, 860, amp, t)
    g = rect(-60, 700, 120, 830, 10); cel_(cv, g, GRN, I, 6, 1., 20, 8, 6)
    by = 1000-190*touch; g = rect(380, by, 520, by+90, 14); cel_(cv, g, RED, I, 6, 1., 18, 8, 6); cv.drawLine(450, by+90, 450, by+220, pt(I, 1, 34)); tag(cv, 'ЛАМС', 450, 1150, t, w(138), w(141), None, size=72)
    if t > w(139):
        P = skia.Path().moveTo(870, end).quadTo(960, end-10, 1030, end-10-110*go(t, w(140), w(142))); cv.drawPath(P, pt('#ff4a30', 1, 10)); cv.drawLine(870, 760, 1060, 760, pt('#7fdca4', .9, 6)); bigx(cv, 450, 560, 80, pop(t, w(139), .25))
    stamp(cv, 'ЛАРЗИШ', 540, 430, 120, (t-w(139))/.25, '#ffb23e', -4) if t < w(141) else stamp(cv, 'НИШОН КАҶ', 540, 430, 100, (t-w(141))/.25, '#ff4a30', -4)
def s_brake(cv, t, lt):
    bg(cv, t, 0, 0, 1.3, True, .3); k = go(t, w(143), w(145)); z = 1.2+2.4*k; x = 540-(622-48)*z*k; y = 820; R(cv, x, y, z, scope=False); tag(cv, 'ТОРМОЗ', 540, 440, t, w(146), w(148), (x+(635-48)*z, y-20*z), size=100)
def jets(cv, x, y, a, t):
    for sg in (-1, 1):
        for i in range(3):
            bx = x-60+i*55
            for wd, c, L in ((1., '#f0702a', 1.), (.62, '#ffb23e', .8), (.3, '#fff2b8', .6)):
                P = Polygon([(bx-20*wd, y+sg*40), (bx-90*wd-60, y+sg*(40+L*230*a)+14*math.sin(t*37+i+wd*5)), (bx-30, y+sg*(40+L*300*a)), (bx+20*wd, y+sg*40)]).buffer(0); g = pathof(soft(P, 6)); (cv.drawPath(g, pt(I, a, 10)) if wd == 1. else None); cv.drawPath(g, pt(c, a))
def s_shot(cv, t, lt):
    hit = w(149); q = max(0, t-hit) % 1.25 if t > hit else -1; a = max(0, 1-q/.9) if q >= 0 else 0; sx, sy = shake(t, [(hit, 26), (hit+1.25, 20), (hit+2.5, 16)]); bg(cv, t, 0, 0, 1.3, True, .35, sx=sx, sy=sy)
    kick = 40*max(0, 1-q/.3) if q >= 0 else 0; z = 3.0; x = 500-(622-48)*z-kick+sx; y = 820+sy; R(cv, x, y, z, scope=False); mx = x+(635-48)*z
    if a > 0: jets(cv, mx, y, a, t); flash(cv, mx+100, y, 90, cl(q/.35), int(t*30)); bx = mx+120+q*1500; put(cv, P_BULLET, bx-236, y, 0, 2.0) if False else (cv.save(), cv.translate(bx, y), cv.scale(2.4, 2.4), cv.translate(-118, 0), put(cv, P_BULLET), cv.restore())
    stamp(cv, 'БА ПАҲЛӮ', 540, 430, 110, (t-w(151))/.25, '#ffb23e', -4) if t < w(154) else stamp(cv, 'ЗАРБА СУСТ', 540, 430, 120, (t-w(154))/.25, '#7fdca4', -4)
    if t > w(154): arrow(cv, 500, 1160, 180, 90+120*(1-go(t, w(154), w(156))), 40, '#7fdca4', 1)
# ---------- сармо
def grooves(cv, X, Y, z, fx, fy, pull, k, t):
    for i, x in enumerate((-240, -205, -170, -135)):
        q = pop(t, k+.12*i)
        if q > 0:
            P = [on(X, Y, z, fx, fy, p) for p in ((x-190*pull, -30), (x+16-190*pull, -30), (x+4-190*pull, -18), (x-12-190*pull, -18))]; g = Polygon(P).buffer(0); cv.drawPath(pathof(g), pt(I, q, 12)); cv.drawPath(pathof(g), pt('#7fd6e0', min(1, q)))
def s_groove(cv, t, lt):
    cbg(cv, t); z = 3.0+.4*go(t, w(157), w(162)); X, Y, fx, fy = 540, 800, -185, 10; C(cv, X, Y, z, fx, fy, t=t, cock=1, mag=3); grooves(cv, X, Y, z, fx, fy, 0, w(160), t); frost(cv, t, go(t, w(157), w(158)), 14)
    tag(cv, 'ҶӮЯКЧАҲО', 540, 430, t, w(161), w(163), on(X, Y, z, fx, fy, (-160, -26)), size=82); stamp(cv, 'САРМО', 540, 1180, 120, (t-w(158))/.25, '#bfe6ff', -4)
def s_ice(cv, t, lt):
    cbg(cv, t); m = go(t, w(168), w(169)); p = .45*(.5-.5*math.cos(max(0, t-w(169))*7)); z = 2.6; X, Y, fx, fy = 640, 800, -150, 10; C(cv, X, Y, z, fx, fy, t=t, lift=1, pull=p, cock=1, mag=3); grooves(cv, X, Y, z, fx, fy, p, -9, t)
    for i in range(8):
        q = go(t, w(163)+.14*i, w(163)+.14*i+.6, lin)
        if q > 0:
            x0, y0 = on(X, Y, z, fx, fy, (-234+35*(i % 4)-190*p, -24)); x = x0+10*(i//4); y = 420+(y0-420)*q; r = 16+5*(i % 3)
            for j in range(3): a = math.pi*j/3+t; cv.drawLine(x-r*math.cos(a), y-r*math.sin(a), x+r*math.cos(a), y+r*math.sin(a), pt(I, 1, 11)); cv.drawLine(x-r*math.cos(a), y-r*math.sin(a), x+r*math.cos(a), y+r*math.sin(a), pt('#e8f8ff', 1, 5))
    stamp(cv, 'ЯХ', 800, 1170, 150, (t-w(163))/.25, '#bfe6ff', -6) if t < w(169) else stamp(cv, 'БАНД НАМЕШАВАД', 540, 1180, 80, (t-w(170))/.25, '#7fdca4', -4); check(cv, 870, 480, pop(t, w(171)))
# ---------- сир
def s_secret(cv, t, lt):
    bg(cv, t, 0, 0, 1.15+.03*lt, True, .45); R(cv, 540, 1080, .84+.02*lt, -6+2*math.sin(t*1.5)); bigq(cv, 540, 700, pop(t, w(173)), 1.0*(1+.05*math.sin(t*9))); stamp(cv, 'СИР', 540, 430, 180, (t-w(173))/.25, '#ffb23e', -5) if t < w(175) else stamp(cv, 'КӢ СОХТ?', 540, 430, 130, (t-w(175))/.25, '#ffffff', -4)
def medal(cv, x, y, k, year, t):
    if k <= 0: return
    cv.save(); cv.translate(x, y-250); cv.rotate(5*math.sin(t*2.4+x)); cv.scale(k, k); cv.drawLine(-70, -60, 0, 190, pt('#2b4f9c', 1, 56)); cv.drawLine(70, -60, 0, 190, pt('#cf3a2a', 1, 56)); cv.drawCircle(0, 270, 122, pt(I)); cv.drawCircle(0, 270, 110, pt('#d9a23c')); cv.drawCircle(0, 270, 84, pt('#f6d272')); text(cv, year, 0, 292, 64, '#4e2f0c', 900); cv.restore()
def s_cooper(cv, t, lt):
    bg(cv, t, 0, 0, 1.1+.012*lt, False, .2); medal(cv, 400, 760, pop(t, w(181)), '1984', t); medal(cv, 680, 760, pop(t, w(181)+.35), '1988', t)
    R(cv, 540+1000*(1-eout((t-w(178))/.8)), 1130, .8, -3+math.sin(t)); tag(cv, 'МАЛКОЛМ КУПЕР', 540, 330, t, w(178), 1e9, None, size=72); stamp(cv, 'ОЛИМПӢ', 540, 1010, 100, (t-w(183))/.25, '#ffb23e', -4) if t < w(184) else None
    if t > w(184):
        k = pop(t, w(184)); cv.save(); cv.translate(540, 960); cv.scale(k, k); [(cv.drawCircle(0, 0, r, pt(c))) for r, c in ((100, I), (92, '#fbf6e6'), (66, I), (44, '#fbf6e6'), (22, '#cf3a2a'))]; cv.restore()
    if t > w(181): [sparks(cv, x, 780, t-w(181)-d, 150, 12, 5, '#fff0a8', 8) for x, d in ((400, 0), (680, .35))]
def s_ask(cv, t, lt):
    bg(cv, t, 0, 0, 1.08+.01*lt); k = 1-eout(lt/.6); R(cv, 540-900*k+6*wn(t, 1), 900+6*wn(t, 2), 1.0+.012*lt, -30+1.5*wn(t*.6, 3))
    q = pop(t, w(187))
    if q > 0:
        L = 'НАВИС!' if t > w(190) else 'AWP?'; cv.save(); cv.translate(560, 520); cv.scale(q*(1+.03*math.sin(t*6)), q*(1+.03*math.sin(t*6))); g = UU([rect(-310, -120, 310, 100, 60), Polygon([(-150, 80), (-40, 80), (-170, 190)])]); cv.drawPath(pathof(g), pt(I, 1, 24)); cv.drawPath(pathof(g), pt('#fff8e6')); text(cv, L, 0, 32, 124, '#d23a26', 900); cv.restore()
def at(i): return w(i)-.1
S = [(-1, s_title), (at(8), s_name), (at(15), s_sweden), (at(20), s_five), (at(28), s_mag), (at(33), s_spring), (at(42), s_bolt), (at(47), s_lift), (at(50), s_cock), (at(56), s_pull), (at(62), s_push), (at(70), s_down), (at(74), s_lugs), (at(81), s_hold), (at(88), s_trig), (at(94), s_free), (at(99), s_primer), (at(104), s_gas), (at(111), s_barrel), (at(118), s_spin), (at(124), s_float), (at(131), s_paper), (at(136), s_touch), (at(143), s_brake), (at(148), s_shot), (at(157), s_groove), (at(163), s_ice), (at(172), s_secret), (at(178), s_cooper), (at(186), s_ask)]
ACT = [w(28), w(42), w(70), w(88), w(111), 1e9]
def frame(cv, t):
    play(cv, t, S); counter(cv, t, w(20), w(178)-.3, ACT, 5); karaoke(cv, t, T); ilmafzo(cv); f = smooth((t-(END-.3))/.3)
    if f > 0: cv.drawColor(col('#000000', f))
if __name__ == '__main__': run(frame, N, HERE, T)
