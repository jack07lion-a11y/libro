# Jannat filmi: topshirish qog'ozi

Tarmoq: `claude/happy-brahmagupta-3p55lh`. Ish Claude Duet'ga o'tdi; bu sessiyada film ustida ish to'xtatilgan, render ketmayapti.

## Egasi nima xohlaydi
Jannatga *o'xshatib* juda ulug' tasvir yaratish: ko'rgan odam "tasvir shunday bo'lsa, asli qanaqa ekan" deb jannatga intilsin. Uslubni umuman tasdiqladi va "yarat" dedi, lekin **eski qasr yoqmadi: "wow" yo'q, yangilansin, mavjudi yo'qotilmasin**. Yangi ulkan qasrni u hali ko'rmagan.

## Eng yangi qaror (oldingisidan ustun)
- **Videoga domla ovozi qo'yilmaydi** (videoni qisqartirib yuboradi). Keyinroq qo'shilishi mumkin.
- Ssenariydagi har obyekt yasaladi va har biri bir necha kadrda ko'rsatiladi: umumiy, oldidagi bog'lar, ichi, me'morchiligi, ichidagi xonalar. Keyin video bo'linadi.
- SFX va tabiiy tovushlar **faqat ElevenLabs** bilan (egasi ruxsat berdi), koddan emas. Musiqa ham kerak.

## Qoidalar
- Temur va eski kutubxona modellari ishlatilmaydi. Har obyekt noldan, unikal. Path tracing, sifat birinchi, har detal ishlangan.
- Harakat tabiiy va fantastik. Dunyo juda katta, ochiq (open world).
- "Abadiy yoshlik": tasvir yo'q, film "Ichi tashidan..."dan boshlanadi.
- Hurlar: qiz qiyofasi yo'q, faqat chiroyli nur va musiqadek ovoz.
- Suv, sut, asal, may daryolari alohida va bir-biridan butunlay farqli.
- Qasr eng muhim: juda ulkan, uzoqdan, ichidan, hamma joydan, uzoq ko'rsatiladi.
- "Xursandchiligi mukammal": bor joylar boshqa rakursdan. "Shodligi ulkan": butun jannat juda keng kadrda, yangi narsalar bilan.
- "Vasfi ulug'" va "diydor": yangi tasvir yo'q; ovoz qo'yilsa sekin va past.
- Taklifim: quyosh gardishi ko'rsatilmaydi (Qur'on 76:13); chodir ichi bo'sh ulkan marvarid (Buxoriy 4880, Muslim 2838); daraxt tanasi oltin (Termiziy 2525); oltin-kumush g'isht hadisining (Termiziy 2526) darajasida ixtilof bor. Matnni bilimdon kishiga ko'rsatish tavsiya qilingan.
- Format 16:9 (egasi 16:9 yoki 9:16 savoliga alohida javob bermagan).

## Ssenariy va vaqt (`out/jannat_toza_ovoz.wav` bo'yicha, ~0.2 s aniqlik, ekrandagi yozuvdan)
| № | Soniya | Gap | Holat |
|---|---|---|---|
| 1 | 0.0-1.7 | Abadiy yoshlik | tasvir yo'q |
| 2 | 1.8-5.3 | Ichi tashidan, tashi ichidan ko'rinib turadigan xonalar | boshlanmagan |
| 3 | 5.4-8.1 | Ko'z ko'rmagan, quloq eshitmagan ne'matlar | boshlanmagan |
| 4 | 8.4-11.3 | Ovozi musiqa bo'lgan ohu ko'z hurlar (nur) | boshlanmagan |
| 5 | 11.4-16.3 | Salqini, kengligi 100 yillik masofaga teng bo'ladigan daraxtlar | boshlanmagan |
| 6 | 16.6-19.7 | Uzunligi, kengligi 60 mil bo'lgan chodirlar | boshlanmagan |
| 7 | 20.0-21.9 | Tinimsiz oqib turadigan daryolar | boshlanmagan |
| 8 | 22.2-23.1 | Sutli daryolar | boshlanmagan |
| 9 | 23.4-24.3 | Asalli daryolar | boshlanmagan |
| 10 | 24.6-25.7 | May-sharobli daryolar | boshlanmagan |
| 11 | 25.8-27.1 | Baland qasrlar | yarim (pastda) |
| 12 | 27.2-28.7 | Mevalar yaqin bog'lar | boshlanmagan |
| 13 | 28.8-30.1 | Ko'tarilgan so'rilar | boshlanmagan |
| 14 | 30.4-31.9 | Tizib qo'yilgan qadahlar | boshlanmagan |
| 15 | 32.0-33.5 | Terib qo'yilgan yostiqlar | boshlanmagan |
| 16 | 33.8-35.3 | To'shab qo'yilgan gilamlar (shedevr gilam) | boshlanmagan |
| 17 | 35.4-37.1 | Xursandchiligi mukammal bo'lgan joy | bor joylar, boshqa rakurs |
| 18 | 37.2-39.3 | Shodligi ulkan bo'lgan maskan | eng keng kadr |
| 19 | 39.4-42.3 | Xushbo'y hidlari 500 yillik masofadan kelib turadigan joy | boshlanmagan |
| 20 | 42.6-43.7 | Vasfi ulug' | yangi tasvir yo'q |
| 21 | 43.8-46.0 | Allohning diydori ko'riladigan joy: Jannat | yangi tasvir yo'q |

