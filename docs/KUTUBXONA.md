# 3D kutubxona

Hammasi noldan, koddan yasalgan; tashqi model yoki tekstura yo'q. Rasmli katalog: `kutubxona.jpg`.

## Ikki qatlam
1. `library/*.lib`: haykal, suyak vaznlari, rang niqoblari, plash simulyatsiyasi (aniqligi 0,02 mm). `python3 src/library.py unpack` → `cache/`. O'zgartirsang: `cache/` dagi faylni yangila, `library.py pack`, `library.py check`.
2. Material, soch, yung, zirh, xaroba, dasht, chumoli, olov, osmon kod bilan yasaladi (`src/`), bir necha soniyada.

## Tayyor .blend fayllar
`cd src; python3 export_lib.py <papka> <guruh>`, keyin istasa `python3 finish_lib.py fayl.blend` (oddiy ochiladigan qiladi). Har obyekt o'z kolleksiyasida, asset sifatida belgilangan, teksturalar ichida.

| Guruh | Chiqadigan fayllar |
|---|---|
| `s28` | Temur_shoh, Ot_jiyron_shohona_egar (ikkalasi bitta nuqtada: birga qo'shsang egarda o'tiradi), Lashkar_otliq_1..4, Joy_lashkargoh_gulxan_bayroq |
| `s02` | Temur_yosh_ot_ustida, Ot_oq_chopayotgan, Quvgin_otliq_2..8 |
| `s01` | Quvgin_otliq_1, Joy_dasht_tun |
| `s15` `s21` `s23` | Temur_yosh_otirgan (+ Joy_xaroba_ichi), Temur_yosh_boshini_kotargan, Temur_yosh_tik |
| `s11` | Sardor, Navkar_piyoda_1 2 4, Joy_xaroba_hovli |
| `s10` `s09` | Navkar_piyoda_3 5 6 |
| `s20` | Chumoli_don_bilan, Joy_chumoli_devori |
| `s08` `s22` | Joy_xaroba_tashqi, Joy_xaroba_darvoza |
| `props` | nayza, qilich, qin, qalqon, mash'ala, o'qdon, kamon, 3 dubulg'a, 2 bayroq |
| `title` | Sarlavha_oltin_harflar |

`s28` birinchi marta ~2 daqiqa oladi (podshoh plashi qayta simulyatsiya qilinadi). `.blend` lar harakatsiz holat; **harakat kodda**.

## Harakat kutubxonasi (src/)
- `motion.py`: otning chopishi va turishi (tuyoq sirg'almaydi), yol va dum, suyakli odam `Man`, plash/etak/qurol inersiyasi, olov.
- `faces.py`: og'iz, tish, jag', lab, qosh, qovoq; ovoz faylidan lab sinxroni. `antrig.py`: chumolining olti oyoqli yurishi.
- `film.py`: `setup(sahna)`, `step(t)`: holat faqat vaqtga bog'liq, istalgan kadrdan davom etadi. `scenes.py`: rejissura va kamera. `board.py`, `sets.py`: joylar.
- `sdf.py`: yangi personaj haykali shu bilan yo'niladi. `cloth.py`: mato. `print.py`: rang, yomg'ir, uchqun, 2K. `sign.py`: xameleon imzo.

## Guruhlar
| Fayl | Ichida |
|---|---|
| Temur_shoh | podshoh: bosh, qo'l, etik, ko'ylak, to'n, kamzul, belbog', shim |
| Temur_yosh | yosh Temur: o'tirgan, bosh ko'targan, tik, ot ustida + plash harakati |
| Ot_shohona | yaqin kadr oti, ikki zichlikda |
| Otlar | navkar otlari: 8 chopish + turish holati |
| Navkarlar_quvgin / _piyoda_sardor / _lashkar | r0-r7 / f0-f5, c0 sardor, umumiy bosh / u0-u3 |
| Plash | podshoh plashi aylanma harakati |
| Osmon_naqsh | bulutli osmon va kiyim naqshlari |

## Google Drive nusxasi
Papka "3D Kutubxona - Amir Temur filmi" (id `19_pe_LWEetzB9ICispZMtOYcT_qJsWiT`): Temur_shoh, Temur_yosh, Otlar, Navkarlar_va_sardor, Plash_osmon_naqsh. O'sha `.lib` fayllar, 7 MB dan kattasi `bolak1, bolak2...` ga bo'lingan (`cat fayl.lib.bolak* > fayl.lib`). Asosiy manba repo; model o'zgarsa Drive'ni ham yangila.

## Tanga va satilcha (films/tanga)
Haqiqiy buyumlardan: 1 somoniy (old yuzi egasining videosidan 68 kadr yig'ib tiklangan; orqa yuzi 2001-yilgi rasmdan, VAQTINCHA) va "Сметана" satilchasi (yorlig'i 3 rasmdan ochib yig'ilgan). O'lchov: 1 birlik = 1 sm; tanga 27 mm (taxmin), satilcha 1 litrlik.
- `films/tanga/models.py`: `coin(True)` yaqin kadr (naqsh haqiqiy geometriya), `coin(False)` minglab nusxa uchun yengil, `bucket()` bitta bo'sh obyektga bog'langan. `python3 models.py fayl.blend` tayyor faylni saqlaydi.
- `look.py coin|back|coins|real|bucket rasm.png`: tekshiruv rasmi. `assets/`: naqsh balandligi va yorliq. `yasash/`: videodan/rasmdan ajratish kodi (stack → rect → sfs → height; fit → comp).
