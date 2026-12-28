"""9:16 muqova (AK-47 andozasi). films/<nom>/cover.py: from film import *; from cover2d import *; make(HERE+'/out/X_muqova.jpg', draw, small, title, size, (l1a, l1b, l2), halqa)"""
import numpy as np, reel2d
from reel2d import *
from sk2d import SkArt
def make(out, draw, small, title, size, L, xs, ring, dim=.22, ly=1010):
    s = skia.Surface(W, H); cv = s.getCanvas(); draw(cv)
    g = skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 1330), skia.Point(0, 1640)], [col('#060c16', 0), col('#060c16', .72)])); cv.drawRect(skia.Rect.MakeLTRB(0, 1330, W, H), g); g = skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 640), skia.Point(0, 240)], [col('#060c16', 0), col('#060c16', .55)])); cv.drawRect(skia.Rect.MakeLTRB(0, 0, W, 640), g)
    cv.save(); cv.rotate(-3, 540, 420); size = min(size, size*900/font(900, size).measureText(title)); text(cv, small, 540, 322, 60, '#ffffff', 800, out=INK, ow=18); text(cv, title, 540, 330+size*.80, size, '#ffb23e', 900, out=INK, ow=40); cv.restore(); y = 1530; m = lambda q, z: font(900, z).measureText(q); k = min(1, 850/(m(L[0], 92)+m(L[1], 100)+66)); a, b = m(L[0], 92*k), m(L[1], 100*k); x0 = 540-(a+b+66*k)/2; xs = (x0+a/2, x0+a+66*k+b/2); ring = b/2+46
    text(cv, L[0], xs[0], y, 92*k, '#ffffff', 900, out=INK, ow=28); text(cv, L[1], xs[1], y, 100*k, '#ffb23e', 900, out=INK, ow=28); text(cv, L[2], 540, y+118, min(88, 88*880/m(L[2], 88)), '#ffffff', 900, out=INK, ow=28)
    so = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); w = 270; R = skia.Rect.MakeXYWH(108, ly, w, w*372/800); IA = reel2d._IA
    cv.drawImageRect(IA, R.makeOffset(0, 4), so, skia.Paint(ColorFilter=skia.ColorFilters.Blend(col('#0a0e16', .8), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(8, 8))); cv.drawImageRect(IA, R, so, skia.Paint(Alphaf=.95)); text(cv, '@ilmafzo', 108+w/2, ly+w*372/800+50, 36, '#ffffff', 700, out='#0a0e16', ow=7)
    A = SkArt(8, 9., cv); q = np.array([[xs[1]+(ring+10*math.sin(a*2))*math.cos(a)*(1+.012*a), y-32+(84+3*a)*math.sin(a)] for a in np.linspace(-2.5, 4.4, 90)]); A.stroke(q, 1.5, '#5a0d0a', .5, .2); A.stroke(q, 1.0, '#ff3b26', .5, .2)
    cv2.imwrite(out, post(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], 0), [1, 95])
