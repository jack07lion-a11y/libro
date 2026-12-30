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

## Nima qayerda
- `docs/TEMUR.md`: Temur filmining to'liq pasporti (syujet, matnlar, ovozlar, uslub, xatolar va saboqlar). Temur yoki shu uslub kerak bo'lsa o'qi.
- `library/*.lib`: hamma tayyor model (93 MB). `docs/KUTUBXONA.md`: ro'yxat va ishlatish. `docs/kutubxona.jpg`: rasmli katalog.
- `src/`: dvigatel (Blender bpy + numpy, hammasi koddan). `audio/`: ovoz, tovush, musiqa, miks. `store/`: render qilingan kadrlar (siqilgan). `covers/`: muqovalar.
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
- `apps/robot_puppet/`: **Sayyoh robot** (`films/robot`, `claude/friendly-gauss-eb1f7m` tarmog'ida) kamera bilan jonli boshqariladi: yuz, qo'l, barmoq, oyoq (MediaPipe + three.js). `export_web.py` modelni `sayyoh.glb` qiladi, `python3 build.py` bitta `robot.html` yig'adi. "Robotimiz" deyilsa shu; yangi robot yasama.

## Borono (2D strategik o'yin, 16:9): boshlanish bosqichi
- **Treyler tayyor (66 s, 1080p)**: `films/borono/borono_treyler_720.mp4` (yengil nusxa). `film.py` (38 kadrlik montaj; `OUT=<papka> python3 film.py look|render [kadr raqamlari]`, to'liq render ~2 daqiqa), `film_tovush.py` (nutq, musiqa, tovush miksi; `ovoz/subs.json` subtitr va `ovoz/ogiz.json` og'iz harakatini yozadi, shuning uchun renderdan oldin yuradi), `synth.py` (koddan zarba/yurak/gumbur). Yig'ish: `$OUT/fNN.mp4` larni ketma-ket ulab `mix.wav` qo'shiladi.
- Ovozlar `films/borono/ovoz/` da saqlangan. ElevenLabs eleven_v4: naqlchi Farruh `9TwIsobDB8LwfbmaVTlt` (balandlik 0.86 + pastki qatlam), podshoh Pahlavon `BvU4zSojYIQElGEUzxTw`, ota Abadjon `b63rH61Ny1LpEnqZDAql`, Zug'um Obsidian `acrqYoDVmcpJemOxjC39` (0.70), bola Dilzoda `dQR1p9Ft6NUixxE7xn1l`. **Har narsadan bitta variant yaratiladi (generations_count 1), egasi eshitmaguncha ikkinchisi qilinmaydi.** Jami 1225 kredit (Jasurbek). Musiqa bitta maromda bormasin, vaziyatga qarab o'zgarsin; koddan faqat ishonchli tovushlar.
- Kengroq storibord (47 kadr, 192 s): `storibord.py`, varaqlar `storibord_1..6.jpg`. Kadrlar: `treyler.py`, `jang.py`, `olam.py` (ochiq dunyo `olam()`, `Cam3`), `zarba.py`. `kino.py`: qatlamli kamera, `og()` gapirayotgan og'iz. `sinov.py out.jpg "Kadr" t1 t2`: tez ko'rish.
- **O'yin qarori (egasi)**: yakka jangchi himoyasi, uzoq plan, yon ko'rinish. Qahramon **nayzakash** chapda joyida turadi, yurmaydi; ekranni sidirsa nayza otadi. Orqasida 2 nayza beruvchi (o'lmaydi), oldida 2 katta qalqonli himoyachi (uzun nayza; o'lsa tangaga yangisi olinadi). O'ngdan jirkanchlar to'lqin-to'lqin keladi: har biri boshqa shakl, tezlik, yurish, qurol. Orqada 3 parallaks qabat, har birida botlar o'zaro urushadi. Tepada jon, himoyachilar joni, tanga. Nayzakash birinchi rol, keyin boshqalari ham bo'ladi. Kadr namunalari: `nayza.py` (`python3 nayza.py <papka> [1-4]`), `nayza_1..4.jpg` (sohil, Adlan darvozasi, tun, qorli dara); egasi tanlashi kutilmoqda. Oldingi A/B namunalar (`oyin.py`) rad etilgan, faqat tugma/panel funksiyalari ishlatiladi.
- **Tasdiqlangan kadr**: `sarkarda.py` (`python3 sarkarda.py <papka>`), `sarkarda_1.jpg`, `sarkarda_qahramonlar.jpg`. Qahramon sarkarda (qizil chopon, oltin zirh, mushakli), qo'l bilan otiladigan yengil nayza; 2 himoyachi tiz cho'kib oldinroqda; plan uzoq, jirkanchlar orasi ochiq; orqada uch qabat. **Uslub o'zgarmasin**: personajlar `uslub.py` da (katta bosh, oq yuz, Stick 2D), kuch va chiroy zirh, mushak va detal bilan beriladi. Odam nisbatidagi realistik gavdani (`askar.py` dagi `man`) egasi rad etgan; `askar.py` dan faqat yordamchi funksiyalar ishlatiladi.
- **O'YIN, 1-BOB tayyor (10 uroven x 10 to'lqin, 8 qurol, 5 xo'jayin; egasi sinayapti)**: `films/borono/oyin1/web/`: `rig.js` bo'g'imli personaj, `ovoz.js` tovush, `fon.js` orqa jang (oldindan hisoblangan 113-173 s loop), `daraja.js` urovenlar `LV` va saqlash, `qurol.js` qurollar `WP`, `oyin.js` dushman kuchi `TY` va harakat, `ui.js` xarita, do'kon, barmoq (orqaga tortib otiladi, oldinga emas). Artefakt https://claude.ai/artifact/3yWNQnCcy3nRWiEj7PruGc (slug 1816071e-d46e-424c-bfa3-57573c5f03a1; `publish_files` bilan faqat o'zgargan fayl). Rasmlar `python3 oyin_eksport.py` (films/borono da): `uslub.py` va `oyin_yangi.py` (yangi maxluqlar, qurollar, 10 muhit) dan; qo'lda qayta chizma. Sinov: web ichida `python3 -m http.server 8123`, keyin `oyin1/sinov/`: `ekran.js <papka>` (hamma ekran rasmi), `telefon.js <papka>` (barmoq), `bob.js` (bot butun bobni o'ynaydi), `tezlik.js` (kadr narxi, hali yurgizilmagan). Haqiqiy telefonda tezlik o'lchanmagan.
- **SINOV TARTIBI (egasi qarori)**: o'yin qism-qism yaxshilanadi, asosiy artefakt har safar yangilanmaydi. Har mavzuga alohida shaxsiy artefakt ochiladi, nomi `Borono sinov: <mavzu>` (interfeys, bitta uroven, personaj, qirol, qurol, animatsiya...). Unda FAQAT aytilgan qism ko'rinadi va tez ochiladi: boshqa uroven, rasm va tovush yuklanmaydi. Kodi `films/borono/sinov/<mavzu>/` da, o'yinning o'z fayllari va rasmlaridan olinadi (keyin tayyor holda ko'chsin). Tuzatishlar o'sha artefaktning o'zida, faqat shu qism tekshiriladi. Egasi "tasdiqlayman / qo'sh" demaguncha `oyin1/web/` ga tegilmaydi; tasdiqlangach (bir nechtasi birdan bo'lishi mumkin) qo'shiladi, butun o'yin bir marta sinaladi va asosiy artefakt yangilanadi. Ochilgan sinovlar ro'yxati (nom, havola, holat) shu yerda yuritiladi: hozircha yo'q.
- **Tiniqlik (egasi talabi)**: rasm ekran nuqtasiga 1:1 tushadi, hech qachon pasaytirilmaydi; kichik ekranda butun son marta kattaroq (2K gacha). Tik telefonda burish kanvas ichida (`asos()`), CSS `rotate` bilan emas: egasining iPhone'ida CSS bilan burilgan kanvas xira chiqqan. Sekin qurilmada orqa jang har ikkinchi kadrda chiziladi (`orqa()`). Sinov: `sinov/tiniq.js <papka>`, tiqilishga `sinov/tiqilish.js <uroven 0-9>`. Atlas lossless webp.
- O'yin tovushlari: `oyin1/tovush/` (28 ta), musiqa `ovoz/jang_musiqa_60s.mp3`; Drive papkasi "Borono o'yini: ovoz effektlar" (id 1_qJfp2dfWKZxCReOASuy6Cq82GQocapd), nomida qayerga ishlatilishi yozilgan. 529 kredit (Jasurbek).
- **Qon va yara: doim `qon.py`** (`blood`, `jet`, `gash`, `cutarm`, `cuthead`, `fly`, `slow`): tig' tanaga kirib narigi yoqdan chiqadi, a'zo kesim yuzasi bilan uziladi, qon bosim va og'irlik bilan otilib ko'lmak bo'ladi. Oddiy dog' chizishni egasi rad etgan. Yig'indi: `zarba_sinov.mp4`.
- Tarix (egasiniki): jirkanchlar sivilizatsiya bilan tushgan, davlatsiz qit'a xalqini qirgan, keyin qabila bo'lib urushib olimlari va texnikasini yo'q qilgan; bitta sarkarda (nomi Zug'um, taklif) qabilalarni birlashtirib 100 yilda qayta kuch yig'gan; Borono bundan bexabar. Naqlchi matni "qadim zamonda" deb boshlanmasin. Dunyo ulkan open world bo'lib ko'rinsin, chizgi ko'p bo'lsin.
- Egasi qarori: 18+ (qon bor; boron qoni qizil, jirkanchniki yashil), sanoqsiz lashkar (yakka odam emas), bosh podshoh va olti o'lka qiroli o'z strategiyasi bilan. Qalin ovozli naqlchi (qadimiy ertak uslubi) boshlaydi, o'zbekcha lotin, pastda kinematografik subtitr, to'liq 16:9. Personajlar ham gapiradi; ovozlar ElevenLabs kutubxonasidan, repoda saqlansin. Musiqa ko'pi bilan 1000 kredit (qisqa loop); boshqa ovozga limit yo'q. Ovoz va video u "yarat" degach.
- `films/borono/`: heroes.py (boronlar, qabila, jirkanchlar), sets.py (joylar), board.py (15 kadrli kirish storibordi: `python3 board.py`). Uslub: "Professor Fotima" / Stick 2D (`skills/stick-2d-animatsiya/engine`). Oddiy geometrik chizishni egasi rad etgan.
- Dunyo: Borono qit'asi (boron xalqi, 250 mln, hali telefon/internet yo'q: kamon, nayza, qilich), poytaxt Adlan ("adolat shahri"), Tetis okeani; narigi qit'ani osmondan tushgan jirkanchlar egallagan, 100 yildan keyin dengiz orqali hujum qiladi. O'yin shu hujumdan boshlanadi, ma'nosi: vatan himoyasi va o'q otish san'ati.
