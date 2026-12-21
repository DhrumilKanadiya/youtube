# Shot plan: What If Earth Stopped Spinning for 1 Second?

**Status (2026-12-21): PLAN ONLY. Nothing generated, 0 credits spent.** Generation is not approved for this run: the standing per-Short budget in channel.md exists only on an unmerged branch, not on main. Do not generate until the owner approves a tier (or the budget lands on main). Fact-check verdict: PASS WITH FIXES (both fixes are already in script.md; VO lines below are the fixed ones).

## Credits (quoted 2026-12-21 with openart_model_cost, OpenArt Starter plan)

| | Credits |
|---|---|
| Current balance | **324** |
| **Tier 2, recommended (plan A): 8 stills + 8 Vivix W1 clips + shot 2 as Ken Burns + cover** | **281** (72 stills + 200 clips + 9 cover), leaves **43** = room for one clip redo (25) and one still redo (9) |
| Tier 2, plan B (all 9 shots as Vivix W1 clips + cover) | **306** (72 + 225 + 9), leaves 18 = still redos only, **no clip redo** |
| Tier 1, Veo 3.1 Lite 720p no audio (for comparison) | **1,001** (72 stills + 920 clips + 9 cover), 677 over the balance |
| Tier 1 at Veo 3.1 Lite 1080p no audio (for comparison) | **1,461** (72 + 1,380 + 9), 1,137 over the balance |
| Tier 3, animated stills only (Ken Burns in tools/assemble.py) | **94** (8 x 9 text2image + 13 for shot 3 image2image + 9 cover), leaves 230 |

Prices used (exact configs quoted today; other settings cost differently and the final price is set at submission):

| Model / mode | Config | Credits |
|---|---|---|
| Seedream 5.5 (`byte-plus-seedream-5-5`) text2image | 1K, 9:16, 1 image | 9 |
| Seedream 5.5 image2image | 1K, 9:16, 1 image, 1 reference | 13 |
| Vivix W1 (`vivix-w1`) image2video | 720p, 9:16, 5 s | 25 |
| Vivix W1 image2video | 720p, 9:16, 6 s | 30 (not used; 5 s is the minimum and is enough) |
| Veo 3.1 (`veo3-1`) image2video, mode lite | 720p, 9:16, no audio, 4 s / 6 s | 80 / 120 |
| Veo 3.1 image2video, mode lite | 1080p, 9:16, no audio, 4 s / 6 s | 120 / 180 (4 s figure given by the caller) |
| PixVerse V6 image2video (reference only) | 540p, 5 s, no audio | 50 |

Notes on the tier-2 maths:
- **Shot 3 reuses still 2 as its start frame** (same mug, same table; the clip starts calm and then the mug slides). So 8 stills, not 9: 8 x 9 = 72.
- **Vivix W1 clips are 5-15 s only.** Every shot renders at 5 s (25). Shorter shots (3-4 s) are trimmed in tools/assemble.py. Shot 8 (6 s) renders at 5 s and assemble.py slows it to fill 6 s (it slows clips shorter than the scene); a slow tick on a stopwatch tolerates 0.83x speed.
- **Vivix W1 always includes a soundtrack** (no audio switch in its form). tools/assemble.py drops clip audio, so this costs nothing and adds no sound, but do not use the raw clips anywhere else with their audio.
- **Plan A fallback shot:** shot 2 (the still mug, "perfectly still, very slow dolly sideways") becomes a Ken Burns `pan_right` on still 2. It is the shot with the least motion in the script, so it loses the least. If a second cut is ever needed (for example a clip fails twice), shot 5 (3 s ocean swell) goes to Ken Burns `zoom_in` next, saving another 25.
- **Redo rule:** at most one clip redo (25) and one still redo (9) in plan A. Never go past the approved amount; if credits run out partway, stop and report which shots are done. Any clip that still fails after its redo falls back to Ken Burns on its still at no extra cost.

### Tier 1 clip breakdown (Veo 3.1 Lite renders only 4, 6 or 8 s)

| Shot | Script length | Veo length | 720p | 1080p |
|---|---|---|---|---|
| 1 | 3 s | 4 s | 80 | 120 |
| 2 | 4 s | 4 s | 80 | 120 |
| 3 | 5 s | 6 s (trim) | 120 | 180 |
| 4 | 5 s | 6 s (trim) | 120 | 180 |
| 5 | 3 s | 4 s | 80 | 120 |
| 6 | 4 s | 4 s | 80 | 120 |
| 7 | 5 s | 6 s (trim) | 120 | 180 |
| 8 | 6 s | 6 s | 120 | 180 |
| 9 | 5 s | 6 s (trim) | 120 | 180 |
| **Clips** | **40 s** | | **920** | **1,380** |

