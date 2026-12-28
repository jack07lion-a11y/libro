# Oxirgi yaproq (O. Henry "The Last Leaf" asosida), so'zsiz 2D, ~5 daqiqa, 1920x1080, 24 fps

```bash
pip install skia-python numpy scipy mido opencv-python-headless   # apt: libegl1 libgl1 fluidsynth musescore-general-soundfont
python3 render.py sheet [sahna...]   # kadr varaqlari      python3 stills.py blank:7.6 ...
python3 build.py                     # out/oxirgi_yaproq_1080p.mp4 (~5 daqiqa)
python3 page.py                      # topshirish sahifasi out/page/
```

- `engine/toon.py`: Stick 2D animatsiya dvigatelining chizish qismi. `rig.py`: personajlar. `anim.py`: harakat (uzluksiz yo'l, oyoq mixlanadi, prujina). `sets.py`: joylar. `film.py`: 17 sahna. `SSENARIY.md`.
- Tovush: ESC-50 yozuvlari (https://github.com/karolpiczak/ESC-50, **CC BY-NC 3.0: faqat notijorat**, muallif ko'rsatiladi). Repoda saqlanmaydi, `sound.py` o'zi yuklaydi.
- Saboqlar (1.0 "Buloq" dan keyin): har holat silliq o'tsin; buyum qo'lga qo'l borib tekkanda o'tsin; yurish sekin va mixlangan; alohida sinovchi agent kadrma-kadr sakrashni o'lchasin.
