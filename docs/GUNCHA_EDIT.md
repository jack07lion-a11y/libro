# G'uncha edit (12 s, 9:16, tugagan)
Egasining G'uncha qahramoni tog' cho'qqisida, musiqa zarbiga qo'yilgan "velocity edit". Birinchi yuborilgan video (shamol tegirmoni) o'lchov bo'lgan: kesish kadrlari aynan o'sha.
Topshirildi: artefakt `1465e46f-42d2-408e-8bbb-34f27c9c8171`, 1080x1920, 30 kadr/s, 25 Mbit, 38 MB.

## Fayllar (`films/guncha_edit/`)
- `edit.py`: 20 kadr, `CUT` zarblar, kamera, pozalar, `SIG` (sigma yuzi qaysi kadrda). `poses.py`: pozalar, `sigma()`. `props.py`: qora ko'zoynak, tilla zanjir.
- `summit.py`, `summit_g.py`: cho'qqi, bulut dengizi, tog'lar, uch osmon (gold, dusk, blue). `sim.sh`: quloq, dum, yung (8 soniya).
- `r.py`: render. `post.py`: chaqnash, silkinish, ko'z ichidan chiqish, rang. `guard.sh`, `watch.sh`: uzoq render. `finish.sh post`, `finish.sh enc`: yig'ish va sahifa.
- `store/sNN.mkv`: effektsiz toza kadrlar, sahnalar bo'yicha. Pastdan chiqish (a0047-54) va ko'z ichidagi (e0073-81) yordamchi kadrlar saqlanmagan: kerak bo'lsa `r.py 0:1:1 papka 10 1080 200000 x` qayta chiqaradi (~10 daqiqa).
- G'uncha modeli Google Drive paketida; `code/` ichida `model.py`, keyin `export.py 200000`. Yo'li `GUNCHA_CODE` va `GUNCHA_WORK` orqali beriladi (`gpath.py`).

## Saboqlar
- 1080x1920, 10 namuna, OIDN: kadr 20-70 s, 379 kadr 3 soat 50 daqiqa.
- Tez kadrlarda 6 namuna yetadi. Yung uchun yorug'lik faqat qahramonga ulansin (light linking), aks holda qoya oqarib ketadi.
- Yaqin planda ko'z yumish xunuk chiqadi. Lab oldinga chiqqanda tishlarni ichkariga olish kerak.
- Instagram uchun: donadorlik yo'q, yuqori bitreyt, fon ozgina xira.

## Nomi va qayerda saqlangan
Egasi buni **"Aylana edit"** deydi (velocity, bit, zarb, tryaska, sigma edit ham shu). Skil: `skills/aylana-edit/`. Drive papkasi `11Uf7JzR0ctBjRM4OiYhxJdvnvCvmHOAS`: yengil video, muqova, musiqa, podpis, teglar, kod, asl video 6 bo'lakda. Muqova: `cover.py 1080 48`, keyin `cover_text.py chiqish.jpg 700` (shrift `Anton-Regular.ttf` shu papkada).
