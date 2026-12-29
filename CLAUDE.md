# Libro: video, animatsiya va tajriba studiyasi

Bu repo egasining (Jasurbek, "shef") kino, multfilm, montaj va tajribalari uchun. Birinchi katta ish: **"Amir Temur: Chumoli"** (114 s, tugagan, tasdiqlangan). Yangi ish boshqa mavzuda bo'lishi mumkin; Temur filmi sifat va uslub o'lchovi, qolip emas.

## Avval shuni bil
- Javoblar: o'zbekcha, lotin, qisqa, sodda, texnik so'zsiz. "Shef" deb murojaat qilsa bo'ladi. Ortiqcha yozma, limitni teja; so'rasa foiz va soatni ayt.
- **Temur va uning personajlarini faqat egasi so'rasa ishlat.** Yangi mavzuda uslub, dvigatel va tajribadan foydalan, qahramon va voqea yangi bo'lsin.
- Tayyor modelni qaytadan yasama: `library/` dan och, kerak bo'lsa yangila va qayta saqla.
- Mantiqan yordam ber: kamchilik yoki yaxshiroq yo'l ko'rsang, qisqa ayt. Boshlaganidan keyin savol bilan to'xtatma.
- Tartib: syujet → storibord (rasm) → ovoz → tabiiy tovushlar → musiqa → egasi tasdiqlaydi → harakat sinovi → render → yig'ish → topshirish. Har bosqichda ko'rsat/eshittir. "Render qil" demaguncha katta render boshlanmaydi.
- Pulli ovoz/musiqa (ElevenLabs) dan oldin narxini ayt.
- Yangi ish tugagach shu faylni va kerakli bo'lsa `docs/` ni yangila, modelni `library/` ga qo'sh.

## Qurol va harbiy texnika videolari: doimiy qoidalar (egasi so'ramasa ham bajar)
1. Faqat "qanday ishlaydi". Yasash, yig'ish, o'qlash, sozlash o'rgatilmaydi.
2. Odamga qaratish, qon, urush va siyosat yo'q.
3. "Даст нарасон, 112 занг зан" degan ogohlantirish bo'ladi.
4. Sotish yoki qayerdan olish haqida gap yo'q.
5. Ehtiyot uchun podpisga "16+" qo'shiladi (bu maslahat, qonun talabi ekani tasdiqlanmagan).

