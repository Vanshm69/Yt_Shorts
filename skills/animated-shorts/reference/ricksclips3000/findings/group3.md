# Group 3 findings: videos 09, 10, 11, 12

Source: every contact sheet of all 4 videos read (09: 32 sheets, 10: 32, 11: 33, 12: 33), plus cuts.txt, frames.csv-derived runs and summary.json. All videos are 30 fps, 1080x1920 vertical. Frame f = (sheet-1)*60 + row*10 + col.
Frame numbers inside dissolves are approximate to +/-2 frames (contact-sheet resolution).

## Measured baseline (summary.json)

| Video | Frames | Dur | cuts.txt events | Genuine hard cuts | Camera moving | Luma | Contrast | Sat | Near-black | Shadow tint |
|---|---|---|---|---|---|---|---|---|---|---|
| 09 car/insurance | 1867 | 62.25 s | 9 | 7 | 67.0% | 0.394 | 0.223 | 0.457 | 4.51% | +0.049 |
| 10 roller-coaster loop | 1895 | 63.17 s | 0 | 1 (f630, missed) | 83.7% | 0.409 | 0.179 | 0.492 | 1.91% | +0.110 |
| 11 Baker-Miller pink jail | 1957 | 65.25 s | 5 | 0 | 74.8% | 0.519 | 0.193 | 0.375 | 1.25% | +0.042 |
| 12 railroad gaps | 1955 | 65.17 s | 2 | 0 | 89.3% | 0.443 | 0.199 | 0.488 | 0.21% | -0.051 |

Group means: 63.96 s, camera moving 78.7% of frames, luma 0.441, contrast 0.199, saturation 0.453, near-black 1.97%.

---

## 1. Cuts and transitions

### Classification of every cuts.txt event

| Video | Frame | What it really is |
|---|---|---|
| 09 | 37/38 | Camera flies out through the windshield (fly-through), not a cut. dy -5.1 at f36 |
| 09 | 99 | Hard cut, punch-in on red car brake-check |
| 09 | 145 | Inside a dissolve f142-150 (8 fr) |
| 09 | 209 | Hard cut to medium shot of green-shirt guy |
| 09 | 884 | Hard cut dusk -> night (luma 0.46 -> 0.22) |
| 09 | 1101 | Hard cut office -> night pool (0.525 -> 0.324) |
| 09 | 1161 | Hard cut pool -> night driveway/police (0.38 -> 0.32) |
| 09 | 1657 | Hard cut to dashcam POV with HUD (0.318 -> 0.403) |
| 11 | 609 | Inside a dissolve f607-620 |
| 11 | 789 | Floor-crack FX burst, same shot |
| 11 | 1164/1167/1168 | One continuous camera rise through ceiling/roof (luma 0.728 -> 0.319 -> 0.647; f1165 dx -8 dy -40) |
| 12 | 112 | Train passing in the foreground occludes frame (foreground wipe) |
| 12 | 1928 | Explosion white-out at the end (luma 0.578 -> 0.889 over f1926-1930) |

Detector precision: 8 of 16 events are genuine hard cuts (09 only, 7 of 9). Videos 11 and 12 have 0 genuine hard cuts.

### Missed transitions (not in cuts.txt)

