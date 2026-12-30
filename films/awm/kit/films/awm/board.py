"""Storibord: har asosiy sahnadan bitta kadr (haqiqiy uslubda). python3 board.py out.png"""
from obj import *
def R(cv, x, y, z, rot=0, **k): cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(z, z); cv.translate(-48, 0); rifle(cv, **k); cv.restore()
def C(cv, x, y, z, fx=0, fy=30, **k): cv.save(); cv.translate(x, y); cv.scale(z, z); cv.translate(-fx, -fy); cut(cv, **k); cv.restore()
def hand(cv, P, ang, sh, s=1.6, mid=None, pose='pinch', flip=1, L=(360, 330)):
    a = math.radians(ang); w = V(*P)-rotv(V(152, -14*flip)*s, a); el = ik(sh, w, L[0]*s, L[1]*s, 1); arm(cv, WINTER, w, ang, el, sh, pose, s, flip, .5, 'under'); (mid(cv) if mid else None); arm(cv, WINTER, w, ang, el, sh, pose, s, flip, .5, 'over')
def wall(cv): bg(cv, 1, 0, 0, 1.3, True, .35)
def num(cv, n, c): cv.drawCircle(880, 1120, 78, pt(I)); cv.drawCircle(880, 1120, 66, pt(c)); text(cv, str(n), 880, 1154, 98, '#fff6dd', 900)
def cap(cv, s):
    w = s.split(); L = [s]
    if font(900, 66).measureText(s) > 860: m = min(range(1, len(w)), key=lambda k: max(len(' '.join(w[:k])), len(' '.join(w[k:])))); L = [' '.join(w[:m]), ' '.join(w[m:])]
    for i, l in enumerate(L): text(cv, l, 540, 1425+i*82-(len(L)-1)*41, 66, '#ffffff', 900, out=I, ow=16)
def steps(cv, n):
    for i in range(5):
        x = 284+i*108
        if i: cv.drawLine(x-78, 306, x-30, 306, pt('#38a09a' if i < n else '#46566a', 1, 8))
        cv.drawCircle(x, 306, 34, pt(I)); cv.drawCircle(x, 306, 29, pt('#ff8a2a' if i == n-1 else '#38a09a' if i < n-1 else '#33435a')); text(cv, str(i+1), x, 320, 40, '#ffffff', 900)
