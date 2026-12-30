# check.py films/NAME : har sahnadan bitta kadr -> out/check_a.jpg, check_b.jpg
import sys, os, numpy as np, cv2, skia
sys.path.insert(0, sys.argv[1]); import film as f; F = f.F
ts = [1.2, F.HOOK+1.0]
for i, (t0, fn) in enumerate(F.scenes):
    t1 = F.scenes[i+1][0] if i+1 < len(F.scenes) else F.END
    if t0 and fn not in (F.hookf, F.finf): ts.append(t0+(t1-t0)*.75)
ts += [F.FIN+1.8]
s = skia.Surface(1080, 1920); c = s.getCanvas(); ims = []
for t in sorted(ts):
    c.resetMatrix(); c.clear(skia.ColorBLACK); c.save(); F.frame(c, t); c.restore()
    a = s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]; ims.append(cv2.resize(a, (270, 480), interpolation=cv2.INTER_AREA))
while len(ims) % 14: ims.append(ims[0]*0)
R = [np.hstack(ims[i:i+7]) for i in range(0, len(ims), 7)]; os.makedirs(sys.argv[1]+'/out', exist_ok=True)
cv2.imwrite(sys.argv[1]+'/out/check_a.jpg', np.vstack(R[:2])); cv2.imwrite(sys.argv[1]+'/out/check_b.jpg', np.vstack(R[2:4])); print(F.END, len(ts))
