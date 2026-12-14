# Group 2 findings: videos 05, 06, 07, 08

All 125 contact sheets were read (05: 30, 06: 30, 07: 31, 08: 34). Frame numbers are at 30 fps. "Detected" means listed in cuts.txt. "Missed" means I saw the transition on the sheets but the detector did not flag it.

| Video | Frames | Duration | Detected events | Real shot changes (visual) | Camera moving | Luma, 1st → 2nd half | Saturation | Shadow tint | Near-black |
|---|---|---|---|---|---|---|---|---|---|
| 05 R-mWVMM-LAs | 1772 | 59.1 s | 2 | about 14 (9 cuts, 4 dissolves, 1 white-out) | 82.6% | 0.313 → 0.283 | 0.377 | +0.004 | 0.2% |
| 06 aD73kaL_PtY | 1783 | 59.5 s | 10 | about 20 | 70.0% | 0.489 → 0.377 | 0.285 | -0.014 | 0.15% |
| 07 TRUkQ1wbV2E | 1832 | 61.1 s | 12 | about 22 | 77.2% | 0.415 → 0.352 | 0.550 | -0.125 | 1.39% |
| 08 i4hYq1oSXTg | 2005 | 66.9 s | 0 | 18 (all dissolves) | 84.7% | 0.363 → 0.502 | 0.406 | +0.018 | 0.38% |

The histogram detector is unreliable for this style. It caught 24 events across the 4 videos, against about 74 visual transitions, and 2 of its 24 were flashes, not cuts (05 f1729 fireball, 07 f59 muzzle flash). Dissolves and cuts between shots in the same palette slip through. Do not use cuts.txt as a shot count.

---

## Video 05: samurai-era "flying thunder" bomb (59.1 s)

**1. Cuts and transitions**
- Detected: f1729 is an explosion white-out (luma 0.50 → 0.84 between f1726 and f1731), not a cut. f1741 is the end of a dissolve that runs f1735-1745.
- Missed hard cuts (8): f25, 373, 473, 589, 969, 1063, 1173, 1628. Confirmed with jumps.py.
- Missed dissolves (3): f266-275, f543-548, f563-568, each 6-10 frames.
- Total: about 9 hard cuts, 4 dissolves and 1 white-out, so about 14 changes in 59 s (one every 4.2 s).

**2. Camera**
- The camera moves in 82.6% of frames.
- Continuous drone/crane flight f120-195.
- Orbit inside the tent f420-470.
- Fast push to an extreme close-up of a face f1150-1170.
- Exploded-view object shots f1350-1440 and f1590-1610.
- Trucking moves alongside walking characters.
- There are almost no locked-off shots. The only static one is the final wide, f1745-1771.

**3. Characters**
- Flat 2D with a thin, uniform black outline, about 2-3 px at 1080 wide.
- Big white/cream round head. Stick limbs about 1/15 of head width. Bean-shaped torso with a pattern.
- About 3.5-4.5 heads tall.
- More than 12 distinct expressions, including red glowing "evil" eyes.
- Lit by the scene: warm fire rim light, darker at night, soft contact shadows.
- Duplicate-frame holds at f23=24, f373=374 and f1063-1065, which suggests animation on 2s in places.

**4. World**
- Fully 3D with textures: grass blades, stone walls, carpet. No outlines on the geometry.
- Mild depth of field and volumetric smoke.
- The bomb is a 3D prop. There is one in-world diagram: the exploded view.

**5. Colour and light**
- Navy night against warm fire, f0-269, shadow tint +0.08 to +0.10.
- Warm tent interior s09-s17, tint -0.10 to -0.16.
- Day ending reaches luma 0.59 at s57.
- Near-black stays at 0.2%, so there are no crushed blacks even at night.

**6. On-screen text**
- White bold sans with a black stroke and drop shadow, centred, about 70% down the frame.
- 1-2 words per caption, held 5-20 frames, synced to speech.
- No title card, no logo, no CTA.