## Tayyor
- `out/jannat_toza_ovoz.wav/.mp3`: tozalangan domla ovozi. `out/jannat_qasr_namuna.mp4`: eski qasr, 5 s, 1080p.
- `eski_qasr/`: o'sha videoni bergan kodning to'liq, alohida nusxasi (importi tekshirilgan). Unga tegilmasin.
- Umumiy dvigatel: `lib.py`, `jmats.py`, `tex.py`, `palace.py` (ravoq, gumbaz, minora qismlari), `garden.py` (daraxt, gul, o't, suv, sharshara, qush), `clouds.py`, `motion.py`, `finish.py`.

## Yarim: yangi ulkan qasr (faqat sinov kadrlari, `kadrlar/`)
- `palace2.py` qasr (~1200 m, 8 pog'ona, osma bog'), `scene2.py` vodiy va 7 rakurs, `sky2.py` tong osmoni, `grade2.py` rang/tuman/nur ustuni, `ichki.py` ichki zal va 3 rakurs, `sheet.py` kadrlarni jamlash.
- Kamchiliklar: `keng` da daraxt qasrni to'sgan; `zal` va `zalustun` da ustun kamerani to'sgan; zal gumbazi o'ta yorug', muqarnas qo'pol, qandil ko'rinmaydi; tog'lar silliq; oltin rang ko'p; minoralar bir xil; `havo` da tekis yer bo'sh.
- Harakat yangi sahnaga ulanmagan: `motion.py` hali `scene.py` ga bog'langan. ElevenLabs tovushlari qilinmagan.

## Ishga tushirish
```bash
pip install bpy numba scikit-image opencv-python-headless scipy numpy pillow OpenEXR soundfile
export JW=<ish papkasi>; mkdir -p $JW; cd films/jannat
python3 sky2.py 1
python3 scene2.py 960 8 keng,havo,suv,bog,peshtoq,gumbaz,minora
python3 ichki.py 960 14 zal,zalgumbaz,zalustun      # sky2.npz kerak
python3 sheet.py s1 keng,havo,suv,bog
```
4 yadroda: vodiy ~30 s quriladi, 960 px kadr 10-20 s. Eski qasr 1280 px, 12 namuna: ~25-35 s/kadr. Fikr: sekin kameralarda har ikkinchi kadrni chizib, orasini hisoblash vaqtni ~2 barobar qisqartiradi (sinalmagan).
ElevenLabs: 2026-12-27 da ~8 500 kredit qolgan, 28-dekabrda yangilanadi.

## Git'da yo'q
- Eski namunaning 120 ta xom kadri (EXR, ~940 MB): `eski_qasr/` dan qayta chiziladi (~1 soat).
- `sky.npz` (49 MB), `sky2.npz` (17 MB): `clouds.py` / `sky2.py` bir daqiqada qayta yaratadi. Yangi qasr sinov kadrlarining EXR asli ham yo'q (JPG bor).
- Egasi yuborgan asl video (13 MB) va ovoz tozalash modellari/skriptlari qo'shilmagan. Usul: Kim_Vocal_2 -> DeepFilterNet 0.5.6 -> 8.40-54.46 s kesim -> -15 LUFS.
