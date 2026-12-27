# Мӯрча ба ҳаҷ (Stick 2D, tojikcha, 22,8 s, 9:16)
Asl qisqa videoning (chumoli hajga ketyapti) kadrma-kadr vaqtiga mos, lekin butunlay yangi chizilgan versiyasi. O'zimizning personajlar: ehromli va atlas tugunli chumoli, toqi va choponli bola.
- `dialog.py`: matn, so'z vaqtlari, subtitrlar, lab harakati. `art.py`: Stick 2D dvigatel (`figure()`: bitta skelet, `yaw` bilan old/yon/orqa) va cho'l foni. `film.py`: 10 ta kadr va VHS ko'rinish. `sound.py`: ovoz va tabiiy tovushlar.
- Ovoz: ElevenLabs eleven_v4, chumoli "Хӯроз tjk", bola "Teddy Twinkle"; jami 191 kredit.
```bash
pip install cairocffi opencv-python-headless scipy numpy
cd films/murcha && python3 film.py still a.png 2 6 11.2 18.4 20.3   # tekshirish
python3 film.py render vid.mp4 && python3 sound.py mix.wav           # ~1 daqiqa
```

Musiqa: asl videoning minusi. `minus.py` (UVR MDX-Net: Inst_HQ_3, Inst_HQ_4, Kim_Vocal_2; ~2 daqiqa) gapni ajratadi, `music.py` kuyning yo'qolgan qismini qaytaradi, `sound.py` ovoz ostiga qo'yadi. Musiqa birovniki: e'lon qilishda mualliflik huquqini hisobga ol.

Muqova: `python3 cover.py out.png` (6 soniya) -> `covers/murcha_9x16.jpg`.