**7. Opening and closing 3 s**
- f0-24: night. A character bowls a 3D bomb toward camera, so there is action in frame 0. First cut at f25.
- f1680-1771: fireball white-out f1729, a dissolve f1735-1745, then a static daylight wide of a painterly mushroom cloud. Last caption "powder." No CTA, and the video loops cleanly.

**8. Premium vs cheap**
- Premium: continuous crane and orbit moves, depth of field, smoke, scene-lit characters, the exploded view.
- Cheap: duplicate frames in character animation, and a static final shot.

---

## Video 06: lone tree beside an empty road (59.5 s)

**1. Cuts and transitions**
- Detected (10): 285-286 (dissolve to the "DAYS SINCE LAST CRASH" sign), 687, 815, 1069, 1122, 1192, 1369, 1473, 1552, 1754.
- Missed: dissolves at 363-367, 516-519 and 657-659; hard cuts at 722, 869, 1008, 1266 and 1728.
- Pupil match-zoom f1440-1446: the camera pushes into the sheriff's eye, and the pupil becomes a POV through a rainy windshield.
- Continuous weather change in one shot, f1020-1060: stormy to clear through a cloud vortex with god rays.
- Total: about 20 changes, one every 3.0 s.

**2. Camera**
- Moving in 70% of frames, the lowest of the group.
- Crane up from grass with foreground depth of field (f30-59).
- Aerial wide of the road, then crane down (f153-270).
- Fast orbit reveal of a sign (f383-387).
- Tilt up into the sky (f1060-1100).
- Long pull-back aerial (f1200-1260, f1470-1560).
- Push to an extreme close-up of the eye (f1380-1410), then the match-zoom.
- Slow push toward the sign in POV (f1728-1754).

**3. Characters**
- Same rig as 05: trucker cap, sheriff.
- Rage effect with red glowing eyes (f900-959).
- Hypnotic red spiral eyes on a warm-lit face while the world goes near-black (f1680-1720).
- Expressions change on beats: shock, then fall (f16-30).

**4. World**
- 3D road, a huge 3D tree, cars as physical props: a crash f80-110, a car standing vertical f1301-1336.
- Bulb-marquee "HIT THIS TREE" arrow sign.
- Cash bills as particles (f600-656).
- Lightning (f960-1019), rain, wipers.

**5. Colour and light**
- Luma falls from 0.489 to 0.377 between halves.
- Day to dusk at about f450 (0.50 → 0.23).
- Grey storm f900-1019, then a bright sky f1020-1100.
- Rainy night from f1440 to the end.
- Saturation 0.285, the lowest of the group. Tint about neutral (-0.014).

**6. On-screen text**
- Captions in the same style as 05.
- In-world text carries jokes: the "DAYS SINCE LAST CRASH" counter flips 7 → 0 at f338-342; the "HIT THIS TREE" sign; a "DON'T" panel slides on at f420-440; the "TARGET FIXATION" road sign.

**7. Opening and closing 3 s**
- f0-15: a character plants a seed. f16-30: a giant tree slams down with dust. A visual gag lands within 1 s.
- Last 3 s: a dark side-on night wide; the car slowly bumps the stump, "just a stump." No CTA.

**8. Premium vs cheap**
- Premium: the match-zoom through the pupil, the weather change inside one shot, and in-world signage gags.
- Cheap: the lowest saturation of the group, and a dim, low-contrast night ending.

---

## Video 07: gold-mine salting (61.1 s)

**1. Cuts and transitions**
- Detected (12): 59-60 (muzzle flash plus a cut), 321, 483, 644, 736, 930, 1360, 1387, 1536, 1613, 1642.
- Missed: hard cuts at 276, 824, 866, 1071 and 1295; dissolves at 566-572, 1004-1010 and 1036-1042.
- Lens wipe f950-962: the camera pushes through the magnifying-glass ring.
- Foreground-post wipe at f1555.
- Dust-cloud wipe f1670-1690.
- Total: about 22 changes, one every 2.8 s, the fastest of the group.

