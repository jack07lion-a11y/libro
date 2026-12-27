# Bilolbek vs DLS Ismoilov (kulgili 2D, 9:16, faqat o‘zbekcha)
Holat: TUGAGAN, 178 s, 1080x1920, 30 kadr/s.
- `kit.js`: chizish dvigateli (personaj, stadion, karta). `scenes.js`: 28 sahna, vaqt funksiyasi. `page.html`: brauzerda chizadi.
- `NODE_PATH=$(npm root -g) node board.js && python3 sheets.py`: storibordni qayta chiqaradi.
- `ovoz.txt`: ovoz matni. Ismoilovning haqiqiy ovozi taqlid qilinmaydi.

## V2 chizish (egasi so‘radi: klassik kino-multfilm darajasi)
Syujet va 28 kadr tasdiqlangan; `kit.js` uslubi eskirdi, kadrlar `v2/` usulida qayta chiziladi.
- `v2/draw.js`: siyoh kontur (o‘zgaruvchan qalinlik), yuz 3/4, ko‘z, soch, mushakli qo‘l-oyoq, kaft, yorug‘lik hoshiyasi, bo‘yoq fon.
- `v2/test.js`: 4 sinov kadri. `node shot.js T1 T2 T3 T4`, harakat: `node anim.js 0..3`. 1080x1920, 4 oqimda ~3 kadr/soniya.

## Tayyor film (`film/`)
Tartib: `film/ovoz.py` (ovoz + lab, `SPD` tezlik) -> `node film/render.js bg` (fonlar) -> `node film/hisob.js` (hamma kadrda xato bormi, 10 s) -> `film/render.sh` (~12 daqiqa, 4 oqim) -> `python3 film/sakrash.py` (sakrashlar) -> `python3 film/miks.py` -> `film/yig.sh` -> `sahifa/build.py`.
- Lab: ElevenLabs so'z vaqtlari ichida tovushma-tovush moslash; `mouthV` (rig.js) 7 o'lchamli og'iz. m/b/p da to'liq yopiladi.
- `rig.js`: `man(sp,p)` istalgan holatdagi odam (qo'l-oyoq IK), `KP` kalit holatlar. `film.js`: 28 sahna, harakatlar `c.w('so'z')` vaqtiga bog'langan.
- Skrinshotlardagi ruscha yozuvlar `rasm_uz.py` bilan o'zbekcha qilingan.
- Saboq: render oldidan har doim `hisob.js`; qo'l yelkaga juda yaqin kelsa chizma buziladi (IK da eng kichik masofa bor).
- Stadion olqishi Drive kutubxonasida yo'q, fon uchun `audio/sfx/host.mp3` ishlatilgan.
