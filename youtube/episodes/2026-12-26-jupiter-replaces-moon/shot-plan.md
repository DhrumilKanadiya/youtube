# Shot plan: What If Jupiter Replaced The Moon?

**Status (2026-12-26): MADE with the zero-credit Blender option.** 0 credits spent. The finished video is `upload/jupiter-short.mp4` (34.8 s). The paid tiers below were not used. To rebuild: `blender/textures.py`, `blender/render_all.sh`, `blender/make_clips.py`, then `tools/assemble.py`. Jupiter and Io textures are procedural illustrations; Earth is NASA's Blue Marble (the copy in the basemap-data Python package, because NASA's image hosts are blocked from the cloud machine).

## Credits (balance 324; prices checked 2026-12-26, 9:16)

| Option | Sum | Total | Left |
|---|---|---|---|
| **Target:** Seedream 5.5 1K stills + Vivix W1 720p 5 s clips | 8x9 + 8x25 + cover 9 | **281** | 43 |
| Premium: same stills + Veo 3.1 Lite 720p | 72 + 7x120 (6 s) + 1x80 (4 s, shot 4) + 9 | **1,001** | short 677 |
| Animated stills | 8x9 + cover 9 | **81** | 243 |
| Blender | none | **0** | 324 |

Shot 8 reuses still 1, so the 8th still is a spare (272 if unused). Veo's 4 s price is from Dec 25.

## Consistency bible (start every still prompt with STYLE)

- **STYLE:** "Photorealistic 3D render, vertical 9:16, cinematic soft light, shallow depth of field, crisp detail, no text, no logos, no people."
- **Jupiter:** cream, tan and rust bands, slightly flattened, one Great Red Spot lower left, no rings. Nearly fully lit from Earth.
- **Earth:** blue oceans, white clouds, thin atmosphere, no Moon.
- **House:** one-storey dark timber, gable roof, two amber windows left, chimney right, bare plain.
- **Light:** neutral-white Sun, deep indigo space, pale cream Jupiter glow at night.
- **Layout:** Jupiter's top edge at least 23% down the frame (title above); keep 70-80% down clear for captions.

## Scale rules and rejects