def arr(cv, x, y, r, L=130, c='#ffb23e'): arrow(cv, x, y, r, L, 34, c)
def T_(cv, s, num_=None, y=430, size=90, tg=None): tag(cv, s, 540, y, 1.0, 0, 9, tg, num_, size)
def f1(cv): bg(cv, 1, 0, 0, 1.08); R(cv, 540, 840, 1.0, -38); stamp(cv, 'AWP', 440, 470, 200, 1, '#ffb23e', -6); cap(cv, 'AWP дар ҳақиқат вуҷуд дорад?')
def f2(cv): bg(cv, 3, 0, 0, 1.15, True, .1); R(cv, 540, 860, .86); T_(cv, 'ARCTIC WARFARE', y=470, size=74); stamp(cv, 'ҶАНГИ САРМО', 540, 1120, 100, 1, '#bfe6ff', -4); cap(cv, 'Барои яхбандии Шветсия сохтанд')
def f3(cv): bg(cv, 2, 0, 0, 1.3, True, .2); R(cv, 700, 700, 1.9, mag=(400, 0)); hand(cv, (640, 1035), -80, (420, 2200), 1.7, lambda c: R(c, 700, 700+0, 1.9, scope=False, stock=False) if False else (c.save(), c.translate(610, 870), c.scale(1.9, 1.9), c.translate(40, 0), put(c, P_MAG), c.restore())); steps(cv, 1); T_(cv, 'ТИРДОН', 1); arr(cv, 830, 1100, -90); cap(cv, 'Тирдон, яъне қуттии фишанг')
def f4(cv): wall(cv); C(cv, 540, 760, 2.5, 60, 60, mag=4); steps(cv, 1); num(cv, 1, '#339ab0'); arr(cv, 880, 960, -90); tag(cv, 'ФАНАР', 290, 470, 1, 0, 9, (540, 1110), None, 70); cap(cv, 'Дар зераш фанар аст')
def f5(cv): wall(cv); C(cv, 600, 760, 2.2, -130, 40, lift=1, cock=1, mag=4); steps(cv, 2); T_(cv, 'ЗАТВОР', 2); arr(cv, 250, 990, -90); tag(cv, 'ФАНАРИ СӮЗАН', 330, 560, 1, 0, 9, (470, 660), None, 54); cap(cv, 'Дастаро боло мекунӣ: фанар қат мешавад')
def f6(cv): wall(cv); C(cv, 640, 760, 2.0, -110, 20, lift=1, pull=1, cock=1, spent=True, empty=(40, -105, -35), mag=4); steps(cv, 2); hand(cv, (232, 930), -55, (-250, 1900), 1.5); num(cv, 2, '#3a72c8'); arr(cv, 470, 1060, 180); tag(cv, 'ГИЛЗАИ ХОЛӢ', 650, 470, 1, 0, 9, (650, 560), None, 60); cap(cv, 'Ақиб мекашӣ, гилза берун мепарад')
def f7(cv): wall(cv); C(cv, 600, 760, 2.2, -90, 40, lift=1, pull=.55, cock=1, fed=.75, mag=3); steps(cv, 2); arr(cv, 250, 560, 0); T_(cv, 'ФИШАНГИ НАВ', y=430, size=66); cap(cv, 'Пеш мебарӣ, фишанги нав медарояд')
def f8(cv):
    wall(cv); C(cv, 540, 800, 4.0, 20, 0, cock=1, mag=3); steps(cv, 3); T_(cv, 'ШАШ ДАНДОН', 3, size=76); stamp(cv, 'ҚУЛФ!', 780, 1140, 160, 1, '#7fdca4', -6)
    inset(cv, 250, 1100, 150, 1, lambda c: (c.drawCircle(250, 1100, 150, pt('#141922')), c.drawCircle(250, 1100, 118, pt('#c3a24a')), c.drawCircle(250, 1100, 70, pt('#3a72c8')), [c.drawArc(skia.Rect.MakeLTRB(250-94, 1100-94, 250+94, 1100+94), a-17, 34, False, pt(BRASS['light'], 1, 50)) for a in range(30, 390, 60)], arrow(c, 190, 985, 20, 110, 24, '#ffb23e'))); cap(cv, 'Дандонҳо чарх мезананд ва қулф мешаванд')
def f9(cv): wall(cv); C(cv, 660, 740, 3.0, -190, 40, cock=0, pin=.6, sear=1, mag=3); steps(cv, 4); T_(cv, 'СПУСК', 4); arr(cv, 250, 1060, 180); tag(cv, 'СӮЗАН', 800, 560, 1, 0, 9, (835, 610), None, 64); cap(cv, 'Пахш кардӣ, сӯзан озод шуд')
def f10(cv): wall(cv); C(cv, 540, 780, 2.7, 130, 0, pin=1, gas=1, bul=130, mag=3); steps(cv, 4); T_(cv, 'ГАЗ', y=470, size=100); arr(cv, 620, 640, 0, 170); cap(cv, 'Борут месӯзад, газ тирро меронад')
def f11(cv):
    wall(cv); steps(cv, 5); T_(cv, 'МИЛ', 5); R(cv, 540, 690, .84);
    def bore(c):
        c.drawCircle(540, 1000, 240, pt('#2a3240')); c.drawCircle(540, 1000, 180, pt('#0b0f15'))
        for i in range(6):
            P = skia.Path()
            for j in range(30): a = math.radians(60*i+j*3.4); r = 180-j*5.4; (P.moveTo if j == 0 else P.lineTo)(540+r*math.cos(a), 1000+r*math.sin(a))
            c.drawPath(P, pt('#8ea2bd', 1, 18))
        c.drawCircle(540, 1000, 34, pt(COPP['base'])); c.drawCircle(530, 990, 10, pt(COPP['spec']))
    inset(cv, 540, 1010, 240, 1, bore); cap(cv, 'Хатҳои печдор тирро мечархонанд')