- 09: dissolve f306-322 (16 fr, diagonal light streak); hard cut f387; dissolve f480-484; dissolve f606-612 (to dusk); dissolve f830-838; dissolve f965-982; foreground wipe f1307-1325 (car edge/wiper sweeps across); dissolves f1398-1404, f1498-1504 (light streak), f1688-1700, f1802-1806.
- 10: dissolves f78-86, f203-215, f295-304 (day->night), f482-488, f665-672, f906-925 (night->day), f1005-1022, f1027-1035, f1080-1090, f1312-1330, f1388-1394, f1440-1450, f1626-1636; hard cut f630; whip/orbit f1097-1113 (11.5 px/fr).
- 11: dissolves f106-120, f243-250, f367-382, f449-460, f657-663, f906-924, f970-980, f1311-1325 (with window-grid overlay), f1785-1800; foreground-character wipes f413-425 and f700-710; push into a CRT screen f1390-1398.
- 12: fast tilt/fly to the desert f274-276; fly-through past a foreground box f296-316; dissolves f348-354, f404-409, f647-652, f784-790, f842-848 (contains the f852-853 jump), f944-950, f1080-1086, f1434-1444, f1631-1637, f1790-1799, f1887-1895; whip pan f630-637 (16.4 px/fr, fastest in the group); lamp-post foreground wipe f789-791; push through a carriage window f800-828; colour jump f1518-1519 is the rail heat ramp, not a cut.

### Transition counts

| Video | Dissolves | Hard cuts | Foreground wipes | Fly/push-through | Whip |
|---|---|---|---|---|---|
| 09 | 10 | 7 | 1 | 1 | 0 |
| 10 | 13 | 1 | 0 | 0 | 1 |
| 11 | 10 | 0 | 2 | 2 (roof, CRT) | 0 |
| 12 | 11 | 0 | 2 (train, lamp post) | 3 (box, window x2) | 1 |
| Total | 44 | 8 | 5 | 6 | 2 |

65 transitions in 255.8 s = one every 3.9 s. Dissolves are 44/65 = 68%. Hard cuts are 8/65 = 12%, and 7 of them are in one video.
Dissolve length: 5-20 frames; most are 6-10 frames (25 of 44). The longer ones (15-20 fr) carry time-of-day changes (09 f306-322; 10 f906-925; 11 f906-924).

### How the camera gets between moments

The camera usually keeps moving through a dissolve: the outgoing shot is still pushing or panning when the incoming one fades in, so movement never stops. Typical patterns:
- Character exits frame -> camera keeps going -> dissolve. Examples: 12 f720-760, f1144-1150 and f1745-1760.
- Something passes close to the lens and wipes the frame: 09 f1307, 11 f413 and f700, 12 f112 and f789.
- The camera flies through a surface into the next place: through the windshield (09 f37), through the roof up to the map (11 f1143-1200), into the CRT screen (11 f1390), through the carriage window (12 f800-828).

---

## 2. Camera

Moving frames: 67.0% / 83.7% / 74.8% / 89.3% (mean 78.7%). Static holds exist, but they are short: two-shot dialogue (11 f1617-1720, 103 fr; 12 f1380-1430, about 50 fr) and gags (12 rail close-up f1200-1320, 120 fr, fixed camera).

Move runs (speed > 0.25 px/fr for 8 or more frames): 09 16 runs, 10 20, 11 9, 12 21 = 66 runs.
- Length 8-88 frames. Median about 15 frames (0.5 s).
- Long slow moves (more than 45 fr): 09 f1584-1632 (49 fr, 1.4 px/fr); 10 f388-450 (63 fr, 1.6), f693-745 (53, 1.2), f1435-1522 (88, 2.4), f1573-1632 (60, 2.8); 11 f1726-1785 (60, 2.8). These are slow push-ins at 1.2-2.8 px/fr held under narration.
- Fast moves (peak more than 7 px/fr): 10 f86-107 (7.9), f1097-1113 (11.5); 12 f630-637 (16.4), f996-1016 (10.1). These are whip, orbit and reveal moves, 8-21 frames long.

Shot types:
- Medium full shot of a character, head at about 25-35% from the top. This is the default.
- Close-up where the face fills 40-60% of the width (12 f425-455 boss leaning to lens; 11 f1846-1900).
- Extreme wide establishing shots: 09 highway, 10 park, 11 farmland aerial, 12 canyon.
- Low-angle hero shots: 12 f407-419, f480-530.
- POV and rail-level shots: 10 f1120-1260; 12 f1700-1735, f1440-1499.
- Top-down shots: 11 f180-239.

