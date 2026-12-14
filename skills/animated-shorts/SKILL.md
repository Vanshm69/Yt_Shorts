---
name: animated-shorts
description: Make viral-style animated YouTube Shorts with code - flat 2D characters lit inside a colourful 3D world (three.js + Remotion), no AI video generator. Covers studying a reference channel's latest shorts frame by frame at 30 fps with a measuring script, writing a numeric style bible, the paradox-hook script formula, fact-checked original stories, building and rendering the scene, background music and dramatic per-event sound effects, and closing the look gap with a team of measuring agents. Use when the user wants to make an animated short or explainer short, clone or learn a shorts style from reference videos, analyze a channel's shorts, or says "2D characters in a 3D world", "make a short like this channel".
---

# Animated Shorts (2D characters, 3D world, built in code)

The method in one line: **don't ask what a video looks like, measure it.** An opinion can't be
recreated; a number can. Every phase below ends in numbers you can check your own render against.

Make the *type* of short, never a copy: same lighting, camera, cuts and script formula, but your
own story, your own characters and your own world. Don't reuse a channel's characters, art,
stories or audio.

## Phase 1 — References (ask before downloading)

1. Get the reference channel from the user. Take its **latest 20 shorts** in the target style
   (about 18 min, ~32,000 frames). Confirm the channel and the count with the user before
   downloading anything.
2. Download with yt-dlp (`pip install yt-dlp` if missing). YouTube may serve an auto-dubbed audio
   track (e.g. German); ask for the **original** track:
   ```
   yt-dlp -f "bv*[height<=1920]+ba[format_note*=original]/bv*+ba/b" --merge-output-format mp4 \
     -o "refs/%(upload_date)s_%(id)s.%(ext)s" --playlist-end 20 "https://www.youtube.com/@CHANNEL/shorts"
   ```
   Check each file's audio language before transcribing; re-pull any that came back dubbed.

## Phase 2 — Measure every frame at 30 fps

A plain "analyze this video" samples a few frames. The look lives in the tiny stuff — micro
animation, small camera drifts, shading and light changes — which only shows at full frame rate.

```
python ~/.claude/skills/animated-shorts/scripts/measure.py refs --out analysis/ref
```
Per video it writes contact sheets (60 frames = 2 s per image; frame = (sheet-1)*60 + row*10 + col), a
per-frame CSV and a summary; `summary_all.json` holds the averages. It measures:
- **camera** by phase correlation, frame to frame *and* over a 15-frame lag (slow push-ins sit
  below 1-frame noise — the original analysis wrongly concluded "camera still 80% of the time";
  it actually moves in ~65% of frames)
- **hard cuts** (histogram break), seconds per shot
- **luma, contrast, saturation, near-black %, shadow tint** (blue/purple vs brown), first vs
  second half brightness (does the light shift at the explanation?)

Then review the contact sheets. **Watch the token cost**: 20 shorts = ~640 full-size sheets, and
5 Opus reviewers spent ~1.1M tokens on them (2026-12-10). Do it cheaper:
- Review 6-8 shorts, not 20; in the measured run all 5 reviewer groups reached the same rules.
- Run reviewers on `model: "sonnet"` (or haiku), 2-4 shorts each, and have them write findings to
  a file and return under 300 words.
- `cuts.txt` only catches hard cuts and flashes. It **misses dissolves** (most transitions in this
  genre) and flags whip pans, fly-throughs and lighting changes as cuts. Consecutive frame numbers
  are one event. Have reviewers classify the flagged events and count dissolves themselves.
Each reviewer returns findings with frame numbers. Merge into `style-bible.md` using
`reference/style-bible-template.md`. Every rule carries a number or a frame reference.

**Ready-made style: RicksClips3000** (20 shorts measured 2026-12-10), stored in this skill under
`reference/ricksclips3000/`. When the user wants shorts like that channel, use it instead of re-analyzing:
- `style-bible.md`: the build rules (format, transitions, camera, framing, characters, world, colour, captions, ending)
- `script-formula.md`: pace, hook patterns, "You see" placement, structure, the 20 topics already used
- `measurements.json`: per-video numbers for `measure.py --compare` (average under "average")
- `findings/group1-5.md`: the frame-by-frame review of every contact sheet, with frame numbers
It corrects several claims below: that channel changes scene every 3-4 s, mostly by 6-12 frame
dissolves and "travel-through" pushes into pupils, lenses and portholes; it has no ink lines on the
scenery; characters are ~3 heads tall; and it runs word-by-word captions at 70% height.

### What the tutorial's style measured (starting values — re-measure for your channel)
- Characters: flat 2D, but lit by the scene key light and casting real shadows. Bodies ~3.5
  heads tall, thin limbs, rounder heads than you'd guess. Many expressions (14 face states:
  laughing, whistling, nervous, shocked...).
- World: real 3D geometry with **black ink outlines on ~3 of 4 edges**, hand-painted-looking
  textures (wood grain, dark gaps between planks, stone), background depth-of-field blur so the
  eye lands on the character.