## Format and delivery

- Format: shot-plan (b-roll / story), full AI route per channel.md (photoreal still, then image-to-video clip per shot), at the budget tier. No presenter. Narration (VO), word-pop captions and the two on-screen text cards (shot 1 top text, shot 9 end card) are added in tools/assemble.py, never inside generated images.
- Aspect ratio: **9:16 native** for every still and clip, so no video-resize pass is needed for the Short. If a 16:9 version is wanted later, run video-resize on the final clips.
- Audio: none from generation. Vivix W1 soundtracks are discarded in assembly. If tier 1 is ever used, set `generateAudio: false`.
- Save location (only when generation is approved): OpenArt project "Personal Project" (PT28NFF51Yd5OvTjQwkb), new folder **"Xplane - Earth stops spinning"**. The folder is **not created yet**. Create it only after approval and pass projectId + folderId on every generate call.
- Order of work (tier 2, plan A): stills 1, 2, 4, 5, 6, 7, 8, 9 and the cover (81 credits); review all stills for text, people and style; then 8 clips, each with its still as `startFrame` (shot 3 uses still 2), 200 credits; then any single redo.
- Safety (from script.md): objects are swept away, never people. No people, no hands, no bodies, no homes, no gore anywhere. Car is empty and parked. No readable text, numerals, logos, labels, borders or city lights in any image.

## Consistency bible (paste into every still prompt)

- **STYLE:** photorealistic 3D render, Angelo Motion style, one hero object, clean uncluttered frame, soft studio lighting, shallow depth of field, creamy bokeh, subtle film grain. Vertical 9:16 composition with the hero in the upper-middle third (captions sit in the lower-middle).
- **EARTH (shots 1, 6, 7, 9):** realistic Earth with deep blue oceans, soft white cloud swirls and natural green-brown land, a thin glowing blue atmosphere on the limb. No borders, no grid lines, no labels, no city lights.
- **MUG (shots 2, 3):** plain white glossy ceramic mug with no logo or print, filled with dark coffee, on a warm light-oak wooden table, soft morning light from the left.
- **SPACE BACKGROUND (shots 1, 7, 9):** deep indigo-purple starfield with fine soft stars (brand colours).
- **NEGATIVE (all stills):** no text, no letters, no numbers, no logos, no labels, no watermark, no people, no hands, no animals.

---

## Shots

### Shot 1 | 0:00-0:03 | 3 s | 9:16 | HOOK
- **Covers VO:** "Earth stops spinning for one second. You don't."
- **On-screen text (assembly only):** WHAT IF EARTH STOPPED? (top, 0:00-0:03)
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render of planet Earth floating against a deep indigo-purple starfield, filling most of the vertical frame and sitting in the upper-middle third. Deep blue oceans, soft white cloud swirls, natural green and brown continents, a thin glowing blue atmosphere on the limb. Soft warm sunlight from the upper left lighting the planet, a gentle falloff into shadow on the right edge, fine soft stars behind. Cinematic, clean, shallow depth of field on the stars, subtle film grain. Vertical 9:16. No text, no labels, no borders, no grid lines, no city lights, no spacecraft, no people.
- **Motion (Vivix W1, image2video, 720p, 9:16, 5 s, 25 cr; use first 3 s):**
  Earth rotates smoothly from west to east for about one second, then its rotation stops abruptly, while the white cloud swirls keep drifting a little further across the surface. Slow steady camera push-in toward the planet. Lighting and stars stay constant. No text, no new objects, no cuts.

### Shot 2 | 0:03-0:07 | 4 s | 9:16 | PROMISE / the stake
- **Covers VO:** "At the equator, you're moving east at about one thousand miles per hour."
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render of a single plain white glossy ceramic mug filled with dark coffee, standing on a warm light-oak wooden table, a thin wisp of steam rising. Soft morning studio light from the left, gentle warm highlights on the glaze, a soft shadow to the right. Very shallow depth of field, creamy beige bokeh background, subtle film grain. Calm and perfectly still. Vertical 9:16, mug in the upper-middle third with clear table surface to its right. No logo, no print on the mug, no hands, no people, no text, no other objects.
- **Motion, plan A (Ken Burns, 0 cr):** tools/assemble.py `motion: "pan_right"` on still 2, 4 s. Matches the script's "very slow dolly sideways".
- **Motion, plan B only (Vivix W1, image2video, 720p, 9:16, 5 s, 25 cr; use 4 s):**
  The mug stays perfectly still and the thin steam rises gently. The camera makes a very slow, smooth lateral dolly from left to right. Calm, quiet, nothing else moves. No hands, no text, no new objects.

