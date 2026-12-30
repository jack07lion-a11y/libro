"""KULGU: kadrlar ro'yxati. Har kadr: sarlavha, his, ichki ovoz (o), gap (g), kamera, soniya, chizish."""
from rasm import *
SHOTS = []; ACT = ['']
def bolim(t): ACT[0] = t
def K(title, note, cam, sec, his_='', o='', g=''):
    def w(fn): SHOTS.append(dict(act=ACT[0], title=title, note=note, camn=cam, sec=sec, his=his_, o=o, g=g, fn=fn)); return fn
    return w
GZ = -26; OQ = (255, 246, 226)
def qora(cv, c=(12, 10, 16)): cv.clear(C(c)); G.shc, G.rimc, G.sun, G.shade, G.rim = (20, 14, 46), (255, 214, 140), nz(V(.75, .45, .3)), .55, .55; glow(cv, (1300, 380), 1000, (90, 66, 80), .6, skia.BlendMode.kPlus)
def KO(fas, yoniq=0, kun=0, blur=0): return lambda cv: kocha(cv, fas, yoniq, kun, blur)
def kaft(a, g=-1, u=0): q = a.arm[g]; return q['W']+q['d']*(9+u)-q['n']*2.5
def tosh(cv, c, r=7): fill(cv, tube([c-V(r*.4, 0, 0), c+V(r*.4, r*.2, 0)], [r, r*.85]), hx('9a968e'), float(G.cam.k(c)[0]), 1.)
def olomon(z, n=7, seed=1, x0=-330, x1=330, yaw=None, bosh=0, **k):
    r = np.random.default_rng(seed); return [Odam(x, z+r.uniform(-18, 18), yaw if yaw is not None else r.choice([-90, 90])+r.uniform(-20, 20), f'xalq{int(r.integers(5))}', r.uniform(.94, 1.05), walk=k.get('walk', 0), ph=r.uniform(0, 1), head=(bosh, 0, 0), eye=.4 if bosh else 1, mood=k.get('mood', 0), mouth=k.get('mouth', 0)) for x in np.linspace(x0, x1, n)+r.uniform(-14, 14, n)]
def ork(fn=None, e='kulgu', az=8, sz=62, dx=0, dy=0, **k):
    """orzudagi malika"""
    def f(): m = Malika(e=e, lib='orzu', **k); yuzga(m, az, -2, sz, 85, dx, dy); return dict(bg=lambda cv: orzu(cv), A=[m], soya=0, fx=lambda cv: zarra(cv, 70), memo=1)
    return f
# ============================================================ 1
bolim('1. KULGUGACHA')
@K('Qora ekran', "Qorong'ida bitta non aylanib tushadi va havoda qotadi. Nomi chiqadi.", "Makro, qimirlamaydi", 4)
def _(): kam((0, 0, 210), (0, 0, 0), 60); return dict(bg=qora, soya=0, A=[B((32, 0, 0), lambda cv: non(cv, V(32, 0, 0), 24, V(-.45, .45, 1)))], txt=[('KULGU', 640, 540, 150, 0, (246, 226, 180)), ("Fariduddin Attor hikoyasi asosida", 640, 612, 42, 1, (214, 196, 170))])
@K('Tong, bozor', "Shahar uyg'onadi. Gado tandir oldida og'ir chelak ko'tarib o'tadi. Olomonda uni ajratish qiyin.", "Umumiy, sekin yaqinlashadi", 5, "yo'q odam")
def _():
    g = Gado(-20, 130, 80, 'charchoq', head=(0, 16, 0), walk=1, ph=.1, bp=16, rh=(6, 68, 118), curl=0, rc=.9); kam((40, 150, 640), (20, 125, 0), 30)
    def chel(cv): fill(cv, U(tube([V(8, 34, 118), V(8, 56, 118)], [11, 14], end=False)), WOOD, 3, 1.); seg(cv, [V(-5, 56, 118), V(8, 70, 118), V(21, 56, 118)], 1.6, INK)
    return dict(fas='tong', bg=lambda cv: bozor(cv), A=[g, B((8, 40, 120), chel), B((-190, 50, 90), lambda cv: tandir(cv, -190, 90), (56, 30)), Odam(-255, 60, 60, 'novvoy', mood=-.2), Odam(150, 60, -90, 'xalq1', walk=1, ph=.3), Odam(235, 150, -80, 'xalq2', walk=1, ph=.7), Odam(300, 40, 85, 'xalq3', walk=1, ph=.1), Odam(-330, 170, 90, 'xalq4', walk=1, ph=.4)], fx=lambda cv: rays(cv, (255, 230, 170), .22, 200, 5))
@K("Hech kim qaramaydi", "Odamlar u tomonga emas, u orqali qaraydi. Biri yelkasi bilan urib ketadi va burilib ham qaramaydi.", "Bel balandligida, odamlar orasidan", 4, "ko'rinmaslik")
def _():
    g = Gado(10, 60, 10, 'charchoq', head=(-10, 18, 0), look=(0, -.7), bp=14, rsh=3); kam((-20, 60, 300), (10, 74, 0), 40)
    return dict(fas='tong', bg=lambda cv: bozor(cv, blur=4), A=[g, Odam(-62, 95, 82, 'xalq0', walk=1, ph=.2), Odam(80, 100, -95, 'xalq3', walk=1, ph=.6), Odam(150, 180, -90, 'xalq1', walk=1, ph=.3), Odam(-150, 190, 90, 'xalq2', walk=1, ph=.8)])
@K('Haqi: bitta non', "Novvoy nonni qaramasdan uzatadi. Ikki qo'l uni qush bolasidek ushlaydi.", "Juda yaqin: qo'llar", 3, 'ehtiyot')
def _():
    g = Gado(0, 0, 0, rh=(-10, 118, 34), lh=(10, 118, 34), rwr=80, lwr=80, rc=.25, lc=.25); kam((40, 158, 120), (0, 118, 32), 60)
    return dict(fas='tong', bg=lambda cv: bozor(cv, blur=9), soya=0, A=[g, B((0, 126, 50), lambda cv: non(cv, V(0, 123, 40), 11.5, V(.05, 1, .5)))])
@K("Yuzini birinchi ko'ramiz", "Nonni hidlaydi, ko'zi yumiladi. Uch kundan beri birinchi non. Yuz shu yerda birinchi marta ochiladi.", "Yaqin, sekin aylanadi", 4, 'rohat', o="Issiq...")
def _():
    g = Gado(0, 0, 0, 'hidlash', head=(0, 10, 4), rh=(-13, 138, 27), lh=(13, 138, 27), rwr=60, lwr=60); yuzga(g, 24, 6, 62, 85, .04, .06); n = g.hc+g.hf*17-g.hu*17
    return dict(fas='tong', bg=lambda cv: bozor(cv, blur=11), soya=0, A=[g, B(n+g.hf*4, lambda cv: non(cv, n, 13, g.hf*.5+UP))], fx=lambda cv: (rays(cv, (255, 226, 160), .2, 300, 4), [stroke(cv, P2(np.array([n+V(x, 6+i*7, 4)+V(math.sin(i*1.3+x)*2.4, 0, 0) for i in range(5)])), 2.4, (255, 250, 236), True, .5) for x in (-6, 1, 8)]))
@K('Och kuchukcha', "Oyog'i oldida undan ham och kuchukcha. Nonga emas, ko'ziga qaraydi.", "Tepadan pastga, gado nigohi", 3, 'iltimos')
def _():
    d = It4(0, 0, 0, .55, hp=-30, bi=9, bo=-2, ear=.1, eas=1, ps=1.35, lu=.02, hu=16, es=1.2); kam((26, 66, 92), (0, 19, 6), 50); return dict(fas='tong', bg=KO('tong', blur=3), A=[d])
@K('"Birga yeymiz"', "O'zi och, lekin nonni ikkiga bo'lmoqchi. Bizga uning kimligini shu yuz aytadi.", "Pastdan, kuchuk balandligidan", 4, 'mehr', g="GADO: Shoshma. Birga yeymiz.")
def _():
    g = Gado(0, 0, 0, 'mehr', sit=2, head=(4, 26, 5), look=(0, -.6), rh=(-12, 54, 46), lh=(12, 54, 46), rwr=80, lwr=80); kam((-64, 44, 215), (-6, 74, 12), 42); d = It4(-46, 74, 150, .6, hp=-34, ear=.3, tail=50)
    return dict(fas='tong', bg=lambda cv: bozor(cv, blur=5), A=[g, d, B((0, 62, 58), lambda cv: non(cv, V(0, 60, 48), 11.5, V(0, .9, .7)))])
@K('Malika: oltin ichida zerikish', "Saroyda hamma narsa bor, voqea yo'q. Kanizak sochini tuzatadi, u esa o'ziga ham qaramaydi.", "Yaqin, oyna tomondan", 4, 'zerikish')
def _():
    m = Malika(20, 0, 8, 'zerikish', sit=1, head=(-12, 6, -7), look=(-.6, -.3)); kz = Malika(-38, -46, 30, 'oddiy', lib='kanizak', toj=0, head=(20, 14, 0), lh=(6, 112, -14)); kam((34, 112, 190), (6, 92, 0), 50); return dict(gr=(1.04, 1, .92), bg=lambda cv: xona(cv, blur=5), A=[m, kz])
@K("Ko'chaga bir qarash", "Tashqaridan bozor shovqini keladi. Yuziga yetti kunda birinchi marta qiziqish keladi.", "Yondan, deraza nuri yuzida", 3, 'qiziqish', g="MALIKA: Bugun ko'chadan o'tamiz.")
def _():
    m = Malika(0, 0, -50, 'qiziqish', head=(0, -4, 0), look=(.3, .2)); yuzga(m, 52, 0, 62, 85, .14, .02); return dict(gr=(1.06, 1.02, .9), bg=lambda cv: xona(cv, blur=8), soya=0, A=[m], fx=lambda cv: rays(cv, (255, 240, 190), .3, -100, 5))
