# Tanga portlashi (17,5 s, 1080x1920, tayyor)
Egasining videosi (tanga satilchaga tashlanadi) + 11 025 ta hisoblangan tanga. Keyingi ish: 4 oynali va plastilin varianti; tanga orqa yuzi vaqtincha.

Tartib (`S` ish papkasi, `S/p/%04d.png` asl video kadrlari 720x1280, 1 dan; `export PLATES=$S/p SIM=$S/s6.npz`):
1. `sim.py $S/s6.npz` (40 s): fizika. Otilishlar 0 / 1,5 / 4,26 / 6,04 s; 0 = 264-kadr. Salafan yumshoq, korobka, devor va pol qattiq (`assets/solid.npz`, `solid.py` bilan qurilgan).
2. `plate.py $S/p $S/w` toza fon, `env.py $S/w` yorug'lik.
3. `render.py $S/s6.npz $S/w $S/cg 219-526 864 10`: CG kadrlar, ikki jarayonda ~2 soat 10 daqiqa (11 ming tanga kadrda bo'lsa sekinlashadi). Fon buyrug'i 2 soatda to'xtaydi, qayta yoqilsa davom etadi.
4. `comp.py $S/w $S/cg $S/f1 1-526 1080`: yig'ish. 264-kadrgacha haqiqiy satilcha silkinadi, keyin model; salafan tanga tekkanda titraydi.
5. `sound.py $S/s6.npz asl.wav mix.wav 1.1 .75`: asosi egasi tashlagan HAQIQIY tanganing satilchadagi tovushi (`ovoz/haqiqiy_tanga.wav`), vaqti fizikadan; sonlar: metall shaqirlash va har tanganing polga "jiring"i (`ovoz/beton*.mp3`) kuchi. Sun'iy jarang egasiga yoqmagan, ishlatma.
6. `sahifa.py film.mp4 prev.mp4 poster.jpg out kalit`: topshirish sahifasi.

Saboqlar: buyum haqiqiy videoda bo'lsa, iloji boricha o'sha piksellarni ishlat (satilcha silkinishi modeldan ancha ishonarli chiqdi). Tanga uyumi qaynamasligi uchun tinchlantirish kerak. Videodagi har bir haqiqiy buyum to'siq bo'lishi shart.

Muqova: `muqova.py` (tayyor kadrlardan, rendersiz) -> `covers/Tanga_Instagram_9x16.jpg`. Instagram matni: `podpis.txt`.
