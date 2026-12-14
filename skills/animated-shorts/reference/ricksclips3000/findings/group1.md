# Group 1 findings: videos 01-04

Method: every contact sheet of all four videos read (01: 31 sheets, 02: 34, 03: 31, 04: 28). Frame = (sheet-1)*60 + row*10 + col, 30 fps. Numbers from summary.json / frames.csv are quoted as measured; frame ranges are from the sheets (accurate to about +-1 frame for dissolve edges).

| | 01 traffic chief | 02 WWI fake tree | 03 space toilet | 04 tunnel to bank |
|---|---|---|---|---|
| frames / s | 1805 / 60.2 | 2000 / 66.7 | 1836 / 61.2 | 1659 / 55.3 |
| detector hard cuts | 16 frames, 9 events | 14 frames, 6 events | 2 | 7 frames, 2 events |
| real hard cuts (my count) | 4 (810, 839, 874, 969) | 2 (176, 1271) | 7 (803, 867, 1561, 1672, 1737, 1782, 1804) | 1 (974) |
| dissolves (my count) | ~19 | ~9 + 2 occlusion wipes + 1 iris | ~10 | ~17 |
| moving-camera frames | 76.2% | 80.8% | 77.8% | 90.1% |
| mean luma / sat | .433 / .329 | .477 / .387 | .242 / .530 | .461 / .334 |
| near-black % | 1.68 | 3.13 | 25.7 | 0.54 |
| shadow tint | +.004 | -.074 | +.071 | +.049 |
| luma 1st/2nd half | .411 / .455 | .435 / .518 | .264 / .220 | .443 / .479 |

---

## Video 01 (fRiuArwaa5E) - traffic chief, seatbelt spike

### 1. Cuts / transitions
cuts.txt events (9):
- 280-282: 2-3 f cross-dissolve, street -> car interior (frame 280 double exposure).
- 319-321: 2-3 f cross-dissolve back to street.
- 810: hard cut to POV through office blinds.
- 839: hard cut to street two-shot ("Are you insane?").
- 874: hard cut to low-angle chief at window ("Give it a month.").
- 1339-1340: ~3 f dissolve to driver CU.
- 1363: ~3 f dissolve to orange car + 25 sign.
- 1639-1641: not a cut; camera trucks past the driver's head (head fills frame 1625-1636), occlusion wipe.
- 1678-1679: not a cut; fast swing (whip-like) back to driver.
Missed by detector: hard cut 969 (to DAYS SINCE LAST CRASH sign); dissolves 367-376 (10 f), 543-553 (11 f, day -> night), 605-612, 723-728, 772-777 (night -> morning office), 1212-1218, 1307-1311, 1393-1396, 1484-1490, 1522-1526, 1564-1569, 1613-1619 (12 dissolves, 4-11 f, median ~7 f).
Between moments the camera usually glides: push into car window 15-29, pull out window 65-69 then crane up 70-95, pan/tilt to bird's-eye 120-179, swoop down 208-229, pull out through window 1750-1765.

### 2. Camera
Shot types: high 3/4 wide (0-14, 70-208), medium/CU of character in car (30-59, 300-319, 723-770, 1212-1311, 1680-1739), low angle (230, 874-907), bird's-eye (180-208), POV (810-838), ECU prop (605-700 steering wheel, 1386-1395 headlight). Moves: push-in ~25 f ease-in-out (15-29), swoop ~22 f (208-229), crane reveal 908-930 (~22 f), fast dolly-out 1166-1180 (15 f) while counter races, pull-out through window 15 f (1750-1765). Most moves are ease-in-out; holds are rare and short (180-208 = 28 f overhead; 1780-1804 = 25 f static end). Character heads sit in upper-middle third; captions at ~70% height never cover faces.

### 3. Characters
2D flat cel: white round/egg head roughly as wide as body, body a pill/bean, stick limbs (line thickness ~ the outline weight), ~2.5-3 heads tall. Thick dark brown/black outline, flat fill with one soft shade; they cast soft 3D-matched shadows on pavement (840-899). Face = dots/ovals eyes, simple brows, mouth shapes; sweat drop (30-59, 1484+), shock eyes 744-748, closed-eye smile 752-770, smug 1680-1739. Expression changes counted in 305-318: ~4 in 14 f. Walk: legs alternate as stick lines (360-419). Props are 3D (brake disc, spike, airbag pop on a single frame 1244, deflate 1260-1264, sunglasses drop 1267-1271).