@K("Yo'l bo'shaydi", "Karnay. Taxtiravon kelyapti. Hamma devorga taqalib, yerga qaraydi.", "Umumiy, ko'cha bo'ylab", 4, "qo'rquv")
def _():
    kam((-300, 150, 520), (30, 118, 40), 30); return dict(fas='tong', bg=lambda cv: bozor(cv), A=olomon(20, 6, 3, -330, -60, 0, 34, mood=-.3)+olomon(20, 3, 5, 270, 390, 0, 34)+[B((110, 100, 130), lambda cv: mahofa(cv, 110, 130, 0), (150, 40)), Odam(-62, 128, -90, 'posbon', walk=1, ph=.2, rh=(-84, 100, 160)), Odam(276, 130, -90, 'posbon', walk=1, ph=.6)])
@K("Faqat u ko'rmay qoldi", "Boshlar egilgan. Bittasi tik: nonni endi og'ziga olib borgan.", "Tepadan, burchak ostida", 3, 'xavf')
def _():
    g = Gado(0, 40, 0, 'hidlash', rh=(-11, 142, 66), lh=(11, 142, 66), rwr=60, lwr=60); kam((120, 420, 330), (0, 90, 30), 38); A = [Odam(x, 30+(i % 2)*14, 0, f'xalq{i % 5}', head=(46, 0, 0), eye=.2, lean=30) for i, x in enumerate((-250, -185, -120, -62, 64, 122, 186, 250))]; n = V(0, 152, 72)
    return dict(fas='tong', bg=KO('tong'), A=A+[g, B((0, 150, 80), lambda cv: non(cv, n, 13, V(0, 1, .5)))])
# ============================================================ 2
bolim('2. KULGU')
@K("Parda ochildi", "Shamol pardani suradi. Uning ko'zi bilan, juda qisqa: atigi bir yarim soniya.", "POV, qisqa", 1.5, 'mo\'jiza')
def _():
    m = Malika(0, 118, 0, 'qiziqish', y=52, sit=1, sc=.9, look=(-.2, -.2)); kam((-40, 146, 400), (0, 156, 120), 78); return dict(fas='oltin', bg=KO('oltin', blur=7), soya=0, A=[B((0, 150, 120), lambda cv: mahofa(cv, 0, 120, 1, lambda: m.draw(cv)))], fx=lambda cv: zarra(cv, 60))
@K("U qotib qoldi", "Butun ko'cha tovushi o'chadi. Kamera uning yuziga yetib keladi: ko'zi kattalashadi, nafasi to'xtaydi.", "Yaqin, tez yaqinlashib to'xtaydi", 3, 'hayrat', o="...")
def _():
    g = Gado(0, 0, 0, 'hayrat'); yuzga(g, -8, 0, 52, 85, 0, .02); return dict(fas='oltin', bg=KO('oltin', blur=12), soya=0, A=[g], fx=lambda cv: zarra(cv, 46, 9))
@K('Non tushdi', "Barmoqlar o'z-o'zidan ochiladi. Non juda sekin tushadi, yerga tovushsiz tegadi. Kuchukcha ham qarab qoldi.", "Yerdan, sekinlashtirilgan", 3, "o'zini unutish")
def _():
    g = Gado(0, 0, 20, 'hayrat', ru=-46, rs=18, rf=16, rc=.05, rsp=.8); d = It4(58, 24, -70, .55, hp=-24, ear=.7); kam((-46, 13, 128), (8, 48, 6), 32); n = V(-6, 40, 46)
    return dict(fas='oltin', bg=KO('oltin', blur=3), A=[g, d, B((-6, 40, 50), lambda cv: non(cv, n, 13, V(-.6, .5, .8)))], fx=lambda cv: zarra(cv, 40, 4))
@K("U kuldi", "Malika unga qarab kuladi. Oltin nur, sekin, jimlik. Filmdagi eng chiroyli kadr shu bo'ladi va yolg'oni ham shunda.", "POV, qisqa, yuzgacha yaqinlashadi", 2, 'baxt')
def _():
    m = Malika(0, 0, 0, 'kulgu', look=(-.1, -.15), head=(-4, 4, 5)); yuzga(m, 8, -4, 58, 100, 0, .10); return dict(fas='oltin', bg=lambda cv: (orzu(cv, 9)), soya=0, A=[m], fx=lambda cv: (zarra(cv, 90, 2), rays(cv, (255, 246, 200), .3, 0, 6)), memo=1)
@K("Ko'zidagi aks", "Endi yana u. Qorachig'ida kulib turgan malika. Bu tasvir yetti yil o'chmaydi.", "Makro: faqat ko'zlar", 3, 'muhrlanish')
def _():
    g = Gado(0, 0, 0, 'oshiq', ref=aks, u=dict(ps=1.7, lu=.05, wet=.5), look=(0, 0)); p = g.hc+g.hf*9-g.hu*(-1.6)+g.L*4.2; yuzga(g, 6, 0, 15, 100, p=p); return dict(fas='oltin', bg=KO('oltin', blur=14), soya=0, A=[g])
@K("Yuzi erib ketdi", "Umrida birinchi marta kimdir unga qarab kuldi. Nima qilishni bilmaydi: jilmayadi, ko'zi yoshlanadi, qulog'igacha qizaradi.", "Juda yaqin, qimirlamaydi", 4, 'birinchi sevgi', o="Menga... qaradi.")
def _():
    g = Gado(0, 0, 0, 'oshiq', head=(0, -2, 7)); yuzga(g, 14, -3, 46, 100, .05, .02); return dict(fas='oltin', bg=KO('oltin', blur=14), soya=0, A=[g], fx=lambda cv: zarra(cv, 40, 7))
@K("Mahofa ketdi", "Tovush birdan qaytadi: arava, oyoq, baqiriq. Uning qo'li hali ham non ushlagandek turibdi.", "Yelka ortidan", 4, "bo'shliq")
def _():
    g = Gado(-50, 230, 190, rh=(-34, 128, 200), lh=(-64, 124, 200), rc=.3, lc=.3, head=(-14, 0, 0)); kam((-104, 166, 400), (60, 128, 0), 38); return dict(fas='tong', bg=KO('tong', blur=2), A=[g, B((190, 100, 60), lambda cv: mahofa(cv, 190, 60, 0), (150, 40)), Odam(20, 58, 90, 'posbon', walk=1, ph=.3), Odam(360, 58, 90, 'posbon', walk=1, ph=.7), Odam(-170, 120, 70, 'xalq1', walk=1, ph=.2)])
@K('"Menga kuldi"', "Olomon yana uni urib o'tyapti, lekin endi u sezmaydi. O'ziga o'zi shivirlaydi.", "Yondan, olomon xira oqadi", 4, 'ishonch', g="GADO: Menga kuldi.", o="Qaradi. Demak ko'rdi. Ko'rdi, demak...")
def _():
    g = Gado(0, 0, 0, 'xayol', u=dict(o=.16), look=(.3, .25), head=(0, -6, 3)); yuzga(g, 48, 0, 60, 70, .16, 0); return dict(fas='tong', bg=lambda cv: (bozor(cv, blur=10)), soya=0, A=[g], fx=lambda cv: rays(cv, (255, 230, 170), .25, 200, 4))
# ============================================================ 3
bolim('3. BIRINCHI YIL: QUVONCH')
@K("Devor tagiga keldi", "Kuchukcha ortida. Bahor, gulbarglar. U devorga xuddi uyiga kelgandek qaraydi.", "Umumiy, odam kichkina, devor ulkan", 4, 'umid')
def _():
    g = Gado(-70, 60, 150, walk=1, ph=.15, head=(0, -14, 0)); kam((0, 90, 780), (0, 215, 0), 30); return dict(fas='bahor', bg=KO('bahor'), A=[g, It4(-140, 80, 110, .55, walk=1, tail=50)], fx=lambda cv: havo(cv, 'bahor'))
@K("Chiroq yondi", "Kechqurun tepadagi derazada chiroq yonadi. U o'rnidan sakrab turadi.", "Juda pastdan, uning ortidan", 4, 'hayajon', o="Shu yerda ekan...")
def _():
    g = Gado(-20, 20, 165, head=(0, -34, 0), yil=.5, rh=(10, 118, -8), rc=.1); kam((-84, 26, 168), (52, 250, -62), 26); return dict(fas='tun', bg=KO('tun', 1), A=[g, It4(-62, 6, 150, .55, hp=-26)], fx=lambda cv: yorug(cv, (95, 330, WZ), 160, a=.9))
@K("Yuziga nur tushdi", "Deraza nuri yuzini yoritadi. Bola kabi quvonadi.", "Yaqin, tepadan, u bizga qaraydi", 3, 'quvonch', o="U meni kutyapti. Aniq kutyapti.")
def _():
    g = Gado(0, 0, 0, 'quvonch', yil=.5, head=(4, -30, 0), look=(0, .3)); yuzga(g, 10, 14, 56, 70, -.05, 0); return dict(fas='tun', bg=KO('tun', blur=9), soya=0, A=[g], fx=lambda cv: (glow(cv, (1300, 100), 1100, (255, 196, 96), .75), zarra(cv, 24, 8)))
@K("XAYOL: qaradi, demak...", "Yotib ko'kka qaraydi. Yuzining yonida o'sha kulgu paydo bo'ladi. Fikr bir zinadan ikkinchisiga sakraydi.", "Tepadan, sekin pastga tushadi. Ikki tasvir ustma-ust", 6, 'xayolparast', o="Menga qaradi, demak ko'rdi. Ko'rdi-yu kuldi, demak yoqdim. Yoqdim, demak... sevar ekan!")
def _():
    g = Gado(0, 0, 0, 'xayol', yil=.7, head=(16, -10, 6), look=(.7, .5)); yuzga(g, -14, -4, 60, 85, -.22, 0); return dict(fas='tun', bg=KO('tun', blur=9), soya=0, A=[g], fx=lambda cv: glow(cv, (1500, 420), 900, (255, 200, 130), .5), orzu=(ork(dx=.22, head=(-14, 0, 5), look=(-.4, 0)), .76, .46, .32, .62, .95))
