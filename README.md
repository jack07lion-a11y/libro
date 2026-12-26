# Libro — noldan yaratilgan 3D chavandoz

Ot, chavandoz, kiyim, zar kashta, egar-jabduq, osmon va dasht to'liq kod bilan yasalgan.
Tayyor model, tekstura yoki animatsiya ishlatilmagan. Render: Blender Cycles (path tracing).

| Fayl (`src/`) | Vazifasi |
|---|---|
| `sdf.py` | Implitsit skulptura dvigateli (numba) |
| `horse.py`, `rig.py`, `coat.py` | Ot anatomiyasi; skelet va oyoq IK; yung, yol, dum, ko'z |
| `face.py`, `rider.py`, `dress.py` | Yuz; kiyim, etik, qo'l; soqol, qosh, yig'ish |
| `tack.py`, `textures.py`, `mats.py` | Egar, yugan, toj; naqshlar; materiallar |
| `cloth.py` | Plash uchun XPBD mato simulyatsiyasi |
| `sky.py`, `env.py` | Hajmli bulutlar; dasht, supa, shahar |
| `still.py`, `anim.py`, `post.py` | Statik kadr; 6 soniyalik animatsiya; rang ishlovi |

## Ishga tushirish

```bash
pip install bpy numba scikit-image opencv-python-headless scipy numpy   # Python 3.13
cd src
python3 textures.py && python3 sky.py 3000 8000
python3 build_horse.py .003 md && python3 build_horse.py .004 lo
python3 rider.py shirt robe tunic sash pants boot hands head
python3 still.py md 500000 hero 1280 1811 80 ../renders/raw
python3 anim.py lo 150000 810 1146 24 ../cache/frames 0 144
python3 post.py ../cache/frames ../cache/graded
```

`anim.py` to'xtab qolsa, xuddi shu buyruq tayyor kadrlarni o'tkazib yuborib davom etadi.

## "Amir Temur" filmi (tayyor: 114 s, 2560x1440, 24 kadr/s, 15 Mbit CBR)

Render qilingan 2676 kadr `store/` ichida, oxirgi miks `audio/final.flac`.

```bash
cd src
bash run_film.sh ../frames 0 1 1280 8          # path tracing, to'xtasa davom etadi
python3 assemble.py print ../frames            # har sahnani 2K qilib chiqaradi
python3 assemble.py film ../seg/Amir_Temur_2K.mp4
python3 page/build.py film.mp4 preview.mp4 poster.jpg ../seg/page kalit   # yuklab olish sahifasi
```

## Kutubxona va xotira
`CLAUDE.md` (yangi sessiya uchun), `docs/TEMUR.md` (film pasporti), `docs/KUTUBXONA.md` (3D modellar), `library/` (modellarning o'zi).
