# "Sado" (aks-sado): film pasporti

38 soniya, so'zsiz, 16:9, 24 kadr/s. Egasi "o'zing hal qil" degan: syujet, qahramon, musiqa noldan.

**Syujet.** Tumanli dovonda kichkina qo'shoyoq (qizil sharf) onasining fonarini ko'radi, tuman uni yutadi. U ulkan jomga kung-fu qilib tashlanadi: "tink", sirg'alib tushadi. Umidsiz o'tirganda yuragi urishi jomda aks-sado beradi. Bir xotir nafas, yumshoq kaft: BOOM. Tuman ochiladi, quyosh chiqadi, ona keladi, quchoq. Fikr: kuch emas, xotirjamlik eshitiladi.

**Sahnalar** (`films/sado/film.py`, `SHOTS`): A keng, B yuz, C fonar tumanda, D jomga qaraydi, E tayyorlanadi, F hujum, G yopishib sirg'aladi, H yurak urishi, I nafas va zarba, J to'lqin va tong, K umid, L ona keladi, M quchoq va nom.

## Fayllar (`films/sado/`)
| Fayl | Ish |
|---|---|
| `critter.py` | qo'shoyoq: haykal, mo'yna, yuz (`SH`), qovoq, dum; `KID`, `MOM` |
| `world.py` | supa, jom, darvoza, bayroqchalar, tog'lar, bulut dengizi, sovuq va iliq osmon |
| `film.py` | aktyorlik, kamera, sharf, fonar, prujinalar; holat faqat vaqtga bog'liq |
| `render.py` `final.sh` | kadr render; ikki ishchi bitta papkada, uzilsa davom etadi |
| `post.py` | 1080p ga kattalashtirish, nur, qor, chang, rang, nom |
| `score.py` | musiqa va miks (`audio/mix.wav`) |
| `lib.py` | model: `library/Sado_qoshoyoq.lib` |
| `st.sh` `po.sh` `motion.py` `sheet.py` | sinov kadrlari, harakat tekshiruvi, varaq |
| `page/` | topshirish sahifasi |

## Qayta ishga tushirish
```bash
pip install bpy numba scikit-image opencv-python-headless scipy pillow mido; apt-get install -y fluidsynth fluid-soundfont-gm
cd films/sado; python3 lib.py unpack; bash final.sh        # frames/sado/
python3 post.py ../../frames/sado film.mp4; python3 score.py
```

## Saboqlar
- Og'iz chizig'i teri yuzasida bo'lsin: ichida qolsa tabassum umuman ko'rinmaydi. Yuzni yaqin kadrda, uch xil his bilan sina.
- Tozalagich `ACCURATE` bo'lsin: `FAST` bayroqcha va tumanli tog'da don qoldiradi, vaqt farqi oz.
- Ikki ishchi (har biri 4 oqim) bitta ishchidan tez. O'ldirilgan ishchidan `.lock` qolsa o'chir.
- Sakrash va qo'nishda oyoqni qotirib qo'y, `motion.py` bilan o'lcha.
- Jom, "tink", rezina g'ijirlashi va kichik ovozchalar sintez qilingan; qolgan tovushlar `audio/sfx/` dan.
- Personaj biror narsaga suyansa, avval ichiga kirishini raqam bilan o'lcha. `press()` (`film.py`) quloq va tumshuqni jomga yumshoq bosadi. Render oldidan har sahnani shunday tekshir.
- `final.sh` 2 soatlik fon chegarasida to'xtaydi: tugashini kuzatib, qayta ishga tushir (tayyor kadrlar saqlanadi).

Tayyor film: `films/sado/Sado_1080p.mp4` (repo nusxasi), muqova `covers/Sado_16x9.jpg`. 960x540 da chizilib, 1080p ga kattalashtirilgan.