**2. Camera**
- Moving in 77.2% of frames.
- Push to an extreme close-up of shells f24-35, then pull back.
- Follows a flying nugget into the wall (f80-130).
- Trucks between characters (f130-240; f1209-1230, summed dx +146.5 at s40).
- Push-ins at f530-560, 600-640 and 1440-1530.
- Follows thrown dynamite (f1560-1612).
- Tilt down to the final reveal (f1800-1831).
- Longest static-ish hold: the rich guy laughing, f1071-1209 (about 4.6 s).

**3. Characters**
- Same rig, more costume variety: sheriff hat, beanie with a teal torso, white suit with top hat and moustache, bowler hat with glasses.
- Many talking mouth shapes and a wink (about f50).

**4. World**
- Mine tunnels with lanterns, gold veins that crackle with glow (f236), a cliff exterior with the "NELLIE" mine cart, an assay office, an old car, a crowd (f660-736).
- Macro gold-flake wall (f1004-1036).
- Explosion out of the mine door (f1650-1670).

**5. Colour and light**
- Saturation 0.550, the highest of the group.
- Warm everywhere: tint -0.125 overall, -0.10 to -0.22 in the mine.
- Near-black peaks at 17.29% at f960 (inside the lens wipe) and 8.72% at s54. Darkness is used as a transition, not as a look.
- Daylight exterior from f321 lifts luma.

**6. On-screen text**
- Captions in the same style.
- In-world text: a newspaper "MILLIONAIRE DUE TOMORROW" (f330-420), the "SURE THING MINE" sign (f644), and chalk "10 FT ↑" on the wall (f1800-1831).

**7. Opening and closing 3 s**
- f0-59: a sheriff in a spotlight cone in a dark mine. Push to the gold shells, a wink, and he fires at f59. An action beat before 2 s.
- Last 3 s: tilt down to the chalk "10 FT ↑" plus the previous owner's dropped hat and pick. A callback punchline; last caption "up." No CTA.

**8. Premium vs cheap**
- Premium: three motivated wipes (lens, post, dust), macro inserts, saturated warm grading, a callback ending.
- Cheap: one 4.6 s held laugh shot.

---

## Video 08: 82-rocket arrow cart (66.9 s)

**1. Cuts and transitions**
- 0 hard cuts, 0 detected events.
- 18 dissolves, each 4-10 frames: f182-188, 226-234, 284-292, 388-393, 426-431, 867-872, 1101-1110 (night → sunrise), 1170-1174, 1212-1217, 1302-1305, 1353-1357, 1405-1410, 1450-1454, 1522-1527, 1756-1761, 1811-1814, 1907-1914, 1963-1969.
- One change every 3.7 s.
- Inside shots, the camera carries the change: f33-80 is a push past the face to a drill-bit close-up, then a crane up the wall to a vista (summed dx about -140 at s06 and -123 at s07). f600-700 runs from a tilt along the strings to a pull back to the crowd.

**2. Camera**
- Moving in 84.7% of frames, the highest of the group.
- Push-ins: f100-180 (army), f420-480, f480-600 (into the board of 82 holes; macro of paper-wrapped rods).
- POV through the launch rack f1530-1680.
- Rockets fly past camera f1650-1700.
- Pan with the launch to the fields f1826-1860.
- Low ground camera with grass in the foreground in most exteriors.
- Near-static: the ending f1969-2004 and a few dialogue 2-shots (f300-388, f1020-1100). Those still have slow drift.

**3. Characters**
- Same rig: red tunic with headband, commander with helmet and plume, soldiers in blue, green and yellow uniforms, a general with a parasol.
- Crowds of tens to hundreds: army fields f1302-1450 with instanced soldiers.
- Rage effect: red lightning lines and a darkening vignette around him (f760-779), then an impact ring (f777-782) that cracks the ground (f780-839).
- At night, his face is lit warm by lanterns against blue (f870-1000).
- Comic eye-pop at f885.

**4. World**
- Stone castle wall with blue dragon banners, Asian roof pavilions, a vista of mountains and fields, a detailed 3D grass foreground.
- Hero prop: the wooden board with 82 holes, rods, a twisted rope fuse.
- Night rain with lanterns (f870-1100).
- Sunrise (f1110-1170).
- Rocket smoke trails filling the sky (f1830-1910).
- Painterly orange explosion and mushroom cloud (f1910-2004).