Move vocabulary:
- slow push-in on the speaking character (the most common)
- orbit/truck around the character to reveal the set (12 f490-530, f560-580)
- crane down/up (09 f418-468; 11 f180-239, f1143-1200)
- pull back to reveal (10 f25-60; 11 f1553-1560)
- whip pan (12 f630-637)

Easing: moves start and stop smoothly. Velocity ramps up over about 5-8 frames and settles over about 10-15 (09 f38-50 ease-out about 15 fr; 12 f320-347 push decelerates). No linear starts or stops were seen.

Framing:
- Single characters are usually centred horizontally, or at one-third in two-shots.
- Headroom is small. The top of the head or hat sits at about 15-30% of frame height. The upper 15% is sky or set.
- The caption band (60-75% of height) usually falls over the character's torso or legs, or over the ground. Faces are kept above the caption band in every sheet; I saw none overlapped by text.
- Bottom 25%: ground texture (ballast, planks, floor) with strong perspective lines.

---

## 3. Characters

- Flat 2D, Cyanide-and-Happiness-like: a circular white head with a dark-brown or near-black outline of about 3-4 px at 1080 width; dot or ring eyes; small line mouths. Bodies are a capsule torso with stick limbs, about 2.5-3 heads tall.
- Costumes give identity through one strong silhouette prop:
  - 09: yellow shirt; insurance agent in a navy suit.
  - 10: rival with a moustache.
  - 11: guards with caps; inmate.
  - 12: bowler hat plus mustard vest (boss); striped engineer cap plus teal vest (engineer); top hat (tycoon); navy conductor cap.
  - Clothing has simple cel shading and gold buttons. Clothes are drawn, not 3D.
- Expressions change every 3-8 frames while speaking, in time with the caption words (09 f0-35; 12 f540-560). Mouth shapes alternate about every 3-4 frames (09 f965-1100; 12 f1380-1430).
- Emotion FX are drawn on top of the character:
  - Face colour fills purple from the chin up over 8 frames (12 f525-533) and drains top-down over 9 frames (f600-609).
  - Steam puffs (12 f525-600), a sweat drop (09 f1657+; 12 f870-960), spiral dizzy eyes (10 f1740-1780) and red rage veins (11 f800-880, f1930-1956).
- Characters are lit by the world: they take the scene tint (purple at dusk in 09, blue at night) and cast a soft 3D shadow on the ground (09, 12 f960-1019 newspaper reader).
- Sprite flips for facing: 11 f25-30. Walk cycles use about 2-3 frames per pose (11 f480-500).
- Props are 3D objects held by 2D characters: newspaper, sign, briefcase, teacup, hammer, coin.

## 4. World

- Every set is full 3D with PBR-like materials and real-time shadows.
  - Realistic ballast and pebbles (12), realistic grass (09 f306+), wood planks and railings (12), glass-roof station with a clock tower (12 f960-1079), plush red train interior with warm bulbs (12 f800-900), jail cell, cafeteria and farmland (11).
  - Low-poly stylised props sit next to realistic ground textures.
- Depth cues: parallax from near objects (rails, railings, lamp posts), distant mesas, atmospheric haze, depth of field on backgrounds (11 cafeteria f970+; 12 f300-318), and motion blur on fast moves (12 f120-180, f274-318).
- Scale gags use the world: a deep blue void "you can't see the bottom" (12 f230-265), a tiny worker on a beam.
- Location count: 09 about 14, 10 about 13, 11 about 12, 12 about 14 distinct sets in about 64 s. That is a new place about every 4.5 s.
- Background extras are present in crowd scenes (12 f1040-1079 station crowd; 10 grand opening).

## 5. Colour and light

- Saturated and warm-dominant. Mean saturation is 0.453 (range 0.375-0.492). Near-black averages 1.97%, so true black is rare except at night.
- Each video has a two-hue anchor:
  - 09: red car vs blue sky, then purple dusk.
  - 10: blue sky vs orange/teal.
  - 11: teal-blue cell vs Baker-Miller pink.
  - 12: orange-red canyon vs cobalt sky, with magenta/violet accents.
