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

## Stick 2D uslubi (muhim)
- "Stick 2D" deyilsa: `skills/stick-2d-animatsiya/SKILL.md` ni o'qib, aynan shunday qil. Nomi shunaqa, lekin chiziqli odam EMAS: oq personaj, qalin qora kontur, jonli mimika ("Uyda to'p o'ynama!"). Uslubni hech qachon o'zgartirma; Reshotka/Eshik/Quduq boshqa uslub.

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

## Fotima filmi ("Professor Fotima", 9:16, 4 daq 32 s, Stick 2D)
- `films/fotima/`: heroes.py, sets.py, turn.py (personajni burish: yon, 3/4, orqa; `yaw`), board.py (41 kadr), anim_lib.py + film.py (harakat), sound.py (miks), cover.py, page.py.
- Render: `OUT=papka python3 film.py video` (4 yadro, ~10 daqiqa), `python3 sound.py`, keyin ffmpeg bilan birlashtirish, `python3 page.py $OUT`. Ko'rib chiqish: `python3 film.py sheet 7 8`.
- Burilish kerak bo'lgan har yangi Stick 2D ishda `turn.py` usulini ishlat (egasi so'ragan).

## Kredit hisobi (MAJBURIY)
- ElevenLabs'da kredit ketadigan har ishdan oldin `skills/elevenlabs-kredit/skills/elevenlabs-kredit/SKILL.md` ni o'qib bajar: "Jasurbek yoki Jumanazar?" ikki marta so'raladi (AskUserQuestion, 2 savol), ish tugagach sarf Drive "ElevenLabs kreditlari" papkasidagi hujjatga yoziladi.