## Nima qayerda
- `docs/TEMUR.md`: Temur filmining to'liq pasporti (syujet, matnlar, ovozlar, uslub, xatolar va saboqlar). Temur yoki shu uslub kerak bo'lsa o'qi.
- `library/*.lib`: hamma tayyor model (93 MB). `docs/KUTUBXONA.md`: ro'yxat va ishlatish. `docs/kutubxona.jpg`: rasmli katalog.
- `src/`: dvigatel (Blender bpy + numpy, hammasi koddan). `audio/`: ovoz, tovush, musiqa, miks. `store/`: render qilingan kadrlar (siqilgan). `covers/`: muqovalar.
- `src/ink2d.py` (chizish: tush chiziq, cel soya) + `src/sk2d.py` (harakat dvigateli, skia: har qism alohida qimirlaydi, istalgancha yaqinlashadi; 1080x1920 kadr ~0.2 s, 86 s film 3.5 daqiqada). 2D Reels shu bilan qilinadi, Blendersiz.
- `films/ak47/`: "AK-47 qanday ishlaydi" (86 s, 9:16, tojikcha, tugagan). `gun.py` qurol qismlari, `inner.py` ichki mexanizm, `hands.py` qo'llar, `fx.py` yozuv/subtitr/olov/tutun, `film.py` sahna va kamera (`still` kadr, `render`), `cover.py` muqova, `audio/mix.py` ovoz+tovush, `finish.sh` yig'ish, `page/` topshirish sahifasi va podpis. Ovoz vaqti v, film vaqti T(v): ovoz va kadr bitta jadvalda. Kerak: `pip install shapely skia-python`, `apt install libegl1 libgl1`; avval `python3 bg.py`.
- Subtitr (namuna `fx.py` karaoke): qutisiz, oq qalin harf + tush kontur, markazda y 1425, 1-2 teng qator, aytilayotgan so'z sariq va sakraydi. Qora quti ichidagi subtitr yoqmaydi.
- **2D ning yangi avlodi** (granata, tank, kolt): `src/reel2d.py` (sahna, kamera, subtitr, teg, bosqich chizig'i, Ilm Afzo, olov/tutun), `src/arm2d.py` (mushakli, bukiladigan qo'l: SOLDIER, TANKER, COWBOY; `arm` + `wrap` = buyumni o'rab ushlash), `src/reelmix.py` (ovoz+tovush miksi), `src/cover2d.py` (muqova), `src/finish2d.sh`, `src/page2d/` (topshirish sahifasi). Yangi Reels shu bilan boshlanadi.
- `films/granata/` (77 s), `films/tank/` (82 s), `films/kolt/` (85 s), tojikcha, tugagan: `obj.py` buyum va fon, `film.py` sahnalar, `audio/mix.py`, `render.sh` (~4 daqiqa), `cover.py`, `podpis.txt`, `SSENARIY.md`. Har filmga boshqa fon, boshqa qo'l, boshqa ovoz.
- **`films/tank/` 2-nashr = hozirgi eng yuqori 2D uslub** (egasi: "Ana shunaqa degandim men"). `t72.py`: "chizg'ich" `R(x,y,z)` (sm) bilan perspektiv 2D chizma, `cam()` istalgan burchak/zum, `tank34`, `scene`; `parts.py`: motor, avtomat, ekipaj, kesim, `claw` (temir qo'l), `pull` (yulish fizikasi), snaryad, tovuq; `film.py`: bitta uzluksiz kamera yo'li (`CK` jadvali). 3D render/dvigatel ISHLATILMAYDI, detal to'liq chiziladi.
- **Ikki uslub, ikki skill** (`skills/`, akkauntga ham saqlanadi): "2D animatsiya ikkinchi versiya" = AK-47 va Kolt (bosqich chizig'i, nom yorlig'i, rangli kesim; eng tushunarli); "2D animatsiya 3-versiya" = tank (perspektiv chizma, uchuvchi kamera, yulish). "Kulgili 2D" ga tegilmaydi. Yaratish: skill ichidagi `kit/`.
- **Skill topshirish**: `python3 skills/pack.py <papka>` bitta zip yasaydi (skillar + `BUYRUQ.md`; egasi zipni chatga tashlaydi). `.plugin` fayl egasida ishlamadi. Har yangi skillni Google Drive "skills" papkasiga (id `1vtKBKI7vFpFoXF5ORyKit8nW_XaJVHe2`) kategoriya papkasi bilan qo'y ("2D animatsiya" bor); fayl 7 MB dan kichik bo'lsin.
- **Tank filmining kamchiligi** (egasi aytdi): sahna va sxema kam, vizual tushunarsiz. 3-versiyada har gapga o'z ko'rinishi, har qismga 4 bosqich (qayerda, chiqarish, ichida qanday ishlaydi, natija), ovozsiz ham tushunarli bo'lsin.
- **Tushuntirish kamera bilan, UI bilan emas**: kamera egri uchib boradi, o'sha joyda ichi ochiladi (yorug' chiziq `WIPE`). Dumaloq oyna, bosqich hisoblagich, HUD yo'q.
- **Qismlar yulib olinadi** (hamma kelajak videolarda): qo'l eplasa qo'l, eplamasa temir qo'l; 2-3 marta tortadi, keyin uziladi, tovushi bilan; biri tez, biri sekin. Diktor buni aytmaydi.
- Ovozga sun'iy pauza qo'shma, kadr hech qachon qotmasin; portlash gap ostida pasaysin (`finish(dk=.68)`). Sanagich 666 ni ko'rsatmasin (20 talab sana).
- Render bo'lak-bo'lak (`films/tank/render.sh`, 24 bo'lak, `.ok`): mashina o'chsa davom etadi. ~25 daqiqa.
- Egasi "норинҷак" emas, "граната" deyishni xohlaydi; asl nomlar (Чека, Ударник, Торсион) aytiladi, keyin sodda izoh.
- Chizish saboqlari: `shape` matnida juda kichik son (6e-15) xato beradi, `round` qil; `rect` radiusi yarim kenglikdan kichik bo'lsin, aks holda shakl yo'qoladi.
- **Ilm Afzo hamkor belgisi** Reelsda boshidan oxirigacha: logo + 3 qator tojikcha matn, chapda, o'rtadan sal teparoq, 40 % xira (`fx.py` ilmafzo, `assets/ilmafzo_white.png`); podpisda "Амбассадор: @ilmafzo". To'liq kit Drive'da.
- 2D saboqlar: birinchi kadrda qahramon ko'rinib tursin (bo'sh kadr yo'q); render oldidan `still` bilan hamma sahnani ko'r; ElevenLabs matnga aylantirish ham pulli (86 s = 453 kredit), oldin narxini ayt.
- `README.md`: buyruqlar. `FILM_PLAN.md`: ishlab chiqarish kundaligi (tarix).
- Yangi film: umumiy dvigatel `src/` da qolsin, filmning o'z sahna/ovoz/matnlari `films/<nom>/` da bo'lsin.

## Tez boshlash
```bash
pip install bpy numba scikit-image opencv-python-headless scipy numpy pillow   # Python 3.13, bpy 5.3.1
cd src && python3 library.py unpack            # 3 soniya: library/ -> cache/
python3 export_lib.py ../out s28               # tayyor .blend fayllar (docs/KUTUBXONA.md)
```

## Mashina haqida saboqlar
- GPU yo'q, 4 yadro. 1280x720, 8 namuna + OIDN, soatiga ~125-135 kadr. Avval bir necha kadr o'lchab, vaqtini ayt.
- Navbat tugab, kuzatiladigan fon buyrug'i qolmasa, mashina ~6 daqiqada uxlaydi va render to'xtaydi: `bash src/awake.sh <kadr>` ni run_in_background bilan (timeout 7200000) yoqib qo'y, tugasa yangila.
- Render `guard.sh` orqali: o'chib qolsa davom etadi, tayyor bo'laklarni `store/` ga saqlab push qiladi.
- Ulagich orqali Google Drive'ga bitta fayl ko'pi bilan ~7 MB. Bu sessiyalardan GitHub Release yaratib bo'lmaydi.
- Tayyor video shaxsiy artefakt sahifada topshiriladi: tepada 360p, pastda asl fayl, 0-100 % to'ladigan bitta tugma (`src/page/build.py`). Bir chaqiruvda 64 MiB, versiyada jami 256 MiB; birinchi bo'lak `.mp4`, qolgani `.bin`; keyin `downloads` ruxsatini e'lon qil.
- Ovozni quloq bilan eshitib bo'lmaydi, telefonda sinab bo'lmaydi: buni ochiq ayt.