def f12(cv):
    wall(cv); steps(cv, 5); R(cv, -150, 760, 2.1, scope=False); cv.save(); cv.translate(720, 830); cv.rotate(-5); g = rect(-90, -26, 90, 190, 8); cv.drawPath(pathof(g), pt(I, 1, 9)); cv.drawPath(pathof(g), pt('#fbf6e6')); [cv.drawLine(-60, y, 60, y, pt('#9db4d8', 1, 5)) for y in range(40, 180, 30)]; cv.restore()
    T_(cv, 'МИЛ ОЗОД АСТ', y=470, size=76); arr(cv, 720, 1150, -90); cap(cv, 'Варақи коғаз аз байнашон мегузарад')
def f13(cv):
    wall(cv); steps(cv, 5); R(cv, -1010, 820, 2.6, scope=False); [smoke(cv, 735, 820+sg*45, 1.0, 6, sg+3, -14, sg*24, 7, 2.2) for sg in (-1, 1)]; [arr(cv, x, y, r, 150) for x, y, r in ((640, 720, -135), (700, 930, 130))]; T_(cv, 'ТОРМОЗ', size=90); stamp(cv, 'ЗАРБА СУСТ', 540, 1150, 100, 1, '#7fdca4', -4); cap(cv, 'Газ ба паҳлӯ мебарояд')
def f14(cv):
    wall(cv); C(cv, 660, 790, 2.6, -110, 10, cock=1, mag=3)
    for x in (480, 570, 660, 750): g = shape(f'M {x} 790 L {x+24} 756 L {x+40} 774 L {x+60} 760 L {x+54} 804 L {x+14} 810 Z', 2); cv.drawPath(pathof(g), pt(I, 1, 8)); cv.drawPath(pathof(g), pt('#d9f2ff'))
    T_(cv, 'ҶӮЯКЧАҲО', y=470, size=80); stamp(cv, '−40°', 830, 1130, 150, 1, '#bfe6ff', -6) if False else stamp(cv, 'ЯХ', 830, 1130, 170, 1, '#bfe6ff', -6); cap(cv, 'Ях ҷой мегирад, қулфак банд намешавад')
def f15(cv):
    bg(cv, 4, 0, 0, 1.1, False, .2)
    for x in (400, 680): cv.drawLine(x-70, 470, x, 720, pt('#2b4f9c', 1, 56)); cv.drawLine(x+70, 470, x, 720, pt('#cf3a2a', 1, 56)); cv.drawCircle(x, 800, 122, pt(I)); cv.drawCircle(x, 800, 110, pt('#d9a23c')); cv.drawCircle(x, 800, 84, pt('#f6d272')); text(cv, '1984' if x < 500 else '1988', x, 822, 64, '#4e2f0c', 900)
    T_(cv, 'МАЛКОЛМ КУПЕР', y=330, size=72); R(cv, 540, 1100, .8); cap(cv, 'Ду карат қаҳрамони Олимпӣ')
def f16(cv):
    bg(cv, 5, 0, 0, 1.08); R(cv, 540, 860, 1.0, -30); cv.save(); cv.translate(560, 520); g = UU([rect(-310, -120, 310, 100, 60), Polygon([(-150, 80), (-40, 80), (-170, 190)])]); cv.drawPath(pathof(g), pt(I, 1, 24)); cv.drawPath(pathof(g), pt('#fff8e6')); text(cv, 'НАВИС!', 0, 32, 124, '#d23a26', 900); cv.restore(); cap(cv, 'Ту AWP-ро дӯст медоштӣ?')
F = [f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12, f13, f14, f15, f16]
def shot(fn):
    s = skia.Surface(W, H); c = s.getCanvas(); fn(c); ilmafzo(c); return post(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], 0)
if __name__ == '__main__':
    sel = [int(a) for a in sys.argv[2:]] or range(1, 17); ims = []
    for i in sel:
        a = cv2.resize(shot(F[i-1]), (540, 960), interpolation=cv2.INTER_AREA); cv2.rectangle(a, (0, 0), (64, 44), (0, 0, 0), -1); cv2.putText(a, str(i), (10, 32), 0, 1, (255, 255, 255), 2); ims.append(a)
    n = 4 if len(ims) > 3 else len(ims)
    while len(ims) % n: ims.append(ims[0]*0)
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(ims[i:i+n]) for i in range(0, len(ims), n)]), [cv2.IMWRITE_JPEG_QUALITY, 90])
