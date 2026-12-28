# "Buloq": so'zsiz 2D multfilm (16:9, 1920x1080, 24 fps, ~4 daqiqa 55 soniya)

**Voqea:** bo'ronda qoya tushib buloqni to'sadi. Boy tovus suvni yashiradi. Lapashang kuchukcha oxirgi suvini qurib borayotgan ko'chatga quyadi.
Sabrli toshbaqa bilan birga toshchalarni bittalab tashiydi. Ayiqning kuchi, tulkining hiylasi, olmaxonning tezligi yolg'iz yetmaydi.
Richag, yalqovning og'irligi va kuchukchaning qoqilishi birga qoyani qo'zg'atadi. Oxirida kuchukcha tovusga ham barg kosada suv tutadi.
Yakunda Navoiy bayti: "Odamiy ersang, demagil odami, / Onikim, yo'q xalq g'amidin g'ami".

**Uslub:** rangli ingichka kontur, hajmli soya (cel), qatlamli (parallaks) fon. Hammasi koddan, tayyor model yo'q.

| fayl | nima |
|---|---|
| `kit.py` | chizish yordamchilari (soya, kontur, naycha shaklli a'zolar) |
| `chars.py` | 10 qahramon: kuchukcha, tovus, tulki, bo'ri, yo'lbars, ayiq, toshbaqa, quyon, yalqov, olmaxon |
| `anim.py` | pozalar, yurish/yugurish/sakrash, pirpiratish, quloq-dum tebranishi, tovush hodisalari |
| `sets.py` | vodiy, buloq va chinor, boy hovlisi, dara |
| `fx.py` | chang, suv sachrashi, qush, kapalak, yulduzcha va h.k. |
| `film.py` | 31 sahna (voqea shu yerda) |
| `music.py` | bastalangan musiqa (FluidR3 cholg'u namunalari, MIT) |
| `sound.py` | qadam, "vush", suv, tosh, qush, hayvon ovozlari (hammasi sintez) |
| `render.py`, `build.py` | kadrlar va yakuniy yig'ish |

```bash
apt-get install -y libegl1 libgl1 fluidsynth fluid-soundfont-gm
pip install skia-python numpy scipy numba mido pillow
python3 build.py                 # out/buloq_1080p.mp4 (4 yadroda ~15 daqiqa)
python3 render.py sheet 6        # hamma sahnadan namuna varaq
```
