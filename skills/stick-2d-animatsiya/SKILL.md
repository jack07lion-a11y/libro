---
name: stick-2d-animatsiya
description: "Jasurbek's Stick 2D animatsiya: funny 9:16 cartoon (10-15 s) with thick black outlines, white-skinned characters, painterly background, hand-drawn-feel motion, voice-synced lips, sound, cover and caption, built from code. Use when he says or types stick 2D animatsiya, 2D stick, stik animatsiya, stick multfilm; стик 2D анимация, 2Д стик, стик мультфильм; stick 2D animation, stick cartoon; Stick 2D 动画, 棍子2D动画; رسوم ستيك متحركة, ستيك 2D; or asks for a video like 'Uyda to'p o'ynama' or 'Tuzi sal kam'. If no topic is given, invent an original one. Not for plain '2D animatsiya', 'kulgili 2D' or 'qalam animatsiya' (other skills)."
---

# Stick 2D animatsiya

Teglar: `stick 2d animatsiya` `2d stick` `stik animatsiya` · `стик 2D анимация` `2Д стик` · `stick 2D animation` `stick cartoon` · `Stick 2D 动画` `棍子2D动画` · `رسوم ستيك متحركة` `ستيك 2D`

Three finished films set the bar: "Uyda to'p o'ynama!" (12.4 s) "Tuzi sal kam" (12.7 s) and the epic "The Last Realm" (34 s, four characters, several sets); their full source is in `examples/`. Take the method and quality from them, never the characters, place, joke or lines. The style is a drawn cartoon with full bodies; "stick" is the name he gave it, so do not draw line-figures.

## Uslub qulfi (egasining talabi, 2026-12-30): HECH QACHON O'ZGARTIRMA
Chizishdan oldin `references/namuna/` dagi ikkala rasmni OCHIB KO'R. Natija ular bilan yonma-yon bir oiladek turishi shart.
- Personaj: SOF OQ teri, qalin qora kontur, katta yumaloq bosh, kalta tana, ochiq ko'rinadigan katta qo'llar.
- Chuqur mimika va jonli harakat; yuzning yirik planlari; har 1-3 soniyada yangi poza yoki kadr.
- Kiyim tekis rangli, fon issiq va hajmli, yozuv tepada oq, qora konturli.
- Boshqa uslubga o'tma: siyoh/qalam rasm (Reshotka, Eshik, Quduq, qalam animatsiya), ingichka chiziqli "stick odam", 3D, rangli terili yoki realistik qahramon TAQIQLANADI. Egasi shu ishda o'zi aniq so'rasagina.
- Har yangi filmni `engine/` bilan qil, dvigatelni noldan yozma. Topshirishdan oldin o'z kadrlaringni namuna yoniga qo'yib solishtir.

## Egasining syujeti bo'yicha film (bu rejim pastdagi kulgi va 10-15 s qoidalaridan USTUN)
- Misol filmlardan FAQAT uslub olinadi. Hazil, syujet qolipi, personaj, muhit, shablon olinmaydi: hammasi shu syujet uchun yangidan chiziladi.
- Syujet va ma'no aniq saqlanadi. Uzunlik syujetga qarab, chegara yo'q. 9:16.
- Narrator YO'Q: faqat personajlar gapiradi. Qissada aytib berilgan joylar tasvirda ko'rsatiladi.
- Ekranda yozuv, subtitr, UI YO'Q. Personajning o'yi boshi ustida tasvir bo'lib chiqishi mumkin.
- Kinematografik rejissura va rakurslar. Qo'l, oyoq, yuz mimikasi va tana harakati namuna videolar darajasida to'liq.
- Ovozlar: ElevenLabs tayyor kutubxonasidan, KLONLANGAN ovoz ishlatilmaydi; qaysi personajga qaysi ovoz, o'zing tanlaysan.
- Effekt va tabiiy tovushlar: ElevenLabs. Musiqa: kreditni tejab 5-15 s lik bir necha bo'lak yaratib, har xil qilib takrorla; yetmagan joyini kod bilan o'zing yoz (gibrid).
- Tartib: syujet -> storibord (rasm) -> egasi ko'radi -> ovoz va film. Pulli yaratishdan oldin narxini ayt.

## How to work with him
- Answer in simple, short Uzbek Latin, call him "shef", no technical words. If he writes in another language, answer in that one. Film dialogue is Uzbek Latin unless he names a language.
- He gave a topic, plot or lines: use his, improve weak spots in one sentence. He gave none: pick everything yourself and do not ask.
- Once started, do not stall with questions. State voice cost before generating voices (roughly 25-100 ElevenLabs credits for 3-5 short lines); one take each, never regenerate to retry.
- Finish with: video, 9:16 cover, caption with hashtags. Say plainly that you cannot hear audio or test on a phone.

