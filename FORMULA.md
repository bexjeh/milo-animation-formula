# The Milo Animation Formula

A studio-ready formula for AI animation video of **Milo the Orange Cat and
the Rain Lantern** — the story of a small cat lost in the rain who finds an
unlit paper lantern, lights it, and warms a whole street with its glow.

The judged entry is the 998-character formula that `main.py` writes to
`entry.txt`. This document is the full working version behind it: the same
locks, the same workflow, expanded so a stranger can run it without asking
a question.

## 1. The story spine

Six scenes, one arc, no detours:

1. **Rainy street** — Milo shelters under an awning, cold and alone.
2. **Alley** — Milo finds the lantern, dark and forgotten.
3. **The nudge** — Milo touches the lantern with his nose.
4. **First spark** — a small light catches inside the paper.
5. **Glow spreads** — the light grows; the rain softens around it.
6. **Lantern's glow** — the lantern burns warm and steady; Milo sleeps in
   its light while the street glows amber behind him.

Every scene must answer three questions before it is generated: what does
Milo do, what does the light do, what does the rain do. If any answer is
missing, the scene is not ready.

## 2. The Milo lock (paste at the start of every shot)

> Milo, small orange tabby, amber eyes, white chest patch, cream belly,
> pink nose, short tail, dark tip; same size, same coat, same 3/4 view,
> every scene.

Rules of the lock:

- **Never reword the cat.** Copy the lock verbatim into every prompt. New
  wording is how drift starts — a bigger cat in scene 3, a different tail
  in scene 5.
- **One reference sheet.** Generate a single character sheet first (front,
  3/4, side, sleeping curl) and use it as the image reference for every
  scene. No scene is generated from text alone.
- **Fixed seed.** Seed 7 for every video generation. A changed seed is a
  changed cat.
- **Continuity check.** Before accepting a scene, hold its last frame next
  to the previous scene's last frame: same cat, same glow, same rain. If
  anything moved that the story did not move, regenerate.

## 3. The prompt formula

```
[LOCK] + [SCENE] + [ACTION] + [LIGHT] + [SOUND]
```

- **LOCK** — the Milo lock above, verbatim.
- **SCENE** — one place, one time of night, one weather state.
- **ACTION** — one thing Milo does, in plain verbs.
- **LIGHT** — where the lantern light falls and how strong it is.
- **SOUND** — the rain, the piano, the hum, at their scene levels.

Camera language, fixed for the whole film: eye-level, slow push-in,
35mm lens, 16:9, 24fps. One lens, one height, one speed — the camera
never becomes a second character.

## 4. Look: palette and grade

- **Palette** — wet indigo street against warm amber lantern glow. The
  film lives in that contrast: cold blue everywhere, warm amber only where
  the lantern reaches.
- **Grade (DaVinci Resolve)** — teal shadows, amber highlights, gentle
  film grain, no crushed blacks (the rain must stay visible).
- **Light arc** — scene 1 is almost all indigo; by scene 6 amber owns the
  frame. The grade follows the story, not the other way round.

## 5. Sound: the three layers

The same three layers run through all six scenes; only their balance
moves.

| Layer | Source | Scene 1 | Scene 6 |
| --- | --- | --- | --- |
| Rain | steady loop, no thunder | -18 dB, forward | -24 dB, behind the glow |
| Piano | soft, sparse, one motif | -14 dB | -14 dB, motif resolved |
| Lantern hum | 220 Hz sine, warm | silent (lantern dark) | -20 dB, steady |

Master at -14 LUFS. The hum enters only when the lantern lights — it is
the sound of the story turning.

## 6. Tool chain and settings

| Step | Tool | Settings |
| --- | --- | --- |
| Character sheet | Midjourney | same prompt + seed 7, 4 views on one sheet |
| Storyboard | any board tool | 6 frames, one per scene, locked before video |
| Video | Kling image-to-video | seed 7, CFG 7, 24 fps, 16:9, image reference = sheet |
| Upscale + clean | Topaz Video AI | upscale to 1080p, denoise light, no sharpening |
| Grade | DaVinci Resolve | teal shadows, amber highlights, film grain |
| Mix | Audacity | rain / piano / hum per the table above, master -14 LUFS |
| Continuity | frame compare | last frame vs previous last frame, cat + glow + rain |

## 7. Workflow, start to finish

1. **Lock sheet + seed 7.** Character sheet first. Nothing else starts
   until the sheet is approved.
2. **Storyboard 6 scenes.** One frame per scene, with the three
   questions answered for each.
3. **Generate video.** Image-to-video from the sheet, seed 7, CFG 7,
   24 fps, 16:9.
4. **Upscale + denoise.** Topaz, light touch.
5. **Grade.** DaVinci, teal shadows, amber highlights.
6. **Mix.** Audacity, three layers, master -14 LUFS.
7. **Continuity check.** Cat, glow and rain match the previous scene's
   last frame. Fail means regenerate, not patch.

## 8. Why it holds

The formula works because it removes decisions instead of adding them.
One cat description, one seed, one lens, one palette, three sound layers.
A model given fewer choices to make has fewer ways to drift — and the
continuity check catches the drift that remains. That is the whole
formula: lock everything that must not change, and let only the story
move.
