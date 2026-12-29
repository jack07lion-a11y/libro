# Eshik: 2D, so'zsiz, 39.3 s, 1920x1080, 24 k/s (2-variant, egasi ko'rib chiqadi)

**Ma'nosi:** har bir chol ichida bitta bola yashaydi.
To'p derazani sindiradi → bola qo'rqadi → chol eshikni ochadi, avval bolani ko'rmaydi → bola yolg'iz tangasini uzatadi → chol to'pga qarab yumshaydi, lekin eshikni yopadi → bola ketadi → **eshik ortida chol yolg'iz: devorda yoshlik surati, u ham bola paytida oyna sindirgan (`ichki.py`)** → eshik ochiladi, to'p dumalab keladi → chol eski darvozabon kepkasi va qo'lqopida (ichkarida yoshlik surati va kubogi) → gol → ikkinchi oyna ham sinadi → ikkalasi kuladi.

```bash
pip install skia-python opencv-python-headless scipy numpy mido; apt install libegl1 libgl1 fluidsynth fluid-soundfont-gm ffmpeg
python3 sheet.py sheet.png                      # personajlar burilishi va mimikasi
python3 film.py sheet kadr.png 5.8,14.6,28.8    # istalgan soniya
bash build.sh <chiqish> <tovushlar> [ovoz]      # ~1.5 daqiqa; "ovoz" = rasm qayta chizilmaydi
```
- `ink.py`: qalam (qalin-ingichka kontur, har chizmada yangi titrash, soya, yorug'lik). `cast.py`: chol va bola. Bosh `Vol` hajmidan har burchakda **yangi kontur** bilan chiziladi, tayyor bo'lak aylantirilmaydi. `sett.py`: bo'yoqli fon. `film.py`: aktyorlik jadvali (`Track`), kamera. `sound.py`: musiqa (MIDI) va tovush.
- Chizma ikkitalik (12/s), tez harakatda birtalik (24/s). Tayyorlanish `ant`, oshib o'tish `back`. Tez burilishda bosh cho'ziladi va ko'z yumiladi.
- ESC-50 tovushlari (CC BY-NC 3.0) faqat notijorat; `sound.py` papkada vidIQ yozuvi bo'lsa o'shani oladi.
- Saboq: 3D render soatlab, bu esa butun film 1 daqiqada. Mimika uchun qosh + qovoq + mo'ylov birga yurishi kerak.
- 2-variantda qo'shildi: devorga tushgan soya, gavdadagi issiq-sovuq nur va barg soyasi (`lit`), quruq mo'yqalam izi (`smear`), qiya rakurslar (`persp`), rangli kontur, ko'zdagi aks va yosh (`refl`, `wet`), g'amgin qovoq (`sadl`), kechikuvchi etak/soch, gavda egilishi (`arc`), yelka (`sh`). Ichki sahna 22.4 s da; undan keyingi vaqtlar kodda eski, `INS` avtomatik suradi.