### 4. World
Full 3D, stylised PBR (cars, brick roofs, highways, office with blinds, teal building). No ink outline on the world. Soft textures (brick, asphalt), mild DOF on CUs. Crowd of ~50 2D people at 908-930. Props: stop sign flies in 240-249, split-flap DAYS SINCE LAST CRASH counter with ~3-4 f per flip (1020-1079), marquee bulbs, confetti 1064+, pigeon 1143-1150.

### 5. Colour and light
Day: warm sun, sat ~.33, luma rising .36 (0-59) to .53-.56 (60-180). Night 540-719: luma .17-.30, shadow tint +.13 (blue/purple ambient), warm orange street lamp with bloom. Brake disc glows orange emissive 425-470 and lights the road. Morning office 772+: white window blow-out, green walls, magenta floor. Traffic light emissive 1564-1613. Near-black 7-8% only around 1620-1680 (car interior).

### 6. On-screen text
One caption at a time, 1-3 words (single words dominate; full phrase only for quoted dialogue at 839 and 874). White heavy rounded sans, thin black outline + small drop shadow, centred x, baseline ~70% height, ~10-30 f each, appears/disappears on the word with no pop/scale animation. In-world text carries information (DAYS SINCE LAST CRASH, THANK YOU CHIEF signs, phone 5:47).

### 7. Opening / last 3 s
0-89: wide highway, caption "If" at frame 0; push into red car window 15-29; worried driver medium 30-59; pull out 65-69 and crane up 70-89. The first move starts at frame 15.
1715-1804: driver CU 1715-1749, pull out through window 1750-1765, static side wide 1780-1804, last caption "back."; no CTA, no fade, no end card.

---

## Video 02 (uvpU0esVoKc) - WWI fake observation tree

### 1. Cuts / transitions
cuts.txt events (6):
- 176: hard cut, aerial crater field -> trench two-shot.
- 956-961: ~6 f dissolve.
- 1271: hard cut, sniper eye ECU -> muzzle flash at tent.
- 1283, 1298-1301, 1307-1308: not cuts; lighting and motion changes inside one bullet-cam tracking shot 1272-1319 (speed lines, ground light changes).
Missed: dissolves 292-299, 373-378 (to night gun line), 496-503 (moonlit), 695-702 (sunrise), 769-772, 825-831 (to cross-section diagram), 1037-1043, 1124-1131 (match-dissolve: map model tree -> real tree) = 8, 4-8 f. Occlusion wipes 457-459 (lamp post), 646-650 (trunk). Iris match 1847-1859 (push into binocular eyepiece -> POV).

### 2. Camera
Low angle opening on soldier chopping (0-35), tilt up with airship lifting trunk 36-59, fast pull back 108-119 (12 f), aerial 120-160, orbit 600-610, crane down through ground strata to bunker 840-899, fast fly across mud 1185-1199, fly/push to sniper ECU 1200-1269, bullet-cam 1272-1319, orbit + push into bark hole 1440-1499, crane down to underground cross-section 1560-1619, static cross-section 1620-1679 (one of the longest holds, 60 f), push into eyepiece 1847-1859, POV fly-over 1860-1919, sweep down to general 1964-1970 (7 f).

### 3. Characters
Same 2D construction as 01. Costume carries identity: brodie helmet (British), pickelhaube + moustache (German general). FX on characters: white motion-smear arcs on the axe (frames ~7-8, 23, 34), X-eyes after explosions 1020-1040, sweat drop + ~8 expression changes 1740-1799, white steam puffs from angry general 1980-1999. Decoy head shatters 352-359.

### 4. World
3D giant stylised tree, crater fields, trenches, snow. Cutaways and diagrams are built in-world: cross-section strata (825-899), exploded steel tube tree (1500-1559), lit tunnel cross-section (1560-1679), tree goes transparent to show the seated observer (1709-1720). Particles: wood chips, dust puffs, bark chips, mud.

### 5. Colour and light
Mean luma .477, sat .387, tint -.074 (brown-leaning shadows: mud/wood). Night 420-600: luma .28-.32, near-black 6-10%. Sat peaks .57 at 840 with tint -.21; 1320-1500 tint -.14 to -.23 (bark/earth browns). Sunrise 695-702. Muzzle flashes 404-406, 423-425, 1271 with star flare; sniper glint star 348-349. Second half brighter (.518).

### 6. On-screen text
1-2 words per caption ("sure,", "their best", "sniper", "puts 20", "rounds"), 10-25 f each, same style/position as 01.

### 7. Opening / last 3 s
0-89: low angle soldier swinging axe at a giant tree, caption "He cut" at frame 0, smear arcs from frame 7, wood chips; airship lifts trunk 36-59 with tilt up; dust and push 75-89.
1910-1999: POV fly-over ends, soldiers haul ladders/cannon 1920-1963, sweep down 1964-1970 to the German general, angry with steam puffs, last caption "attack." at 1999. No CTA or end card.

