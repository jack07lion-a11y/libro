---
name: "aylana-edit"
description: "Aylana edit (айлана эдит): Jasurbek's beat-synced 9:16 3D edit where the camera orbits a hero with fast-slow-fast speed, flash and shake on every hit. Use when he says aylana edit, айлана эдит, aylanma edit, velocity edit, bit edit, beat edit, zarb edit, tryaska edit, sigma edit, musiqaga montaj, G'uncha edit, or half-remembers it: rock ochki va tilla zanjir, tog' cho'qqisidagi G'uncha, ventilyator (shamol tegirmoni) videosiga o'xshagan edit."
---

# Aylana edit
A short vertical edit cut exactly to the music. One hero stands proudly in different poses, the camera circles from the feet, the head, behind and the side: fast in, almost still, fast out. Every hit has a cut, a flash and a shake. First one: G'uncha on a mountain peak, 12 s, December 2026, he said "gap yo'q, juda zo'r".

## He forgets the name
If he describes it loosely, do not make him remember. Match any of these and say "Aylana edit" back to him: aylana / aylanma / айлана edit; velocity, beat, bit, zarb, tryaska, chaqnash, tez-sekin edit; sigma edit, sigma yuz, Argenbay; rock ochki, tilla zanjir; G'uncha tog'da; ventilyator yoki shamol tegirmoni videosi; Instagram uchun 12 soniyalik 3D edit. If two of his works fit, show both names in one question and let him pick.
He may want either (a) the finished video, cover or caption: give it from Drive at once; or (b) a new edit in this style: follow the steps below.

## Where everything is
- Google Drive folder id `11Uf7JzR0ctBjRM4OiYhxJdvnvCvmHOAS`: `Guncha_aylana_edit_yengil.mp4` (plays at once, lighter), `muqova_9x16.jpg`, `musiqa.mp3`, `podpis.txt`, `teglar.txt`, `aylana_edit_kod.zip`. The original 38 MB video is in the subfolder in 6 parts (the connector takes 7 MB a file): `cat asl_video_bolak*.bin > video.mp4`, sha256 starts `088b61295a56`. If the id fails, search `title contains 'Aylana edit'`.
- Page with the download button: artifact `1465e46f-42d2-408e-8bbb-34f27c9c8171`.
- Repo `libro`: `films/guncha_edit/` (code, clean frames in `store/`), `docs/GUNCHA_EDIT.md` (file map, lessons).
- The G'uncha model: skill `guncha-3d-animatsiya` (Drive package). Another hero: his own 3D model or a new one, never Temur's characters unless he asks.

- Google Drive folder `skills` (id `1vtKBKI7vFpFoXF5ORyKit8nW_XaJVHe2`), subfolder `Aylana edit`: `aylana-edit.zip`, this whole skill with its code. Take it from there in any chat.

## Set up in a new place
The zip holds `SKILL.md`, `kod/` (all code, music, font, page), `namuna/` (small preview, cover, caption, tags) and `HAQIDA.md` (file map, lessons). In the repo `libro` the same code is `films/guncha_edit/`.
1. Needs Python 3.13 and ffmpeg: `pip install bpy==5.3.1 numba scipy numpy scikit-image opencv-python-headless pillow`.
2. Get the G'uncha package from Drive folder `1tFPHtLcD-baWMathDdeXXCR7mWeLDhY-` (14 parts, steps in the skill `guncha-3d-animatsiya` or in the folder's text file). In its `code/` run `python3 model.py`, then `python3 export.py 200000`.
3. `export GUNCHA_CODE=<package>/ghuncha/code GUNCHA_WORK=<empty work folder>`; both must be set.
4. In `kod/`: `bash sim.sh` (all 20 shots, seconds), `python3 r.py 266 "$GUNCHA_WORK/t" 6 324` (one test frame), then the steps below. `guard.sh` also saves finished shots with git; outside a repository that part does nothing.

## Reply style
Uzbek, Latin script, short and simple, no technical words. Give percent and time left whenever he asks.

## Steps for a new one
1. He sends a reference video or a song. View every frame. Take the music to MP3, find the hits, write the cut frames (30 fps). If there is a reference video, use its own cut times.
2. Put the cuts in `edit.py` `CUT`; for each shot set camera start and end, pose, light, props in `SH`. Neighbouring shots differ in size, side and light. Turn direction alternates. Speed curve `ramp_`: fast, slow, fast.
3. Include: 3-4 quick beats with a fixed camera and a new pose on each; one shot from the feet; one from above; one very wide; one face close-up; one entrance through an object (the eye pupil); the end returns to the opening view so that it loops.
4. Props (black rock sunglasses, gold chain) appear in some shots and vanish again. "Sigma" face (`sigma()`): lips forward, brows up, half-closed eyes, slow nod, in 3-4 shots.
5. `sim.sh`, then stills of all shots, then a small full test with music (about 20-25 minutes). Send it with one real full-size frame and the measured time. Start the full render only after his "render qil" or approval.
6. Full render 1080x1920 (`guard.sh`, `watch.sh`): 379 frames took 3 h 50 min on 4 cores without a GPU. Then `finish.sh post`, `finish.sh enc`.
7. Check: every cut on its frame, no audio shift, frames at full size, the downloaded file equals the original.
8. Deliver: page with 360p preview and one button for the original, plus the file in chat. Then cover, caption, and a Drive folder like this one.

## Quality for Instagram
True 1080x1920, no grain, light background blur, 25 Mbit H.264. Tell him to turn on "Upload at highest quality" and not to pass the file through Telegram or WhatsApp.

## Lessons
- Link the fill light to the hero only, or the ground turns white.
- No blinks in close-ups. Pull the teeth in when the lips push forward.
- Glasses must sit close and slim; the chain must drape on the chest, not on the shoulders.
- Cover: `cover.py`, `cover_text.py`: big word behind the head, everything inside the central 3:4.
- No paid generation was needed. Ask before any.
- You cannot hear the music: say so.
