# AMIR TEMUR: film ishlab chiqarish rejasi (uzilib qolsa, shu yerdan davom etiladi)
Foydalanuvchi talabi: 16:9 to'liq ekran (qora chiziqsiz), 2560x1440, 24 k/s, H.264 15 Mbit CBR; har piksel path tracing (Cycles).
Eng muhimi animatsiya: yerga tegish aniq, go'sht/yol/dum/kiyim/plash/qurol inersiyasi, suv va aks, o't-bulut-olov tirik, har navkar o'zicha,
yuz mimikasi, barmoqlar, ko'z hissiyoti, lab sinxroni. Imzo (sign.py) har kadrda, k~.75. Oxirida title.py. "Kuch" bir marta (raw/temur_qari 11.3 s dan).
Savol berilmaydi; foiz, qolgan soat va namunaviy kadrlar yuborib turiladi. To'xtasa: src/run_film.sh qayta ishga tushiriladi.

## Texnik qaror
- Kadrlar 1280x720 da ~8 spp + OIDN, keyin 2x kattalashtirish + detal; 2736 kadr, ~17-23 soat (4 yadro).
- `src/film.py`: har sahna = build() + step(t). Harakat t ning funksiyasi (istalgan kadrdan davom ettirsa bo'ladi).
- Ot: extras.gallop, tezlik v = 2*amp/(S*STRIDE), shuning uchun tuyoq yerda sirg'almaydi; audio/cues.json bilan bir vaqtda.
- Odamlar: x_*.npz dagi bo'g'imlardan suyak va vazn (LBS), Pose(t) ga o'tkaziladi.
- Yuz: og'iz choki qirqiladi, jag'/lab/qosh/qovoq maydoni; ovoz to'lqinidan viseme.

## Holat (davom ettirish uchun)
- Harakat: src/film.py (dunyo), scenes.py (rejissura), motion.py, faces.py, antrig.py. Bitta kadr: `python3 render.py s04 1280 8 <papka> 41 42`.
- To'liq render: `cd src; setsid nohup bash guard.sh &` (tayyor kadrlar o'tkazib yuboriladi). Foiz: `python3 progress.py ../frames`.
- Harakat tekshiruvi: `python3 motioncheck.py s23`. Chop etish: `python3 print.py ../frames s04 seg/s04.mp4`; bitta kadr: `print.py ../frames s04 still 41 out.jpg`.
- Oxirida: bosh qism (0-2.5 s, "Rivoyat qilurlarki..."), 29 sahna, title/ (5.8 s dan), listen/5_film_ovozi_toliq.mp3; CBR 15 Mbit. Tugagach soatlik vazifa trig_01XqBurp5pE2kfjkgHeJn9GC o'chiriladi.

## Topshirish (foydalanuvchi buyrug'i)
- Tayyor film shaxsiy artefakt sahifasida: tepada darhol ochiladigan 360p ko'rish nusxasi, pastda ASL video (2560x1440, 15 Mbit CBR, ~214 MB) uchun bitta "Yuklab olish" tugmasi, 0% dan 100% gacha to'ladi, uzilsa davom etadi.
- Asl fayl 4 MiB bo'laklarda (bir chaqiruvda 64 MiB gacha, versiya jami 256 MiB gacha). Namuna: 3d-animatsiya-3-versiya skill, assets/page/build_page.py va index.html. Sahifa matni o'zbekcha lotin.
- Bo'laklar qayta yig'ilganda asl fayl bilan sha256 bir xilligini tekshirish. Foydalanuvchiga savol berilmaydi.

## Muhim: mashina uxlab qolmasin
Navbat tugab, hech qanday kuzatuvchi (harness) fon buyrug'i qolmasa, mashina ~6 daqiqada o'chadi va render to'xtaydi.
Har navbat oxirida `bash src/awake.sh` ni run_in_background bilan, timeout 7200000 da yoqib qo'yish SHART. U tugashi bilan yangisini yoqish kerak.

## Sayqal (100 % dan keyin, yig'ishdan oldin)
- s14: qo'l dastani to'liq o'rasin, tirnoqlar ko'rinsin.
- s29: podshoh terisi biroz silliq (mumdek); teri g'ovagi va ko'proq namuna (spp) bilan qayta chizish; yoqa yonidagi teri bo'lagini tekshirish.

## Foydalanuvchi buyrug'i (26-dekabr): JIM ishlash, limit tejash
50 % (1338 kadr) bo'lguncha hech narsa yozma, tekshirma. Kuzatuvchi tugasa, faqat `awake.sh 1338` ni qayta yoq. 50 % da bir marta yoz.

## Holat (26-dek, 15:45)
s14 (qoʻl) va s29 (teri) tuzatildi, qayta chizilyapti; eskisi frames/old da. Sahifa: src/page/build.py + template.html (sinalgan). Bosib chiqarish: assemble.py print ../frames (fonda, seg/print.log).

**Holat (26 dekabr):** film tayyor, tekshirildi va sahifaga joylandi.
