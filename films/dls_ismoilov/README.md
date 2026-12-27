# Bilolbek vs DLS Ismoilov (kulgili 2D, 9:16, faqat o‘zbekcha)
Holat: storibord tayyor, tasdiq kutilmoqda. Keyin ovoz, tovushlar, render.
- `kit.js`: chizish dvigateli (personaj, stadion, karta). `scenes.js`: 28 sahna, vaqt funksiyasi. `page.html`: brauzerda chizadi.
- `NODE_PATH=$(npm root -g) node board.js && python3 sheets.py`: storibordni qayta chiqaradi.
- `ovoz.txt`: ovoz matni. Ismoilovning haqiqiy ovozi taqlid qilinmaydi.

## V2 chizish (egasi so‘radi: klassik kino-multfilm darajasi)
Syujet va 28 kadr tasdiqlangan; `kit.js` uslubi eskirdi, kadrlar `v2/` usulida qayta chiziladi.
- `v2/draw.js`: siyoh kontur (o‘zgaruvchan qalinlik), yuz 3/4, ko‘z, soch, mushakli qo‘l-oyoq, kaft, yorug‘lik hoshiyasi, bo‘yoq fon.
- `v2/test.js`: 4 sinov kadri. `node shot.js T1 T2 T3 T4`, harakat: `node anim.js 0..3`. 1080x1920, 4 oqimda ~3 kadr/soniya.
