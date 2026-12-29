# Quduq (2D, 130 s, so'zsiz)

Sa'diy Sheroziyning "Bo'ston" dostonidagi hikoya: cho'lda bir kishi tashnalikdan o'layotgan itni ko'radi, kulohini chelak, sallasini arqon qilib suv tortadi.
Manba: https://sacred-texts.com/isl/bus/bus06.htm (saxovat bobi).

**Asl hikoyada bor:** cho'l, tashna it, kuloh-chelak, salla-arqon, suv berish.
**Bizniki:** odamning o'zi ham tashnalikdan o'lay deydi va birinchi suvni itga beradi; kuchi tugaganda it arqonni tishlab birga tortadi; ketarkan kuloh-chelakni keyingi yo'lovchiga qoldiradi, undan qush suv ichadi. Asl hikoyada payg'ambar xabar beradi: **tasvirlanmagan**.

- `tana.py`: odam va it. Ichida 3D suyak va bo'g'im (yelka, tirsak, bilak, 5 barmoqning bo'g'imlari, chanoq, tizza, to'piq, oyoq uchi), ustida har kadr yangidan chizilgan siyoh rasm. Rakurs erkin.
- `olam.py`: cho'l, quduq, arqon, kuloh, suv, soya, chang, yakuniy ishlov. Uch xil yorug'lik: `NOON`, `LATE`, `EVE`.
- `film.py`: 28 sahna (`python3 film.py list`), tekshiruv varag'i: `python3 film.py sheet a.png "tomchi:2.6,berdi:3"`.
- `sound.py`: tovushlar (vidIQ tekin kutubxonasi + sintez) va o'zimiz yozgan musiqa (nay, setor, doira; shur maqomi). Halqa yo'q: har ibora harakatga javob.
- `bash build.sh <chiqish> <tovushlar> [ovoz]`: ~7 daqiqa (4 yadro).

Qoliplardan dars: qo'l va tutqich yuzni to'smasin; soya yerda yassilansin; ikki kishi yaqin turgan yirik kadrda kim kimni to'sayotganini avval rasmda tekshir.

Sahifa: `films/quduq/page/` (`python3 page/build.py film.mp4 kichik.mp4 poster.jpg chiqish kalit`).