AI models may break scale. Measure every still and each clip's last frame. **Reject if:**
- Shots 1, 2, 8: Jupiter isn't about 52% of frame width (accept 47-57%), is cropped, or fills the sky.
- Any second moon or planet appears (shot 2's Moon is added in edit).
- Shot 3: breaking or giant wave.
- Shot 5: Earth isn't about 1/11 of Jupiter's width.
- Shot 6: orbit radius isn't about 5.4 Jupiter radii.
- Shot 7: more than one plume, lava seas, or Io looks like Earth.
- Shot 8: damage, fire or cracks.
- Anywhere: text, people, warped bands, changed house.

## Shots

**1. 0:00-0:04.5** VO: "What if Jupiter replaced your Moon tonight? You'd lose more than the Moon."
- Still: Small quiet house low on a dark plain. One complete banded Jupiter above, half the frame width, open starry sky both sides. 40-degree lens.
- Motion: Very slow push toward the house; Jupiter stays the same size.
- Blender: simple house, noise-displaced plain; Jupiter sphere sized to 21.4 degrees, camera at 40 degrees.

**2. 0:04.5-0:09** VO: "Jupiter looks about forty-one times as wide. Still, it doesn't fill the sky."
- Still: Complete Jupiter, half the frame width, over a flat dark horizon, empty sky, right side clear. 40-degree lens.
- Motion: Locked camera; bands drift almost imperceptibly.
- Blender: shot 1 without the house; exact Moon sphere at 1/41 width.

**3. 0:09-0:13.5** VO: "Its tidal force is about twenty-six thousand times the Moon's."
- Still: Dark open ocean at night, one long smooth low swell, cream light on the water, no planet visible.
- Motion: The swell rises and passes slowly, unbroken; camera glides low.
- Blender: Ocean modifier, low choppiness, plus one broad animated swell.

**4. 0:13.5-0:17** VO: "But here's the twist. Jupiter would not orbit us."
- Still: Space. Small sharp Earth in the left foreground; edge of a huge soft-focus Jupiter entering behind at right.
- Motion: Camera slides right, revealing Jupiter behind Earth.
- Blender: two spheres, camera slide, focus on Earth.

**5. 0:17-0:21.5** VO: "It has three hundred eighteen times Earth's mass. At best, we become its moon."
- Still: Jupiter 85% of frame width, fully visible; tiny Earth, one eleventh its width, in front near the left edge.
- Motion: Earth glides slowly left to right, constant size. Locked camera.
- Blender: exact radii, orthographic camera.

**6. 0:21.5-0:26.5** VO: "Give Earth enough speed to orbit. One lap takes about a day and a half."
- Still: Straight down on small Jupiter at centre, one sixth of frame width; one thin glowing circle spans 90% of the width; tiny blue Earth on it.
- Motion: Earth follows the circle smoothly; Jupiter stays centred. Locked camera.
- Blender: exact radii and orbit; emissive curve; keyframed Earth. **Best Blender candidate:** AI will likely miss this geometry. True-scale Earth is about 16 px, so add a glow, not a bigger globe.

**7. 0:26.5-0:31** VO: "Jupiter's moon Io, slightly farther out, flexes by up to one hundred meters."
- Still: Close-up of Io, mottled yellow volcanic sphere, one faint bluish plume on its edge, soft Jupiter blurred behind.
- Motion: Slow drift around Io; plume shimmers.
- Blender: noise-coloured sphere, small volume plume, blurred Jupiter.

**8. 0:31-0:36** VO: "Earth could face more earthquakes. Would you want this view? Comment."
- Still: **reuse still 1**, no new prompt.
- Motion: Window light flickers twice, tiny camera tremor, then settles on the opening frame.
- Blender: shot 1 scene, keyframed window light and camera noise.

**Cover.** Still: Jupiter above the house as in shot 1, clear space at top. Words added in edit.

## Timing against VO

Only shot 5 is likely to overrun (by 0.2 s); shot 6 has no slack. Estimated at 3.2 words/s plus 0.35 s pad (voice model not installed here, so not measured).

| Shot | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| VO + pad (s) | 4.4 | 4.4 | 3.5 | 3.2 | **4.7** | **5.0** | 4.4 | 3.8 |

`assemble.py` extends scenes if VO overruns and slows short clips.

## On-screen labels (edit only, never AI-drawn)

| Shot | Title | Small label |
|---|---|---|
| 2 | 41x AS WIDE | Moon, for scale; our calculation |
| 3 | 26,000x | force, not wave height; our calculation |
| 5 | 318x MASS | NASA data |
| 6 | ABOUT 1.5 DAYS | Assumes Earth moves at about 18 km/s; our calculation |
| 7 | UP TO 100 m | Io, not Earth. Europa and Ganymede help cause it. NASA |
| 8 | ONE NIGHT? YES OR NO | none |

**`tools/assemble.py` can:** add word-pop captions, one top title per scene (orange, whole scene), and zoom, pan or shake on stills only.

**It can't:** add small labels, fade in shot 2's Moon, or delay shot 8's title. Fix: a second ffmpeg pass on the finished MP4 for small labels, Moon disc (1/41 of Jupiter's measured width, about 14 px, with pointer) and end title. **Fact-check requires the labels.** Still zoom adds 12%: use "still" on shots 2 and 6.

## Zero-credit Blender route

Method: the Dec 15 tree Short's `blender/scenes.py` (branch `origin/claude/project-thread-puram1`): Cycles on CPU, 540x960, 24 fps, upscaled. 890 frames took roughly 2.5 hours; this needs about 870. Blender must be reinstalled.

- Exact scale and free retakes, but simpler, softer pictures.
- **Textures:** procedural by default. Use NASA public-domain maps only after checking each image's rights; record source and credit.

## Order of work

Owner picks a route; measure VO; still 1 and scale check; clip 1 (Vivix is untested, so stop if poor); stills 2-7; clips 2-8; cover; assemble; label pass; owner review.

On approval, use OpenArt folder "Xplane - Jupiter Moon", with generated audio off.

## If credits run short, drop in this order

1. Cover still: use still 1 (saves 9).
2. Clip 8: still 1 with a slight shake (saves 25).
3. Clip 6: Blender (saves 25 + still 9).
4. Clips 2, then 7: slow-moving stills (saves 25 each).

Protect clips 1 and 4. A still-plus-clip retake costs 34, so target allows one.
