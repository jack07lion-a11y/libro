"""Har rasm -> qatlamlar: layers/kNN_{bg.jpg,fg.png,d.png}. python3 layers.py DEPTH.onnx"""
import sys, os
import numpy as np, cv2, onnxruntime as ort
from PIL import Image
from rembg import remove, new_session

S = ort.InferenceSession(sys.argv[1], providers=['CPUExecutionProvider'])
R = new_session('birefnet-general-lite')
os.makedirs('layers', exist_ok=True)


def depth(rgb):
    x = cv2.resize(rgb, (924, 518), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
    x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype(np.float32)
    d = S.run(None, {S.get_inputs()[0].name: x})[0][0]
    d = cv2.resize(d, (1920, 1080), interpolation=cv2.INTER_CUBIC)
    lo, hi = np.percentile(d, (1, 99.3))
    return np.clip((d - lo) / (hi - lo), 0, 1)          # 1 = yaqin


# rasm: (usul, chegara)  r = BiRefNet kesma, d = chuqurlik bo'yicha old plan
HOW = {i: ('r', 0) for i in range(1, 22)}
HOW.update({9: ('d', .62), 10: ('d', .62), 15: ('d', .62)})

for i, (how, thr) in HOW.items():
    rgb = np.array(Image.open(f'keyart/k{i:02d}.jpg').convert('RGB').resize((1920, 1080), Image.LANCZOS))
    d = depth(rgb)
    a = np.zeros((1080, 1920), np.float32)
    if 'd' in how:
        m = (d > thr).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5)))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        for k in range(1, n):
            if st[k, 4] < 6000: m[lab == k] = 0
        a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.6)
    if 'r' in how:
        r = np.array(remove(Image.fromarray(rgb), session=R))[..., 3] / 255.
        a = np.maximum(a, r.astype(np.float32))
    if i == 21:      # bayroq dastasi va bayroq bitta qatlam
        a = np.array(Image.open('cut/k21.png').convert('RGBA').resize((1920, 1080)))[..., 3] / 255.
        a = a.astype(np.float32)
    hole = cv2.dilate((a > .08).astype(np.uint8), np.ones((31, 31)))
    small = cv2.inpaint(cv2.resize(rgb, (640, 360), interpolation=cv2.INTER_AREA), cv2.resize(hole, (640, 360), interpolation=cv2.INTER_NEAREST), 9, cv2.INPAINT_TELEA)
    big = cv2.GaussianBlur(cv2.resize(small, (1920, 1080), interpolation=cv2.INTER_CUBIC), (0, 0), 3)
    soft = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 7)[..., None]
    bg = (rgb * (1 - soft) + big * soft).astype(np.uint8)
    # fon chuqurligi: qahramon o'rni atrofdagi uzoqlik bilan to'ldiriladi
    dbg = cv2.inpaint((cv2.resize(d, (640, 360)) * 255).astype(np.uint8), cv2.resize(hole, (640, 360), interpolation=cv2.INTER_NEAREST), 7, cv2.INPAINT_TELEA)
    dbg = cv2.resize(dbg, (1920, 1080)) / 255.
    Image.fromarray(bg).save(f'layers/k{i:02d}_bg.jpg', quality=93)
    Image.fromarray(np.dstack([rgb, (a * 255).astype(np.uint8)])).save(f'layers/k{i:02d}_fg.png', compress_level=3)
    cv2.imwrite(f'layers/k{i:02d}_d.png', (np.dstack([cv2.GaussianBlur(dbg.astype(np.float32), (0, 0), 12), cv2.GaussianBlur(cv2.dilate(d, np.ones((9, 9))), (0, 0), 8), a]) * 255).astype(np.uint8))
    print(i, round(float(a.mean()), 2), flush=True)