- Colour: heavily saturated, warm highlights, cool blue shadows, purple shadows at sunset,
  **no pure black anywhere**. Lighting follows the story: warm and bright during set-up, deep night
  blue as the explanation starts.
- Camera: almost never cuts (12 of 20 had one hard cut or none). It travels into the next moment.
  Moves glide over ~23 frames with ease-in/ease-out; between moves a slow constant push-in.

## Phase 3 — Script formula

Transcribe the originals with `python ~/.claude/skills/animated-shorts/scripts/transcribe.py refs`
(local faster-whisper, word timings; `pip install faster-whisper`; it resumes if stopped) and
confirm the formula holds for your channel:
1. **Hook = one sentence containing a paradox.** No intro, no setup.
   ("74 soldiers knock down an iron bridge just by walking across it.")
2. Escalate.
3. **Pivot** where the real reason comes out — this channel flips with the same two words,
   "You see", in 14 of 20.
4. Payoff, then **one last line where the twist lands**.
- Delivery: ~4 words/second (RicksClips3000 measured 3.7), almost no dead air. Count words/sec on the transcripts.

## Phase 4 — Story

- Pick a story the reference channel has **not** told; check their titles/transcripts first
  (the first topic in the source tutorial was dropped because the channel already had it at
  5.7M views).
- **Fact-check every number before writing a word** (date, counts, depths). Real facts often hold
  the best joke: "Luckily, the river was only 2 ft deep. Unluckily, the river was only 2 ft deep."
- Write the script to the formula, time it at ~4 words/s, and get the user's OK on it.

## Phase 5 — Build (three.js rendered by Remotion)

three.js does exactly this look (flat characters standing in a real 3D world); Remotion renders it
frame by frame, deterministically. Load the `remotion-official` skill (three.js section) for the
mechanics. Start from a 5-second look test before the full short.

- **Characters**: drawn in code (SVG/canvas → texture) on camera-facing planes using a *lit*
  material (`MeshStandardMaterial`, `alphaTest`, `castShadow`), so they catch the key light and
  cast shadows. Give them several face states.
- **World**: free CC0 3D models (trees, rocks, stalls, carts...) plus procedural textures painted
  in code (grass, cobbles, roofs, water). Build hero props in code (the bridge: towers, chains,
  deck; it bounces with every step until it fails).
- **Ink lines**: a custom post-process that finds edges from depth + normals and draws black
  lines. Run it **after** any blur pass — in the source project the blur ran in the same step and
  wiped the ink out completely.
- **Depth of field**: strong enough to see. A blur you can't see is a bug.
- **Grade**: saturated, warm key/cool fill, lift blacks (no pure black), purple shadows at dusk.
- **Camera**: keyframe glides of ~23 frames with ease-in-out, slow push-in between. Never snap
  (3-frame jumps read as cheap). Keep the camera from passing the subject.
- **Lighting cue**: switch to night blue at the pivot line.
- Audio: voice-over (see Voice below), music bed ~15 dB under the voice (see below), dramatic SFX on every event.

### Voice
Never clone the reference creator's own voice (a real person). Match the *style* instead: a fast, punchy
narrator with ~0.28 s between sentences and no dead air. Free and keyless: `edge-tts --voice en-US-AndrewNeural
--rate +12%`, one clip per sentence so sentence times are exact; ElevenLabs if the user has a key.

### Music bed (measured on 6 RicksClips3000 shorts)
Music plays under the whole short, starting with the voice at 0.00 s (no intro). Measured with 50 ms RMS:
quiet floor (10th pct) ~-28.4 dB, voice (90th pct) ~-13.6 dB, so the bed sits **~15 dB under the voice**.
1. **Mood follows the story**: curious/playful orchestral or pizzicato loop for setup and explanation, dark
   or tense strings from the pivot (night, danger), back to the curious loop for the payoff/tally.
2. **Source**: Epidemic Sound "Musical, Loop, ..." entries via the same `search_sound_effects` tool
   (e.g. "funny orchestra curious mysterious loop", "dark loop string ensemble"). One download per track.
3. **Level**: measure each loop's median RMS vs the VO's 90th pct; pre-gain with ffmpeg (`volume=NdB`) so the
   gap is ~15 dB, rather than Remotion volume above 1.
4. **Place**: `<Audio loop>` in a `<Sequence>` per mood section, 12-frame fade in, 15-frame fade out,
   sections overlapping ~15 frames as a crossfade; anchor section edges to sentence times.
5. **Master**: compare floor/voice/gap with the reference numbers above; if the whole mix is quieter, raise
   it with `-af "volume=XdB,alimiter=limit=0.89:level=false"` (audio only, `-c:v copy`) and check 0 clipped samples.

