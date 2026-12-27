# Qalin konturli 2D multfilm uslubi (namuna tahlili + bizning dvigatel)

Namuna: 31 s, 720x1280, 30 k/s, 929 kadr (CircleToonsHD roligi, egasi yuborgan). Uslub o'rganildi, uning personajlari ishlatilmaydi.
**Skill nomi hali aytilmagan: egasi nom berganda shu fayl va `films/top/` asosida skill qilinadi.**

## O'lchangan (720 px kenglikda)
| Nima | Qiymat |
|---|---|
| Personaj konturi | umumiy planda 6-10 px, yirik planda 16-20 px, qora, uchi yumaloq |
| Teri | sof oq `#ffffff`, soyasiz; kiyim bitta tekis rang |
| Xona ranglari | `#3f301c #0e0b07 #745225 #96713a #e8b55d` |
| Ikkinchi joy (xaroba) | `#394d39 #1d2628 #556464 #838d88 #9eb6a6` |
| Fon | bo'yoqli gradient, notekis jigarrang chiziq, nur, chetlari qorong'i. Personaj tekis, fon hajmli |
| Chizma almashishi | ko'pincha har 1-3 kadrda, gap orasida 4-8 kadr ushlab turiladi |
| Yangi poza | 1 kadr cho'zilgan oraliq (smir), keyin poza, keyin ~15 kadr davomida 2-3 px sekin tinchlanish |
| Yozuv | tepada (~18 %), oq + qora kontur, 1-2 kadr kichik chiqib kattalashadi, baqiriqda yirikroq |
| Kamera | kesish + 5-6 kadrda tez uzoqlashish/yaqinlashish |

## Qoidalar
1. Rasm cho'zilmaydi: avval nuqtalar egiladi, keyin kontur bir xil qalinlikda qayta chiziladi (`cast.py: Draw`). Har chizmada chiziq sal boshqacha.
2. Poza jadvali: oraliq .52 -> o'tib ketish 1.16 -> 1.05 -> .955 -> 1. Bosh 1 kadr kechikadi. Pozadan 2 kadr oldin teskari tayyorlanish.
3. Lab: ovoz kuchi va so'z vaqtidan A E O U M N shakllari kadrma-kadr. Ko'z narsaga qaraydi (`track`), qosh har pozada alohida.
4. To'p: g=6.6 px/kadr2, har urilishda tezlik x0.78, urilganda yassi, tushayotganda cho'ziq, tepada sekin.
5. Qattiq narsa tebranishi: qirradan qirraga, kichraygan sari tezlashadi; har tegishda tovush.

## Ishga tushirish
```bash
apt-get install -y libegl1 libgl1 && pip install skia-python opencv-python-headless scipy
cd films/top && python3 film.py ev && python3 sound.py
for k in 1 2 3 4 5 6; do python3 film.py plates $k; done
for k in 0 1 2 3; do python3 film.py $k 4 & done; wait     # 374 kadr, 1080x1920: 1 daqiqadan kam
ffmpeg -framerate 30 -i /tmp/top_out/%04d.png -i audio/mix.wav -crf 16 -pix_fmt yuv420p top.mp4
```
Fayllar: `toon.py` dvigatel, `cast.py` personajlar, `room.py` xona, `film.py` poza/lab/kamera/fizika, `sound.py` tovush.
Ovoz: ElevenLabs eleven_v4, dada "Abdulloh", bola "Guli" (1.13 baland), jami ~77 kredit.

## 2-versiya: qo'llar (egasi 1-sinovda aynan shundan norozi bo'lgan)
Yangi ishda `films/osh/cast2.py` dan foydalan (`Fig`, `paw`, `la/ra`, `lerp2`), eski `cast.py` dagi qo'lni ishlatma.
- **Ikki bo'g'im**: yelka-tirsak va tirsak-bilak uzunligi o'zgarmaydi, tirsak yumaloq va ko'rinib turadi; faqat yetmay qolsa cho'ziladi. `la/ra(kim,dx,dy,burilish)` yelkadan bilakkacha; tirsak o'zi pastga va tashqariga tushadi.
- **Panja katta** (R = bosh yarim kengligining ~.37 i), barmoqlar kalta, yo'g'on, dumaloq. Turlari: relax, open, fist, point, pinch, flat, grip, thumb. Yalang'och bilak panja bilan bitta shakl.
- **Yoy**: qo'l pozadan pozaga yelka atrofida aylanib o'tadi, panja bilakdan 1-2 kadr kechikadi, tez harakatda 1 kadr surkalma, so'ng oshib ketib qaytadi.
- **Buyum** qo'lga bog'lanadi (`pl/pr`): qoshiq, kapgir, tuz idishi. Panja buyumni to'sib qo'ymasin: uni o'q bo'ylab surib chiz.
- Personaj ustiga muhit nuri: tepadan ko'k, pastdan olov (`lit`).
- Tekshir: buyum ko'rinadimi, matn boshga tegmaydimi, bug' yuzga tushmaydimi, voqea mantig'i (savol berilganda lagan bo'sh).
- Bitta buyruq: `bash films/osh/build.sh`. Muqova 9:16, muhim narsa y 240-1680 ichida (`cover.py`).