## Make every film unique
Before writing, decide these fresh, and check that they differ from the examples and from anything made earlier in the session or project: place and time of day, palette, 1-3 characters (body build, hair, hat, clothes, colours), one key object that goes wrong, the twist, the camera plan, the music riff. No characters from other people's cartoons or brands. Real-life Central Asian situations work well: bazaar, taxi, wedding, school, barber, neighbour, phone, tea, guest.

## Story shape (10-15 s, 300-450 frames at 30 fps)
1. 0-3 s: a face already doing something; one short line that sets the rule or wish.
2. 3-6 s: confident action; the viewer sees the disaster before the hero does.
3. 6-8 s: disaster in one clear shot, then a freeze: eyes slide to camera. Silence here sells the joke.
4. 8-11 s: someone asks an innocent question or repeats the hero's own words back.
5. 11-15 s: the punch line, then one wordless reaction after it.

At most 5 lines, 2-5 words each. Check the logic of every shot (a guest asking "is it ready?" must have an empty plate). An animal or bystander watching with changing eyes adds a second laugh for little work.

## Build
```bash
bash <skill>/new_film.sh films/<nom>     # installs what is missing, copies engine + a running template
cd films/<nom> && python3 film.py sheet 6        # contact sheet of the whole film: LOOK at it
bash build.sh <nom>                                # frames + sound + cover + mp4, about a minute
```
Write files under the project, not inside the skill folder. If the sandbox cannot install `skia-python` (needs libEGL), say so and suggest running the same request in Claude Code.

Order: story → voices → characters and set on one test sheet → poses, lips, camera → sound → full sheet check → build → cover → deliver. Read `references/style.md` before drawing; it has the measured numbers and the mistakes already paid for.

- `engine/people.py`: `person('nom', build, ...)` makes a new character from options; subclass `Person` for anything it lacks. White skin always.
- `engine/anim.py`: `Actor(who, keys, lips, cuts)`, `Film`, `cover`, `caption`, `lit`, `shake`. Template `film.py` shows all of them.
- `engine/cast2.py`: two-bone arms. `la(who,dx,dy)` / `ra(...)` give the wrist relative to the shoulder; hands: relax, open, fist, point, pinch, flat, grip, thumb. Props go in `pl` / `pr`.
- `engine/lips.py`: `table(mp3, words, start_frame)` turns ElevenLabs word timings into mouth shapes.
- `engine/sfx.py`: boing, clink, wood, whoosh, crash, pluck, shaker, pour, scrape, pop, gulp, dong, meow, thump, step, ding, slide; ambience; `Mix`.
- `examples/realm/`: longer epic film: `heroes.py` subclasses `Person` (cape, crown, goggles, kite), `world.py` has a set per location, `film.py` shows falling landings, colour draining, bursts and a title card. Run it with `STICK=<skill>/engine`.
- `examples/osh/yard.py`, `examples/top/room.py`: how rich a set should be. The template's plain fence is only a placeholder; draw a set at this level.

Eyes: dot, wide, tiny, happy, shut, squeeze, half, angry, sly (or a pair for left/right). Mouths: A E O U N M GASP GRIN GRIT rest SMILE SAD WAVE SMIRK.

For 25-40 s use the same shape with 8-11 shots and about 8 short lines; expect ~200 credits and a build of about two minutes.

## Voices
With the ElevenLabs connector use `eleven_v4`, a different voice per character, emotion tags in brackets. Uzbek voices used before: Pahlavon Mirzayev `BvU4zSojYIQElGEUzxTw` (warm man), Farruh `9TwIsobDB8LwfbmaVTlt`. Confirm they still exist with the voice list, and vary them between films. Word timings come back with the generation. For a child, pitch up with `rate=1.13` in `Mix.voice` (length and word timings stay the same). If `elevenlabsusercontent.com` is blocked, use the fallback download link. No connector: make the film with captions and effects, and say the voice is missing.

## Check before delivering
View the contact sheet and enlarge the key frames. Hands visible and not behind the head; the held object not covered by the palm; caption not touching a head; nothing pale crossing a face; feet and shadows on the ground; mouth moving only while its owner speaks; loudness near -14 LUFS; duration as planned. Fix and re-render: it is cheap.

## Cover and caption
Cover: `cover.py`, strongest shocked pose, 2-line title in white and yellow, everything important within y 240-1680 so Instagram's 3:4 grid does not cut it. Never ship it unseen.
Caption: hook line quoting the film, 1-2 lines of context, a question or a "write X in comments" call, about 10 hashtags. Uzbek Latin by default. Claim only what is true about how it was made.
