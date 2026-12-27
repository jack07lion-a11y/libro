# Кӯҳшикам: 18 секундлик даҳшат видеоси (2026-12-26/27)

Бу файл лойиҳанинг хотираси. Янги сессия шуни ўқиб, ишни шу жойидан давом эттиради.
Модель ва тайёр видеолар бу репода йўқ (репо очиқ). Улар эгасининг Google Drive'ида: «Кӯҳшикам 3D модели» папкаси, ичида «ЯНГИЛАНИШ 2 · 2026-12-27 · Видео ва анимация».

## Нима тайёр
| Файл (Drive) | Нима |
|---|---|
| `Kuhshikam_toliq_video_imzo.mp4` | Тўлиқ видео, 18 с, 1080×1920, 24 fps, 15 Mbit CBR, лўп, имзо осмонда |
| `Kuhshikam_clay_render_imzo.mp4` | Тепада CLAY ва риг, пастда RENDER, икки тилда рендер вақти, имзо |
| `Kuhshikam_oblojka_*.jpg` | Иккита 9:16 обложка |
| `Kuhshikam_yangilanish_2.tar.xz.*` | Анимацияли модель (`kuh_act.blend`), шу код, овозлар, маълумотлар |

Иккаласини эгаси кўриб, «жуда зўр» деди (овоз ҳақида алоҳида гапирмади).

## Сюжет (432 кадр, лўп)
Тунги водий, тўлин ой, ёнаётган ўрта аср қишлоғи, дарё, шаршара. 229 одам ва 23 от қочади, болалар йўқ. Кӯҳшикам ўнг қўли билан ушлайди (3,95 с), тишлайди (6,25), чайнайди, камерага бир марта тикилиб бўкиради (9,7–11,9), чап қўли билан ушлайди (13,55), тишлайди (15,85), бошига қайтади. Вақтлар `act.py` нинг бошида.

## Эгаси нимани хоҳлайди
- Даражаси «шедевр». Биринчи содда одамларни рад этди. Соатлаб рендер бўлса ҳам майли, лекин неча соатлигини аниқ айтиш керак.
- Модель фақат ўзининг Кӯҳшиками, бошқа тайёр модель йўқ. Даҳшат, кулгили эмас. Қон ва ички аъзо кўрсатилмайди, болалар йўқ.
- 9:16, 1080p, 15 Mbit, лўп. Мусиқа ва эффектлар ElevenLabs'дан.
- Ҳар 33% да йиғиб юбориш. «Қанча қолди» деса: кадр сони, фоиз ва дақиқа.
- CLAY версияси: қоронғи кулранг, туманли фон, сариқ ва пушти риг чизиқлари. Ёзув: чапда «Render vaqti: 6 soat (1080p)», ўнгда «Render Time: 6 Hours (1080p)».
- Имзо «X. Jasurbek Egamberdiyevich», Амир Темур фильмидагидек билинар-билинмас (`sign.py`).
- Чатда ўзбек кирилл, «шеф» деб. Подпис ўзбек лотинда ва инглизча (`captions.md`).
- Тайёр ишни бекорга қайта рендер қилмаслик. CLAY алоҳида рендер эканини олдиндан айтиш.

## Аниқ рақамлар
- Асосий рендер: 432 кадр, 21 878 с = 6:04:38, ўртача 50,6 с/кадр (4 ядро, GPU йўқ, 5 семпл + OIDN).
- CLAY: иккита параллел жараён билан тахминан 55 дақиқа (биттаси 8,6 с/кадр, иккитаси биргаликда 7 с/кадр).
- Топшириқдан тайёр файлгача 8 соат 29 дақиқа. ElevenLabs: 447 кредит.
- Махлуқ: 1 271 971 нуқта, 58 суяк.

## For Claude: rebuild
Paths are hard-coded: `S_`/`W` in the scripts is the old scratch folder `/tmp/claude-0/s/480294628634/scratchpad/`. Replace it with yours first: `grep -rl 480294628634 . | xargs sed -i "s#/tmp/claude-0/s/480294628634/scratchpad/#$W/#g"`. `run.sh` writes it without the trailing slash, fix it separately.
Needs `bpy==5.3.1`, numba, scipy, opencv, OpenEXR, PyOpenColorIO, ffmpeg; about 25 GB of disk, 16 GB of memory.
Put in `$W`: `kuh/` (the `3_code` folder of the main model package), `snd/` (from `sound/*.mp3`), and from `data/`: `rig.pkl rigfull.pkl runners.pkl creature.json`. `loop.wav` is `sound/loop.flac` decoded to 32-bit float WAV. `kuh_act.blend` from the Drive update saves step 2.
1. `mkpeople.py` : people and horses (`people.pkl`)
2. `bakeact.py` : keys the performance, bakes the jiggle bones (`kuh_act.blend`)
3. `flesh.py` : skin-wide flesh simulation (`creature.dat`, 6.2 GB). Run after every change of the animation.
4. `rigout.py`, then `crowd.py clips`, `crowd.py run`, `crowd.py vic` (one at a time)
5. `mix.py` : sound (`loop.wav`)
6. `run.sh 5` : full render, resumable (`fr/*.exr`)
7. `assemble.py 432 out.mp4` : compositing and encode, checks the loop
8. `rigfull.py`, `clay.py 0:432:1 4 $W/cl`, `split.py $W/cl $W/fc $W/sp 0 1 6`, `splitenc.py $W/sp out.mp4`
9. `signed.py $W/fc $W/sg`, `splitenc.py $W/sg out.mp4`; covers: `cover.py $W/cov`; save page: `page/build.py`

The chain ran step by step in the original session. It has not been re-run from zero on a clean machine.

## Lessons
- Depth fog and dust need softened depth at the edges of blurred people, otherwise a dark saw-tooth rim appears (`post.py`, `near`/`ed`). Look at crops at 100%, contact sheets hide it.
- Changing look, colour, fog, embers, sound or signature needs only compositing (about 2 minutes), never a new render.
- Two render processes gain about 20-30% on 4 cores, 5 GB each. A second one can run the frame list backwards; temp names must differ.
- Clay frames are lit neutrally and take the mood of the film in `split.py` from the finished frame and its depth.
- A plain letter signature disappears on grass and roof: put it on sky or dark forest.
- Never judged: the sound by ear, saving on a real phone.

## Кейинги ғоялар (қилинмаган)
4K версия, иккинчи саҳна, юриш цикли, Кӯҳшикам учун овозли гап.
