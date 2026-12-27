"""Танк чӣ тавр кор мекунад: 1080x1920."""
from obj import *
load_subs(HERE+'/audio/subs.json')
G1 = 62.62; T = timemap([(G1, 1.25)]); END = T(79.92)+1.1; N = int(END*FPS); FIRE = T(G1-.02)+.06
def KV(t, ks): return K(t, [(T(k[0]), *k[1:]) for k in ks])
def TK(cv, x, y, z, t, r=0, **k): cv.save(); cv.translate(x, y); cv.rotate(r); cv.scale(z, z); tank(cv, t, **k); cv.restore()
XR = lambda c: c.drawPicture(P_XRAY)
def boxfill(cv, c0='#13202b', c1='#22384a', t=0):
    """metall xona ichi: panellar va parchinlar"""
    cv.drawColor(col(c0))
    for i in range(4):
        for j in range(5): x, y = -40+i*300, -60+j*420; cv.drawPath(pathof(rect(x+8, y+8, x+292, y+412, 22)), pt('#070c11')); cv.drawPath(pathof(rect(x+14, y+14, x+286, y+404, 18)), pt(c1)); cv.drawRect(skia.Rect.MakeLTRB(x+30, y+16, x+270, y+24), pt('#4a6c84', .6)); [(cv.drawCircle(x+a, y+b, 9, pt('#070c11')), cv.drawCircle(x+a-1, y+b-2, 6, pt('#5f8199'))) for a in (36, 264) for b in (38, 382)]
    cv.drawCircle(540, 500, 620, pt('#ffd08a', .14, 0, 200))
# ---------- 1. sarlavha
def s_title(cv, t, lt):
    sp = 330*(1-smooth((t-1.7)/.9)*.35); off = t*sp; dy, bd = rolling(t, 330); sx, sy = 3*math.sin(t*41), 4*math.sin(t*53); x = 1000-330*eout((t+.55)/2.2); z = 1.42+.05*t; land(cv, t, off*1.4, 1300, 1.1, sx=sx, sy=sy); dust(cv, x+420*z*.7, 1290, t, 2.6, 9, (60, -30)); TK(cv, x+sx, 1306+sy, z, t, off=off, dy=dy, body=bd, gun=4+1.2*math.sin(t*3)); dust(cv, x+200, 1330, t+.4, 1.6, 5, (80, -14)); tag(cv, 'ТАНК', 540, 370, t, .25, T(2.36), None, size=118)
# ---------- 2. vazn, loy, nishon
@rec(41, 2.6)
def ELE(A):   # fil
    p = dict(deep='#3a4250', shadow='#5f6b7c', base='#93a0ae', light='#c2ccd2', spec='#f0f4f2'); g = UU([ell(0, -92, 100, 66), ell(-104, -112, 48, 46), rect(-74, -70, -38, 0, 6), rect(-26, -60, 4, 0, 6), rect(20, -60, 52, 0, 6), rect(58, -80, 92, 0, 6), shape('M -140 -120 Q -186 -80 -166 -14 L -150 -16 Q -160 -70 -112 -84 Z', 3)]).buffer(-3).buffer(6).buffer(-3); A.cel(g, p, 4, 13, 6); A.clip(g); A.stroke('M -34 -56 L -34 0', 1, p['deep']); A.stroke('M 54 -56 L 54 0', 1, p['deep']); A.end(); A.ink(g, 1.6, I); e = shape('M -92 -150 Q -44 -164 -50 -112 Q -58 -74 -92 -86 Z', 5); A.cel(e, p, 3, 9, 4); A.ink(e, 1.4, I); A.fill(circ(-122, -124, 5), I); A.stroke('M 98 -110 Q 120 -90 112 -58', 2, I, .8, .3); h = shape('M -134 -86 Q -150 -70 -172 -78 Q -150 -94 -138 -98 Z', 1); A.fill(h, '#fff6e0'); A.ink(h, .9, I)
def s_weight(cv, t, lt):
    land(cv, t, 0, 1330, 1.06); a = K(lt, [(0, 9.), (.45, -6.5, ein), (.7, -4.5), (1., -5.5)]); cx, cy = 540, 1170; _g = shape(f'M {cx-90} 1336 L {cx} {cy} L {cx+90} 1336 Z', 6); cel_(cv, _g, ARM2, I, 10, 1., 26, 10); cv.save(); cv.translate(cx, cy); cv.rotate(a); g = rect(-500, -22, 500, 14, 6); cel_(cv, g, dict(deep='#3a1d0c', shadow='#6a3a1a', base='#a9672f', light='#d99a58', spec='#ffe0a8'), I, 9, 1., 12, 6)
    cv.save(); cv.translate(-262, -24); cv.scale(.66, .66); tank(cv, t); cv.restore()
    for i in range(7):
        q = back((lt-.35-.07*i)/.3, 1.5); r = (0, 0, 0, 0, 1, 1, 2)[i]; k = (0, 1, 2, 3, 0, 1, 0)[i]
        if lt > .35+.07*i: put(cv, ELE, 130+k*98+r*50, -22-r*98-260*(1-q), 0, .62)
    cv.restore(); cv.drawCircle(cx, cy, 26, pt(I)); cv.drawCircle(cx, cy, 18, pt('#ffd27a')); tag(cv, '41 ТОННА', 500, 440, t, T(2.6), T(4.2), None, size=104)
def s_mud(cv, t, lt):
    off = lt*300; dy, bd = rolling(t, 300, 1.4); land(cv, t, off*1.5, 1290, 1.1, mud=1); z = 1.5; x = 660-60*lt; TK(cv, x, 1322, z, t, off=off, dy=dy, body=bd, gun=2); topland(cv, [(q, 1306+9*math.sin(q*.03+t*5)+7*math.sin(q*.011-t*3)) for q in range(-20, 1120, 20)], '#6f4a2a', '#a07448', 8)
    for i in range(26): f = (t*1.5+rnd(i, 1)) % 1; s_ = x-280*z+rnd(i, 2)*560*z; px = s_+(150+230*rnd(i, 3))*f; py = 1300-(230*rnd(i, 4)+110)*f+430*f*f; r = 9+15*rnd(i, 5); cv.drawCircle(px, py, r*(1-.4*f)+4, pt(I)); cv.drawCircle(px, py, r*(1-.4*f), pt('#7a5230')); cv.drawCircle(px-3, py-4, r*.4*(1-.4*f), pt('#b98a58'))
    # botib qolgan etik
    cv.save(); cv.translate(140, 1440+36*smooth(lt)); cv.rotate(-7); g = shape('M -44 -190 L 40 -190 L 44 -40 L -44 -40 Z', 6); cel_(cv, g, RUB, I, 9, 1., 14, 6); cv.restore(); g = ell(140, 1452, 130, 26); cel_(cv, g, dict(deep='#2e1a0c', shadow='#4a2e18', base='#6f4a2a', light='#a07448', spec='#d9ae7a'), I, 7, 1., 0, 6)
def topland(cv, prof, c, hi, w=9):
    P = pathof(Polygon(list(prof)+[(1120, 2010), (-30, 2010)]).buffer(0)); cv.drawPath(P, pt(c)); q = np.array(prof, float); cv.save(); cv.clipPath(P, True); [cv.drawLine(*map(float, a+[0, 14]), *map(float, b+[0, 14]), pt(hi, 1, 11)) for a, b in zip(q, q[1:])]; cv.restore(); [cv.drawLine(*map(float, a), *map(float, b), pt(I, 1, w)) for a, b in zip(q, q[1:])]
    [cv.drawOval(skia.Rect.MakeXYWH(1150*rnd(i, 1)-60, 1360+560*rnd(i, 2), 60+70*rnd(i, 3), 11), pt(hexmix(c, I, .35), .6)) for i in range(34)]