---

## Video 03 (NpRAk-5VKlo) - space toilet

### 1. Cuts / transitions
cuts.txt events (2): 867 hard cut (to porthole, sweating new guy); 1737 hard cut (navigator with sextant).
Missed hard cuts (5): 803 (mission control OFF COURSE), 1561 (cockpit front, 3 crew), 1672 (POV phone No GPS Signal), 1782 (sextant eyepiece POV), 1804 (ship burns toward two stars). Hard cuts cluster in the last 10 s: 4 cuts in 1561-1804 (243 f).
Dissolves (~10, 5-12 f): 414-423 (to night), 495-499, 530-541 (through near-black), 707-713 (star-chart card), 764-770, 1008-1015, 1217-1222, 1280-1286, plus a few short ones in the fly-through.
Frame-in-frame pull-outs: 32-59 (pull out through door porthole to ship exterior), 120-129 (ship turns out to be on a mission control monitor), 285-305 (wall screen turns out to be a monitor in the station). Fly-through: hose/WASTE VENT tube 1260-1403.

### 2. Camera
Continuous pull back from medium astronaut to space exterior in 28 f (32-59). Truck right 150-179, crane-in crew 133-139, slow orbit/pull out 620-700, pull back along hull 890-960 revealing LODESTAR lettering, dolly to hatch 1200-1260, swoop along hull 1310-1339, slow push 1561-1671.

### 3. Characters
Astronaut (yellow jumpsuit), captain (red), navigator (purple, brown hat), new guy. Same 2D build. Eyes widen 584+; sweating 867+; mission director yelling 803. Prop drop-in: sextant at 1755; phone tossed 1724-1725.

### 4. World
3D station interior (checker floor, cockpit), space exterior with Earth, engine plume. In-world UI: FLUSH WINDOW ring countdown 3-2-1 (182-224), green GO AUTHORIZED 224, red NO GO 274 with whole scene relit red, NO FLUSHING TONIGHT banner glitch-in 283-289, COMM INCOMING red pulsing light 764+, OFF COURSE 803, sextant LOCK green 1795+. Diagrams: star chart card with tape (707-713), toilet exploded view (1148-1175), snowflake diagram 1413-1420.

### 5. Colour and light
Darkest of the four: luma .242, near-black 25.7% (up to 46-66% around 420, 720, 900-960, 1260, 1800), sat .53 (peaks .84), shadow tint +.071 (blue/purple, .05-.12). Engine plume purple-white bloom 99+, sun bloom 1520+, emissive cyan hose 1200-1260, orange vapour on boiling droplet 1356+. Second half darker (.22).

### 6. On-screen text
Opening captions: "If you" 0-7, "flush" 8-16, "the" 17-19, "toilet" 20-32 (3-13 f each, one per spoken word). Same style. Last caption "stars."

### 7. Opening / last 3 s
0-89: medium astronaut by toilet (window to Earth), 4 captions in 32 f, continuous pull out through door porthole 32-59 to ship exterior, ship drifts 60-89.
1746-1835: navigator with sextant, hard cut 1782 to eyepiece POV (LOCK 1795+), hard cut 1804 to ship firing engines toward two stars + Earth, ends mid-burn at 1835 on "stars.". No CTA.

---

## Video 04 (7dGWuCeZ8Ic) - prison tunnel into bank vault

### 1. Cuts / transitions
cuts.txt events (2):
- 974: hard cut, cellblock entrance door -> cell bars (guard search).
- 1418-1423: ~6 f dissolve, night head count -> cross-section diagram.
Missed dissolves (~16, 5-10 f): 74-82 (to soil cross-section), 141-147 (to vault), one more back to the vault in 180-239, 345-351 (vault -> street cross-section), 373-379 (to canteen card game), 440-447 (to corridor with guards), 537-543 (to vault), 625-632 (to night cell, glowing hole), 790-797 (to bunk, cash under mattress), 865-872 (to hole at night), 916-925 (to morning door), 1250-1256 (to security monitor room, CAM 24), 1308-1314 (to shovel with red bow), 1350-1354 (to night head count), 1474-1480 (to Lane 2 x-ray screening), 1581-1586 (to street with gift boxes). No other hard cuts found.

### 2. Camera
Highest motion share (90.1%), median speed .166. Push in as he jumps in hole 60-73; crane back / pull out through floor to street cutaway 230-360; slow push-ins on vault 240-299; pan/truck left 850-856; doors swing open toward camera 953-959; pull back through cell bars 1226-1239; tilt up from shovel to prisoner 1325-1340; truck right along x-ray belt 1500-1560; peak motion 29.3 around 1500. Static holds only on the diagram shots (80-140, 1423-1480).