- Time-of-day arcs, measured:
  - 09 goes day -> dusk (f606-838, sheets 12-14, near-black 10.9-15.3%) -> night (f884-1300, sheets 21-22 luma 0.21-0.22) -> rainy teal morning -> day. Luma by half: 0.430 then 0.357.
  - 10 goes day -> night (f295-906, sheets 6-7 near-black 13.8% / 22.7%) -> day. Luma by half: 0.339 then 0.479.
  - 11 stays day. Night control room f1311-1390; sheet 23 near-black 22.5%.
  - 12 stays day, with a sunset finale (f1790-1954).
- Every video has at least one lighting shift.
- Emissive colour ramps are used as story beats:
  - 12: rails heat violet -> magenta -> pink -> yellow over about 60 frames (f1152-1215). A second ramp, violet -> magenta -> orange -> white-yellow, takes 16 frames (f1514-1530) and comes with sparks.
  - 10: the track glows orange f1683-1700; the string lights glow at night.
  - 11: pink glow plus pink flake particles f1617-1720.
- Particles appear in every video:
  - sparks: 10 f16-22; 12 f0-60, f770-779, f1520-1535, f1853-1859
  - money: 09 f457-480
  - debris: 09 f118; 10 f1430-1460
  - confetti: 10 f906+
  - pink cubes with a radial white flash: 11 f1546-1555
  - shockwave rings: 11 f837, f880; 10 f1863
- Big finale explosions: 10 (white-yellow fireball over 12 frames from f1863, then a mushroom cloud) and 12 (fireball from f1927, peak luma 0.889 at f1928-1930, then a mushroom cloud by f1940).
- Shadow tint: mean +0.038. 10 is warmest (+0.110; sheets 24-25 +0.48 / +0.44). 12 is cool (-0.051) except sheets 3-4 (+0.43 / +0.41).

## 6. On-screen text

- Word-by-word captions. White, bold rounded geometric sans (Montserrat/Poppins ExtraBold-like), with a thin dark outline plus a soft drop shadow.
- Size: cap height about 2.5-3% of frame height. Centred horizontally. The baseline sits at about 70% of frame height (y about 233/331 in every sheet cell). Measured identical in all 4 videos.
- 1-3 words per caption. Most are 1-2 words, for example 12's "a finger", "wide", "gap", "between", "every", "single", "rail,". Each caption holds about 5-15 frames, and longer holds come on punch words (12 "purple." about 20 fr).
- The switch is a hard swap, with no pop, scale or colour animation. Punctuation is kept ("rail,", "purple.", "Meanwhile,").
- Captions are never hidden. They stay through dissolves and explosions (12 f1928-1954).
- Diegetic in-world text is a recurring device:
  - 09: "PAID" sign; "DAYS SINCE NECK INJURY" counter flipping 2->0 (f1060-1064); dashcam HUD with REC dot, timestamp and MPH counting 0->54->0 (f1685-1807).
  - 10: "GRAND OPENING" banner; "FIRST!" sign.
  - 11: "P-618 BAKER-MILLER PINK" poster.
  - 12: "FIRST LINE IN GETS IT ALL!" banner; "VANDERGOLD" carriage; "RED CANYON SHORT LINE"; newspaper "THE CLICKETY CLACK LINE!"; "ALL ABOARD!" sign; calendar "1880 MAY".
- There are no title cards, no channel logo and no subscribe overlay.

## 7. Opening 3 s (f0-90) and last 3 s

Openings:
- 09: in medias res inside the car. Expressions change every 4-8 frames. The first caption is at f0 ("He"). By f37 the camera has flown out through the windshield to the exterior.
- 10: a hammer smash with orange sparks at f16-22, then a crane pull-back reveal at f25-60, then a rise/orbit at f86-107 (7.9 px/fr).
- 11: a guard paints the wall pink at f0-60, then a truck to the poster at f68-80.
- 12: a character saws a rail with sparks at dusk, with a train headlight in the distance (f0-60). The camera orbits at f54-80.