def bumps(x): return 26*max(0, math.sin(x*.009))+16*max(0, math.sin(x*.021+1))
def ride(cv, t, lt, x, y, z, sp=330, aim=True, tgt=(130, 590), **k):
    """notekis yerda yurish: korpus tebranadi, stvol nishonda"""
    off = lt*sp; land(cv, t, off*z, y-16, 1.12); prof = [(q, y+4-z*bumps((q-x)/z-off)) for q in range(-20, 1120, 12)]; topland(cv, prof, '#c99a54', '#f0c884'); dy = [-bumps(wx-off) for wx in WX]; mf, mb = np.mean(dy[:3]), np.mean(dy[3:]); br = math.degrees(math.atan2(mb-mf, 258)); by = (mf+mb)/2; dust(cv, x+330*z, y-10, t, 2.4, 8, (60, -30)); cv.save(); cv.translate(x, y); cv.scale(z, z)
    # stvol dunyoda gorizontal: burchak = -br + nishon burchagi
    a = 3.0; tank(cv, t, off=off, dy=dy, body=(0, by, br), gun=(a-br) if aim else a, **k); cv.restore(); r = math.radians(br); gx, gy = GP; px = gx*math.cos(r)-(gy+80)*math.sin(r); py = gx*math.sin(r)+(gy+80)*math.cos(r)-80+by; X, Y = x+px*z, y+py*z; ar = math.radians(a if aim else a+br); return X, Y, ar