@K("XAYOL: bulutlar ustida", "U toza, soqoli olingan, zar to'n kiygan. Malika bilan shahar ustida uchib yuribdi.", "Birga uchadi, yengil tebranadi", 5, 'baxt', o="Qo'limdan ushlaydi. Hech kim meni turtmaydi.")
def _():
    g = Gado(-27, 0, 34, 'quvonch', kiyim='kuyov', kir=0, tarak=1, head=(14, 0, 4), lh=(2, 104, 30), lc=.5, pp=16, bp=12, ff=-26, gf=-34, fu=18, gu=26, fp=50, gp=50, wx=-10); m = Malika(30, 0, -28, 'kulgu', lib='orzu', head=(-16, 0, -4), rh=(2, 104, 32), wx=14); kam((0, 98, 320), (0, 122, 0), 36)
    return dict(bg=orzu, soya=0, A=[g, m], old=lambda cv: [cv.drawPath(U(*[circ((x+i*92, 1010-abs(math.cos(i))*50), 100) for i in range(-2, 3)]), paint((255, 244, 222), .95, blur=6)) for x in (420, 960, 1500)], fx=lambda cv: zarra(cv, 80), memo=1, roll=-4)
@K("Non bo'lishish", "Xayolida ham boylik so'ramaydi: u bilan bitta nonni bo'lishadi, xolos.", "O'rta, iliq", 4, 'iliqlik', o="Nonimni yarmini beraman. Kattasini.")
def _():
    g = Gado(-30, 0, 52, 'mehr', kiyim='kuyov', kir=0, tarak=1, sit=1, rh=(-14, 62, 34), lh=(-2, 66, 30)); m = Malika(38, 0, -46, 'mehr', lib='orzu', sit=1, rh=(14, 62, 32), head=(0, 10, 4)); kam((0, 76, 250), (0, 62, 0), 42); return dict(bg=orzu, soya=0, A=[g, m, B((4, 70, 44), lambda cv: non(cv, V(3, 70, 36), 12, V(0, .5, 1)))], fx=lambda cv: zarra(cv, 60, 6), memo=1)
@K("Uyg'onish: kuchukcha", "Yuzidagi mehr aslida kuchukchaning tili ekan. U kuladi. Haqiqatda ham sevilyapti, faqat buni tushunmaydi.", "Yaqin, keskin kesim", 4, 'kulgu', g="GADO: Ertaga chiqadi. Mana ko'rasan.")
def _():
    g = Gado(0, GZ, 0, 'qahqaha', yil=.8, sit=1, head=(14, -6, -10)); d = It4(47, GZ+16, -94, .62, y=22, a1u=26, a2u=26, a1f=10, a2f=10, ch=72, ph=46, hu=14, hp=-16, ton=1, mo=.4, ear=.5, tail=70, sm=.6); yuzga(g, 0, 2, 92, 60, -.10, .16); return dict(fas='bahor', bg=KO('bahor', 0, 0, 5), A=[g, d], fx=lambda cv: havo(cv, 'bahor', 4, 16))
@K('Birinchi chiziq', "Tosh bilan devorga birinchi kunni tirnaydi. Mag'rur, xuddi ism yozgandek.", "Juda yaqin: qo'l va devor", 3, 'sabr', o="Bir kun.")
def _():
    g = Gado(-100, 0, 196, yil=.8, rh=(-120, 40, -54), rc=.75, rth=.9, sit=2, gr=13); kam((-176, 66, 40), (-122, 40, -56), 40); return dict(fas='bahor', bg=KO('bahor', 0, 1), A=[g, B((-112, 36, 60), lambda cv: tosh(cv, kaft(g, -1, 3), 3.4))])
# ============================================================ 4
bolim("4. IKKINCHI YIL: ISHONCH")
@K("Chiroq yondi: \"ko'rdi\"", "Kechqurun. Chiroq yonsa, u bosh irg'ab salom beradi.", "Yaqin, yonidan", 4, "o'z dalili", o="Chirog'ini yoqdi. Demak, meni ko'rdi.")
def _():
    g = Gado(0, GZ, 0, 'umid', yil=2, sit=1, head=(24, -26, 0), look=(.4, .5), u=dict(c=.8, br=.7)); yuzga(g, -10, 2, 74, 60, -.16, .04); return dict(fas='tun', bg=KO('tun', 1, 300, 3), A=[g], fx=lambda cv: glow(cv, (1500, 60), 1100, (255, 196, 96), .75))
@K("Chiroq o'chdi: \"uyaldi\"", "Chiroq o'chsa ham dalil topadi. Ayyor jilmayadi. Biz kulamiz va ichimiz achiydi.", "Xuddi shu kadr, faqat qorong'i", 4, "o'zini aldash", o="O'chirdi... Uyaldi. Sevgan qiz uyaladi-da.")
def _():
    g = Gado(0, GZ, 0, 'ayyor', yil=2, sit=1, head=(14, 4, -7), look=(.5, .3)); yuzga(g, -4, 2, 74, 60, -.16, .04); return dict(fas='tun', bg=KO('tun', 0, 300, 3), A=[g], fx=lambda cv: glow(cv, (1700, 0), 800, (150, 180, 255), .4))
@K("Chiroqni kim yoqadi?", "Ichkari. Chiroqni kanizak puflab o'chiradi. Malika bu xonada umuman yo'q. Buni faqat biz bilamiz.", "O'rta, xona ichi, sokin", 4, 'sovuq haqiqat')
def _():
    m = Malika(-20, 20, 60, 'charchoq', lib='kanizak', toj=0, u=dict(o=.2, w=.5), head=(10, 10, 0), lh=(34, 128, 40)); kam((60, 140, 330), (34, 120, 0), 38); return dict(gr=(1, 1, 1), bg=lambda cv: xona(cv, 'night'), A=[m, B((44, 130, 50), lambda cv: fonar(cv, V(44, 132, 48)))])
@K("Kuchukka maslahat", "Kuchukka to'y rejasini tushuntiradi, qo'llari bilan chizib ko'rsatadi. Kuchuk esnaydi.", "O'rta, ikkalasi yonma-yon", 5, 'maqtanish', g="GADO: To'yda sen eng oldinda o'tirasan. So'z!")
def _():
    g = Gado(-26, GZ, 24, 'quvonch', yil=2, sit=1, rh=(-66, 92, 14), lh=(26, 100, 16), rc=.05, lc=.05, rsp=.7, lsp=.7, head=(20, 6, 6)); d = It4(56, GZ+16, -40, .72, yil=1, mo=.9, lu=.8, ear=.1, hp=-18, a1f=0); kam((20, 66, 300), (6, 62, -20), 46); return dict(fas='yoz', bg=KO('yoz', 0, 420), A=[g, d])
@K("XAYOL: to'y", "Karnaylar, gullar. U kuyov. Malika yonida, kuchuk eng oldinda.", "Umumiy, tantanali, simmetrik", 5, 'eng baland baxt', o="Hamma bosh egadi. Endi menga qaraydi hamma.")
def _():
    g = Gado(-24, 10, 6, 'quvonch', kiyim='kuyov', kir=0, tarak=1, lh=(-2, 100, 26)); m = Malika(28, 10, -6, 'kulgu', lib='orzu', rh=(6, 100, 26)); d = It4(0, 92, 0, .7, sm=.7, ear=.6, tail=60, mo=.3, ton=.5); A = [Odam(s*x, z, -s*58, f'xalq{i % 5}', lean=22, head=(22, 0, 0), eye=.5, mood=.5) for i, (x, z) in enumerate(((105, 30), (160, 60), (220, 95), (290, 135))) for s in (-1, 1)]; kam((0, 128, 520), (0, 100, 0), 36)
    return dict(bg=lambda cv: (orzu(cv), yer(cv, hx('f0c890'), -200)), A=[g, m, d]+A, fx=lambda cv: (havo(cv, 'bahor', 3, 60), zarra(cv, 60)), memo=1)
@K("Haqiqat: xuddi shu holat", "Keskin kesim: aynan shu joylashuv, aynan shu qo'l. Yonida hech kim yo'q.", "Umumiy, xuddi o'sha simmetriya", 4, "yolg'izlik")
def _():
    g = Gado(-24, 10, 6, 'xayol', yil=2.3, lh=(-2, 100, 26), rc=.4, u=dict(lu=.9)); d = It4(0, 92, 0, .7, yil=1, lu=.5, ear=0); kam((0, 128, 520), (0, 100, 0), 36); return dict(fas='yoz', bg=KO('yoz', 0, 600), A=[g, d, Odam(250, 60, 90, 'xalq2', walk=1, ph=.3)])
# ============================================================ 5
bolim('5. UCHINCHI YIL: RASHK')
@K("Sovchilar", "Kuz. Etiklar, zar etaklar, sovg'alar. Orasidan pastda uning yuzi.", "Yerdan, etaklar orasidan", 4, 'xavotir')
def _():
    g = Gado(0, GZ, 0, 'ikkilanish', yil=3, sit=1, look=(.3, .5)); kam((16, 26, 250), (2, 50, -26), 45); A = [Odam(x, z, 90, l, walk=1, ph=p) for x, z, l, p in ((-58, 84, 'elchi', .2), (56, 100, 'shoh', .5), (92, 40, 'elchi', .8))]; return dict(fas='kuz', bg=KO('kuz', 0, 1000, 2), A=[g]+A, fx=lambda cv: havo(cv, 'kuz'))
@K("Rashk", "Yuzi birinchi marta qorayadi. Jag'i qisilgan, ko'zi mehmonning zar yoqasida.", "Yaqin, pastroqdan, sekin yaqinlashadi", 4, 'rashk', o="Baland. Chiroyli. Qo'llari oppoq.")
def _():
    g = Gado(0, GZ, 0, 'rashk', yil=3, sit=1, look=(.7, .3), head=(-6, 4, 0)); yuzga(g, -16, -8, 52, 85, -.10, .02); return dict(fas='kuz', bg=KO('kuz', 0, 1000, 9), soya=0, A=[g], fx=lambda cv: havo(cv, 'kuz', 5, 8))
@K("XAYOL buziladi", "O'sha oltin osmon, faqat endi qizil. Malika begonaga kulyapti. O'sha kulgu, o'sha burilish.", "O'rta, qiyshiq kadr", 4, "og'riq", o="Yo'q. Bu kulgu meniki!")
def _():
    m = Malika(-20, 0, 50, 'kulgu', head=(12, 0, 5), lh=(12, 112, 20)); e = Odam(48, 0, -48, 'elchi', mood=.9, rh=(18, 112, 22)); kam((0, 134, 270), (12, 134, 0), 42); return dict(bg=lambda cv: orzu(cv, 0, 1), soya=0, A=[m, e], gr=(1, .82, .78), roll=9)