All 4 openings share a pattern:
- The first caption appears on frame 0.
- The hook sentence states the paradox action in the first 2-3 s ("He bent the roller coaster's loop out of shape.", "He sawed gaps into a railroad every 39 feet.").
- An action happens with particles (sparks or a smash) within the first 20 frames in 3 of 4 videos.
- The camera is moving before f90 in 4 of 4.

Endings (last 90 frames):
- 09: day sky brightens (luma 0.49-0.55, f1830-1866); a smug smirk on "invented."; it ends on that word.
- 10: explosion from f1863 behind the hero, who turns with a smug smile f1868+. Ends f1894 on "of that perfect circle."
- 11: needles snap f1920-1925, rage with red veins and a vignette f1930-1956. Ends on "opposite."
- 12: a train falls off a buckled bridge; fireball f1927; mushroom cloud; the hero pair is revealed in the foreground, shocked, with the boss's hat flying (f1938-1954). Ends on "it."

Shared: there is no end card, no outro, no fade to black. The last frame is mid-reaction with the final caption word still on screen, so the video can loop. 2 of 4 end on an explosion with a character reaction in front of it.

## 8. Premium vs cheap: what the frames show

Premium markers, each with the count it is based on:
1. The camera never stops for long: moving 67-89% of frames. Static holds are 50-120 frames and are used only for dialogue or gags.
2. Transitions are mostly motivated by movement or soft: 44 dissolves, 5 foreground wipes and 6 fly-throughs against 8 hard cuts. The camera keeps moving through the dissolve.
3. Eased moves: about 5-8 frames ramping up and 10-15 settling. The speed range is wide (1.2 px/fr pushes up to a 16.4 px/fr whip).
4. Real 3D lighting on 2D characters: the scene tint and cast shadows land on the sprites, and every video has a time-of-day change.
5. Materials and depth: realistic ground textures, haze, depth of field, motion blur and parallax foreground objects in every video.
6. Emissive colour ramps and particles mark each story beat; 4 of 4 videos use sparks or glow.
7. A new location about every 4.5 s, with diegetic signage that tells the story (6+ signs in 12).
8. Restraint in the text: one plain caption style in one place, with no animated captions or emoji.

Cheap tells these videos avoid:
- no linear or abrupt camera starts
- no flat unlit sprites on flat backgrounds
- no static slideshow holds longer than 4 s
- no hard-cut-only editing (except 09's 7 cuts, which still sit between moving shots)
- no end card
- no caption covering a face
- no pure-black frames outside night scenes (near-black is 0.21-4.51%)

## Cross-video rules for our three.js build

1. Aim for about 78% of frames with the camera moving. Push at 1.2-2.8 px/fr for 45-90 frame holds, with 8-21 frame bursts at 7-16 px/fr for whips and reveals. Ease every move: about 6 frames in and 12 out.
2. Use about one transition every 3.9 s: about 68% dissolves of 6-10 frames (15-20 frames for time-of-day changes). Use foreground wipes and fly-throughs about once per 10 s, and hard cuts at most a few per video.
3. Change location about every 4.5 s. Include at least one lighting arc (day->dusk/night or reverse) and at least one emissive colour-ramp beat.
4. Captions: white bold rounded sans with an outline and shadow, 1-3 words, centred, baseline at 70% of height, hard swap. Keep faces above the 60-75% band.
5. Characters: a flat outlined sprite about 2.5-3 heads tall, with the expression changing every 3-8 frames. They must take the scene light tint and cast 3D shadows. Emotion FX are drawn overlays.
6. Open on action with particles in the first 20 frames, with a caption from frame 0 and the camera moving. End on a reaction (often in front of an explosion) on the last caption word, with no end card.
