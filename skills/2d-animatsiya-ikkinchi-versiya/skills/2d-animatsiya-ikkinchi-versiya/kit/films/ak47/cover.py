"""9:16 muqova: filmning o'z chizmasidan. Hamma narsa o'rtadagi 3:4 maydonda (y 240-1680)."""
from film import *
def cover(cv):
    k = 1920/2160*1.12; cv.save(); cv.translate(540, 860); cv.scale(k, k); cv.translate(-1920, -900); cv.drawImage(BGI, 0, 0, SAM); cv.restore(); cv.drawColor(col('#060c16', .30))
    cv.drawCircle(560, 1130, 430, pt('#ffd27a', .42, 0, 150)); cv.save(); cv.translate(600, 1090); cv.rotate(33); cv.scale(1.5, 1.5); cv.translate(-400, -150)
    put(cv, H_GRIP_B)
    for n, p in EXT.items():
        if n == 'magazine': magazine(cv, dict(n=11), 1)
        elif n == 'trigger_guard': cv.drawPicture(H_INDEX); cv.drawPicture(p)
        elif n != 'bolt_cover': cv.drawPicture(p)
    cv.save(); cv.clipPath(PWIN, True); mech(cv, dict(c=0, ham=0, trig=1, ammo=lambda c: put(c, P_CASE, 430.4, 110), H=dict(spring=.9, piston=.7), gasfx=lambda c: (gasfill(c, 30, 396, 105.9, 114.1, 3.3, .7, 1, -26, 120), gasfill(c, 163, 171, 81, 95, 3, .6, 1, 1, 20)))); cv.restore()
    cv.drawPicture(H_GRIP_F); put(cv, H_SUP, 292, 146); flash(cv, 33, 110, 30, .0, 5); cv.restore()
    cv.save(); cv.rotate(-3, 540, 420); text(cv, 'Як бор пахш мекунӣ...', 540, 322, 60, '#ffffff', 800, out=INK, ow=18); text(cv, 'АК-47', 540, 540, 262, '#ffb23e', 900, out=INK, ow=40); cv.restore()
    y = 1530; text(cv, 'Дар', 225, y, 92, '#ffffff', 900, out=INK, ow=28); text(cv, 'дохилаш', 640, y, 100, '#ffb23e', 900, out=INK, ow=28); text(cv, 'чӣ рӯй медиҳад?', 540, y+118, 88, '#ffffff', 900, out=INK, ow=28)
    # Ilm Afzo logotipi: chapdagi bo'sh devorda, 3:4 maydon ichida
    import fx; so = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); w = 270; R = skia.Rect.MakeXYWH(108, 1010, w, w*372/800)
    cv.drawImageRect(fx._IA, R.makeOffset(0, 4), so, skia.Paint(ColorFilter=skia.ColorFilters.Blend(col('#0a0e16', .75), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(7, 7))); cv.drawImageRect(fx._IA, R, so, skia.Paint(Alphaf=.95))
    text(cv, '@ilmafzo', 108+w/2, 1010+w*372/800+50, 36, '#ffffff', 700, out='#0a0e16', ow=7)
    A = SkArt(8, 9., cv)   # qo'lda chizilgan qizil halqa
    q = np.array([[640+(290+10*math.sin(a*2))*math.cos(a)*(1+.012*a), y-32+(84+3*a)*math.sin(a)] for a in np.linspace(-2.5, 4.4, 90)]); A.stroke(q, 1.5, '#5a0d0a', .5, .2); A.stroke(q, 1.0, '#ff3b26', .5, .2)
s = skia.Surface(W, H); c = s.getCanvas(); cover(c); a = post(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], 0); cv2.imwrite(HERE+'/out/AK47_muqova.jpg', a, [1, 95])