@K("O'z qo'llari", "Qo'lini ochib qaraydi: yoriq, qora, tirnog'i singan. Birinchi marta uyaladi.", "Uning ko'zi bilan, qisqa, darrov yuzga qaytadi", 2, 'uyat')
def _():
    g = Gado(0, 0, 0, yil=3, rh=(-14, 104, 44), lh=(14, 104, 44), rwr=95, lwr=95, rc=.2, lc=.2, rsp=.5, lsp=.5); kam((0, 160, 14), (0, 100, 48), 34); return dict(fas='kuz', bg=KO('kuz', blur=4), soya=0, A=[B((0, 100, 40), lambda cv: [Man.dfore(g, cv, q) for q in (-1, 1)])])
@K("Ko'lmakdagi yuz", "Yomg'ir suvida o'zini ko'radi. Suvga musht tushiradi, suv tinchiydi, yuz yana o'sha yuz.", "Tepadan, aks", 4, "o'zidan jirkanish", o="Shu yuzga kim kuladi?")
def _():
    g = Gado(0, 0, 0, 'jirkanish', yil=3, head=(0, -4, 0), look=(0, -.2)); yuzga(g, 0, 0, 62, 70)
    def suv(cv): cv.save(); cv.clipPath(circ((960, 560), 800, 455), skia.ClipOp.kDifference, True); cv.drawPaint(paint(hx('b98452'))); dabs(cv, poly([(0, 0), (1920, 0), (1920, 1080), (0, 1080)]), hx('b98452'), 120, 4, 90, .2); cv.restore(); cv.drawPath(circ((960, 560), 800, 455), paint(hx('6f8a96'), .34)); cv.drawPath(rough(circ((960, 560), 800, 455), 3, 8), paint(INK, .8, w=6)); [cv.drawPath(circ((960, 600), r, r*.56), paint((230, 240, 244), .5, w=5)) for r in (180, 330, 500, 690)]
    return dict(fas='kuz', bg=lambda cv: (osmon(cv, FAS['kuz']), clouds(cv, [((-300, 700, -1800), 200)], (255, 230, 200), 0)), soya=0, A=[g], old=suv, fx=lambda cv: havo(cv, 'kuz', 8, 9))
@K("Sovchilar bo'sh qaytdi", "Sovg'alar qaytib ketyapti. U ham yig'laydi, ham kuladi. Yana umid, yana yolg'on.", "Juda yaqin, titroq", 5, "yig'i aralash kulgu", g="GADO: Meni kutyapti!", o="Rad qildi. Men uchun rad qildi.")
def _():
    g = Gado(0, GZ, 0, 'yigkulgi', yil=3, sit=1, head=(6, -12, 6), look=(.2, .3)); yuzga(g, 10, 0, 46, 100, 0, .02); return dict(fas='kuz', bg=KO('kuz', 0, 1000, 10), soya=0, A=[g], fx=lambda cv: (glow(cv, (300, 100), 900, (255, 200, 120), .4), havo(cv, 'kuz', 11, 8)))
# ============================================================ 6
bolim("6. TO'RTINCHI YIL: SHARMANDALIK")
@K("Kulayotgan soyalar", "Qish. Bolalarni ko'rmaymiz, faqat devordagi soyalari kuladi va qor otadi.", "O'rta, devorda katta soyalar", 4, 'tahqir', g="BOLALAR: Malikaning kuyovi! Malikaning kuyovi!")
def _():
    g = Gado(10, GZ, 0, 'soxta', yil=4, sit=1, qor=.6, lh=(24, 104, 4), head=(-14, 6, 0)); kam((0, 90, 420), (0, 112, -30), 42)
    def bg(cv):
        kocha(cv, 'qish', 0, 1400); c = G.cam
        for x, s, l in ((-170, 1.45, 1), (-92, 1.2, 0), (150, 1.55, 1), (232, 1.3, 0)):
            a = Odam(0, 0, 60 if x < 0 else -60, sc=1, mouth=1, **{('lh' if (x < 0) == bool(l) else 'rh'): (24 if x < 0 else -24, 186, 10)}); G.cam = Cam((0, 90, 420), (0, 112, 0), 30); G.cam.f = c.f; G.sil = []; dm = skia.Surface(4, 4).getCanvas(); a.draw(dm); sil, G.sil = G.sil, None; G.cam = c; o = P2(V(x, 4, WZ))[0]; q0 = np.array([960., 540+c.f*(90/420)*0]); cv.save(); b = P2(V(0, 0, 0))[0]; cv.translate(*map(float, o)); cv.scale(s*.6, s*.6); cv.translate(-960, -float(b[1])); cv.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(4, 4), BlendMode=MUL, Alphaf=.5)); [cv.drawPath(p, paint((66, 66, 120))) for p in sil]; cv.restore(); cv.restore()
    return dict(fas='qish', bg=bg, A=[g], fx=lambda cv: ([cv.drawPath(circ(c, r), paint((255, 255, 255), .95, blur=2)) for c, r in (((700, 420), 26), ((1240, 330), 34), ((880, 250), 18))], havo(cv, 'qish', 2, 120)))
@K("Birga kulmoqchi bo'ldi", "Ularga qo'shilib kulmoqchi bo'ladi. Labi kuladi, ko'zi kulmaydi. Atrofda kulgi to'lib yotibdi, lekin birortasi o'sha emas.", "Juda yaqin, uzoq ushlanadi", 5, "soxta jilmayish", o="Kulgi ko'p... O'sha emas.")
def _():
    g = Gado(0, GZ, 0, 'soxta', yil=4, sit=1, qor=.7, head=(-4, 4, 4), look=(-.3, .1)); yuzga(g, 12, 0, 48, 100, .04, .02); return dict(fas='qish', bg=KO('qish', 0, 1400, 10), soya=0, A=[g], fx=lambda cv: havo(cv, 'qish', 5, 70))
@K("Bo'ron", "Kecha. Ulkan devor, ostida bir hovuch odam. Tepada chiroq iliq yonadi.", "Juda umumiy, tepadan", 4, 'tashlab ketilganlik')
def _():
    g = Gado(0, GZ, 0, 'muz', yil=4, sit=1, qor=1, bp=34, head=(0, 34, 0)); kam((-330, 420, 640), (30, 180, -40), 30); return dict(fas='qishtun', bg=KO('qishtun', 1, 1400), A=[g], fx=lambda cv: (yorug(cv, (95, 330, WZ), 130, a=.9), havo(cv, 'qish', 7, 420)))
@K("Titramay qoldi", "Kiprigida muz. Titrashdan to'xtadi, bu yomon belgi. Ko'zi yumilyapti.", "Makro, yonboshlagan yuz", 4, "o'lim yaqin", o="Iliq bo'lib ketdi...")
def _():
    g = Gado(0, GZ, 0, 'muz', yil=4, sit=1, qor=1, head=(0, 10, 0)); yuzga(g, 16, 4, 38, 100, 0, .02); return dict(fas='qishtun', bg=KO('qishtun', 0, 0, 12), soya=0, A=[g], roll=16, fx=lambda cv: (havo(cv, 'qish', 9, 90), glow(cv, (1500, 200), 900, (255, 200, 130), .22)))
@K("XAYOL: u chiqdi", "Malika qor ustida yalangoyoq keladi va ustiga to'nini yopadi. Issiq nur.", "O'rta, qor oltinga aylanadi", 4, 'najot', o="Kelding-ku. Bilardim.")
def _():
    g = Gado(-26, GZ+10, 30, 'xayol', yil=4, sit=1, qor=.5, head=(20, -22, 0), look=(.4, .3)); m = Malika(44, GZ+16, -62, 'mehr', lib='orzu', lean=30, head=(-6, 28, 0), lh=(-2, 74, -8), rh=(4, 88, 14)); kam((20, 96, 300), (10, 94, -20), 38); return dict(fas='qishtun', bg=KO('qishtun', 0, 1400, 3), A=[g, m], fx=lambda cv: (glow(cv, (1100, 440), 900, (255, 206, 130), .85), zarra(cv, 60, 3), havo(cv, 'qish', 4, 80)))
@K("Aslida: itlar", "Uni itlar isitdi. Birin-ketin kelib tizzasiga, yoniga yotishdi.", "O'rta, jimlik, tong oqaradi", 4, 'sezilmagan mehr')
def _():
    g = Gado(0, GZ, 0, 'bosh', yil=4, sit=1, qor=.9, head=(-8, 16, 6), u=dict(lu=1)); D_ = [It4(36, GZ+34, -100, .95, 1, 2, lu=1, hp=20), It4(-44, GZ+30, 80, 1., 1, 5, lu=1, hp=16), It4(-22, GZ+30, 80, .75, 1, 2, y=27, lu=1, hp=18)]; kam((30, 88, 260), (0, 50, -8), 42); return dict(fas='qish', bg=KO('qish', 0, 1400, 2), A=[g]+D_, fx=lambda cv: havo(cv, 'qish', 6, 60))
@K("Birinchi qaragani: deraza", "Ko'zini ochadi. It yuzini yalayapti. U esa it orqali derazaga qaraydi.", "Yaqin, ikki yuz", 4, "ko'rlik", o="Chirog'i yonib turibdi. Uxlamabdi.")
def _():
    g = Gado(0, GZ, 0, 'umid', yil=4, sit=1, qor=.6, head=(20, -20, 0), look=(.5, .5), u=dict(c=.4)); d = It4(-46, GZ+20, 104, .72, y=12, yil=2, a1u=16, a2u=16, ch=78, ph=52, hp=-6, ton=1, mo=.3, lu=.3, bi=5, tail=30, b1u=4, b2u=4); yuzga(g, -6, 2, 78, 70, .04, -.04); return dict(fas='qish', bg=KO('qish', 0, 1400, 7), A=[g, d], fx=lambda cv: (glow(cv, (1700, 60), 900, (255, 206, 130), .5), havo(cv, 'qish', 8, 40)))
