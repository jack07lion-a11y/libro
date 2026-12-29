---
name: reshotka-1-animatsiya
description: "Reshotka +1 animatsiya: Jasurbekning klassik 2D so'zsiz multfilm uslubi ('Eshik' va 'Quduq' darajasi) - har kadr yangidan chizilgan siyoh rasm, ichida suyak va bo'g'im, kino kamera, chuqur mimika, tabiiy tovush va sahnaga yozilgan (shablon bo'lmagan) musiqa. Egasi 'Reshotka', 'Reshotka +1', 'Quduq uslubi', 'Eshik uslubi' desa yoki so'zsiz klassik 2D film, adabiy asardan sahna so'rasa ishlat."
---

# Reshotka +1 animatsiya

"Reshotka +1" shunchaki nom (topish oson bo'lsin). Ichida ikki tayyor ish bor: **Eshik** (39 s) va **Quduq** (130 s). Ular **sifat o'lchovi, qolip emas**: har safar yangi qahramon, yangi voqea, yangi musiqa.

## 0. Avval Google Drive
1. Drive'da `skills` papkasi ichidagi `Reshotka +1 animatsiya` papkasini qidir (`title contains 'Reshotka'`).
2. U yerda shu skillning zip'i yangiroq bo'lsa (ichidagi `VERSIYA`), o'shani ol va shuni ishlat.
3. **Drive ishlamasa yoki topilmasa to'xtama va so'rama**: shu papkadagi fayllar yetarli. Kod ham ochilmasa, `references/uslub.md` dagi qoidalar bilan dvigatelni qaytadan yoz. Uslub shundan olinadi, fayldan emas.

## Egasi bilan gaplashish
O'zbekcha, lotin, qisqa, texnik so'zsiz. "Shef". Boshlagach savol bilan to'xtatma. Pulli ovoz/musiqa oldidan narxini ayt. Ovozni eshitib bo'lmasligini va telefonda sinalmaganini ochiq ayt.

## Ish tartibi
1. **Syujet.** Klassik adabiyotdan (Sa'diy, Hofiz, Rumiy, Navoiy) bitta sahna; shoirlar qahramon emas. Manbani qidirib tekshir. Payg'ambar va muqaddas shaxslarni tasvirlama. O'zing nima qo'shganingni ayt. Bir jumlada ma'nosi bo'lsin, so'zsiz tushunilsin.
2. **Sahnalar jadvali:** har biriga nom, soniya, kamera, o'yin, tovush.
3. **Kadr varag'i** (`film.py sheet`): har sahnadan kalit kadrlar. Ko'r, tuzat, egasiga ko'rsat.
4. **Harakat tekshiruvi:** tayyor bo'lakdan ketma-ket kadrlar (`ffmpeg ... tile`).
5. **Ovoz:** avval tabiiy tovush, keyin musiqa; har biri aniq kadrga.
6. **Render, yig'ish, butun filmni 36 kadrli varaqda yana ko'rish**, keyin topshirish: shaxsiy sahifa (kichik nusxa tepada, asl fayl tugma bilan; `scripts/quduq/page/`).

## Kod
```bash
pip install skia-python opencv-python-headless scipy numpy pillow mido      # ffmpeg ham kerak
bash scripts/setup.sh                      # tovushlarni ochadi: assets/sfx/*.wav
cd scripts/quduq && python3 film.py list && python3 film.py sheet /tmp/k.png "tomchi:2.6,berdi:3"
bash build.sh /tmp/quduq_out ../../assets/sfx          # ~8 daqiqa, 4 yadro, 1920x1080
cd ../eshik && bash build.sh /tmp/eshik_out ../../assets/sfx   # fluidsynth + fluid-soundfont-gm kerak
```
Yangi film: `scripts/quduq/` ni yangi papkaga ko'chir; `tana.py` (odam, it), `olam.py` (muhit) asos, `film.py` va `sound.py` yangidan yoziladi. Yangi qahramon: kiyim, bosh shakli, yuz, rang boshqacha.

## Sifat eshigi (topshirishdan oldin, hammasi "ha")
- Yuz hech bir muhim lahzada qo'l, bosh kiyim yoki buyum bilan to'silmaganmi?
- Qo'l ushlayotgan narsaga haqiqatan tegib turibdimi? Oyoq yerda sirpanmaydimi?
- Soya yerda yassimi? Quduq, ustun kabi narsalar to'g'ri tartibda (kim kimni to'sadi)?
- Har harakatda tayyorlanish, oshib o'tish, ortdan ergashish bormi?
- Qo'shni sahnalar rakursi boshqacha; kamera sababli harakatlanadimi?
- Tovush har harakat bilan mosmi; jimlik joylari qoldimi; musiqa halqa emasmi?