### Shot 3 | 0:07-0:12 | 5 s | 9:16 | ESCALATION 1: second one
- **Covers VO:** "The planet halts. Your mug, your car and the air keep going."
- **Still:** none, reuses **still 2** as the start frame (0 cr).
- **Motion (Vivix W1, image2video, start frame = still 2, 720p, 9:16, 5 s, 25 cr):**
  Locked-off camera. After a brief calm moment the table jolts to a dead stop, and the white mug and its coffee keep moving: the mug slides fast across the tabletop to the right and flies off the edge in slow motion, the coffee arcing out of it in a smooth glossy brown ribbon. The steam streaks sideways. No hands, no people, no text, no other objects, camera does not move.

### Shot 4 | 0:12-0:17 | 5 s | 9:16 | ESCALATION 2: the surface
- **Covers VO:** "Trees and boulders get flung sideways. Winds scour the surface clean."
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render, low camera angle on an empty desert road: a single small, clean, silver compact car parked alone on the asphalt, no driver, empty seats, no number plates, no badges. Pale sand and scattered rocks either side, a few dry shrubs. On the left horizon a towering wall of golden-brown dust and sand is rolling in. Warm late-afternoon light from the upper left, dramatic but soft, shallow depth of field. Vertical 9:16, car in the upper-middle third, road leading toward it. No people, no animals, no buildings, no signs, no text, no logos.
- **Motion (Vivix W1, image2video, 720p, 9:16, 5 s, 25 cr):**
  The wall of dust and sand sweeps in from the left across the road; small shrubs and pebbles are blown sideways to the right; the empty car lifts slightly and slides out of frame to the right. Slow push-in from the low camera into the dust. No people, no animals, nothing living is hit, no fire, no text.

### Shot 5 | 0:17-0:20 | 3 s | 9:16 | PATTERN BREAK: the slow version
- **Covers VO:** "Then the oceans drain toward the poles."
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render from just above the water: a single huge, glassy, deep-blue ocean swell rolling away from the camera toward the horizon, smooth curved surface with soft white foam on its crest, under a dark stormy grey-blue sky with a pale band of light at the horizon. Cinematic, shallow depth of field, fine spray in the air, subtle film grain. Vertical 9:16, the swell in the upper-middle third. No coastline, no boats, no people, no animals, no text.
- **Motion (Vivix W1, image2video, 720p, 9:16, 5 s, 25 cr; use 3 s):**
  The great swell rolls steadily away from the camera toward the horizon and the water surface flows after it. Slow tracking shot gliding low over the water, following it away. No boats, no coastline, no people, no text.
- **Second fallback:** if plan A needs another 25 credits, this shot becomes Ken Burns `zoom_in` on still 5.

### Shot 6 | 0:20-0:24 | 4 s | 9:16 | PAYOFF 1: the new map
- **Covers VO:** "They leave one giant megacontinent around the equator."
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render of a planet-Earth globe floating in a dark studio, lit by a soft warm key light from the upper left and a cool rim light from behind on the right. The globe shows one broad continuous belt of dry brown and green land wrapping all the way around its middle, and two large deep-blue oceans capping the north and south poles, with thin soft white cloud wisps. Clean, stylised but realistic surface detail, shallow depth of field, black background. Vertical 9:16, globe in the upper-middle third. No labels, no lines, no grid, no stand, no text, no logos.
- **Motion (Vivix W1, image2video, 720p, 9:16, 5 s, 25 cr; use 4 s):**
  The camera makes a slow, smooth 30-degree orbit around the globe, keeping the brown-green equatorial belt and the blue polar oceans in view. The globe itself does not spin. Lighting constant. No text, no new objects.

### Shot 7 | 0:24-0:29 | 5 s | 9:16 | PAYOFF 2 + open loop
- **Covers VO:** "One day lasts a whole year. Six months of sun, six of night."
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render of planet Earth from space, exactly half-lit: the left half in bright daylight with blue oceans and white clouds, the right half in deep night with no city lights at all, a sharp but soft-edged straight terminator line down the middle. Thin glowing blue atmosphere on the day side limb. Deep indigo-purple starfield behind. Vertical 9:16, Earth in the upper-middle third. No text, no labels, no city lights, no spacecraft.
- **Motion (Vivix W1, image2video, 720p, 9:16, 5 s, 25 cr):**
  The terminator line stays fixed while the camera slowly orbits from the bright day side toward the dark night side. Earth does not rotate. Stars stay steady. No text, no new objects, no city lights appearing.