# ============================================================ 7
bolim("7. BESHINCHI YIL: G'AZAB")
@K("Tosh", "Yomg'ir. Qo'lida tosh, derazaga mo'ljallaydi. Besh yillik sukut yorildi.", "Juda pastdan, qiyshiq", 3, "g'azab")
def _():
    g = Gado(-6, 30, 150, 'gazab', yil=5, head=(-116, -8, 0), rh=(44, 206, 34), lh=(-52, 118, -20), rc=.8, lc=.7, gr=6, bt=-24, fs=20, gs=18); kam((-70, 16, 170), (34, 178, -10), 28); return dict(fas='yomgir', bg=KO('yomgir', 0, 1780), A=[g, B((44, 210, 40), lambda cv: tosh(cv, kaft(g, -1), 8))], roll=-9, fx=lambda cv: havo(cv, 'yomgir'))
@K('"Bitta qara!"', "Baqiradi. Yomg'ir va yosh aralashib ketgan. Tomirlari bo'rtgan.", "Juda yaqin, kamera titraydi", 4, "g'azab va iltijo birga", g="GADO: Bitta qara! Bittagina!")
def _():
    g = Gado(0, 0, 0, 'gazab', yil=5, head=(0, -16, -5), look=(0, .3)); yuzga(g, 8, -8, 48, 70, 0, .02); return dict(fas='yomgir', bg=KO('yomgir', 0, 0, 9), soya=0, A=[g], roll=5, fx=lambda cv: (glow(cv, (300, 0), 900, (200, 220, 255), .4), havo(cv, 'yomgir', 3)))
@K("Chiroq yonmadi", "Hech kim eshitmadi. G'azab bir zumda iltijoga aylanadi.", "O'sha kadr, kesmasdan: yuz o'zgaradi", 4, 'iltijo', o="Hech bo'lmasa bir marta...")
def _():
    g = Gado(0, 0, 0, 'iltijo', yil=5, head=(0, -14, 5), look=(0, .4)); yuzga(g, 8, -4, 48, 70, 0, .02); return dict(fas='yomgir', bg=KO('yomgir', 0, 0, 9), soya=0, A=[g], fx=lambda cv: havo(cv, 'yomgir', 4))
@K("Tosh tushdi", "Tiz cho'kadi. Tosh yonida yotibdi. It yomg'irda ham ketmagan.", "Tepadan, kichik, yolg'iz", 4, 'sinish')
def _():
    g = Gado(0, 30, 20, 'yigi', yil=5, sit=2, bp=48, head=(0, 40, 0), ru=-52, lu_=-52, rf=20, lf=20); kam((90, 330, 300), (4, 30, 20), 42); return dict(fas='yomgir', bg=KO('yomgir', 0, 1780), A=[g, It4(66, 34, -90, .8, yil=3, hp=14, ear=0, tail=-20), B((-40, 6, 62), lambda cv: tosh(cv, V(-40, 6, 62), 8), (10, 6))], fx=lambda cv: havo(cv, 'yomgir', 6))
@K("Shahar darvozasi", "U ketyapti. Oldida ochiq yo'l, tong. Uni hech kim ushlab turmagan ekan.", "Orqadan, umumiy, darvoza ramka bo'ladi", 5, 'ozodlik imkoni', o="Ketaman. Bo'ldi. Ketaman.")
def _():
    g = Gado(0, 60, 180, yil=5, walk=1, ph=.12); kam((0, 110, 520), (0, 150, 0), 32)
    def bg(cv):
        osmon(cv, FAS['tong']); glow(cv, (960, 560), 800, (255, 236, 180), .8); yer(cv, hx('d8a86c'), -3000, 1500); q = [V(-70, .5, 40), V(70, .5, 40), V(150, .5, -900), V(60, .5, -2900), V(20, .5, -2900), V(40, .5, -900)]; flat(cv, q, hx('f0cf98'), .8); [sarv(cv, x, z, 230, hx('6a8a62')) for x, z in ((-420, -1200), (460, -1500), (-700, -1900), (720, -1000))]
        Z = 0; g_ = D(face([V(-1500, -5, Z), V(-1500, 700, Z), V(1500, 700, Z), V(1500, -5, Z)]), face(arch(0, -10, 250, 330, Z))); G.shc, G.rimc, G.shade, G.rim = (60, 40, 80), (255, 230, 170), .3, .5; fill(cv, g_, hx('6e4a48'), 2.4, 1.1); dabs(cv, g_, hx('6e4a48'), 90, 4, 90, .2); A = arch(0, 0, 262, 338, Z+1); seg(cv, A, 16, INK, st=True); seg(cv, A, 13, dk(TEAL, .6), st=True); seg(cv, A, 4, BRASS, st=True)
    return dict(bg=bg, A=[g, It4(46, 84, 180, .85, yil=3, walk=1, tail=30)], gr=(1.02, .98, .92))
@K("Ortidan kulgu eshitildi", "Bir qadam qolganda ortidan o'sha kulguga o'xshash ovoz keladi. To'xtaydi. Boshi burilyapti, u esa burilgisi kelmayapti.", "Yaqin, yuzi yarim qorong'i", 5, "umid qaytishidan qo'rquv", o="Yo'q. Qayrilma. Qayrilma...")
def _():
    g = Gado(0, 0, 0, 'ikkilanish', yil=5, head=(26, 0, 4), look=(.8, 0)); yuzga(g, -20, 0, 50, 85, -.12, .02); return dict(bg=lambda cv: (osmon(cv, FAS['tong']), glow(cv, (300, 500), 900, (255, 236, 180), .9)), gr=(.98, .92, .88), soya=0, A=[g], old=lambda cv: cv.drawRect(skia.Rect(0, 0, 1920, 1080), shp(grad((900, 0), (1800, 0), [(30, 16, 40, 0), (30, 16, 40, .62)]))))
@K("Bu boshqa ayol edi", "Notanish ona bolasiga kulyapti. Unga aloqasi yo'q. Lekin shu ham yetadi.", "Uzoqdan, xira, uning nigohi", 3, "adashish")
def _():
    m = Malika(-6, 0, 46, 'kulgu', lib='kanizak', toj=0, lean=26, head=(4, 24, 0), lh=(36, 92, 26), rh=(20, 84, 30)); b = Malika(56, 14, -50, 'quvonch', lib='malika', toj=0, sc=.62, head=(0, -22, 0)); kam((0, 110, 360), (16, 92, 0), 48); return dict(fas='tong', bg=lambda cv: bozor(cv, blur=5), A=[m, b])
@K("Qaytdi", "Ochiq yo'l orqasida qoldi. O'zi yurib, o'z qafasiga qaytib kirdi.", "Darvoza ichidan, qarshidan", 4, 'taslim', o="Balki ertaga.")
def _():
    g = Gado(0, 170, 0, 'bosh', yil=5, walk=1, ph=.6, head=(0, 18, 0)); kam((-30, 62, 500), (0, 126, 0), 36)
    def bg(cv): SHOTS_DARVOZA(cv)
    return dict(bg=bg, A=[g, It4(-52, 150, 0, .85, yil=3, walk=1, hp=6, tail=10)], gr=(.92, .86, .92))
def SHOTS_DARVOZA(cv):
    osmon(cv, FAS['tong']); glow(cv, (960, 520), 760, (255, 236, 180), .9); yer(cv, hx('c89a68'), -3000, 1500); g_ = D(face([V(-1500, -5, 0), V(-1500, 700, 0), V(1500, 700, 0), V(1500, -5, 0)]), face(arch(0, -10, 250, 330, 0))); G.shc, G.rimc, G.shade, G.rim = (60, 40, 80), (255, 230, 170), .5, .5; G.sun = nz(V(.2, .6, -.8)); fill(cv, g_, hx('5a3c42'), 2.4, 1.1); dabs(cv, g_, hx('5a3c42'), 90, 4, 90, .2); A = arch(0, 0, 262, 338, 1); seg(cv, A, 16, INK, st=True); seg(cv, A, 13, dk(TEAL, .6), st=True); seg(cv, A, 4, BRASS, st=True)
# ============================================================ 8
bolim('8. OLTINCHI YIL: UNUTISH')
@K("Yerga chizilgan yuz", "Cho'p bilan malikani chizyapti. Yuzning chizig'i bor, toji bor, labi bor. Ko'zi yo'q.", "Tik tepadan", 4, "eslash azobi")
def _():
    g = Gado(0, 78, 180, yil=6, sit=2, bp=40, head=(0, 26, 0), rh=(26, 14, 22), rc=.75, gr=12); kam((0, 330, 22), (0, 0, -6), 38); X = lambda P: [V(x, .3, z-24) for x, z in P]
    def ch(cv):
        c = hx('5a3420'); seg(cv, X([(math.sin(a)*34, math.cos(a)*42) for a in np.linspace(.0, 6.2, 26)]), 2., c); seg(cv, X([(-34, -30), (-30, -62), (-14, -44), (0, -70), (14, -44), (30, -62), (34, -30)]), 2., c, st=True); seg(cv, X([(-16, 16), (-6, 23), (6, 23), (16, 16)]), 2.6, c); seg(cv, X([(-16, 16), (0, 13), (16, 16)]), 2., c); [seg(cv, X([(x-6, -4), (x+6, 4), (x-5, 5), (x+7, -5)]), 1.2, c, .45) for x in (-13, 13)]; seg(cv, [V(26, 1, 6), V(24, 34, 26)], 2.2, WOOD)
    return dict(fas='yoz', sat=.62, bg=lambda cv: (yer(cv, hx('e3b479'), -600), ch(cv)), A=[g])
@K("Ko'zi qanaqa edi?", "Eslolmaydi. Yuziga vahima keladi: xotira o'chyapti, ushlab qololmayapti.", "Yaqin, juda sekin yaqinlashadi", 5, 'vahima', o="Qora edimi? Ko'kmi? Ko'zi... ko'zi qanaqa edi?!")
def _():
    g = Gado(0, GZ, 0, 'vahima', yil=6, sit=1, look=(-.1, -.1), head=(0, 4, 0), rh=(-18, 100, 6), lh=(18, 100, 6), rc=.5, lc=.5); yuzga(g, 6, 2, 50, 85, 0, 0); return dict(fas='yoz', sat=.62, bg=KO('yoz', 0, 1900, 9), soya=0, A=[g])
@K("XAYOL: yuzsiz malika", "O'sha oltin osmon, o'sha burilish. Yuzi silliq, bo'm-bo'sh, faqat kulgu qolgan.", "O'sha 'U kuldi' kadri, aynan takror", 4, "dahshat", o="Men seni sevamanmi... yoki shu kulgunimi?")
def _():
    m = Malika(0, 0, 0, 'kulgu', look=(-.1, -.15), head=(-4, 4, 5), yuzsiz=1); yuzga(m, 8, -4, 58, 100, 0, .10); return dict(fas='oltin', sat=.55, bg=lambda cv: orzu(cv, 9), soya=0, A=[m], fx=lambda cv: zarra(cv, 40, 2), memo=1)
