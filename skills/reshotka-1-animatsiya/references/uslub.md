# Uslub va dvigatel (kodsiz ham qayta yasash uchun)

## Chizish
- Vektor shakllar (skia), 1920x1080, 24 k/s. Personaj **ikkitalik** (12/s), tez harakatda **birtalik** (24/s), kamera doim 24.
- Har chizma yangidan: siyoh kontur qalinligi o'zgaradi va ozgina titraydi; yumaloq hajm: asos rang + bitta soya shakli + yorug' chet.
- Tayyor bo'lak aylantirilmaydi: bosh va tana har burchakda yangi kontur bilan.
- Yakuniy ishlov: issiq havo titrashi, yorug'lik yoyilishi, chet qorayishi, qog'oz donasi. Vaqtga qarab palitra (tush, kech tush, shom).

## Tana
- Ichida **haqiqiy 3D suyak** (sm; X o'ng, Y tepa, Z tomoshabin), qo'l-oyoqda teskari kinematika (IK): nishon beriladi, tirsak/tizza o'zi bukiladi. Kamera (joy, nishon, burchak, qiyalik) orqali 2D ga tushiriladi, ustiga siyoh.
- Qo'l panjasi: 4 barmoq x 3 bo'g'im + bosh barmoq; bukilish va yoyilish alohida. Narsa ushlaganda qo'l dunyo nuqtasiga mahkamlanadi.
- Oyoq: tovon, uch, tizza; yurishda qadam fazasi masofadan hisoblanadi (sirpanmaydi). Og'irlik: chanoq tushadi, gavda bukiladi, tortganda butun tana orqaga.
- Yuz: qosh ichki va tashqi uchi alohida, qovoq yuqori va pastki, qorachiq yo'nalishi va kattaligi, og'iz ochiqligi, tabassum, kenglik, lab cho'chchayishi, til, mo'ylov bilan soqol birga; ho'l ko'z, titroq, ter, yutinish.
- Kiyim va soch kechikib ergashadi (shamol, inertsiya). It: quloq, dum, til, hansirash, qovurg'a.

## Aktyorlik
Har lahza: kalit holatlar (vaqt, davomiylik, holat, silliqlash). Turlari: `io` yumshoq, `ant` avval teskari, `back` oshib qaytish, `in/out`. Ko'z boshdan oldin, bosh tanadan oldin buriladi. Burilishda ko'z yumiladi. Qaror oldidan pauza va nafas.

## Rejissura
- Yirik kadr faqat his uchun; keng kadr yolg'izlik uchun. Past rakurs qiyinchilik, tepadan ojizlik.
- G'ayrioddiy nuqtalar: quduq tubidan, suv ostidan, oyoq yonidan, suvdagi aks. Ma'no rasm bilan (aks: avval o'zi, keyin it).
- Zarbada kamera silkinadi; horg'inlikda qiyalik (roll).

## Tovush
- Fon (shamol, chirildoq) joyga qarab o'zgaradi; har qadam oyoq tekkan kadrda; nafas, mato, arqon, g'ichirlash, yutinish, it.
- Musiqa **o'zimiz yozgan**, sintezda (nay: nafas shovqini, sirg'alish, titroq; setor: tor tebranishi; doira), sharq maqomi (mikrotonlar), erkin ritm, siyrak, aktyorning harakatiga javob. Muhim joyda butunlay jim. **Egasi shablon musiqani yoqtirmaydi.** Tayyor fon kuyi qo'yma.
- Balandlik: o'zgarmas kuchaytirish + cho'qqi cheklagich (taxminan -15.5 LUFS). `loudnorm` sokin joyni ko'tarib yuboradi, ishlatma.

## Saboqlar (xatolar)
- Qo'l va salla/tutqich yuzni to'sdi: qo'lni yonga chiqar, boshni kameraga bur.
- Ustun quduq oldida chizilgan: chuqurlik tartibini tekshir.
- Soya yerda turib qolmadi: qalinligini rakursga qarab yassila.
- Skia shakl qo'shishda kamdan-kam yiqiladi: xatoni ushla. Tasodif urug'i manfiy bo'lmasin.
- Katta renderdan oldin hamma sahnadan kadr ko'r; tayyor videoni yana ko'r (kichik nuqson faqat shunda ko'rinadi).
