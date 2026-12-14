# Group 4 findings: videos 13, 14, 15, 16

Method: every contact sheet of all four videos read (13: 33 sheets, 14: 33, 15: 33, 16: 29). Frame = (sheet-1)*60 + row*10 + col, 30 fps. Frame numbers below are approximate to +/-2 frames (contact-sheet resolution). Numbers from summary.json and cuts.txt are quoted as-is.

| Video | Frames | Sec | Detector hard cuts | True hard cuts (read) | Scene transitions (read) | Mean frames per scene | Camera moving | Luma 1st/2nd half |
|---|---|---|---|---|---|---|---|---|
| 13 pirate chef | 1937 | 64.6 | 7 | 1 (800) | 15 | ~121 | 85.6% | 0.430 / 0.365 |
| 14 slowest horse | 1922 | 64.1 | 19 | 1 (1464) | 14 + 4 iris wipes | ~128 | 79.2% | 0.504 / 0.396 |
| 15 button town | 1965 | 65.5 | 0 | 0 | 11 | ~164 | 83.6% | 0.494 / 0.461 |
| 16 Slow Eddie | 1682 | 56.1 | 7 (1 event) | 0 | 10 | ~153 | 83.4% | 0.523 / 0.336 |

---

## 1. Cuts and transitions

### Video 13
- Detector events:
  - 39: false positive. Lighting change during a continuous crane.
  - 68: false positive. Fast truck/pan.
  - 377: cross-dissolve, 377-392 (16 f).
  - 768: false positive. The floor brightens.
  - 800: the only true hard cut. It is a whip-in, the end of a fast push 793-799.
  - 1289: end of a porthole dissolve, 1282-1289.
  - 1575: match dissolve from soup broth to the sea, 1570-1583.
- Missed dissolves (11), each 5-15 f: 175-185, 492-502, 563-572, 687-697, 814-823, 884-889, 922-928, 1099-1113, 1181-1186, 1494-1505, 1678-1683.
- Lighting changes inside a shot (not cuts): lightning at 866-873, 1219-1222 and 1259.

### Video 14
- Detector events:
  - 547-551, 568-572, 590-595 and 607-610: four telescope iris wipes. Each is a circular mask over about 5 f with a near-black surround.
  - 1441-1443: dissolve to a sunset street.
  - 1464: true hard cut (luma 0.35 to 0.51) to a day street.
- Missed dissolves:
  - 100-106 and 467-485.
  - 657-665 and 846-858.
  - About 1047-1066, 1291-1300 and 1397-1405.
  - 1582-1587 and 1727-1745.
- Special transitions:
  - Push-through-mirror dissolve 385-405, after a fast push 372-382.
  - Push-through-telescope-lens 1620-1629.
- Ghost double exposure at about 1083-1085, during the mirror flash.

### Video 15
- Zero hard cuts; the detector finds 0.
- 11 dissolves:
  - 371-378, 480-486, 561-566 and 737-747.
  - 840-850, 965-975 and 1141-1150.
  - 1388-1395 and 1446-1455. The second is a whiteout dissolve to bright.
  - 1744-1750 and 1865-1880.
- Long continuous camera moves join several scenes with no edit at all. One example is the crane 110-300: up from the button to a top-down shot of the ring town, then back down.

### Video 16
- The detector event 1338-1344 is a push into the eye pupil, which becomes an iris transition:
  - Push-in on the face accelerates 1300-1330.
  - The pupil fills the frame black 1335-1338.
  - The black disc opens into a porthole looking at Eddie 1338-1344.
  - Pull back 1345-1379 reveals the telegraph office.
  - Luma 0.516 to 0.371 to 0.50 matches this.
- Missed transitions (9):
  - 23-26: dissolve from gun muzzle flame to bullet POV.
  - 262-268: dissolve from wide Eddie to his belly.
  - 408-413: dissolve to the red gunslinger.
  - 627-638: dissolve from the face in the dirt to the boardwalk.
  - 768-775: dissolve from day to sunset.
  - 934-942: dissolve to the "PHOTOGRAPHS" two-shot.
  - 1100-1107: dissolve to the saloon at night.
  - 1528-1537: dissolve from the day office to the night office.
  - 1623-1630: push through the porthole glass into the night street.
- True hard cuts: 0.

### Across all 4
- True hard cuts: 2 in 7506 frames, one every 125 s. Both are energy beats: a whip-in after a fast push (13:800) and a time jump (14:1464).
- Dissolves dominate: 13 + 11 + 11 + 9 = 44. Typical length 6-12 f; range 5-20 f.
- 7 "travel-through" transitions:
  - 14: through the mirror, and through the lens.
  - 16: through the pupil, and through the porthole.
  - 13: porthole dissolve, and broth-to-sea match.
  - 14: telescope iris (counted once).
  - Each is a push-in that ends on a round or reflective object, then the next scene opens out of it.
- Scene length averages 121-164 f (4-5.5 s). No scene is shorter than about 30 f, except iris-wipe beats.