### Dramatic SFX (RicksClips3000 style: a sound for everything that happens)
The channel punctuates every on-screen action with an exaggerated, literal sound: a gunshot when a gun
fires, bangles jingling when bangles move, a skid when a vehicle stops. Silence between voice lines is rare.
1. **Cue sheet**: walk the script sentence by sentence and list every visible event: actions (fire, hit,
   paint, brake, run), reveals, cuts and fades, numbers appearing, the punchline. Anchor each to a word
   time (`wordAt(sentence, "word")`) or a shot's `from`, never a hard-coded frame, so cues follow re-timed VO.
2. **Defaults per event**: deep cinematic boom on the hook, the big reveal and the final line; whoosh
   (~0.35 vol) ~6 frames before every fade transition; record scratch on a comic cut or a sudden freeze;
   rising riser timed so its peak lands on the reveal; pop/tick per number in a tally; literal sounds for
   literal actions (gunshot, skid, splat, roar, laugh).
3. **Source**: Epidemic Sound through the Higgsfield connector (`search_sound_effects` → `download_sound_effect`
   → curl to `public/sfx/<name>.mp3`). Downloads use the user's allowance: one per sound per video, reuse that
   file for repeated cues in the same video. `elevenlabs` sound generation is the fallback.
4. **Find the loud point** of each file (0.1 s energy bins via ffmpeg + numpy) and offset the cue so the
   peak, not the file start, lands on the event (e.g. a skid peaking 1.9 s in starts 1.9 s early).
5. **Place** each cue as `<Sequence from={at} durationInFrames={len}><Audio src=... volume={fade-out}/></Sequence>`;
   VO stays on top (SFX 0.35-1.0, booms loudest), fade the last ~8 frames so long files don't bleed.
6. **Check** the mix with `ffmpeg -af volumedetect` (max under -1 dB) and listen to the hook and the reveal.

### Remotion + three.js gotchas (found building the first short, 2026-12-10)
- Pass `preserveDrawingBuffer: true` if you give `<ThreeCanvas gl={...}>` your own settings; otherwise frames can come out empty.
- `@react-three/postprocessing`'s `<EffectComposer>` renders nothing under Remotion. Build the chain
  by hand with the `postprocessing` package (`EffectComposer` + `RenderPass` + `EffectPass`) and call
  `composer.render()` in `useFrame(..., 1)`. Check a still's mean/std; a flat navy frame means 3D drew nothing.
- With a composer, `toneMappingExposure` has no effect: grade inside the chain (`BrightnessContrastEffect`).
- Brown shadows: add a small custom `Effect` that mixes dark pixels toward blue-violet (weight `(1-luma)^2.2`),
  and use a cool hemisphere ground colour (e.g. `#5a4f8f`), not brown bounce.
- 2D characters: canvas-drawn `CanvasTexture` on a plane, `MeshStandardMaterial` + `alphaTest`, plus a
  `MeshDepthMaterial` (RGBADepthPacking, same map and alphaTest) as `customDepthMaterial` so the shadow has the character's shape.
  Put the key light on the camera's side, or the flat character is backlit and goes dark.
- Keep the camera drifting after keyframes end (add a small `f * k` term), or `camera_moving_pct` drops far below ~79%.
- Measure stills with the same stats as `measure.py` before rendering video; the first look test was +0.12 luma
  and brown shadows until graded.

## Phase 6 — Check stills before rendering video

Render one still per shot first and look at each. Typical faults found this way: camera inside a
house, wrong colours (teal trees), an occluder (a chain) across the faces, camera flying past the
character.

## Phase 7 — Close the gap with measuring agents

Put your frame next to a reference frame. If yours looks dull or cheap, don't tweak by eye:
1. Measure your render: `measure.py renders --out analysis/mine`, then
   `measure.py --compare analysis/ref/summary_all.json analysis/mine/summary_all.json`.
2. Run **one study agent per topic**, each putting reference frames beside yours and reporting
   measured differences, not opinions: colour · ink lines · light & shadow · textures ·
   characters (proportions measured across many references) · depth & framing · motion (camera
   and characters). Add one for sound.
3. Run **rebuild agents**, one per area (camera, world, characters, final look). **Split files, not
   just jobs**: each agent gets its own copy (git worktree) and owns specific files nobody else
   touches; merge back file by file.
4. Re-measure. Expect to find your own earlier notes were wrong — keep only what a measurement
   confirms.
5. Repeat until the compare table is close and the side-by-side holds up.

## Gap list from the source project (check these first)
| Problem | Reference | Fix |
|---|---|---|
| Ink lines | on ~75% of edges | edge pass after blur; check it survives the pipeline |
| Blur | clearly visible background DOF | raise it until visible |
| Camera moves | ~23-frame ease glides | no 3-frame snaps |
| Blacks | none pure | lift blacks in the grade |
| Sunset shadows | purple | not brown; check `shadow_tint` |
| Body | ~3.5 heads tall | not under 3 |
| Limbs | thin | source build was 5x too thick |
| Look | bold, high contrast, painted | not pastel/flat/plain |

## Deliverables
`style-bible.md`, `script.md` (with sources for each fact), the Remotion project, a still per shot,
the compare table, the SFX cue sheet, and the final 1080x1920 30 fps MP4 with VO + music + SFX.
