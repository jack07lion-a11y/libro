# Jason Smile va Meowtin

10 soniyalik birinchi film (1080p, 24 fps, ovozli). Egasi bergan namuna: The Peanuts Movie (2015) uslubi. **Uslub o'sha, qahramonlar o'zimizniki**: Charlie Brown va Snoopy nusxasi emas (mualliflik huquqi).

## Uslub qoidalari
- Dumaloq bosh, yuzda faqat chizilgan chiziqlar: qora oval ko'z, kalta qosh, bitta chiziq og'iz. Pixar'cha katta ko'z, qalin soch, mayda detal YO'Q (birinchi variant shu uchun rad etilgan).
- Harakat "ikkitalik": sekundiga 12 poza, har poza 2 kadr turadi, xiralashish yo'q. Shuning uchun 10 s = 120 kadr render.
- Fon: och ko'k osmon, uzun yumshoq o't, dumaloq daraxtlar, yo'lka.
- **Jason Smile**: kal bosh, oldida jigarrang kokil, feruza futbolka (sariq tabassum chizig'i), ko'k shorti, qizil poyabzal.
- **Meowtin**: MUSHUK (kuchuk emas): malla-oq, 3 ta chiziq, pushti burun, feruza bo'yinbog' va qo'ng'iroqcha, yo'l-yo'l dum.

## Syujet
A 0-2.7 s Jason chaqiradi "Meowtin? ... Meowtin!" · B 2.7-4.7 o'tdan quloq, keyin mushuk chiqadi, miyov · C 4.7-6.3 hayrat, "Meowtin!" · D 6.3-10 sakrash, quchoqlash.

## Fayllar (`films/jason_meowtin/`)
| Fayl | Vazifa |
|---|---|
| `jason.py`, `meowtin.py` | personajlar (kod, ~40 s da quriladi). `save.py jason\|cat out.blend`: oddiy Blender fayli + hamma mimika va suyak tekshiruvi |
| `kit.py` | umumiy: haykal, yuz mexanikasi, chizilgan chiziqlar, suyak, yung |
| `park.py`, `film.py` | fon; rejissura (`film.py A\|B\|C\|D papka w h namuna [kadrlar]`) |
| `studio.py` | tez ko'rish: `studio.py cat out.png 480 8 near '[{"jawOpen":0.8}]'` |
| `render.sh`, `post.py`, `mix.py` | render (o'zi davom etadi), yig'ish, ovoz |
| `track.py`, `mocap.py` | videodagi yuz, qo'l, tana -> personaj harakati |
| `page/` | topshirish sahifasi |

## Kameradan o'ynatish
`python3 track.py video.mp4 t.json modellar/` keyin `python3 mocap.py jason t.json out.blend`. Kerak: `pip install mediapipe`, `apt install libegl1 libgles2`, storage.googleapis.com/mediapipe-models dan 3 ta `.task`.
- Yuz: 52 ta standart (ARKit) mimika; iPhone Live Link Face ham shu nomlarni beradi. Qo'shimcha `noseTwitch`. Suyaklar: Jason 51, Meowtin 54 (barmoqlar, quloq, dum bilan).
- Sinalgan: ikkita oddiy rasmda yuz va tana. **Hali sinalmagan: haqiqiy video, barmoqlar, egasining o'z videosi.**

## Saboqlar
- Ikkala bosh oldin namunaga yonma-yon solishtirilsin, keyin davom etilsin.
- Marching cubes'ning igna uchburchaklari qora nuqta beradi: `weld()` tuzatadi. Yumuq ko'z yaltiramasligi kerak. Yeng va qo'l ko'ylakdan alohida, bo'lmasa yirtiladi.
- 1080p, 16 namuna: kadri ~90 s. Ovoz ElevenLabs: ~600 kredit.
