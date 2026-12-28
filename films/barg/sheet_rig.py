from rig import *
import cv2
sf = skia.Surface(1920, 1080); cv = sf.getCanvas(); cv.clear(col('#8fa6b8'))
faces = [dict(), dict(mc=1, mo=.6, squint=.5), dict(mc=-.8, brow=1, eo=.8, tear=.4), dict(eo=1.3, mo=.8, mw=.7, browy=1, mc=-.1)]
for j, k in enumerate(['momiq', 'ohu', 'bobo', 'hakim']):
    for i in range(1):
        cv.save(); cv.translate(230 + j * 470, 500); cv.scale(1.15, 1.15)
        shadow(cv, 0, 0, 90); Body(cv, k, dict(DEF, turn=[.25, .5, -.4, 0][j])).draw(); cv.restore()
    for i, f in enumerate(faces[1:]):
        cv.save(); cv.translate(90 + j * 470 + i * 140, 940); cv.scale(.75, .75)
        Body(cv, k, dict(DEF, **f)).draw(); cv.restore()
cv2.imwrite('/tmp/claude-0/s/122577292310/scratchpad/rig.png', sf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3])
