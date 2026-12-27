# Raqqos qush (22 s, 1080x1920, 24 kadr/s)
Haqiqiy video (o'rmon loyxo'ragi) ustiga chizilgan multfilm: qizil yeng, oq qo'lqop, shlyapa, disko shar, yonuvchi plitkalar, uchta chuvalchang hakam. Gap yo'q, asl qo'shiq o'zgarmagan.

- Ritm: 117 zarb/daq, `zarb(n) = 0.10 + 0.5125*n` soniya. Hamma harakat shu raqamda (`scene.py`: `N_` berigi qo'l, `F_` narigi qo'l).
- `art.py` chizmalar (skia). `scene.py <ish> <chiqish> a:b:qadam` kadr yig'adi (kadriga ~0.4 s).
- `kuzatuv/`: ish papkasida `in.mp4`, `fr/%04d.png` (0 dan) va `isnet.onnx` (rembg releases) bilan tartib: `beat.py`, `seg.py 0..3` (qush niqobi, `mk/`), `track.py` (kamera), `bird.py` (ko'z), `body.py`, `fin.py` (yelka) -> `rig.npz`, `cam.npz`.
- Obloshka: `kuzatuv/sr.py` (tiniqlashtirish), keyin `cover.py`; tayyorlari `muqova_*.jpg`. Skill: Drive `skills/` ichida "Hayvonlarga qo'l chizish".
- Kerak: `pip install skia-python librosa onnxruntime opencv-python-headless scipy`, `apt-get install libegl1 libgles2 libgl1`.
- Saboq: skia yuzasini `kPremul` bilan och, aks holda nurlar oqarib ketadi. Narigi qo'l va plitkalar qush niqobi ortida, berigi qo'l soyasi qush ustida.