### Shot 8 | 0:29-0:35 | 6 s | 9:16 | TWIST (the real-life fact)
- **Covers VO:** "The twist? Earth really is slowing. Days grow about one point seven milliseconds longer per century."
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D macro render of a single silver mechanical stopwatch lying on a glossy black surface, with a completely blank plain white dial: no numerals, no tick marks, no markings, no brand, just one thin black hand. Polished silver case and crown with crisp reflections, a soft reflection in the black gloss below. Soft top light, a cool rim light on the case edge, dark background. 100 mm macro look, very shallow depth of field. Vertical 9:16, stopwatch in the upper-middle third. No text, no numbers, no logos, no hands of a person.
- **Motion (Vivix W1, image2video, 720p, 9:16, 5 s, 25 cr; slowed to 6 s in assembly):**
  The thin hand ticks forward one tiny step and pauses, then one more tiny step. Slow, steady push-in toward the dial under soft top light. The dial stays blank with no numbers appearing. No person, no text, no new objects.

### Shot 9 | 0:35-0:40 | 5 s | 9:16 | RESOLUTION + CTA
- **Covers VO:** "So it should never fully stop. Where would you want to be standing? Comment."
- **On-screen text (assembly only):** WHERE WOULD YOU STAND? (end card, 0:37-0:40)
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render of planet Earth, smaller in frame, glowing calmly against a deep purple-indigo starfield with soft star bokeh, lit by a warm orange-gold rim light from behind on the right that outlines its edge, and a soft key from the upper left. Blue oceans, white clouds, natural continents, thin blue atmosphere. Peaceful and cinematic, subtle film grain. Vertical 9:16, Earth in the upper-middle third with space around it. No text, no labels, no city lights, no logos.
- **Motion (Vivix W1, image2video, 720p, 9:16, 5 s, 25 cr):**
  Earth spins calmly and smoothly again from west to east. The camera makes a slow pull-back, revealing more of the starfield. The orange-gold rim light glints along the edge. No text, no new objects.

### Cover (thumbnail for the Short)
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render of planet Earth close-up against a deep indigo-purple starfield, a warm orange-gold rim light on the right edge, and a single faint motion-blur streak of white cloud flung off the planet's limb as if the spin just stopped. Dramatic, clean, one hero object, upper two-thirds of the frame, empty dark space at the bottom for words. No text, no labels, no city lights, no logos.
- 1-3 white words (for example "IT STOPS?") are added in editing, not in the image. If the cover still is skipped, use still 1 or still 9 instead (saves 9).

---

## Per-shot cost summary (tier 2)

| Shot | Script length | Still | Plan A clip | Plan A total | Plan B clip | Plan B total | Tier 3 (stills only) motion |
|---|---|---|---|---|---|---|---|
| 1 | 3 s | 9 | Vivix 5 s, 25 | 34 | 25 | 34 | zoom_in (9) |
| 2 | 4 s | 9 | **Ken Burns pan_right, 0** | 9 | 25 | 34 | pan_right (9) |
| 3 | 5 s | 0 (still 2) | Vivix 5 s, 25 | 25 | 25 | 25 | shake on own still, i2i from still 2 (13) |
| 4 | 5 s | 9 | Vivix 5 s, 25 | 34 | 25 | 34 | zoom_in (9) |
| 5 | 3 s | 9 | Vivix 5 s, 25 | 34 | 25 | 34 | pan_left (9) |
| 6 | 4 s | 9 | Vivix 5 s, 25 | 34 | 25 | 34 | zoom_out (9) |
| 7 | 5 s | 9 | Vivix 5 s, 25 | 34 | 25 | 34 | pan_right (9) |
| 8 | 6 s | 9 | Vivix 5 s, 25 (slowed to 6 s) | 34 | 25 | 34 | zoom_in (9) |
| 9 | 5 s | 9 | Vivix 5 s, 25 | 34 | 25 | 34 | zoom_out (9) |
| Cover | | 9 | | 9 | | 9 | (9) |
| **Total** | **40 s** | **81** | **200** | **281** | **225** | **306** | **94** |

Tier 3 shot 3 needs its own still (mug mid-flight with the coffee ribbon frozen in the air) because Ken Burns cannot animate the slide: Seedream 5.5 image2image with still 2 as the reference, 13 credits.

Balance 324. Plan A leaves 43 (one clip redo 25 + one still redo 9, then 9 spare). Plan B leaves 18 (still redos only).

## Results (fill in after approved generation)

| Shot | Still link | Clip link | Notes |
|---|---|---|---|
| 1 | | | |
| 2 | | (Ken Burns in plan A) | |
| 3 | (still 2) | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |
| 9 | | | |
| Cover | | | |