@K("Jazirama", "Ko'cha bo'm-bo'sh. Kichkina odam yerdagi rasmni kafti bilan silab o'chirmoqda.", "Juda umumiy, yuqoridan", 3, "ma'nosizlik")
def _():
    g = Gado(0, 40, 0, 'bosh', yil=6, sit=2, bp=44, head=(0, 34, 0), rh=(14, 8, 84), rc=.05); kam((260, 520, 760), (0, 60, 0), 34); return dict(fas='yoz', sat=.62, bg=KO('yoz', 0, 1900), A=[g, It4(-90, -20, 60, .85, 1, 5, lu=1)])
# ============================================================ 9
bolim('9. YETTINCHI YIL: SUKUNAT')
@K("Joy qolmadi", "Devor chiziqqa to'ldi. Sochi oqargan. O'ttiz ikki yoshda, ellikdek.", "Yonga suriladi, chiziqlar bo'ylab", 4, 'charchoq')
def _():
    g = Gado(56, GZ, -14, 'bosh', yil=7, sit=1, head=(-10, 8, 0)); d = It4(8, GZ+30, 82, .95, 1, 7, lu=.7, hp=14); kam((-170, 74, 210), (10, 62, -40), 34); return dict(fas='kul', bg=KO('kul', 0, 2600), A=[g, d], fx=lambda cv: havo(cv, 'kuz', 3, 6))
@K("Yarim non", "Topgan nonining yarmini qari itga beradi. It yemaydi, qo'lini yalaydi.", "Yaqin, yerga yaqin", 5, 'xayrlashuv', g="GADO: Ye. Birga yeymiz, degandim-ku.")
def _():
    g = Gado(-30, GZ, 34, 'motam', yil=7, sit=1, head=(16, 26, 4), look=(.2, -.5), lh=(20, 34, 26), lwr=150, lc=.2); d = It4(74, GZ+36, -78, .95, 1, 7, lu=.45, ton=.8, mo=.2, hp=2, hu=9, bi=6, bo=-3); kam((40, 44, 250), (16, 50, -8), 46); return dict(fas='kul', bg=KO('kul', 0, 2600, 3), A=[g, d, B((22, 38, 40), lambda cv: non(cv, V(16, 40, 36), 9, V(0, 1, .4), tish=1))])
@K("Oxirgi mehr", "Uning yuzida yetti yil ichida birinchi marta malika yo'q. Faqat it bor.", "Juda yaqin, qimirlamaydi", 5, 'chinakam mehr', o="Sen doim shu yerda eding...")
def _():
    g = Gado(0, GZ, 0, 'jilmayish', yil=7, sit=1, head=(10, 18, 5), look=(.2, -.6)); yuzga(g, 10, -4, 46, 100, 0, .02); return dict(fas='kul', bg=KO('kul', 0, 2600, 10), soya=0, A=[g])
@K("Boshini ko'tarmadi", "Tong. It uyg'onmadi. Tepada chiroq yonadi, birinchi marta u qaramaydi.", "Umumiy, deraza yuqorida yorug', u pastda", 6, "motam")
def _():
    g = Gado(0, GZ, 0, 'motam', yil=7, sit=1, bp=30, head=(8, 34, 0), rh=(-10, 34, 24), lh=(26, 34, 22)); d = It4(24, GZ+42, -86, .95, 1, 7, lu=1, hp=22, hu=0, ear=0); kam((0, 130, 560), (24, 150, -40), 31); return dict(fas='qishtun', bg=KO('qishtun', 2, 2600), A=[g, d], fx=lambda cv: (yorug(cv, (95, 330, WZ), 130, a=.85), havo(cv, 'qish', 3, 90)))
@K("Yoshsiz yig'i", "Yig'lash uchun ham kuchi yo'q. Yuz qotgan, faqat lab burchagi titraydi.", "Makro, uzoq jimlik", 4, "bo'shliq")
def _():
    g = Gado(0, GZ, 0, 'motam', yil=7, sit=1, qor=.3, head=(4, 12, 0), look=(0, -.6)); yuzga(g, 22, 0, 40, 100, .06, .02); return dict(fas='qishtun', bg=KO('qishtun', 0, 2600, 11), soya=0, A=[g], fx=lambda cv: (glow(cv, (1700, 0), 1000, (255, 200, 120), .45), havo(cv, 'qish', 6, 40)))
# ============================================================ 10
bolim("10. O'LDIRISH QARORI")
@K("Ziyofatdagi hazil", "Elchi kulib so'raydi. Butun dasturxon kuladi.", "O'rta, sham nuri", 4, 'masxara', g="ELCHI: Devoringiz tagidagi o'sha kuyovmi?")
def _():
    A = [Odam(-104, 0, 50, 'xalq1', sit=1, mood=1, mouth=.7), Odam(-30, -20, 14, 'elchi', sit=1, mood=1, mouth=.8, rh=(-60, 84, 40)), Odam(50, -20, -14, 'xalq3', sit=1, mood=1, mouth=.6), Odam(122, 0, -50, 'xalq4', sit=1, mood=.9, mouth=.8)]; kam((0, 100, 330), (6, 62, 0), 40); return dict(bg=lambda cv: xona(cv, 'night'), A=A+[B((x, 10, 62), lambda cv, x=x: (non(cv, V(x, 6, 62), 13, V(0, 1, .3))), (16, 8)) for x in (-46, 0, 50)], fx=lambda cv: glow(cv, (960, 700), 900, (255, 180, 90), .4))
@K("Shoh kulmadi", "Bir og'iz gapirmaydi. Qo'riqchilar boshlig'iga bir qaraydi, xolos. Hukm shu.", "Yaqin, yuzma-yuz, sovuq", 4, 'sovuq qaror')
def _():
    s = Odam(0, 0, 0, 'shoh', mood=-.35, eye=.75, look=(.85, 0), head=(0, 0, 0)); yuzga(s, 0, 2, 58, 85, 0, 0); return dict(bg=lambda cv: xona(cv, 'night', blur=8), soya=0, A=[s], old=lambda cv: cv.drawRect(skia.Rect(0, 0, 1920, 1080), shp(grad((900, 0), (300, 0), [(20, 10, 40, 0), (20, 10, 40, .6)]))), fx=lambda cv: glow(cv, (1500, 500), 700, (255, 180, 90), .4))
@K("Pichoq, qop, arqon", "Uchta oddiy narsa stol ustida. Hech kim baqirmaydi, hammasi oddiy ishdek.", "Makro, buyumlar ustidan suriladi", 4, "sovuq tayyorgarlik")
def _():
    kam((0, 96, 120), (0, 0, 4), 45)
    def bg(cv): cv.clear(C((40, 28, 34))); G.shc, G.rimc, G.sun, G.shade, G.rim = (30, 20, 60), (255, 206, 130), nz(V(.6, .6, .2)), .45, .5; [fill(cv, face([V(-160, 0, z), V(160, 0, z), V(160, 0, z+27), V(-160, 0, z+27)]), mix(hx('6b4430'), hx('7d5238'), (i % 2)), 6, .8) for i, z in enumerate(range(-110, 90, 28))]
    def A(cv):
        fill(cv, blob(P2(np.array([V(-78, 0, 8), V(-66, 0, -30), V(-34, 0, -36), V(-20, 0, -8), V(-26, 0, 28), V(-60, 0, 34)]))), hx('a58a62'), 8, 1., deco=lambda v: [ln(v, [V(-70+i*9, 1, 20-i), V(-60+i*8, 1, -4), V(-62+i*8, 1, -28)], .8, a=.5) for i in range(5)])
        for r in (15, 11.5, 8): seg(cv, [V(8+math.cos(a)*r, 1, -20+math.sin(a)*r*.8) for a in np.linspace(0, 6.3, 24)], 4, INK); seg(cv, [V(8+math.cos(a)*r, 1, -20+math.sin(a)*r*.8) for a in np.linspace(0, 6.3, 24)], 3.2, hx('c9a468'))
        fill(cv, poly(P2(np.array([V(2, 1, 27), V(50, 1, 10), V(64, 1, -3), V(54, 1, -2), V(-1, 1, 17)]))), hx('cfd8de'), 8, 1.); seg(cv, [V(4, 1.2, 24), V(50, 1.2, 7), V(63, 1.2, -3)], .8, (255, 255, 255), .9); seg(cv, [V(-26, 1, 32), V(1, 1, 22)], 7.5, INK); seg(cv, [V(-26, 1, 32), V(1, 1, 22)], 6, hx('5b3424'))
    return dict(bg=bg, soya=0, A=[B((0, 0, 0), A)], fx=lambda cv: glow(cv, (1500, 200), 1000, (255, 180, 90), .5))
@K("\"Aybi nima?\"", "Yosh qo'riqchi yutinadi. Boshliq pichoqdan ko'z uzmaydi.", "Yelka ortidan, ikki yuz ikki his", 5, "vijdon va odat", g="YOSH QO'RIQCHI: Uning aybi nima?  BOSHLIQ: Ko'zga tashlanib qoldi. Tonggacha.")
def _():
    a = Odam(-40, 10, 36, 'posbon', mood=-.7, eye=1.1, head=(0, 0, 10), look=(.4, 0)); b = Odam(44, -6, -20, 'posbon', mood=-.15, eye=.45, head=(20, 0, 0), look=(0, -.6), lh=(26, 112, 30), rh=(30, 104, 34), sc=1.06); kam((-10, 142, 270), (2, 146, 0), 52); return dict(bg=lambda cv: xona(cv, 'night', blur=6), A=[a, b], fx=lambda cv: glow(cv, (1300, 700), 700, (255, 170, 80), .45))
