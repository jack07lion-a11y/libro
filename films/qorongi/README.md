# Qo'rqoq tog' (so'zsiz, 30 s, 16:9): syujet tasdiqda

**Fikr:** qorong'idan qo'rqqan mitti undan ming marta katta, lekin undan ham qo'rqoq maxluqni topadi.
Bitta joy, ikki qahramon, bitta hazil, bitta mehr. Odam yo'q, gap yo'q: hammasi ko'z va harakatda.

| s | Kadr | Nima bo'ladi | Tovush |
|---|---|---|---|
| 0-4 | keng, orqadan | Tun. Yong'oq qalpoqli Mitti fonar bilan junli "tepalik"ka chiqadi | shamol, mayda qadam |
| 4-8 | o'rta | Silliq qora "tosh"ga o'tirib, yengil tortadi. Fonar lipillab o'chadi | "tiq", jimlik |
| 8-12 | o'sha kadr | Orqasida ikkita ulkan ko'z ochiladi. Mitti sezmaydi: "tosh" iliq va ho'l, paypaslaydi | og'ir nafas |
| 12-16 | yaqin | Qotib qoladi. Faqat ko'zi sekin orqaga buriladi. Yutinadi | "g'ulq" |
| 16-20 | ro'para | Bahaybat unga g'ilay bo'lib qaraydi. Boyqush sayraydi: BAHAYBAT qo'rqib, panjasi bilan ko'zini yopadi | boyqush, yer titrashi |
| 20-25 | yaqin | Mitti hayron, keyin tushunadi. Burnini silaydi. Bahaybat aksiradi | aksa |
| 25-30 | juda keng | Junidan minglab yaltiroq qurt uchib, vodiyni yoritadi. Butun tog' u ekan; ikkalasi yonma-yon | royal, torlar |

`hero.py`: asosiy kadr, `python3 hero.py out.png 1600 32 1 [y]` (`y` = yaqin kadr). Tuk: numpy + Blender hair curves, tayyor modelsiz.
Saboq: realistik odam yuzi bizda qo'g'irchoqdek chiqadi; junli, katta ko'zli maxluq va makro nur esa kino darajasida chiqadi.

## Harakat sinovi (6 s) tayyor
`shot.py` → `smooth.py <kadrlar> <chiqish>` (miltillashni kamaytiradi, 26 s) → `sound.py` → ffmpeg. 144 kadr, 1280x720, 5 namuna, ~35 s/kadr. To'liq 30 s film egasining tasdig'ini kutmoqda.