def crosshair(cv, x, y, r, c='#ff4a30', a=1.):
    for w, cc in ((16, I), (7, c)):
        cv.drawCircle(x, y, r, pt(cc, a, w)); [cv.drawLine(x+dx*r*.6, y+dy_*r*.6, x+dx*r*1.45, y+dy_*r*1.45, pt(cc, a, w)) for dx, dy_ in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    cv.drawCircle(x, y, 8, pt(c, a))
def s_run(cv, t, lt):
    X, Y, a = ride(cv, t, lt, 790, 1290, 1.18); L = 760; x1, y1 = X-L*math.cos(a), Y-L*math.sin(a); tx, ty = 190, Y-(X-190)*math.tan(a); ty = 995+(ty-ty); tx = 130
    for i in range(16): q = i/16+(t*2 % 1)/16; q = q % 1; cv.drawCircle(560+(tx-560)*q, 1040+(ty-1040)*q, 6, pt('#ff4a30', .9))
    crosshair(cv, tx, ty-40, 74); tag(cv, 'НИШОН ГУМ НАМЕШАВАД', 540, 430, t, T(5.95), T(8.4), None, size=56)
def s_secret(cv, t, lt):
    z = 1.42+.25*smooth(lt/1.5); land(cv, t, 0, 1300, 1.1, True); TK(cv, 600-20*lt, 1306, z, t, cut=(0, -120, 420*smooth(lt/1.1)), inner=XR); cv.drawColor(col('#060c14', .18)); q = back(lt/.4, 2); cv.save(); cv.translate(560, 640); cv.rotate(6*math.sin(t*3)); cv.scale(max(q, .01), max(q, .01)); text(cv, '?', 0, 130, 370, '#ffb23e', 900, out=INK, ow=42); cv.restore()
def s_crew(cv, t, lt):
    z = KV(t, [(10.05, 1.6), (11.7, 1.7), (12.3, 2.7), (14.1, 2.9)]); fx = KV(t, [(10.05, 60), (11.7, 40), (12.3, -60), (14.1, -66)]); land(cv, t, 0, 1300, 1.15, True, px=-fx); cv.drawColor(col('#060c14', .2)); y = KV(t, [(11.7, 1306), (12.3, 1310)]); TK(cv, 540-fx*z, y, z, t, cut=(0, -120, 470), inner=XR); tag(cv, 'Т-72', 540, 520, t, T(10.35), T(11.75), None, size=130)
    for i, (mx, my) in enumerate(MEN):
        q = back((t-T(12.35)-.3*i)/.35, 2.2)
        if t > T(12.35)+.3*i: X, Y = 540+(mx-fx)*z, y+(my-62)*z; cv.save(); cv.translate(X, Y-70); cv.scale(max(q, .01), max(q, .01)); arrow(cv, 0, 40, 90, 60, 24, '#ffb23e'); cv.drawCircle(0, 0, 56, pt(I)); cv.drawCircle(0, 0, 47, pt('#d23a26')); text(cv, str(i+1), 0, 24, 66, '#fff6dd', 900); cv.restore()
# ---------- 1: dvigatel
def s_eng(cv, t, lt):
    boxfill(cv, t=t); sp = KV(t, [(14.2, 3.), (15.2, 7.), (16.6, 15.)]); a = sum(0 for _ in ())+(t-T(14.1))*4+max(0, t-T(14.8))**2*3.2; j = 4*math.sin(t*70); z = 1.5+.05*lt; cv.save(); cv.translate(540+j, 1010+j*.6); vtwin(cv, t, a, z); cv.restore(); tag(cv, 'МУҲАРРИК', 540, 420, t, T(14.85), T(16.6), None, 1, 88)
def s_12(cv, t, lt):
    boxfill(cv, t=t); a = t*17; j = 3*math.sin(t*70); cv.save(); cv.translate(540+j, 830); cv.scale(1.0, 1.0); g = rect(-478, -330, 478, 380, 26); cel_(cv, g, IRN, I, 12, 1., 34, 12, 14); n = 0
    for r, y in enumerate((-300, 20)):
        for i in range(6):
            x = -410+i*164; ph = (a/(4*math.pi)+((0, 4, 2, 5, 1, 3)[i]*2+r)/12) % 1; cv.drawPath(pathof(rect(x-66, y, x+66, y+290, 8)), pt(I)); cv.drawPath(pathof(rect(x-58, y+6, x+58, y+284, 6)), pt('#18202a')); top = y+70+64*(1-math.cos(ph*4*math.pi)); on = back((lt-.05*n)/.25, 1.4); f = max(0, 1-ph/.2) if ph < .2 else 0
            if f > 0: gasfill(cv, x-57, x+57, y+8, top, t+i, 1, min(1, f*1.7), 0, 14); cv.drawCircle(x, y+30, 70*f, pt('#ffd25a', .6*f, 0, 18))
            cv.drawLine(x, top+60, x+30*math.sin(ph*4*math.pi), y+282, pt(I, 1, 30)); cv.drawLine(x, top+60, x+30*math.sin(ph*4*math.pi), y+282, pt('#8a97a4', 1, 19)); cel_(cv, rect(x-54, top, x+54, top+70, 6), ALU, I, 6, 1., 14, 6); [cv.drawLine(x-54, top+14+11*k, x+54, top+14+11*k, pt(I, 1, 3)) for k in range(3)]; n += 1
            if lt > .05*n: cv.save(); cv.translate(x, y-4); cv.scale(max(on, .01), max(on, .01)); cv.drawCircle(0, 0, 33, pt(I)); cv.drawCircle(0, 0, 27, pt('#d23a26')); text(cv, str(n), 0, 13, 35, '#fff6dd', 900); cv.restore()
    cv.restore()
def horse(cv, ph, c, c2):
    """chopayotgan ot (chapga)"""
    leg = lambda x, y, a, b, w: (lambda k, f: (cv.drawLine(x, y, *k, pt(c, 1, w)), cv.drawLine(*k, *f, pt(c, 1, w*.62)), cv.drawLine(*f, f[0]-9, f[1]+3, pt(c, 1, w*.62))))((x+42*math.sin(a), y+42*math.cos(a)), (x+42*math.sin(a)+44*math.sin(b), y+42*math.cos(a)+44*math.cos(b)))
    for x, d in ((-52, 0), (-44, .9), (56, 2.6), (64, 3.4)): s = math.sin(ph+d); leg(x, 18, s*.95, s*.95+(.9*max(0, math.cos(ph+d)) if x < 0 else .5+.6*max(0, math.cos(ph+d))), 19)
    y = 5*math.sin(ph*1+.5); g = UU([ell(0, y, 82, 32), ell(60, y-2, 36, 34), ell(-54, y+2, 36, 35), shape(f'M -84 {y+14} L -118 {y-62} L -146 {y-46} Q -164 {y-40} -158 {y-58} L -122 {y-98} L -112 {y-112} L -104 {y-96} L -34 {y-22} Z', 3)]).buffer(-3).buffer(6).buffer(-3); cv.drawPath(pathof(g), pt(I, 1, 7)); cv.drawPath(pathof(g), pt(c)); cv.save(); cv.clipPath(pathof(g), True); cv.drawPath(pathof(translate(g, -8, -18)), pt(c2, .8)); cv.restore()
    for k in range(5): tap(cv, bez((-106+k*14, y-98+k*15), (-80+k*14, y-116+k*15+6*math.sin(ph+k)), (-54+k*14, y-96+k*15+8*math.sin(ph+k))), 13, I)
    tap(cv, bez((92, y-14), (130, y-32+10*math.sin(ph)), (168, y-4+14*math.sin(ph+1))), 22, I, 1, .5, .1, .4); cv.drawCircle(-124, y-78, 4, pt(I))
def s_horse(cv, t, lt):
    land(cv, t, lt*900, 1010, 1.1); C = [('#7a4322', '#b06c3a'), ('#3a2418', '#6a4630'), ('#a8713c', '#dba868'), ('#5a2f1a', '#8a5230'), ('#c9b08a', '#f0e0bf')]
    for r in range(5):
        y = 1010+r*88-40; s = .78+.17*r
        for i in range(6): x = 1080-(lt*(360+30*r))+i*250*s+(r % 2)*110*s-200; X = x+20*math.sin(t*2+i); cv.save(); cv.translate(X, y-8*abs(math.sin(t*9+i))); cv.scale(s, s); horse(cv, t*13+i*1.7+r, *C[(i*2+r) % 5]); cv.restore()
        dust(cv, 300+r*150, y+70, t+r*.3, 1.5, 6, (90, -16))
    n = int(780*eout((t-T(17.95))/.8)); stamp(cv, f'{n}', 540, 520, 270, (t-T(17.9))/.25, '#ffb23e', -4); stamp(cv, 'ҚУВВАИ АСП', 540, 706, 92, (t-T(18.95))/.3, '#ffffff', -4)
# ---------- 2: gusenitsa
@rec(44, 2.4)
def BLINK(A):   # yirik zanjir halqasi; oraliq 250
    g = UU([rect(-112, -34, 112, 60, 12), rect(-138, -20, -96, 34, 16), rect(96, -20, 138, 34, 16), rect(-34, 56, 34, 96, 6)]); A.cel(g, IRN, 4, 13, 6, 1.6); A.scuffs(g, 22, IRN['spec'], (4, 16), .5, .6); A.ink(g, 1.8, I); h = shape('M -26 -34 L -14 -104 L 14 -104 L 26 -34 Z', 5); A.cel(h, IRN, 4, 8, dx=4); A.ink(h, 1.7, I)
    for x in (-62, 62): A.cel(rect(x-28, -12, x+28, 26, 10), RUB, 2, 4); A.ink(rect(x-28, -12, x+28, 26, 10), 1.2, I)
def bolt(cv, x, y): cv.drawCircle(x, y, 27, pt(I)); cv.drawCircle(x, y, 21, pt('#8a97a4')); cv.drawCircle(x-4, y-5, 11, pt('#e4edf0')); cv.drawCircle(x, y, 6, pt(I))
def s_link(cv, t, lt):
    land(cv, t, 0, 1400, 1.3, True); cv.drawColor(col('#060c14', .22)); cv.save(); cv.translate(0, 860); cv.scale(1.5, 1.5); cv.translate(-120, 0); j = KV(t, [(21.4, 70.), (21.85, 0., ein)]); sag = lambda x: 22*math.sin(x*.004+t*1.2)
    for i in range(5):
        x = 90+i*262+(j if i >= 2 else 0); put(cv, BLINK, x, sag(x), 1.4*math.cos(x*.004+t*1.2))
        if i != 1 and i != 4 or (i == 1 and t > T(22.35)): bolt(cv, x+131-(j if i == 1 else 0), sag(x+131)+6)
    cv.restore()
    k = KV(t, [(21.75, 0.), (22.32, 1., ein), (22.8, 1.), (23.3, 0.)]); px, py = (90+262+131-120)*1.5, 860+(sag(480)+6)*1.5; P = (px+560*(1-k), py+430*(1-k)); mid = lambda c: (bolt(c, *P) if t < T(22.4) else None)
    if t > T(21.75): pinch_at(cv, P, -128, (1300, 1950), 2.7, mid)
    if T(22.32) < t < T(22.7): sparks(cv, px, py, t-T(22.32), 90, 12, 3, '#fff0a8', 8)
    tag(cv, 'ГУСЕНИЦА', 540, 420, t, T(20.95), T(23.35), None, 2, 88)
def pinch_at(cv, P, ang, sh, s, mid, flex=.5, pose='pinch', side=1, L=(360, 330)):
    a = math.radians(ang); w = V(*P)-rotv(V(152, -14)*s, a); el = ik(sh, w, L[0]*s, L[1]*s, side); arm(cv, ST, w, ang, el, sh, pose, s, 1, flex, 'under'); mid(cv); arm(cv, ST, w, ang, el, sh, pose, s, 1, flex, 'over')
def s_road(cv, t, lt):
    off = lt*120; z = 2.5; land(cv, t, off*z, 1290, 1.3); x = 1010; TK(cv, x, 1300, z, t, off=off); cv.drawColor(col('#060c14', .10)); a = smooth((lt-.3)/.4)
    for i in range(5): u = (t*.55+i/5) % 1; X = 960-820*u; Y = 1300-118*z-38+60*max(0, u-.86)/.14*0; arrow(cv, X+60, Y+18, 180, 100, 30, '#ffb23e', a*math.sin(u*math.pi))
    for i in range(4): u = (t*.55+i/4) % 1; arrow(cv, 330+700*u, 1364, 0, 90, 28, '#7fe0a0', a*math.sin(u*math.pi)); tag(cv, 'РОҲИ ОҲАНИН', 540, 440, t, T(23.6), T(25.9), None, size=84)
def s_press(cv, t, lt):
    land(cv, t, 0, 1180, 1.12, mud=.7); q = smooth(lt/.8); g = rect(-20, 1190, 1110, 2000); cv.save(); cv.clipPath(pathof(g), True); [cv.drawOval(skia.Rect.MakeXYWH(1100*rnd(i, 1)-40, 1230+700*rnd(i, 2), 60+60*rnd(i, 3), 12), pt('#5a3c22', .6)) for i in range(60)]; cv.restore()
    # g'ildirak botadi
    dy = 96*q; cv.save(); cv.translate(210, 1040+dy); g = circ(0, 0, 160); cel_(cv, g, RUB, I, 11, 1., 26, 10); cv.drawCircle(0, 0, 88, pt(I)); cv.drawCircle(0, 0, 79, pt('#a8935a')); cv.drawCircle(-10, -12, 56, pt('#d6c386')); cv.drawCircle(0, 0, 24, pt(I)); [cv.drawCircle(46*math.cos(k), 46*math.sin(k), 9, pt(I)) for k in np.arange(0, 6.2, 1.047)]; [cv.drawLine(150*math.cos(k), 150*math.sin(k), 162*math.cos(k), 162*math.sin(k), pt('#4d535c', 1, 9)) for k in np.arange(0, 6.28, .26)]; cv.restore()
    g = Polygon([(-20, 1200), (30, 1176), (90, 1150-10*q)]+[(210+150*math.cos(k), 1040+dy+160*math.sin(k)+2) for k in np.arange(2.45, .69, -.1)]+[(330, 1150-10*q), (400, 1184), (430, 1196), (1120, 1196)]); topland(cv, list(g.exterior.coords)[:-1], '#946d40', '#c49a62', 8); arrow(cv, 210, 1236+dy*.5, 90, 190, 62, '#ff4a30', q)
    cv.save(); cv.translate(910, 1190); cv.scale(1.32, 1.32); tank(cv, t); cv.restore()
    for i in range(7): arrow(cv, 520+i*86, 1236, 90, 76+8*math.sin(t*6+i), 26, '#7fe0a0', smooth((lt-.3-.05*i)/.3))
    cv.save(); [ (cv.drawLine(150, 640-60*s, 270, 640+60*s, pt(I, q, 48)), cv.drawLine(150, 640-60*s, 270, 640+60*s, pt('#f23a26', q, 28))) for s in (1, -1)]; cv.drawPath(skia.Path().moveTo(660, 640).lineTo(730, 700).lineTo(850, 570), pt(I, q, 48)); cv.drawPath(skia.Path().moveTo(660, 640).lineTo(730, 700).lineTo(850, 570), pt('#39c46a', q, 28)); cv.restore()
# ---------- burilish: ikki richag
def topview(cv, t, turn, l, r):
    """tepadan ko'rinish; oldinga = tepa"""
    cv.save(); cv.rotate(turn)
    for sg, v in ((-1, l), (1, r)):
        g = rect(sg*88-27, -190, sg*88+27, 190, 14); cel_(cv, g, IRN, I, 8, 1., 0, 0); cv.save(); cv.clipPath(pathof(g), True); [cv.drawLine(sg*88-27, y, sg*88+27, y, pt(I, 1, 6)) for y in np.arange(-210+(t*v) % 26, 210, 26)]; cv.restore()
    g = shape('M -62 -196 L 62 -196 L 70 -160 L 70 190 L -70 190 L -70 -160 Z', 6); cel_(cv, g, ARM, I, 8, 1., 18, 8); [cv.drawPath(pathof(rect(-56, y, 56, y+12, 3)), pt(ARM['deep'])) for y in (120, 142, 164)]; cv.drawRect(skia.Rect.MakeLTRB(-13, -330, 13, -70), pt(I)); cv.drawRect(skia.Rect.MakeLTRB(-7, -326, 7, -70), pt('#aebb74')); g = ell(0, 0, 76, 84); cel_(cv, g, ARM2, I, 8, 1., 20, 9); cv.drawCircle(30, 10, 22, pt(I)); cv.drawCircle(30, 10, 16, pt('#aebb74')); cv.restore()
def s_steer(cv, t, lt):
    boxfill(cv, '#16181c', '#2c343c', t); L = KV(t, [(29.95, 0.), (30.6, 1.), (33.9, 1.)]); sh = 4*math.sin(t*39)
    # triplex oynasi
    g = rect(230, 210+240, 850, 760, 40); cv.drawPath(pathof(g), pt(I, 1, 34)); cv.save(); cv.clipPath(pathof(g), True); cv.translate(0, -470); land(cv, t, 0, 1090+sh, 1.0, px=-520*smooth((t-T(31.2))/2.9) if t > T(31.2) else 0); cv.restore(); cv.drawPath(pathof(g), pt('#8a97a4', 1, 12))
    for sg, k in ((-1, L), (1, 0.)):   # richaglar va qo'llar
        x = 540+sg*235; bx, by = x, 1760; ty = 1090+150*k+3*math.sin(t*31+sg); tx = x+sg*10; cv.drawLine(bx, by, tx, ty, pt(I, 1, 62)); cv.drawLine(bx, by, tx, ty, pt('#8a97a4', 1, 42)); cv.drawLine(bx-9, by, tx-9, ty, pt('#e4edf0', 1, 9)); wx, wy = tx+sg*150, ty+190; el = (tx+sg*330, ty+640); s = 2.15; arm(cv, ST, (wx, wy), -90-sg*38, el, (tx+sg*560, ty+1300), 'open', s, -sg*-1, .5+.5*k+.1*math.sin(t*20)*k, 'base'); g = rect(tx-34, ty-120, tx+34, ty+110, 26); cel_(cv, g, RUB, I, 10, 1., 12, 7); [cv.drawLine(tx-30, ty-86+i*30, tx+30, ty-86+i*30, pt(I, 1, 6)) for i in range(7)]
        wrap(cv, ST, [(tx-sg*66, ty+84-i*56, 4 if sg > 0 else 176, 6*sg, .72, (3, 2, 1, 0)[i], 1) for i in range(4)], s); wrap(cv, ST, [(tx+sg*72, ty-10, (180+24) if sg > 0 else -24, -8*sg, .92, 4, 1)], s)
    if t < T(29.9):   # rul yo'q
        q = back(lt/.35, 1.8); cv.save(); cv.translate(540, 610); cv.scale(q*.9, q*.9); cv.rotate(25*math.sin(t*6)); cv.drawCircle(0, 0, 130, pt(I, 1, 50)); cv.drawCircle(0, 0, 130, pt('#4d535c', 1, 30)); [cv.drawLine(0, 0, 118*math.cos(a), 118*math.sin(a), pt(I, 1, 34)) for a in (0, 3.14, 1.57)]; [cv.drawLine(0, 0, 118*math.cos(a), 118*math.sin(a), pt('#4d535c', 1, 17)) for a in (0, 3.14, 1.57)]; cv.drawCircle(0, 0, 38, pt(I)); cv.drawCircle(0, 0, 30, pt('#8a97a4')); cv.restore(); k = back((t-T(28.95))/.3, 2)
        if t > T(28.95): [(cv.drawLine(540-150*k, 610-150*s_*k, 540+150*k, 610+150*s_*k, pt(I, 1, 70)), cv.drawLine(540-150*k, 610-150*s_*k, 540+150*k, 610+150*s_*k, pt('#f23a26', 1, 46))) for s_ in (1, -1)]
    else:
        tr = -80*smooth((t-T(31.0))/3.0); inset(cv, 540, 655, 240, (t-T(29.9))/.4, lambda c: (c.drawColor(col('#c99a54')), [c.drawOval(skia.Rect.MakeXYWH(280+520*rnd(i, 1), 380+520*rnd(i, 2), 40, 12), pt('#a87a3c')) for i in range(30)], c.save(), c.translate(540, 655), c.scale(.92, .92), topview(c, t, tr, 40*(1-.8*L), 150), arrow(c, 170*math.cos(math.radians(tr)), 170*math.sin(math.radians(tr)), tr-90, 150, 34, '#7fe0a0', smooth((t-T(31.35))/.3)), arrow(c, -170*math.cos(math.radians(tr)), -170*math.sin(math.radians(tr)), tr-90, 58, 34, '#ff6a3a', smooth((t-T(30.1))/.3)), c.restore()))
# ---------- 3: torsion
def bar(cv, x0, x1, y, r, tw, z=1.):
    """val; tw - buralish: spiral chiziqlar"""
    cv.save(); g = rect(x0, y-r, x1, y+r, 6); cel_(cv, g, ALU, I, 10, 1., r*.55, r*.3, r*.25); cv.clipPath(pathof(g), True)
    for i in range(int((x1-x0)/62)+14): P = skia.Path(); x = x0-460+i*62; [(P.moveTo if k == 0 else P.lineTo)(x+(tw*3.2)*(k/12)*((x-x0)/(x1-x0)+.25)+26*k/12, y-r+2*r*k/12) for k in range(13)]; cv.drawPath(P, pt('#cf3a2a' if i % 3 == 0 else '#5b6878', .95 if i % 3 == 0 else .7, 13 if i % 3 == 0 else 6))
    cv.drawRect(skia.Rect.MakeLTRB(x0, y-r*.62, x1, y-r*.40), pt('#ffffff', .55)); cv.restore()
def s_tors(cv, t, lt):
    land(cv, t, 0, 1420, 1.3, True); cv.drawColor(col('#060c14', .25)); tw = 75*(.5+.5*math.sin((t-T(35.2))*3.6))*smooth((t-T(35.2))/.4); y = 860; bar(cv, 130, 950, y, 58, tw)
    for sg in (-1, 1): # ikki qo'l buraydi
        a = tw*.35*sg; x = 540+sg*300; wx, wy = x+sg*170, y+230-a*1.2; s = 2.5; arm(cv, ST, (wx, wy), -90-sg*36, (wx+sg*110, wy+600), (wx+sg*200, wy+1300), 'open', s, sg, .35+.6*tw/75, 'base'); bar(cv, x-110, x+110, y, 58, tw); wrap(cv, ST, [(x+(i-1.5)*66-sg*4, y-66+a*.6, 80, 8, .74, (3, 2, 1, 0)[i] if sg > 0 else i, 1) for i in range(4)], s)
        wrap(cv, ST, [(x-sg*40+sg*120, y+100, -90-sg*42, -6*sg, .9, 4, 1)], s)
    tag(cv, 'ТОРСИОН', 540, 430, t, T(34.75), T(37.0), None, 3, 92)
def s_stone(cv, t, lt):
    z = 3.3; u = KV(t, [(37.05, -150.), (38.4, 0., smooth), (39.6, 12., lin), (41.2, 150., smooth)]); h = 34*math.exp(-(u/62)**2); land(cv, t, (u+150)*z*.5, 1290, 1.4, True); gy = 1300; cx = 540
    g = Polygon([(-20, gy+4)]+[(cx+(q-u*1.0)*z*1.0, gy-34*z*math.exp(-(q/46)**2)*1.0) for q in range(-150, 151, 8)][::1]+[(1110, gy+4), (1110, 2000), (-20, 2000)]).buffer(0); st_ = soft(Polygon([(cx-u*z+px*z, gy+12-py*z) for px, py in ((-58, 0), (-44, 20), (-16, 33), (12, 34), (40, 22), (60, 0))]), 10); cel_(cv, st_, dict(deep='#4a3f30', shadow='#74644c', base='#a89474', light='#d8c6a0', spec='#fff0cc'), I, 11, 1., 30, 14); lift = h
    # korpus deyarli tekis
    by = -lift*.12; cv.save(); cv.translate(cx, gy); cv.scale(z, z); cv.save(); cv.translate(0, by); g = rect(-260, -190, 260, -84); cel_(cv, g, ARM, I, 3.2, 1., 14, 4, 6); cv.drawPath(pathof(rect(-260, -122, 260, -112)), pt(ARM2['base'])); [cv.drawCircle(x, -100, 3, pt(I)) for x in range(-240, 260, 24)]; cv.restore()
    bx, byy = 62, -92+by   # torsion markazi; richag g'ildirakka
    wx, wy = 0, -WR-3-lift
    for x in (-128, 128): put(cv, P_WHEEL, x, -WR-3, -u*.8)
    q = [(-330, -1.5), (-172, -1.5), (-128, -1.5), (-70, -1.5-lift*.25), (0, -1.5-lift), (70, -1.5-lift*.25), (128, -1.5), (172, -1.5), (330, -1.5)]; q = resample(np.array([(a_, float(PCH([k[0] for k in q], [k[1] for k in q])(a_))) for a_ in range(-330, 331, 6)]), 14.2)
    for i in range(len(q)-1): put(cv, P_LINK, q[i][0]-(u % 14.2), q[i][1], math.degrees(math.atan2(*(q[i+1]-q[i])[::-1]))+180)
    put(cv, P_WHEEL, wx, wy, -u*1.5); g = UU([UU([Point(wx, wy).buffer(9), Point(bx, byy).buffer(15)]).convex_hull]); cel_(cv, g, RED, I, 3.2, 1., 6, 2.6, 2); cv.drawCircle(wx, wy, 6, pt(I)); cv.drawCircle(wx, wy, 4, pt('#ffd27a')); a0 = math.atan2(wy-byy, wx-bx); cv.drawCircle(bx, byy, 13, pt(I)); cv.drawCircle(bx, byy, 11, pt('#c4d0d6')); [cv.drawLine(bx, byy, bx+10*math.cos(a0+k*.785), byy+10*math.sin(a0+k*.785), pt('#4a5562', 1, 1.6)) for k in range(8)]
    k = lift/34; [cv.drawArc(skia.Rect.MakeLTRB(bx-r_, byy-r_, bx+r_, byy+r_), 200, 110*k, False, pt(c, 1, w)) for r_, c, w in ((23, I, 7), (23, '#ffb23e', 4))] if k > .08 else None; cv.restore()
    inset(cv, 800, 560, 205, (t-T(38.45))/.35 if t < T(41.0) else 1-(t-T(41.0))/.2, lambda c: (c.drawColor(col('#1b2c3a')), c.save(), c.translate(800, 560), c.rotate(-18), bar(c, -260, 260, 0, 66, 80*k), c.restore())); stamp(cv, 'БАДАНА ОРОМ', 380, 440, 64, (t-T(39.7))/.3, '#7fe0a0', -4)
# ---------- bashnya ichi, 4: karusel
def s_into(cv, t, lt):
    k = smooth(lt/1.75); z = 1.5+4.0*k**2; fx, fy = 10*k, -150-(-150+130)*k; land(cv, t, 0, 1300+(700*k**2), 1.1+.6*k, True); cv.save(); cv.translate(540, 1000-120*k); cv.scale(z, z); cv.translate(-(120*(1-k)+fx), -fy); tank(cv, t, cut=(0, -130, 420*smooth(lt/.7)), inner=XR); cv.restore(); cv.drawColor(col('#0a1018', .9*smooth((lt-1.35)/.45)))
CY = 1235
def cass(cv, a, sel=0.):
    """karusel ustidagi kasseta (ellips bo'ylab): pastda zaryad+snaryad uchlari"""
    x, y = 540+400*math.cos(a), CY+92*math.sin(a); s = .8+.2*math.sin(a); w, h = 46*s, 64*s; cv.drawPath(pathof(rect(x-w, y-h*1.25, x+w, y+h*.9, 12)), pt(I)); cv.drawPath(pathof(rect(x-w+6, y-h*1.25+6, x+w-6, y+h*.9-6, 9)), pt('#46586a')); f = sel > .5
    if not f: cv.drawCircle(x, y-h*.62, 27*s, pt(I)); cv.drawCircle(x, y-h*.62, 21*s, pt('#cf9836')); cv.drawCircle(x-5*s, y-h*.62-5*s, 9*s, pt('#fff3c0')); cv.drawCircle(x, y+h*.28, 27*s, pt(I)); cv.drawCircle(x, y+h*.28, 21*s, pt('#8a97a4')); cv.drawCircle(x-5*s, y+h*.28-5*s, 9*s, pt('#f8fdfa'))
LOAD = [(49.4, 'sh'), (50.35, 'ch')]
def s_car(cv, t, lt):
    boxfill(cv, '#101a22', '#1e3140', t); rot = KV(t, [(45.2, .0), (47.6, 2.6), (48.3, 3.427, eout), (49.3, 3.427)]); up = t > T(49.22); a = smooth((t-T(43.2))/.3)
    if not up:   # odamlar va aylanayotgan karusel
        cv.drawPath(pathof(rect(60, 985, 1020, 1030, 8)), pt(I, 1, 10)); 
        for i, (x, k) in enumerate(((300, 0), (770, 2))):
            r = skia.PictureRecorder(); A = SkArt(5+i, .8, r.beginRecording(BIG)); man(A, 0, 0, 1, k, -1 if i == 0 else -1); p = r.finishRecordingAsPicture(); cel_(cv, rect(x-90, 880, x+130, 1000, 14), RUB, I, 9, 1., 18, 7); put(cv, p, x, 812+4*math.sin(t*2+i), 0, 4.6)
        cel_(cv, rect(60, 985, 1020, 1030, 8), ALU, I, 9, 1., 14, 6); g = ell(540, CY+30, 500, 132); cel_(cv, g, IRN, I, 11, 1., 44, 12, 18); g = ell(540, CY, 470, 118); cel_(cv, g, dict(IRN, base='#3a4552', light='#5b6b7b'), I, 7, 1., 0, 8)
        for q in sorted([i*2*math.pi/22+rot for i in range(22)], key=math.sin): cass(cv, q)
        g = ell(540, CY-6, 130, 34); cel_(cv, g, ALU, I, 8, 1., 12, 6); arrow(cv, 330, CY-150, 0, 0, 0, '#fff', 0); n = int(cl((t-T(47.75))/1.0)*22)
        if t > T(47.75): stamp(cv, f'{max(1, n)} ТИР', 540, 560, 190, (t-T(47.75))/.25, '#ffb23e', -4)
        tag(cv, 'АВТОМАТИ ПУРКУНАНДА', 540, 440, t, T(43.85), T(45.75), None, 4, 58); return
    # lift va dosillagich: zamok ochiq, chapga itaradi
    by = 800; cel_(cv, rect(-40, by-150, 420, by+150, 14), IRN, I, 12, 1., 46, 14, 20); cv.drawPath(pathof(rect(-40, by-84, 424, by+84, 4)), pt(I)); cv.drawPath(pathof(rect(-40, by-76, 418, by+76)), pt('#1a2530')); cv.drawRect(skia.Rect.MakeLTRB(-40, by-76, 418, by-56), pt('#44586a'))
    li = lambda v: KV(t, [(v-.18, 640.), (v+.18, 0., eout)]); 
    for v, k in LOAD:
        if t < T(v-.18): continue
        x = KV(t, [(v+.22, 700.), (v+.62, 40., ein)]); y = by+li(v); 
        if v == 49.4 and t > T(50.35)-.18: x = K(t, [(T(50.4), 40.), (T(51.1), -210.)])
        cv.save(); cv.clipRect(skia.Rect.MakeLTRB(-40, -100, 1200, 2100)); cv.translate(x, y); cv.scale(.95, .95)
        if k == 'sh': cv.scale(.98, .98); shell(cv)
        else: cv.drawPicture(P_CHG)
        cv.restore()
    v = 49.4 if t < T(50.17) else 50.35; x = KV(t, [(v+.22, 1000.), (v+.62, 330., ein), (v+.72, 330.), (v+.9, 1100.)])   # zanjirli itargich
    for i in range(16): cv.drawCircle(x+40+i*52, by, 30, pt(I)); cv.drawCircle(x+40+i*52, by, 22, pt('#8a97a4')); cv.drawCircle(x+40+i*52, by, 8, pt(I))
    cel_(cv, rect(x, by-46, x+44, by+46, 8), RED, I, 9, 1., 12, 5)
    cv.save(); cv.clipPath(pathof(rect(-60, by-150, 200, by+150)), True); cel_(cv, rect(-40, by-150, 190, by-80), IRN, I, 10, 1., 20, 9); cel_(cv, rect(-40, by+80, 190, by+150), IRN, I, 10, 1., 30, 9); cv.restore()
    kz = KV(t, [(51.25, 0.), (51.55, 1., ein)]); cel_(cv, rect(300, by-330+168*kz-130, 420, by-330+168*kz+330, 10), dict(ALU), I, 11, 1., 26, 11, 12)
    a_ = cl((t-T(49.2))/(T(52.05)-T(49.2))); n = max(1, min(8, int(a_*8)+1)); cv.save(); cv.translate(800, 1200); clock8(cv, 118, a_*8); cv.restore(); stamp(cv, str(n), 560, 1200, 210, .4+a_*8 % 1, '#ffb23e', 0)
    if t < T(50.2): tag(cv, 'СНАРЯД', 640, 480, t, T(49.55), T(50.2), None, size=78)
    else: tag(cv, 'БОРУТ', 640, 480, t, T(50.5), T(51.2), None, size=78)
    stamp(cv, 'ТАЙЁР!', 560, 500, 170, (t-T(52.55))/.3, '#7fe0a0', -5)
def clock8(cv, r, a):
    cv.drawCircle(0, 0, r+16, pt(I)); cv.drawCircle(0, 0, r+9, pt('#8a97a4')); cv.drawCircle(0, 0, r-3, pt(I)); cv.drawCircle(0, 0, r-8, pt('#fbf2d8')); cv.drawArc(skia.Rect.MakeLTRB(-r+8, -r+8, r-8, r-8), -90, 45*a, True, pt('#ffb23e', .8)); [cv.drawLine((r-14)*math.sin(q), -(r-14)*math.cos(q), (r-32)*math.sin(q), -(r-32)*math.cos(q), pt(I, 1, 6)) for q in np.arange(0, 6.2, .785)]; q = math.radians(45*a); cv.drawLine(0, 0, (r-28)*math.sin(q), -(r-28)*math.cos(q), pt(I, 1, 13)); cv.drawLine(0, 0, (r-32)*math.sin(q), -(r-32)*math.cos(q), pt('#d23a26', 1, 7)); cv.drawCircle(0, 0, 14, pt(I))
# ---------- 5: stabilizator
def s_stab(cv, t, lt):
    X, Y, a = ride(cv, t, lt+2, 800, 1290, 1.2, 360); tx, ty = 130, 960
    for i in range(16): q = (i/16+(t*2 % 1)/16) % 1; cv.drawCircle(560+(tx-560)*q, 1035+(ty-1035)*q, 6, pt('#ff4a30', .9))
    crosshair(cv, tx, ty, 70); tag(cv, 'СТАБИЛИЗАТОР', 540, 420, t, T(53.85), T(56.2), None, 5, 74)
def hen(cv, bx, by, br, hx, hy, t):
    """tovuq: tana (bx,by,br) qo'lda, bosh (hx,hy) havoda qotgan"""
    p = dict(deep='#6a4a2a', shadow='#c0a078', base='#f3e4c4', light='#fffaf0', spec='#ffffff'); r = math.radians(br); q = lambda x, y: (bx+x*math.cos(r)-y*math.sin(r), by+x*math.sin(r)+y*math.cos(r)); n = q(-120, -70); m = ((n[0]+hx)/2-14, (n[1]+hy)/2); L = bez(n, m, (hx+16, hy+20), 14); neck = UU([Point(*c).buffer(62-26*i/13) for i, c in enumerate(L)]); body = UU([ell(0, 0, 178, 120), shape('M 110 -50 Q 210 -170 290 -150 Q 270 -90 300 -70 Q 250 -40 270 -10 Q 200 20 130 50 Z', 8)]); body = translate(rotate(body, br, origin=(0, 0)), bx, by)
    [cv.drawLine(*q(x, 90), *q(x+10, 190), pt(I, 1, 24)) or cv.drawLine(*q(x, 90), *q(x+10, 190), pt('#f0a030', 1, 13)) for x in (-30, 50)]; cel_(cv, UU([body, neck]).buffer(-6).buffer(6), p, I, 10, 1., 34, 12, 12); w = translate(rotate(shape('M -80 -30 Q 20 -80 130 -20 Q 100 60 10 56 Q -60 50 -80 -30 Z', 8), br, origin=(0, 0)), bx, by); cel_(cv, w, dict(p, base='#dcc294', light='#f3e4c4', shadow='#a8865a'), I, 8, 1., 20, 8); [tap(cv, bez(q(-30+i*36, -10), q(-10+i*36, 26), q(16+i*34, 36)), 6, I, .7) for i in range(4)]
    c = UU([Point(hx-14+i*20, hy-52-(7 if i == 1 else 0)).buffer(17) for i in range(3)]); cel_(cv, c, RED, I, 8, 1., 7, 4); cel_(cv, circ(hx, hy, 47), p, I, 9, 1., 14, 7); cel_(cv, shape(f'M {hx-40} {hy-12} L {hx-92} {hy+8} L {hx-40} {hy+22} Z', 3), dict(deep='#8a4a0c', shadow='#c97a1a', base='#f7ae33', light='#ffdc7a', spec='#fff'), I, 8, 1., 7, 4); cel_(cv, ell(hx-34, hy+40, 13, 22), RED, I, 7, 1., 6, 3); cv.drawCircle(hx-14, hy-8, 16, pt(I)); cv.drawCircle(hx-14, hy-8, 12, pt('#ffe9a0')); cv.drawCircle(hx-17, hy-8, 7, pt(I)); cv.drawCircle(hx-20, hy-11, 2.6, pt('#ffffff'))
def s_hen(cv, t, lt):
    land(cv, t, 0, 1420, 1.25, True); k = smooth((t-T(57.5))/.3); bx, by, br = 600+90*k*math.sin(lt*4.6), 930+76*k*math.sin(lt*6.3+1), 9*k*math.sin(lt*5.1); hx, hy = 356, 640; s = 2.35; A_ = [(bx+sg*30, sg) for sg in (-1, 1)]
    for sg in (-1, 1): wx, wy = bx+sg*200, by+240; arm(cv, ST, (wx, wy), -90-sg*28, (wx+sg*150, wy+560), (wx+sg*260, wy+1250), 'open', s, sg, .5+.2*math.sin(lt*6), 'base')
    hen(cv, bx, by, br, hx+4*math.sin(t*.9), hy, t)
    for sg in (-1, 1): wrap(cv, ST, [(bx+sg*(186-i*6), by+110-i*58, 180 if sg > 0 else 0, -8*sg, .80, (3, 2, 1, 0)[i], 1) for i in range(4)], s)
    if k > 0: crosshair(cv, hx-10, hy-4, 124, '#ff4a30', .85*k); [arrow(cv, bx+sg*(300+16*math.sin(t*9)), by-140, 90+sg*90-180*0 if 0 else (0 if sg > 0 else 180), 90, 28, '#ffb23e', k) for sg in (1,)]
def s_same(cv, t, lt):
    X, Y, a = ride(cv, t, lt+4, 800, 1290, 1.2, 380); crosshair(cv, 130, 960, 70); inset(cv, 730, 610, 215, (lt)/.3, lambda c: (c.drawColor(col('#7ec0cc')), c.save(), c.translate(730, 610), c.scale(.52, .52), c.translate(-520, -800), hen(c, 600+80*math.sin(lt*8), 930+70*math.sin(lt*10), 0, 356, 640, t), c.restore()))
# ---------- 6: snaryad
def s_sh(cv, t, lt):
    boxfill(cv, '#101a22', '#1e3140', t); y = 800+8*math.sin(t*2); s = 2.7; k = 1-back(lt/.5, 1.2); X = 470; r = -6+2*math.sin(t*1.6); cv.save(); cv.translate(X, y+900*k); cv.rotate(r); arm(cv, ST, (230, 260), -128, (520, 640), (760, 1300), 'open', s, 1, .6, 'base'); cv.save(); cv.scale(1.42, 1.42); shell(cv); cv.restore(); wrap(cv, ST, [(-30+i*62, 84, -86+3*i, -6, .82, (0, 1, 2, 3)[i], 1) for i in range(4)][::-1], s) if 0 else wrap(cv, ST, [(66+i*66, -84, 86, 8, .80, i, 1) for i in range(4)], s); wrap(cv, ST, [(240, 66, -158, -8, 1.0, 4, 1)], s); cv.restore(); tag(cv, 'СНАРЯД', 540, 420, t, T(61.8), 1e9, None, 6, 96)
def bigflash(cv, x, y, s, q):
    flash(cv, x, y, s, cl(q/.3), int(q*30)); [smoke(cv, x-60-i*70, y+rnd(i, 1)*60-30, q+.05-i*.02, 15, i, -26, -4, 10, 1.5) for i in range(4)]
def s_fire(cv, t, lt):
    q = t-FIRE; sx, sy = shake(t, [(FIRE, 60), (FIRE+.1, 34)]); rec_ = 44*max(0, 1-abs(q-.10)/.10) if q < .1 else 44*math.exp(-(q-.1)/.16); land(cv, t, 0, 1300, 1.12, sx=sx, sy=sy); br = -2.6*math.exp(-q/.3)*math.cos(q*9); z = 1.45; X, Y = 900+sx, 1306+sy; TK(cv, X, Y, z, t, body=(9*math.exp(-q/.2), 0, br), gun=2, rec=rec_); mx = X+(GP[0]-500)*z; my = Y+(GP[1]-17)*z; bigflash(cv, 120+sx, my-10, 230, q); dust(cv, 300, 1320, t, 4.2, 12, (-40, -24)); [dust(cv, 400+i*150, 1330, t+i*.2, 2.6, 7, (-30, -30)) for i in range(5)]
    if q < .1: cv.drawColor(col('#fff8e0' if q < .05 else '#ffb23e', .9 if q < .05 else .4))
def sky(cv, t, v, blurk=1):
    layer(cv, BSKY, BW, BH, 0, 200, 1.3); layer(cv, BMNT, BW, BH, 120*math.sin(t*.4), 330, 1.35)
    for i in range(26): y = 1500*rnd(i, 1)+60; L = 300+500*rnd(i, 2); x = 1300-((1-rnd(i, 3))*1700+ (0))+((t*v*(.7+rnd(i, 4))) % 1900)-0; x = (rnd(i, 3)*1900+t*v*(.7+rnd(i, 4))) % 1900-500; cv.drawLine(x, y, x+L, y, pt('#ffffff', .10+.3*rnd(i, 5), 3+7*rnd(i, 6)))
def s_sabot(cv, t, lt):
    sky(cv, t, 2600); op = KV(t, [(63.9, 0.), (64.6, .18), (65.45, 1.9, ein), (65.6, 2.8, lin)]); z = KV(t, [(63.55, 1.35), (65.5, 1.5)]); x = 560-30*lt; y = 820+8*math.sin(t*13); cv.drawPath(pathof(Polygon([(x-300*z, y), (x+420*z, y-190*z), (x+420*z, y+190*z)])), pt('#ffffff', .13)); cv.save(); cv.translate(x, y); cv.rotate(1.2*math.sin(t*17)); cv.scale(z, z); shell(cv, op, t); cv.restore(); tag(cv, 'ҶОМА', 760, 460, t, T(64.45), T(65.5), None, size=84)
def s_dart(cv, t, lt):
    sky(cv, t, 2600); z = KV(t, [(65.5, 1.5), (67.8, 1.85), (69.4, 1.95)]); x, y = 540-10*lt, 800+6*math.sin(t*13); cv.save(); cv.translate(x, y); cv.scale(z, z); put(cv, P_DART); cutk = smooth((t-T(68.0))/.4)
    if cutk > 0:   # ichi yaxlit po'lat
        g = shape('M -216 -13 L 200 -13 L 200 13 L -216 13 Z'); cv.save(); cv.clipRect(skia.Rect.MakeLTRB(-216, -20, -216+416*cutk, 20)); cv.drawPath(pathof(g), pt('#9aa8b4')); cv.clipPath(pathof(g), True); [cv.drawLine(xx, -16, xx+26, 16, pt('#46546b', 1, 2)) for xx in range(-250, 220, 11)]; cv.restore(); cv.drawPath(pathof(g), pt('#ffd27a', cutk, 2.4))
    cv.restore(); [arrow(cv, 330+i*170, y-170, 180, 110, 30, '#ffffff', .8*(1-smooth((t-T(67.9))/.2))) for i in range(0)]; tag(cv, 'ТИРИ БОЛДОР', 540, 440, t, T(66.3), T(67.9), (x+210*z, y-34*z), size=76)
    if t > T(67.9): stamp(cv, 'ТАРКАНДА НЕСТ', 540, 460, 104, (t-T(68.35))/.3, '#ff4a30', -4)
def s_speed(cv, t, lt):
    layer(cv, ISKY, BW, BH, 0, 200, 1.15); layer(cv, IMNT, BW, BH, 0, 250, 1.15); L = [(620, 'САДО', 1.0), (1010, 'СНАРЯД', 5.0)]; u = cl((t-T(69.5))/2.2)
    for y, s, v in L: cv.drawRoundRect(skia.Rect.MakeLTRB(60, y-150, 1020, y+150), 40, 40, pt('#0a141c', .42)); text(cv, s, 100, y-92, 54, '#ffffff', 900, 'l', out=I, ow=12); [cv.drawLine(120+i*170, y+118, 120+i*170, y+140, pt('#ffffff', .8, 6)) for i in range(6)]; cv.drawLine(110, y+129, 980, y+129, pt('#ffffff', .8, 5))
    xs = 960-160*u*1.05; [cv.drawArc(skia.Rect.MakeLTRB(xs-30-k*30, 620-40-k*22, xs+60+k*10, 620+40+k*22), 120, 120, False, pt(c, 1, w)) for k in range(3) for c, w in ((I, 18), ('#7fd0e0', 9))]; xd = 900-800*u*1.0; cv.drawPath(pathof(Polygon([(xd-120, 1010), (1000, 985), (1000, 1035)])), pt('#ffb23e', .55)); cv.save(); cv.translate(max(230, xd)+10, 1010+4*math.sin(t*50)); cv.scale(.72, 1.0); put(cv, P_DART); cv.restore(); stamp(cv, '×5', 800, 985, 230, (t-T(70.7))/.25, '#ffb23e', -6)
# ---------- savol
def barrel(cv, y, r, rif, t, lab):
    """kesilgan stvol: old tomon halqa + ichki yuzasi"""
    x0, x1 = 210, 1120; g = rect(x0, y-r, x1, y+r); cel_(cv, g, IRN, I, 11, 1., r*.34, r*.16, r*.2); b = r*.66; w = shape(f'M {x0} {y-b} L {x1} {y-b} L {x1} {y+b} L {x0} {y+b} Z'); cv.drawPath(pathof(w), pt(I, 1, 10)); cv.drawPath(pathof(w), pt('#5b6878' if rif else '#a4b2bd')); cv.save(); cv.clipPath(pathof(w), True); cv.drawRect(skia.Rect.MakeLTRB(x0, y+b*.35, x1, y+b), pt('#2c3644' if rif else '#74838f')); cv.drawRect(skia.Rect.MakeLTRB(x0, y-b*.72, x1, y-b*.42), pt('#ffffff', .55 if not rif else .25))
    if rif:
        for i in range(12): P = skia.Path(); xx = x0-280+i*118-(t*130) % 118*0; [(P.moveTo if k == 0 else P.lineTo)(xx+230*k/10, y+b*math.sin(-math.pi/2+math.pi*k/10)) for k in range(11)]; cv.drawPath(P, pt(I, 1, 24)); cv.drawPath(P, pt('#c4d0d6', 1, 9))
    cv.restore(); cel_(cv, ell(x0, y, r*.42, r).difference(ell(x0, y, b*.42, b)), ALU, I, 10, 1., r*.2, r*.1); 
def s_quest(cv, t, lt):
    land(cv, t, 0, 1420, 1.25, True); cv.drawColor(col('#060c14', .22)); k = back(lt/.45, 1.1); cv.save(); cv.translate(700*(1-k), 0); barrel(cv, 700, 150, True, t, ''); cv.restore(); k = back((lt-.2)/.45, 1.1); cv.save(); cv.translate(900*(1-k), 0); barrel(cv, 1130, 190, False, t, ''); cv.restore()
    q = (t*.7) % 1; cv.save(); cv.translate(1000-760*q, 700); cv.scale(1.3, 1.3); cv.drawPath(pathof(shape('M -58 0 Q -30 -40 10 -42 L 56 -42 L 56 42 L 10 42 Q -30 40 -58 0 Z', 3)), pt(I, 1, 10)); cv.drawPath(pathof(shape('M -58 0 Q -30 -40 10 -42 L 56 -42 L 56 42 L 10 42 Q -30 40 -58 0 Z', 3)), pt('#cf9836')); cv.save(); cv.clipPath(pathof(shape('M -58 0 Q -30 -40 10 -42 L 56 -42 L 56 42 L 10 42 Q -30 40 -58 0 Z', 3)), True); [cv.drawLine(-60+((i*36+t*260) % 150)-10, -44, -60+((i*36+t*260) % 150)+26, 44, pt('#8a5a1c', 1, 9)) for i in range(5)]; cv.drawRect(skia.Rect.MakeLTRB(-50, -30, 60, -18), pt('#fff3c0', .8)); cv.restore(); cv.restore() if t > T(74) else cv.restore()
    q = (t*.9+.4) % 1; cv.save(); cv.translate(1000-820*q, 1130); cv.scale(.8, .95); put(cv, P_DART); cv.restore(); tag(cv, 'АВТОМАТ', 420, 480, t, T(74.6), 1e9, None, size=62); tag(cv, 'ТАНК', 420, 895, t, T(76.9), 1e9, None, size=62)
    if t > T(78.05): q = back((t-T(78.05))/.3, 2.2)*(1-smooth((t-T(78.7))/.15)); cv.save(); cv.translate(800, 920); cv.scale(max(q, .01), max(q, .01)); text(cv, '?', 0, 130, 380, '#ffb23e', 900, out=INK, ow=42); cv.restore()
    if t > T(78.75): q = back((t-T(78.75))/.35, 2); cv.save(); cv.translate(700, 930); cv.scale(q*.9, q*.9); g = UU([rect(-300, -130, 300, 110, 60), Polygon([(-150, 90), (-40, 90), (-170, 200)])]); cv.drawPath(pathof(g), pt(INK, 1, 24)); cv.drawPath(pathof(g), pt('#fff8e6')); L = 'НАВИС!'; n = int(cl((t-T(78.95))/.5)*len(L)); text(cv, L[:n]+('|' if int(t*4) % 2 else ''), 0, 34, 124, '#d23a26', 900); cv.restore()
S = [(-1, s_title), (T(2.42), s_weight), (T(4.18), s_mud), (T(5.72), s_run), (T(8.44), s_secret), (T(10.05), s_crew), (T(14.13), s_eng), (T(16.62), s_12), (T(17.82), s_horse), (T(20.22), s_link), (T(23.34), s_road), (T(25.9), s_press), (T(28.05), s_steer), (T(34.14), s_tors), (T(37.02), s_stone), (T(41.26), s_into, 1), (T(43.18), s_car), (T(53.28), s_stab), (T(56.22), s_hen), (T(59.74), s_same), (T(61.0), s_sh), (FIRE, s_fire, 1), (T(63.45), s_sabot), (T(65.5), s_dart, 1), (T(69.42), s_speed), (T(72.7), s_quest)]
ACT = [T(14.16), T(20.24), T(34.16), T(43.2), T(53.31), T(61.05)]
def frame(cv, t):
    play(cv, t, S); counter(cv, t, T(14.1), T(72.5), ACT, 5); karaoke(cv, t, T); ilmafzo(cv); f = smooth((t-(END-.3))/.3)
    if f > 0: cv.drawColor(col('#000000', f))
if __name__ == '__main__': run(frame, N, HERE, T)