## 2. Camera
- The camera is moving in 79-86% of frames (summary.json). A locked-off frame is rare and short:
  - Holds of 30-60 f occur mostly on dialogue two-shots (16: 300-407, 960-1049).
  - The final shot of 14 (1890-1921) is also a hold.
- Shot types used, by video:
  - Wide establishing at low height, 1-1.5 m eye level, with a deep street vanishing point (16: 140-240).
  - Medium full-body, character about 45-60% of frame height (16: 300-407).
  - Two-shot (16: 940-1090; 14: 320-380, 730-840).
  - Close-up on face (16: 1260-1319).
  - Insert macro: holster at 16:90-119 and 440-451; button scratches at 15:737-780; clicker counter at 15.
  - Top-down aerial (15: 200-260; 15: 1455-1500).
  - Low-angle ground level with grass or tumbleweed in the foreground (16: 540-640).
- Moves:
  - Slow push or drift, about 0.5-1% of frame per frame, ease-in-out. This is the default.
  - Fast push or whip, 5-10 f long (13: 793-799; 14: 372-382 and 1415-1425; 16: 430-433).
  - Truck alongside walking characters (16: 640-770, Eddie on the boardwalk).
  - Crane up 90-120 f (15: 110-200, 1580-1700).
  - Tilt up the body from holster to face, 20-30 f (16: 120-139, 280-300).
  - Pull back reveal, 30-60 f (16: 140-170, 1345-1379; 15: 620-650, 1500-1520).
- Glide lengths: slow moves span a whole caption phrase, 60-150 f. Fast moves are 5-10 f and always end on an impact or a transition.
- Easing: slow moves ease in and out with no visible stop jolt. Fast pushes accelerate into the cut.
- Framing:
  - Character heads sit at 15-35% of frame height.
  - The subject is offset left or right in two-shots, with the street perspective line running to the other side.
  - Strong depth-of-field blur on the background in every medium or close shot. In 16, buildings are blurred at 300-407 and 940-1090.
- Headroom: small, 5-12% of frame height. Hats often touch or cross the top edge in close shots (16: 280-300).
- Caption area: the band at 66-74% of frame height is kept clear of faces. Faces sit above it; legs and ground pass behind it.

## 3. Characters
- All four videos use the same design:
  - Big round off-white head, about 40% of body height, with a thick dark outline.
  - Capsule or bean-shaped torso in one saturated colour: red, teal, purple, yellow or pink.
  - Thin black stick limbs. Small round hands.
  - Total height about 2.5-3 heads.
- Outline: dark navy or brown, not pure black. About 2-3 px at 360 px width, so about 0.7% of frame width.
- Shading:
  - Soft radial gradient on the head, bright centre, darker rim.
  - Cel band on the torso.
  - The characters cast real 3D shadows on the ground. In 16 they are blue-violet shadows on sand at 160-240; at sunset, 768-1099, they are 3-4x body length.
- Faces:
  - Dot or ring eyes and a line mouth.
  - Expressions swap every 3-8 f during speech. Blinks are 2-3 f (14: 262, 289, 299).
  - Effects: sweat drop (16: 170+ and 1180+), shock eyes, glowing yellow eyes (16: 420-500), squeezed-shut eyes (15: 1200-1290).
- Props are drawn with the same outline and gradient as the characters: hats, revolvers, holsters, phone, beer mugs.
- Mouth flaps every 3-6 f.
- Movement:
  - Walk cycles are about 16-20 f per step pair (16: 640-770).
  - Body squash on falls (16: 506-540, hat flies off at 506).
- Crowds are many 2D cards of the same design with palette swaps (15: 1500-1880; 16: 780-930 riders).
- Recurring cast per video: 2-4 named characters. Each has one signature colour and one silhouette prop: Eddie's cream wide hat and straw, the red gunslinger's black hat.

## 4. World
- Full 3D toon-shaded environments:
  - Western street: false-front shops with readable signs such as "PHOTOGRAPHS", "BEER 5c" and "FIRST BANK".
  - Saloon interior; telegraph office with "THINK BEFORE YOU DRAW".
  - Pirate ship; galley; betting room; racetrack; ring town with a giant wall.
- Major silhouettes have ink outlines. Fine geometry has no outline but is cel-banded.
- Depth cues:
  - Atmospheric haze: pink mesas fade into the distance in 16.
  - Fog in 13.
  - DOF blur at every non-wide distance.
  - Foreground props at the bottom of frame: grass tufts, tumbleweed, stones, table edges.
- Particles drawn as 2D:
  - Dust puffs, splash, coins and shards (14: 30-49).
  - Sparks (14: 1500-1530; 16: 435-439 lens-flare star).
  - Flame aura (16: 417-505).
  - Confetti and money rain (14: 1857-1890).
  - Smoke and explosion with an outline (13: ~1895).