**5. Colour and light**
- Luma rises from 0.363 to 0.502 between halves. It is the only video that gets brighter.
- Order of light: bright day (f0-700), then purple dusk (f700-866), blue rain night (f867-1100, tint goes blue), pink sunrise (f1101-1170), saturated blue-sky day (f1170-end).
- Tint +0.36 at s59 (the explosion against blue sky).
- Warm interior light shafts through the gate arch (f284-480).

**6. On-screen text**
- Captions in the same style, 1-3 words, e.g. "with a string." and "into 82".
- No in-world text.
- The number "82" repeats in captions as the hook payoff ("drilled 82 holes" f0-35, "into 82" f1585-1650, "All 82" f1785-1815).

**7. Opening and closing 3 s**
- f0-35: in bright day he cranks a hand drill into the board. Caption "He drilled 82 holes into the wood": a curiosity hook stated in frame 0.
- Last 3 s (f1915-2004): explosion over the army, a dissolve to the drill guy (the opener character) arms crossed in front of the mushroom cloud, smug half-lidded eyes. Last caption "misses." held about 35 frames. No CTA.

**8. Premium vs cheap**
- Premium: zero hard cuts with every join a dissolve or a camera move; a full day → dusk → rain-night → sunrise → day arc; instanced crowds; particle rockets; macro inserts.
- Cheap: dialogue 2-shots with nearly static camera for 2-3 s.

---

## Across the 4 videos: measured rules

1. **Shot rate.** 14-22 shot changes per 60 s; average 18.5, one every 3.3 s. Hard cuts: 0 (08) to about 13 (06, 07). Dissolves are 4-10 frames, never longer.
2. **Hidden transitions.** All 4 use at least one transition with no visible cut: a white-out flash (05), a match-zoom through an eye (06), lens, post and dust wipes (07), 18 dissolves (08). Changes of location or time of day are dissolves or effects in 4/4. Hard cuts are kept for same-scene angle changes and gag reactions.
3. **Camera.** The camera moves in 70-85% of frames (average 78.6%). Every video has at least two push-ins to an extreme close-up of a face or prop, and at least one crane or aerial reveal. Static holds longer than 3 s: 1 per video at most (07 f1071-1209 at 4.6 s; the 05 and 08 endings).
4. **Characters.** One rig in all 4: big white round head, thin uniform black outline, stick limbs, bean torso, 3.5-4.5 heads tall. Costume (hats, helmets, uniforms) tells characters apart. They are lit by the scene's light (fire, lanterns, night blue). Rage or hypnosis is shown with red glowing or spiral eyes (3 of 4 videos). Mouths animate on speech; at least 10 expressions per video.
5. **World.** Fully 3D, textured, no outlines. Grass foregrounds, depth of field, volumetric smoke, and particles (cash, sparks, rain, rocket trails). One hero prop per video gets macro and exploded-view coverage (the bomb, the tree and sign, the gold, the 82-rod board).
6. **Light arc.** 4/4 change time of day or weather mid-video: 05 night → day; 06 day → dusk → storm → clear → rain-night; 07 dark mine ↔ day exterior; 08 day → dusk → rain-night → sunrise → day. Near-black stays at or under 1.4% on average; darkness is a short beat (07 peaks at 17% for under 1 s).
7. **Captions.** White bold sans, black stroke and shadow, centred, about 70% down the frame. 1-3 words, held 5-20 frames, word-synced. No title card, logo or CTA in any of the 4. In-world text (signs, newspaper, chalk) carries jokes in 2 of 4 (06, 07).
8. **Opening.** Action or a stated hook in frame 0 in 4/4 (bomb thrown, seed then tree slam, gunshot by f59, "He drilled 82 holes" caption). First visual payoff by 1-2 s.
9. **Ending.** No CTA in 4/4. Each ends on its last caption word ("powder.", "stump.", "up.", "misses."). 2/4 end on a painterly mushroom cloud (05, 08); 2/4 end on a callback (07 chalk "10 FT ↑", 08 the opener character returns).
