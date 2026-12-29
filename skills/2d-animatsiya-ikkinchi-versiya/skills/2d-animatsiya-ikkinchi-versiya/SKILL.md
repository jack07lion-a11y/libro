---
name: "2d-animatsiya-ikkinchi-versiya"
description: "2D animatsiya ikkinchi versiya: Jasurbek's how-it-works Reels, AK-47 and Colt style, colour-coded ink cutaways and name tags. Use when he says 2D animatsiya 2 or ikkinchi versiya."
---

# 2D animatsiya, ikkinchi versiya (AK-47 and Colt style)

Separate from "2D animatsiya" (dark parables), "kulgili 2D" and "2D animatsiya 3-versiya" (tank). Answer Jasurbek in Uzbek, in the script he writes in, briefly, "shef".

He approved this one because **everything is explained very clearly**. Look at `references/ak47_kadrlar.jpg` and `references/kolt_kadrlar.jpg` first: nearly every sentence has its own picture. Match that clarity on any topic, with new objects.

## The look
- Classic hand-drawn 2D (old Disney, Nickelodeon), a bit strict, never 3D. Dark ink outline of varying width, flat colour, one hard cel shadow, small highlight, hatching, paper grain.
- Object drawn from the side with real proportions. Painted background fitting the topic (workshop lamp for the AK-47, western sunset for the Colt), blurred on close-ups.
- **Cutaway:** wall cut open with coloured hatched metal, dark cavity, and **each moving part in its own colour** (Colt: red spring, blue pawl, green latch). The colour stays the same all film.

## How it explains
For each part, in this order:
1. A hand pulls the part out and shows it; a paper **name tag** with a pointer appears.
2. The part goes back; the wall becomes a cutaway and the camera dives in like a microscope.
3. The part **works slowly and large**, with arrows showing force and direction.
4. The result is seen: what it hits or moves next.
5. Where it helps, one everyday comparison picture (a door for the bolt), a number dial, a stopwatch, a second view (cylinder from the front with "+1").

Also:
- Step counter at the top, all steps visible, done ones filled, the last one a secret "?".
- One action that does three jobs is split into 1, 2, 3 with three colours.
- A new visual event at least every 2-2.5 seconds.
- Mute test: with no sound the viewer still understands what moves what.

## Kit
- `kit/src/reel2d.py`: scenes, camera, `tag`, `counter`, `inset`, `arrow`, `stamp`, `coil`, smoke, sparks, subtitles, `run`. `ink2d.py` and `sk2d.py`: ink drawing and motion. `arm2d.py`: hands (`arm`, `wrap`).
- `kit/films/ak47/`: `gun.py` parts, `inner.py` mechanism, `fx.py`, `film.py`. Run `python3 bg.py` once first.
- `kit/films/kolt/`: `obj.py`, `film.py` in the newer engine. **Start new films from this one.** An 85 s film renders in about 4 minutes.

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
