---
name: "2d-animatsiya-3-versiya"
description: "2D animatsiya 3-versiya: Jasurbek's detailed how-it-works Reels, T-72 tank style, perspective ink drawing and flying camera. Use when he says 2D animatsiya 3 or 3-versiya."
---

# 2D animatsiya, 3-versiya (T-72 tank style)

Separate from "2D animatsiya", "kulgili 2D" and "2D animatsiya ikkinchi versiya" (AK-47 and Colt). Answer Jasurbek in Uzbek, in the script he writes in, briefly, "shef".

**Aim: the tank's drawing and camera joined with the AK-47 and Colt's clear explanation.** He loved the tank's drawing ("ana shunaqa degandim men") but said the finished film explains too little: few scenes, few schematics, a viewer cannot tell from the picture what happened. Compare `references/tank_kadrlar.jpg` with `ak47_kadrlar.jpg` and `kolt_kadrlar.jpg`. Do not repeat that weakness.

## The look (keep)
- Pure 2D, **never a 3D model, engine or render**. Depth comes from a perspective "ruler": points in centimetres are projected and drawn as flat ink shapes.
- Full realistic detail: bolts, welds, rust, worn paint, treads, cables, real proportions taken from references. Detailed people, not toy figures.
- Living scene: dust, mud, suspension, shadows, parallax mountains, blur on close-ups.

## Camera (keep)
- One continuous flight on a curve. It arrives at a part and the inside opens there (a glowing line wipes the armour away).
- No round inset windows, step counter or HUD. Names are inked lettering in the world that moves with the part.

## Tearing parts out (keep, in every film)
- If a hand could really do it, a muscular hand; if not, a steel claw or machine.
- Tug two or three times with elastic give and a rocking body, then release with flying bolts, dust, shake and sound. Some parts go fast, some slowly. The narrator never mentions it.

## Explanation (the part to do much better)
Before drawing, write a table: sentence | what the viewer sees | what moves what | close-up size. **Every sentence needs its own visual event**; "the object just stands or drives" is not one.

Every part gets at least four beats:
1. **Where**: camera flies to its place on the whole object.
2. **Out**: pulled out, turned, named in inked letters.
3. **How**: cut open, filling at least half the frame, working in slow motion, cause to effect, each moving part in its own bright colour, arrows for force and flow.
4. **Result**: back in place, the whole object reacts, once at real speed.

- A new visual event at least every 2-2.5 seconds; 35-45 different pictures in 80 seconds. Same framing never longer than 3 seconds.
- Compare with something known when a number or principle is abstract.
- Mute test on the stills: without sound, can a stranger say what moves what? If not, add a beat.
- If the text is too fast for the beats, shorten the topic to fewer parts before recording the voice.

What the tank film lacked, as examples:
- Engine: only sparks on top. Show a cylinder cut open, piston, crankshaft, shaft to the sprocket, sprocket to the track.
- Track: show one link and pin, then a narrow wheel sinking in mud beside a wide track that does not.
- Steering: show both tracks from above in two colours, slow and fast.
- Torsion bar: show one bar large, one end fixed, the other twisting with the wheel arm, then springing back.
- Stabiliser: show the gyroscope sensing the tilt and the drive correcting the gun.
- Autoloader: follow one shell from tray to lift to rammer to breech without a cut.

## Kit
- `kit/films/tank/t72.py`: ruler `R(x,y,z)`, `cam()` any angle and zoom, `plate`, `ink`, `tub`, `disc`, `bx`, `bolt`, `weld`, ground, sky, whole tank.
- `parts.py`: engine, autoloader, crew, cutaway, `claw`, `pull` (tearing physics), `debris`, `dust2`.
- `film.py`: camera path table `CK`, wipes `WIPE`, scenes. `render.sh`: 24 resumable chunks, about 25 minutes on 4 cores.
- `kit/src/`: subtitles, hands, sound mix, cover, delivery page. `arrow`, `coil` and `stamp` in `reel2d.py` help the explanations.
- Draw new objects for every topic with these tools; do not reuse the tank.

## Qurol va harbiy texnika videolari: doimiy qoidalar (egasi so'ramasa ham bajar)
1. Faqat "qanday ishlaydi". Yasash, yig'ish, o'qlash, sozlash o'rgatilmaydi.
2. Odamga qaratish, qon, urush va siyosat yo'q.
3. "Даст нарасон, 112 занг зан" degan ogohlantirish bo'ladi.
4. Sotish yoki qayerdan olish haqida gap yo'q.
5. Ehtiyot uchun podpisga "16+" qo'shiladi (bu maslahat, qonun talabi ekani tasdiqlanmagan).

## Research and words
- Check every fact in several independent sources before writing; no invented facts, disputed points labelled. Short source list under the script.
- Voice and on-screen text: pure literary Tajik (Cyrillic), "ту" to the viewer. Say the real part name first, then a plain explanation ("Торсион, яъне мили тобхӯранда"). Short sentences, 4-10 words, cause to effect.
- Shape: plain question about how it works → number of steps promised → numbered steps, each causing the next → two or three intrigues → the full cycle at real speed → one question for the comments (give him the answer for the pinned comment).
- Mechanism only: no blood, no aiming at people, no instructions for making or using weapons.
- Religion, prophets, companions: never depicted or joked about. A running number must not pass through 666; count in steps of 20.

## Voice, sound, credits
- State the ElevenLabs price and the balance before generating and wait for his yes; model eleven_v4, one take. Serious natural narrator, no whispering, no shouting, a voice other than "Jasurbek" unless he names it, a new voice per film. Transcription is paid too (86 s cost 453 credits); 16 effects cost about 98.
- Film time = T(voice time) and one `subs.json` drives picture, subtitles and sound. Every effect lands on its visual hit. No artificial pauses in the voice; the picture never freezes; loud bangs duck under speech (`Mix.finish(dk=.68)`).
- Mostly natural sounds of the real object. No music unless he asks. Final -15 LUFS, true peak about -1.5.

## Always on screen
- Karaoke subtitles: no box, white extra-bold letters with ink outline, centred at y 1425, one or two balanced lines, spoken word yellow and hopping (`karaoke`). Check ӣ ӯ қ ғ ҳ ҷ.
- Ilm Afzo mark from the first frame to the last, left, a little above the middle, about 40 % (`ilmafzo`); the logo also on the cover; "Амбассадор: @ilmafzo" in the caption.
- Safe zone 1080x1920: important content x 65-1015, y 270-1250. The hero is visible in frame one.
- Each film gets a new background, a new hand (muscular, `arm2d.py`) and a new cover. Never reuse a previous hero.

## Making and handing over
1. Needs `pip install shapely skia-python scipy opencv-python-headless` and `apt-get install libegl1 libgl1`. Copy `kit/` to a working folder and keep its layout (`src/` and `films/<name>/`), because the paths are relative. The full project is in his GitHub repo `libro`. The narrator recording is not in the kit.
2. `python3 film.py still out.png v3.2 v5 …` shows frames at voice times. Look at every sentence before rendering.
3. Render in the background in small resumable chunks. Then check a contact sheet and frame-to-frame differences for freezes and pops.
4. `src/finish2d.sh` makes 1080p 10 Mbit CBR and a 360p copy, `cover.py` the 9:16 cover, `src/page2d/build.py` the private page: preview, one button filling 0-100 %, caption. At most 64 MiB per upload call; declare the downloads capability.
5. Send link, cover and caption. Say plainly that you cannot hear the sound or test on a phone. He likes percent and time left while waiting, short replies, and no questions once he has approved.