@K("Kanizak eshitdi", "Yetti yil chiroqni yoqqan qiz. Og'zini qo'li bilan yopadi.", "Yaqin, eshik tirqishidan", 3, "qo'rquv")
def _():
    m = Malika(0, 0, 0, 'qorquv', lib='kanizak', toj=0, head=(14, 0, 4), look=(.7, 0), rh=(0, 150, 24), rcurl=.35); yuzga(m, -10, 0, 60, 85, .02, .08); return dict(bg=lambda cv: xona(cv, 'night', blur=8), soya=0, A=[m], old=lambda cv: (cv.drawRect(skia.Rect(0, 0, 560, 1080), paint((26, 16, 28))), cv.drawRect(skia.Rect(1420, 0, 1920, 1080), paint((26, 16, 28))), cv.drawRect(skia.Rect(560, 0, 580, 1080), paint(hx('8a5a34'))), cv.drawRect(skia.Rect(1400, 0, 1420, 1080), paint(hx('8a5a34')))))
@K("Yetti yilda birinchi marta", "Malika pastga qaraydi. Qor ostida bir odam o'lgan itini quchib o'tiribdi.", "Derazadan tik pastga", 4, "kech ko'rish")
def _():
    g = Gado(20, GZ+20, 0, 'motam', yil=7, sit=1, bp=30, head=(0, 34, 0), qor=1, rh=(12, 34, 44), lh=(46, 34, 42)); d = It4(44, GZ+62, -86, .95, 1, 7, lu=1, hp=22, hu=0, ear=0); kam((30, 420, 70), (30, 0, 6), 38); return dict(fas='qishtun', bg=KO('qishtun', 1, 2600), A=[g, d], fx=lambda cv: (glow(cv, (960, 80), 900, (255, 200, 120), .5), havo(cv, 'qish', 5, 150)))
@K('"Hali ham shu yerdami?"', "Yuzida avval hayrat, keyin tushunish, keyin uyalish. Uchalasi bitta kadrda.", "Yaqin, deraza sovug'i va xona iliqligi", 4, "uyalish", g="MALIKA: U... hali ham shu yerdami?")
def _():
    m = Malika(0, 0, 0, 'rahm', lib='kech', u=dict(o=.25, lu=.1, es=1.12), head=(-8, 16, 0), look=(-.2, -.7)); yuzga(m, 16, -10, 58, 85, .06, .08); return dict(bg=lambda cv: xona(cv, 'night', blur=8), soya=0, A=[m], fx=lambda cv: (glow(cv, (1700, 400), 800, (255, 180, 90), .4), glow(cv, (100, 500), 800, (140, 180, 255), .45)))
# ============================================================ 11
bolim('11. SAVOL')
@K("Itning ustini yopdi", "To'nini yechib itga yopadi, o'zi yupun qoladi. Sochini barmog'i bilan taraydi, xuddi birinchi yildagidek.", "O'rta, fonar nuri keladi", 5, 'oxirgi umid', o="Chaqirdi. Meni chaqirdi.")
def _():
    g = Gado(-20, 0, 24, 'umid', yil=7, tarak=.8, rh=(-44, 176, 6), rc=.35, head=(18, 2, 0)); k = Malika(150, 10, -80, 'rahm', lib='kanizak', toj=0, rh=(112, 104, 26)); d = It4(-84, 10, 60, .95, 1, 7, lu=1, hp=22, hu=0, ear=0); kam((40, 104, 420), (24, 92, 0), 40)
    return dict(fas='qishtun', bg=KO('qishtun', 0, 2600), A=[g, k, d, B((-84, 12, 40), lambda cv: fill(cv, hull(P2(np.array([V(-116, 0, 26), V(-108, 22, 20), V(-84, 32, 12), V(-62, 24, 14), V(-54, 0, 26)]))), hx('6d5f52'), 3, 1.)), B((110, 100, 34), lambda cv: fonar(cv, V(112, 88, 32)))], fx=lambda cv: (yorug(cv, (112, 88, 32), 150, a=.75), havo(cv, 'qish', 4, 80)))
@K("Besh qadam ekan", "Yetti yil yotgan devorining narigi tomoni. Eshikdan o'tib, qalinligini kafti bilan o'lchaydi.", "Yondan, devor kesimi: chapda ko'cha, o'ngda bog'", 4, "achchiq kashfiyot", o="Shunchalik yaqin...")
def _():
    g = Gado(0, 0, 90, 'savol', yil=7, tarak=1, walk=.6, ph=.1, rh=(-24, 128, -22), rc=.05, rsp=.6); kam((0, 128, 460), (0, 118, 0), 36)
    def bg(cv):
        bog(cv, 3); kocha_ = face([V(-900, -20, -30), V(-900, 700, -30), V(-60, 700, -30), V(-60, -20, -30)]); cv.save(); cv.clipPath(kocha_, skia.ClipOp.kIntersect, True); kocha(cv, 'qishtun', 0, 0, 3); cv.restore(); bog_g = (G.shc, G.rimc); w = face([V(-62, 210, -28), V(-62, 700, -28), V(62, 700, -28), V(62, 210, -28)]); fill(cv, w, hx('b98a66'), 3, 1.1); dabs(cv, w, hx('b98a66'), 30, 3, 80, .2); [seg(cv, [V(-62+(i % 2)*20+j*40, 215+i*16, -27), V(-62+(i % 2)*20+j*40+38, 215+i*16, -27)], 1, dk(hx('b98a66'), .5)) for i in range(20) for j in range(3)]; [fill(cv, face([V(s*62-8, 0, -28), V(s*62-8, 214, -28), V(s*62+8, 214, -28), V(s*62+8, 0, -28)]), WOOD, 3, 1.) for s in (-1, 1)]
    return dict(gr=(.62, .66, .92), bg=bg, A=[g], fx=lambda cv: glow(cv, (1500, 560), 800, (255, 190, 100), .5))
@K("Hovuz bo'yida", "Oy. Oralarida bitta fonar. Uning butun umri shu masofada turibdi.", "Umumiy, ikkalasi kadr chetlarida", 5, 'masofa')
def _():
    g = Gado(-150, 10, 80, 'savol', yil=7, tarak=1, head=(0, 22, 0)); m = Malika(150, 10, -80, 'rahm', lib='kech'); kam((0, 140, 470), (0, 128, 0), 32); return dict(gr=(.74, .76, .98), bg=bog, A=[g, m, B((0, 12, 20), lambda cv: fonar(cv, V(0, 13, 20)), (12, 7))], fx=lambda cv: yorug(cv, (0, 20, 20), 190, a=.8))
def bogcha(cv, b=10): bog(cv, b)
BG = (.74, .74, .96)
@K('"Tongda o\'ldirishadi"', "Tez va past ovozda. Qutqarmoqchi, lekin yuziga uzoq qarolmaydi.", "Yaqin, fonar pastdan yoritadi", 4, 'shoshilish', g="MALIKA: Seni tongda o'ldirishadi. Orqa eshik ochiq. Ket.")
def _():
    m = Malika(0, 0, 0, 'rahm', lib='kech', u=dict(o=.3), look=(-.5, -.3), head=(-14, 6, 0)); yuzga(m, 22, 0, 60, 85, .10, .08); return dict(gr=BG, bg=bogcha, soya=0, A=[m], fx=lambda cv: glow(cv, (400, 1080), 900, (255, 180, 90), .5))
@K("Boshini ko'tardi", "Yetti yil kutgan yuzga endi qaraydi. O'lim haqidagi gapni eshitmadi ham.", "Yaqin, pastdan tepaga ochiladi", 4, 'sokinlik', g="GADO: Men jonimdan o'sha kuni kechganman.")
def _():
    g = Gado(0, 0, 0, 'mehr', yil=7, tarak=1, u=dict(wet=1, o=.18, c=.25), head=(6, 2, 0), look=(.2, .1)); yuzga(g, -18, -2, 56, 85, -.08, .02); return dict(gr=BG, bg=bogcha, soya=0, A=[g], fx=lambda cv: glow(cv, (1500, 1080), 900, (255, 180, 90), .5))
@K('"Qaysi kuni?"', "U eslamaydi. Bu savolning o'zi hamma narsani aytib bo'ldi, faqat gado hali tushunmadi.", "Yaqin, o'sha o'lcham", 3, 'bilmaslik', g="MALIKA: Qaysi kuni?")
def _():
    m = Malika(0, 0, 0, 'eslash', lib='kech', head=(-6, 0, 6), look=(-.2, 0)); yuzga(m, 16, 0, 58, 85, .08, .10); return dict(gr=BG, bg=bogcha, soya=0, A=[m], fx=lambda cv: glow(cv, (400, 1080), 900, (255, 180, 90), .5))
@K("SAVOL", "Hamma tovush o'chadi: suv ham, shamol ham. Yetti yil shu bitta jumla uchun yashagan.", "Juda yaqin, to'g'ridan, qimirlamaydi. Eng uzun kadr", 8, 'butun umr bitta savolda', g="GADO: O'sha kuni... nega menga kulgan edingiz?")
def _():
    g = Gado(0, 0, 0, 'savol', yil=7, tarak=1, u=dict(tear=0)); yuzga(g, 2, 0, 42, 100, 0, .02); return dict(gr=(.86, .82, .96), bg=lambda cv: (qora(cv, (16, 16, 34)), glow(cv, (960, 1080), 1000, (255, 180, 90), .3)), soya=0, A=[g], fx=lambda cv: glow(cv, (960, 1200), 900, (255, 180, 90), .5))
@K("U eslayapti", "Qoshi chimiriladi, ko'zi yonga ketadi. Topdi. Topganidan yuzi o'zgardi.", "Juda yaqin, to'g'ridan", 5, "eslash, keyin uyalish")
def _():
    m = Malika(0, 0, 0, 'eslash', lib='kech', u=dict(bi=10, c=-.4, wet=.6), look=(.8, -.2), head=(6, 3, 0)); yuzga(m, 2, 0, 48, 100, 0, .13); return dict(gr=(.86, .82, .96), bg=lambda cv: (qora(cv, (16, 16, 34)), glow(cv, (960, 1080), 1000, (255, 180, 90), .3)), soya=0, A=[m], fx=lambda cv: glow(cv, (960, 1200), 900, (255, 180, 90), .5))
