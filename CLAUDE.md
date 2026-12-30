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

- Tushuntiruvchi videolar (egasining talabi): avval obyektning o'zi ko'rsatiladi, keyin katta realistik simulyatsiya, oxirida **boshqacha** simulyatsiya va ovozlar. Asbob narsaga mos (atomga pinset, boltga kalit). Video qilishdan oldin har mavzudan 3 kadr ko'rsatib tasdiq ol. Namuna: `films/v3/kit/films/bomba/` (2D, `toon.py`).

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
- **Videolar ro'yxati (egasining doimiy talabi):** har yangi videodan keyin Google Drive "Z Projects" papkasidagi jadvalga (ID `1hQBO8Ql58Gl9bAXw-XA6KdUH-N8gfm_Ef7ZdzEgK5QI`) qator qo'sh: №, sana, video nomi, kanal (Z Projects), davomiyligi (soniya), ElevenLabs krediti, holati, havola.
- Tushuntiruvchi video saboqlari: boshida portlash/sinov qisqa (~2 s); qismlar avval tashqaridan, keyin ichkaridan, birma-bir ("bu shu ishni qiladi"); sahna ko'p; oxirida boshqacha va ovozi baland sinov. Dvigatel: `films/v3/kit/src/core.py` (+`fx.py`, `align.py` bepul so'z vaqtlari, `mksubs.sh`, `check.py`, `deliver.sh`). Namunalar: `films/v3/kit/films/{bomba2,samolyot,kema,mashina}`.

## "Ilm video" (bu narsa qanday ishlaydi)
- Yo'riqnoma Google Drive hujjatida: "Ilm video" (ID `1SB7O8WW4RapGx1clYAQYrzcj21AqDAEJEZDgp88Z9Xs`), 2-versiya. Har ish oldidan o'shani o'qi.
- Skill yangilansa: eski nusxa "skills/Ko'hna skillar (arxiv, ISHLATILMAYDI)" papkasiga (ID `1W29IL_HHvnL7g0JG-7Vww4ninazcXywR`), yangisi o'sha hujjatning o'ziga. Faqat yangisi ishlatiladi.
- Majburiy: boy, blur qilingan tirik fon; har bir obyekt aniq chizilgan; asbob qismni to'smaydi; har qismning tabiiy tovushi; oxirida interaktiv savol.
- Namuna: `films/v3/kit/films/kompyuter/` (`bg.py` fon, `art.py` qismlar, `storib.py`).
- Kompyuter videosi tayyor (97 s, 1080x1920, 60 fps, 15 Mbit CBR, 749 kredit): `film.py` (animatsiya; `still`, `render n k`), `audio/mix.py`, `finish.sh`; sahifa `src/page2d/build.py`. 4 yadroda render ~8 daqiqa, yig'ish ~5.
