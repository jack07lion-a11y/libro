# Sayyoh robot (10 s, 1920x1080, 24 kadr/s)
Egasi yuborgan rasm bo'yicha yasalgan steampunk robot: beret + antenna, ko'zoynak, jez burun va quloqlar, kamar, xaritali oyna, ryukzak, qo'lqop, etik. Og'zi qo'shilgan (mis lab, tish).
Voqea: 0-66 uyg'onadi, 66-137 yuradi, 137-240 to'xtaydi, hayron bo'ladi, beretiga qo'l tekkizib salom beradi, qo'l silkiydi, ko'z qisadi.

- `robot.py` model, `mats.py` materiallar, `geo.py` shakl asboblari, `env.py` ish stoli, `pose.py` suyak va oyoq-qo'l hisobi, `anim.py` harakat va kamera, `sound.py` musiqa + tovushlar -> `film.wav`, `post.py` rang va yig'ish, `check.py` kesishish/sakrash tekshiruvi.
- Render: `bash render.sh` (2 soatlik bo'lak, qolgan joyidan davom etadi) va shu zahoti ikkinchi fon buyrug'i `bash finish.sh <papka>`: render uzilsa davom ettiradi va o'zi yig'adi. 1 kadr 45-75 s, jami ~4 soat.
- Tayyor film: `final/Sayyoh_robot_FullHD.mp4` (40 MB).
- Tayyor .blend: `library/robot/` (`export.py`). Og'iz: shape key `rest smile grin ooh talk flat`; etik `bend`.
- Musiqa va tovushlar o'zimizniki (FluidSynth + sintez), pulli narsa yo'q. Kerak: `apt install fluidsynth fluid-soundfont-gm`, `pip install mido`.
- Dizayn birovning rasmidan olingan: ommaviy yoki tijoriy ishdan oldin ko'rinishini o'zgartirish yoki ruxsat olish kerak.