- Speed lines and motion streaks appear on fast moves only (13: 570-574 and 1800-1830; 16: 33-39 bullet).
- Scale gags: a giant wall (15), a giant mirror (14), a bullet hanging in slow motion (16: 40-90).

## 5. Colour and light
- Saturation is high: 0.45-0.65 mean. Near-black is almost absent (0.13-0.39%), except storm 13 at 2.87%. Darks are navy, plum or brown, never #000.
- Shadow tint, from summary.json:
  - Warm or magenta in 13, 15 and 16 (+0.04 to +0.10).
  - Cool in 14 (-0.08).
  - Visually, ground shadows are blue-violet in daylight scenes in all four.
- Every video has a lighting arc. Luma falls 8-36% from the first half to the second half:
  - 13: day, then storm navy (340), then night storm with rain (800-1280), then a warm galley (1289-1500), then storm again with god rays (1780+).
  - 14: day, then interior sun shafts, then sunset purple, then night purple (1727+).
  - 15: day blue/cream, then night deep blue with warm windows and an orange ring (480+), then dusk, then a whiteout to a green field.
  - 16 has 5 looks:
    - Noon blue sky, 0-767.
    - Sunset orange and violet with long shadows, 768-1099.
    - Saloon night, red wallpaper and warm lamps, 1100-1339.
    - Teal day interior, 1345-1529.
    - Deep blue night, 1530-1681.
- Key/fill: warm key (sun or lamp) against cool fill (sky or window). The warm-lamp vs cool-window split recurs (15: 620-650; 16: 1100-1339 and 1530-1620 blue moonbeams through portholes).
- Glows:
  - Bloom on lamps, phone screen (16: 1140-1260), muzzle flames and the aura.
  - Rim light on heads at sunset (16: 780-930).
  - God rays (13: 1780+), sun shafts (14: 657+, 1100-1200), flashlight beams (15: 1100-1170).

## 6. On-screen text
- Style: white bold rounded sans with a thin dark outline and no box. All 4 videos match.
- Size: about 5% of frame width per word, cap height about 2.2% of frame height.
- Position: centred horizontally at about 70% of frame height. In 16 the caption centre sits at y about 233/331 = 0.70 of each tile in every sheet.
- Each caption holds 1-3 words. Common two-word chunks in 16 are "the street", "at noon", "a guy" and "your phone".
- The text changes on the word, about every 5-12 f. Long words are held up to about 30 f ("decision" in 16: 1462-1486).
- No pop, scale or colour animation, and no emphasis colour. Seen in all 4.
- Punctuation is kept ("Eddie.", "After you.", "possible?").
- Diegetic text is used for jokes:
  - 14: "PARKING 10c" and "BETS OPEN"; the board flips to "NINE".
  - 15: tallies '23 '24 '25; clicker 0045 to 0048.
  - 16: "BEER 5c" and "THINK BEFORE YOU DRAW".

## 7. First 3 s and last 3 s
- First frame: every video opens on frame 0 with a character mid-action and the first caption word already on screen.
  - 13: chef pouring, "He".
  - 14: mallet over a piggy bank, "He bet".
  - 15: cop and man at the red button, "There's".
  - 16: gunslinger aiming, "The".
- No logo, title or black lead-in in any of the 4.
- First 90 f: each has a visual event by f30. These are:
  - 13: splash 44-59.
  - 14: piggy bank smash 27-29, then a coin burst 30-49.
  - 15: a push in.
  - 16: gunshot 20-22, dissolve to bullet POV 23-26, slow-motion bullet 40-90.
- The hook line is a paradox statement. In 16, "The fastest gun in the West had one rule: never draw first."
- Last 90 f: a held or slow-drifting two-shot or group shot of the result, with the final caption word.
  - 13 ends on an explosion and smoke.
  - 14 ends on a static hold of the hero on money.
  - 15 ends on Gary wide-eyed, "here.".
  - 16 ends on the night two-shot under FIRST BANK, "own.".
- None has an end card or CTA. The last frame is a normal story frame, which helps the loop.

## 8. What makes it look premium (measured)
1. Almost no hard cuts: 2 in 250 s. Scenes are joined by 6-12 f dissolves or by push-through transitions into round objects (7 instances), so it feels like one continuous camera.
2. The camera is never still for long: 79-86% of frames move. Default slow eased push; 5-10 f whips reserved for impacts.
3. Real 3D lighting on 2D characters: cast shadows on the ground, rim and bloom, and DOF blur behind every medium or close shot.
4. Big lighting arc in each video: at least 3 time-of-day or interior moods, and luma drops 8-36% across the video.
5. No pure black anywhere. Darks are coloured: near-black is at most 0.4% in 3 of 4 videos.
6. Dense physical micro-FX on beats: dust, sparks, coins, aura, speed lines, sweat drops. Each lasts 5-30 f.
7. Consistent character kit and caption kit across all four videos. One signature colour per character.
8. Diegetic signs and props deliver jokes, with no extra UI overlay.