### 3. Characters
Prisoner: orange jumpsuit, brown hair tuft, headlamp; later burglar mask + cash stuffed in jumpsuit (540-620), brown suit when released (1620+). Cellmate on top bunk sips coffee with steam (660-779, "Congrats."). Guards: peaked caps, mirrored aviators, moustache; wink 1200-1209. Body squash: prisoner crawls into hole head-first 603-620, legs vanish 900-906. Closed-eye smile 845+. Expressions change per word in CUs (720-779: ~6 changes).

### 4. World
3D prison (white tiles, light shafts, cell bars painted teal, maroon floors), giant round gold vault door, street cutaways (sky, buildings above, strata below). In-world UI: CAM 24 CELL BLOCK C monitor with timestamp (1250-1310), LANE 2 STAFF SCREENING x-ray screen showing CURRENCY in lunchbox (1480-1560), D.O.C. GROUNDS shovel label. Particles: debris from hole, dust from ripped mattress 1020-1079, leaves blowing on street 1590-1658.

### 5. Colour and light
Mean luma .461, sat .334, near-black .54% (almost none). Night cell 660-840: luma .27-.29, sat .49-.53, tint +.20 (deep blue ambient) with warm glowing hole as the key light (hole is emissive orange-yellow with bloom). 1320: luma .26, sat .56, tint +.18. Day street ending 1440-1620 luma .51-.64.

### 6. On-screen text
1-3 words per caption ("Even if", "he robs", "it,", "he's", "still", "locked", "in", "the vault"), 4-18 f each. Same style and ~70% height. Punctuation kept ("cell,", "prison.", "out.").

### 7. Opening / last 3 s
0-89: prisoner digging with a spoon in a tiled room, captions "He" 0-3, "dug a" 4-12, "tunnel" 13-26 ...; floor cracks at 19, hole glows orange; push in 60-73 as he jumps in; dissolve 74-82 to soil cross-section.
1569-1658: x-ray lane, dissolve 1581-1586 to sunny street with families and gift-box stacks, prisoner in brown suit walks in from left 1621-1630 and waves, ends 1658 on "out.". No CTA or fade.

---

## Across the four videos

1. Transitions: only 14 true hard cuts in 7300 frames (about 1 per 17 s); 3 of 4 videos have 1-4. Most scene changes are short cross-dissolves: ~55 counted, 4-12 f, median ~7 f (an automatic histogram detector misses almost all of them). Hard cuts are kept for punch moments (dialogue punchlines in 01, a gunshot in 02, the closing montage in 03). Camera moves that pass through something (window, porthole, monitor frame, eyepiece, tube, floor) are used instead of cuts at least 10 times.
2. Camera moves 76-90% of frames. Typical move 15-28 f with ease-in-out; fast moves 7-15 f. Holds longer than ~60 f appear only on diagrams/cross-sections. Last shot is either a short static hold (01) or still moving (02, 03, 04).
3. Characters: flat 2D, white round heads, pill bodies, stick limbs, ~2.5-3 heads tall, thick dark outline, one soft shade, real cast shadows on the 3D ground. Expressions change every 3-10 f in close-ups; costume/hat props identify roles. FX on characters are 2D (sweat drops, steam, smear arcs, sparkle stars).
4. World: fully 3D, stylised PBR, no outlines; in-world explanatory graphics in every video (cross-sections in 02 and 04, exploded views in 02 and 03, UI screens/counters in 01, 03, 04).
5. Light: every video changes time of day at least once (night segments luma ~.17-.32 with blue/purple shadow tint +.13 to +.20), lit by warm emissive sources (lamp, glowing hole, brake disc, engine plume) with bloom. Pure black is rare except 03 (space).
6. Captions: always on, 1-3 words, white heavy sans with thin black outline, centred at ~70% height, switched hard on every spoken word or phrase (3-30 f), no animation. Caption at frame 0 in all 4.
7. Opening: caption + character + motion at frame 0; the first camera move starts by frame 15-35; a concrete "If/He..." hook line. Ending: last spoken word ("back.", "attack.", "stars.", "out."), no CTA, no end card, no fade.
8. Premium vs cheap: (a) continuous motivated camera through the world instead of cuts; (b) per-scene lighting moods with emissive props and bloom; (c) 2D characters grounded by real shadows and lit by the scene; (d) in-world diagrams and UI rather than overlay graphics; (e) constant small motion (particles, steam, dust, leaves) so no frame is frozen; (f) dense expression changes. Cheap tells to avoid: long static holds, hard-cut slideshows, flat unlit backgrounds, captions with pop animations or many words.