@K("O'sha kun, aslida", "Oltin nur yo'q. Oddiy chang ko'cha. Og'zi ochiq qolgan bir odam bo'sh qo'lini tishlamoqchi. Kuchuk nonni olib qochyapti.", "Malikaning ko'zi bilan, mahofadan", 4, 'kulgili va shafqatsiz')
def _():
    g = Gado(0, 60, 0, 'lol', rh=(-5, 146, 88), rc=.5, lc=.3, head=(0, 4, 6), rwr=60); d = It4(62, 100, 100, .62, walk=1, wph=.2, tail=60, hp=-6); kam((50, 180, 400), (24, 82, 40), 36); n = d.O+d.F*32+UP*25
    return dict(fas='kul', sat=.8, bg=lambda cv: bozor(cv, 'kul', 2), A=[g, d, B((130, 26, 96), lambda cv: non(cv, n, 9, V(.2, .3, 1)))]+olomon(10, 3, 3, -260, -100, 0, 34)+olomon(10, 2, 6, 170, 270, 0, 34), old=lambda cv: [cv.drawPath(poly(cr(np.array([(x0, -20), (x0+s*330, -20), (x0+s*250, 420), (x0+s*150, 1100), (x0, 1100)]), True)), paint(hx('6b2632'))) for x0, s in ((-40, 1), (1960, -1))])
@K("Ular ustidan kulgan", "Kanizaklar qah-qah uradi. Malika ham kuladi. Bir nafas. Keyin unutadi. O'sha kulgu, endi butun kadr bilan.", "O'rta: 'U kuldi' kadri, faqat kengroq", 4, 'yengil masxara')
def _():
    m = Malika(0, 10, 0, 'kulgu', look=(-.1, -.15), head=(-4, 4, 5)); a = Malika(-48, -20, 34, 'qahqaha', lib='kanizak', toj=0, head=(6, 0, 8), rh=(-18, 134, 20)); b = Malika(50, -20, -34, 'qahqaha', lib='kanizak', toj=0, head=(-4, 0, -8)); kam((0, 138, 210), (0, 134, 0), 50); return dict(fas='kul', sat=.85, bg=lambda cv: bozor(cv, 'kul', 7), soya=0, A=[m, a, b])
@K("JAVOB", "Rostini aytadi. Yolg'on gapirsa yengilroq bo'lardi, buni o'zi ham biladi.", "Juda yaqin, to'g'ridan", 7, "rost aytish og'irligi", g="MALIKA: Men senga kulmaganman. Ustingdan kulganman. Bugun esa rahmim keldi.")
def _():
    m = Malika(0, 0, 0, 'rahm', lib='kech', u=dict(o=.22, tear=1), look=(0, 0), head=(0, 4, 0)); yuzga(m, 2, 0, 48, 100, 0, .13); return dict(gr=(.86, .82, .96), bg=lambda cv: (qora(cv, (16, 16, 34)), glow(cv, (960, 1080), 1000, (255, 180, 90), .3)), soya=0, A=[m], fx=lambda cv: glow(cv, (960, 1200), 900, (255, 180, 90), .5))
@K("Yuzi qimirlamadi", "Hech narsa bo'lmagandek. Faqat ko'zidagi nur so'nadi: qorachig'i kichrayadi. Yetti yil shu yerda tugadi.", "Juda yaqin. Kesmaymiz, qochmaymiz", 6, 'ichdan sinish')
def _():
    g = Gado(0, 0, 0, 'sinish', yil=7, tarak=1); yuzga(g, 2, 0, 42, 100, 0, .02); return dict(gr=(.74, .74, .92), bg=lambda cv: (qora(cv, (14, 14, 30))), soya=0, A=[g], fx=lambda cv: glow(cv, (960, 1300), 800, (255, 180, 90), .35))
@K("Barmoqlar ochildi", "O'sha kuni non tushganda qanday ochilgan bo'lsa, xuddi shunday. Qo'lida hech narsa yo'q.", "Yaqin: qo'l, 'Non tushdi' kadrining takrori", 4, "qo'yib yuborish")
def _():
    g = Gado(0, 0, 20, 'sinish', yil=7, ru=-46, rs=20, rf=20, rc=.04, rsp=.8, lf=-26, ls=30); kam((-60, 78, 120), (-18, 88, 20), 42); return dict(gr=(.60, .64, .92), bg=lambda cv: bog(cv, 5), A=[g], fx=lambda cv: glow(cv, (500, 1080), 900, (255, 180, 90), .45))
@K("Jilmaydi", "Bosh irg'aydi va jilmayadi: 'Rahmat' degandek. Bitta yosh. Endi kim kimga kulyapti, bilib bo'lmaydi.", "Juda yaqin, asta uzoqlashadi", 6, "og'riqli jilmayish", o="Demak, qaramagan ekansan ham.")
def _():
    g = Gado(0, 0, 0, 'jilmayish', yil=7, tarak=1, head=(0, 5, 5)); yuzga(g, 10, 0, 48, 100, .03, .02); return dict(gr=(.78, .76, .94), bg=bogcha, soya=0, A=[g], fx=lambda cv: glow(cv, (1500, 1100), 900, (255, 180, 90), .5))
@K("Fonar ketdi", "Malika ketadi, nur ham u bilan ketadi. U qorong'ida qoladi.", "Umumiy, orqadan, nur uzoqlashadi", 4, "zulmat")
def _():
    g = Gado(-60, 120, 170, yil=7); m = Malika(130, -60, 160, lib='kech', walk=1, ph=.2, lh=(150, 96, -84)); kam((-70, 140, 480), (20, 126, 0), 36); return dict(gr=(.36, .40, .68), bg=bog, A=[g, m, B((112, 84, -86), lambda cv: fonar(cv, V(100, 84, -80)))], fx=lambda cv: yorug(cv, (100, 84, -80), 150, a=.8))
# ============================================================ 12
bolim('12. YAKUN')
@K("Joy bo'sh", "Tong. Qo'riqchilar kechikdi. Kichkina qabr, ustida yarim non. Yosh qo'riqchi yengil nafas oladi.", "O'rta", 5, 'yengillik')
def _():
    a = Odam(-120, 10, 60, 'posbon', mood=.35, head=(18, 0, 0)); b = Odam(-190, -6, 70, 'posbon', mood=-.3, sc=1.06); kam((10, 120, 430), (-40, 88, 0), 38); return dict(fas='tong', bg=KO('tong', 0, 2600), A=[a, b, B((50, 10, 10), lambda cv: qabr(cv, 50, 10), (46, 24))])
@K("Panjara", "Yetti yillik chiziqlar. Kamera uzoqlashgani sari ular panjaraga o'xshaydi. Qafasni o'zi chizgan ekan.", "Tekis, asta uzoqlashadi", 5, 'anglash')
def _(): kam((0, 74, 230), (0, 68, -62), 40); return dict(fas='tong', sat=.8, bg=KO('tong', 0, 2600), A=[], old=lambda cv: cv.drawRect(skia.Rect(0, 0, 1920, 1080), shp(grad((0, 0), (1920, 300), [(40, 20, 50, .5), (40, 20, 50, 0), (40, 20, 50, .35)], [0, .5, 1]))))
@K("Yana non", "Novvoy yana qaramasdan uzatadi. Hammasi boshidagidek, faqat sochi oq.", "Boshidagi kadr takrori", 4, 'davra')
def _():
    g = Gado(20, 40, -56, 'bosh', yil=7, tarak=1, lh=(-8, 112, 56), rh=(-6, 108, 66), rc=.3, lc=.3); n = Odam(-74, 40, 20, 'novvoy', lh=(-22, 114, 60), head=(0, 0, -50), mood=-.1); kam((-20, 130, 330), (-20, 112, 0), 42); return dict(fas='tong', bg=lambda cv: bozor(cv, blur=2), A=[g, n, B((-14, 120, 72), lambda cv: non(cv, V(-14, 120, 62), 13, V(0, .8, .7))), B((-190, 50, 60), lambda cv: tandir(cv, -190, 60), (56, 30))])
@K("Non yana tushdi", "O'sha joy, o'sha burchak. Endi tovushi bor: oddiy, quruq 'tap'. Kuchuk yo'q.", "Yerdan, 'Non tushdi' kadrining takrori", 3, 'takror')
def _():
    g = Gado(0, 0, 20, 'bosh', yil=7, ru=-46, rs=18, rf=16, rc=.05, rsp=.8); kam((-46, 26, 160), (4, 38, 0), 32); return dict(fas='tong', bg=KO('tong', blur=3), A=[g, B((-6, 4, 50), lambda cv: non(cv, V(-4, 3, 46), 13, V(0, 1, .15)), (16, 8))])
@K("Atrofga qaradi", "Kimdir kuladimi, deb kutadi. Yuzida savol ham, umid ham, qo'rquv ham bor.", "Yaqin, 'U qotib qoldi' kadrining takrori", 5, "kutish", o="...")
def _():
    g = Gado(0, 0, 0, 'savol', yil=7, tarak=1, look=(.75, .1), head=(12, 0, 0), u=dict(o=.1)); yuzga(g, -20, 0, 52, 85, 0, .02); return dict(fas='tong', bg=KO('tong', blur=11), soya=0, A=[g])
@K("Hech kim kulmadi", "Hamma o'z yo'lida ketyapti. U yana ko'rinmas odam. Lekin endi ozod.", "Juda umumiy, sekin uzoqlashadi, qora ekran", 6, 'sukunat')
def _():
    g = Gado(0, 60, 0, 'oddiy', yil=7); kam((0, 210, 760), (0, 150, 0), 34); return dict(fas='tong', sat=.75, bg=lambda cv: bozor(cv), A=[g, Odam(-170, 90, -90, 'xalq0', walk=1, ph=.2), Odam(-280, 40, 90, 'xalq3', walk=1, ph=.6), Odam(150, 120, 90, 'xalq1', walk=1, ph=.4), Odam(270, 50, -90, 'xalq4', walk=1, ph=.8), Odam(90, 30, 85, 'xalq2', walk=1, ph=.1)])
@K("Oxirgi yozuv", "Yerdagi non. Bitta gulbarg. Jimlik.", "Makro, qora ekranga o'tadi", 4)
def _(): kam((0, 60, 200), (-26, 0, 0), 60); return dict(bg=qora, soya=0, A=[B((-34, 0, 0), lambda cv: non(cv, V(-34, 0, 0), 24, V(.1, 1, .5), tish=0))], txt=[("Fariduddin Attor", 1500, 520, 72, 0, (246, 226, 180)), ('"Mantiqut-tayr"', 1500, 590, 46, 1, (214, 196, 170))])
