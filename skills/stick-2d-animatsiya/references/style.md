# Uslub: o'lchamlar va saboqlar

## Rasm
- Kontur hamma joyda bir xil qalin, qora, uchi yumaloq: 1080 kenglikda umumiy planda 10-15 px, yirik planda 24-30 px. Dvigatelda `LW=11.5` va kamera kattalashtirishi buni o'zi beradi.
- Teri sof oq, soyasiz. Kiyim tekis rang. Fon esa hajmli: gradient, notekis cho'tka chiziq (`rough`), nur, bo'yoq donasi, qorong'i chetlar. Shu qarama-qarshilik uslubning yarmi.
- Fon chizig'i jigarrang-qora va personajnikidan ingichka. Personaj atrofida fon tinchroq bo'lsin.
- Matn tepada, oq, qora kontur, kichikdan sakrab chiqadi.

## Harakat
- Rasm cho'zilmaydi: nuqtalar egiladi, kontur qayta chiziladi. Har yangi chizmada chiziq sal boshqacha.
- Poza jadvali: 2 kadr teskari tayyorlanish → .40 → .84 → 1.10 (o'tib ketish) → 1.045 → .975 → 1. Bosh 1 kadr kechikadi, panja 1-2 kadr.
- Poza orasi 8-14 kadr; gap ichida har urg'uga yangi poza. Jim turganda ham sekin nafas.
- Qo'l yelka atrofida YOY bo'ylab yuradi, tirsak ko'rinadi, uzunligi o'zgarmaydi. Tez harakatda 1 kadr surkalma.
- Takroriy ish (siltash, aralashtirish, qaltirash): pozaga `fx=lambda p,t,f`.
- Kamera: kesish, 5-7 kadrda tez yaqinlashish, zarbada `shake`. Har sahnada 1-3 foiz sekin yaqinlashish.
- Fizika: og'irlik g = 4-7 px/kadr², sakrashda tezlik x.4-.8, urilganda yassi, uchganda cho'ziq. Chayqalish kichraygan sari tezlashadi, har tegishda tovush.

## Yuz
- Ko'z har doim nimagadir qaraydi (`gx,gy` -1..1). Qosh har pozada alohida (`bl,br`=(ko'tarilish, qiyalik)); g'azab +qiyalik, qo'rquv -qiyalik. Bir qosh baland = shubha.
- Lab ovozdan 1 kadr oldin ochiladi. M da yopiladi. Kuchli unlida bosh ozgina ko'tariladi (dvigatel qiladi).
- Hayrat: `tiny` + `GASP` + qo'llar boshda. Yolg'on kulgi: `happy` + `GRIN` + `sweat`.

## Tovush
- Har ko'rinadigan harakatga tovush: siltash, urilish, tushish. Muhit doim past ovozda bor. Kuy kulgidan oldin to'xtaydi.
- Miks -14 LUFS, cho'qqi -2 dan past (`Mix.finish` qiladi).

## To'langan xatolar
1. Ingichka, bitta egri "sosiska" qo'l va mayda panja: egasi rad etgan. Faqat `cast2` qo'llari.
2. Panja buyumni to'sadi: buyumni o'z o'qi bo'ylab 40-80 px surib chiz.
3. Oq tuz, bug', yozuv yuz ustiga tushsa teshikdek ko'rinadi: bug'ni qahramon ortida, oq zarrani konturli chiz.
4. Bosh juda katta: ko'tarilgan qo'l |dx| ≥ 110 bo'lmasa ortida yo'qoladi, yoki `fl/fr=2`.
5. Buyum qo'l bilan oldinda ko'rinsin desang `mid` va `fl=fr=2`; oldingi buyum (stol, qozon) personajdan keyin chiziladi.
6. Rang 6 xonali bo'lsin (`#ffffff`). `clip` va kontur: avval to'ldir, clip ichida naqsh, keyin kontur.
7. Butun filmni ko'rmasdan topshirma: xatolarning ko'pi faqat varaqda ko'rinadi.
8. Sarlavha yoki yozuv yuzni yopmasin: muqovani yig'ib, albatta ko'r.
9. Kamera zaxira fondan chiqib ketsa cheti chiziq-chiziq bo'ladi: `plates` dagi zaxirani (pad) 1.25-1.4 qil.
10. Yuz oldidan o'tadigan mayda narsani kichikdan boshlab kattalashtir.
11. To'liq jimlik (1-2 s) keyingi tovushni ikki baravar kuchli qiladi.
