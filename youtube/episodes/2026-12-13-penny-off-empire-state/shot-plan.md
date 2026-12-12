# Shot plan: Can A Penny Dropped From The Empire State Building Kill You?

**Status: PLAN ONLY. Nothing has been generated and no credits have been spent.** On 2026-12-12 the coordinator relayed an owner approval for Stage 1 (8 stills, cap 200 credits), but the permission system denied the first generate call (shot 1 still). The stills need the owner's direct approval of the generate call before they can be made. The folder "Xplane - Penny Short" (hUPIcMGM1Ys4YRK8G0cv) already exists in project PT28NFF51Yd5OvTjQwkb and is empty.

## Credits (quoted 2026-12-12 with openart_model_cost, OpenArt Starter plan)

| | Credits |
|---|---|
| Current balance | **1,364** |
| **Primary total (8 stills + 8 clips)** | **1,040** (160 stills + 880 clips) |
| Left after primary | 324 (enough for about 2-3 clip retakes, or all 8 stills twice) |
| **Fallback mix total** | **794** (160 stills + 634 clips), leaves 570 |
| Cheapest floor (all PixVerse V6 clips) | 720 (160 + 560), leaves 644 |

- **Stills:** Nano Banana 2, 9:16, 1K. Shot 1 is `text2image` (20). Shots 2-8 are `image2image` with the shot 1 still as the reference, so the same coin and lighting carry through (20 each). 8 x 20 = 160.
- **Clips (primary):** Veo 3.1, `image2video`, form `mode: "lite"`, `resolution: "720p"`, `aspectRatio: "9:16"`, `generateAudio: false`. Veo only renders 4, 6 or 8 s. The 4 s shots render at 4 s (80). The 5 s and 6 s shots render at 6 s (120) and get trimmed to script length in tools/assemble.py. 2 x 80 + 6 x 120 = 880.
- The prices are for these exact configs. Other settings (1080p, audio on, other durations) cost differently, and the final price is set when a job is submitted.

## Model comparison (image-to-video, no audio, priced for this Short)

| Model | Config priced | Price | 8 clips for this Short | Notes |
|---|---|---|---|---|
| **Veo 3.1 Lite** (chosen) | 720p, 9:16, no audio | 80 / 4 s, 120 / 6 s (20 per s) | **880** | Top-tier photoreal family, strong start-frame fidelity. Only 4/6/8 s, so 5 s shots render at 6 s and get trimmed. 1080p is 120 / 4 s (30 per s) if needed. |
| Kling 3.0 | std (720p), no sound | 100 / 4 s, 125 / 5 s, 150 / 6 s (25 per s) | 1,000 | Very good photoreal i2v and precise camera moves. Exact durations. Total 1,160 with stills leaves only 204 for retakes. Best alternative if Veo results look soft. |
| Kling 3 Omni | std, no sound | 125 / 5 s (25 per s) | 1,000 | Same price as Kling 3.0. Its extras (elements, multi-shot) aren't needed here. |
| Wan 2.7 | 720p | 100 / 4 s, 125 / 5 s (25 per s) | 1,000 | Stable mid-tier i2v. No quality edge over Kling at the same price. |
| Seedance 2.0 Mini | 720p, 9:16, no audio | 200 / 5 s (40 per s); 480p is 80 / 4 s | 1,600 at 720p (over budget); 800 at 480p | 480p is too soft for macro coin detail. |
| Seedance 2.5 Draft | 480p, no audio | 300 / 5 s (60 per s) | 2,400 | Over budget. |
| PixVerse V6 | 720p, no audio | 56 / 4 s, 70 / 5 s, 84 / 6 s (14 per s) | 560 | Cheapest acceptable. Natural camera moves, but less photoreal fine detail than Veo or Kling. Used in the fallback. |

**Pick: Veo 3.1 Lite 720p.** It's the cheapest of the top-tier photoreal models, 20 credits per second against 25 for Kling 3.0 and Wan 2.7 and 40 for Seedance Mini. Even with the 6 s rounding it's 120 credits cheaper than Kling, and it leaves the most room for retakes.

**Fallback mix (794):** Veo 3.1 Lite stays on the two shots that need the most realistic motion, shot 1 (spinning coin, 80) and shot 5 (fluttering fall, 120). PixVerse V6 720p takes the six simple camera-move shots: 56 + 70 + 84 + 70 + 70 + 84 = 434. Clips total 634, plus 160 for stills.

## Format and delivery

- Format: shot-plan (b-roll / story), full AI route (photoreal still, then image-to-video clip per shot). There's no presenter. Narration (VO) and word-pop captions are added in tools/assemble.py.
- Aspect ratio: **9:16 native** for the Short (stills and clips), so no video-resize pass is needed. If a 16:9 version is wanted later, use video-resize on the final clips.
- Audio: `generateAudio: false` on every clip. No generated sound.
- Save location (for when generation is approved): OpenArt project "Personal Project" (PT28NFF51Yd5OvTjQwkb), new folder **"Xplane - Penny Short"**. The folder is **not created yet**. Create it only after approval and pass projectId + folderId on every generate call.
- Order of work: still 1, then check the coin; stills 2-8 (i2i with still 1 as Image 1); review all stills; then the 8 clips with each still as `startFrame`.
- VO lines below are copied from script.md as read on 2026-12-12. Another agent may be editing script.md at the same time. If a VO line changes, the visuals here still apply, but re-check the shot timings before generating.

## Consistency bible (paste into every still prompt)

- **PENNY:** a single U.S. one-cent coin, warm polished copper colour with a slightly darker patina in the recesses, Lincoln profile in soft relief, 19 mm wide and thin, smooth rim with a faint bright edge highlight, tiny micro-scratches. All lettering and dates are soft, worn and illegible. No readable text.
- **LIGHT:** warm key light from the upper left (about 3200K, soft), a crisp cool-white rim light from behind on the right that outlines the coin's edge, low soft fill. Shallow depth of field, 100 mm macro-lens look, creamy bokeh, subtle film grain.
- **STYLE:** photorealistic 3D product render, Angelo Motion style, one hero object, clean uncluttered frame, vertical 9:16 composition with the hero in the upper-middle third (captions sit in the lower-middle).
- **NEGATIVE (all stills):** no text, no letters, no numbers, no logos, no signs, no watermark, no people, no hands, no extra coins.

---

## Shots

### Shot 1 | 0:00-0:04 | 4 s | 9:16 | HOOK, part 1
- **Covers VO:** "You drop one penny off the Empire State Building."
- **Still (Nano Banana 2, text2image, 9:16, 1K, 20 cr):**
  Photorealistic 3D macro render of a single U.S. one-cent coin spinning on its edge on a glossy black studio surface, slightly tilted mid-spin so the Lincoln-profile face catches the light, with a faint sharp reflection of the coin in the black gloss below. Warm polished copper colour, darker patina in the recesses, soft relief, worn illegible lettering, bright edge highlight. Warm soft key light from the upper left, crisp cool-white rim light from behind on the right outlining the edge, deep black background fading to soft darkness. 100 mm macro look, very shallow depth of field, creamy bokeh, subtle film grain. Vertical 9:16 frame, coin in the upper-middle third. No text, no readable letters, no logos, no hands, no other objects.
- **Motion (Veo 3.1 Lite, 4 s, 720p, 9:16, no audio, 80 cr; fallback Veo, 80 cr):**
  The copper coin keeps spinning smoothly on its edge in place, its reflection spinning with it. The camera makes a slow, steady push-in toward the coin. Lighting stays constant. No new objects, no text, no hands, no cuts.

### Shot 2 | 0:04-0:08 | 4 s | 9:16 | HOOK, part 2 (open loop)
- **Covers VO:** "Before it lands, what could it do to someone below?"
- **Still (Nano Banana 2, image2image, ref = still 1, 9:16, 1K, 20 cr):**
  Use the exact same coin as Image 1 (same copper colour, patina, edge highlight). Photorealistic 3D render: the coin lies flat on the edge of a weathered pale limestone parapet very high above a city. Far below, a soft-focus Manhattan-style street grid fades into hazy morning light, with tiny blurred streets and rooftops and no readable signs. Warm low sun from the upper left as the key light, a cool bright sky rim behind on the right, the coin crisp in the foreground, the background strongly out of focus. Macro look, shallow depth of field. Vertical 9:16, coin and parapet edge in the upper third, the long drop filling the lower frame. No people, no signs, no logos, no text, no fences.
- **Motion (Veo 3.1 Lite, 4 s, 720p, 9:16, no audio, 80 cr; fallback PixVerse V6 4 s 720p, 56 cr):**
  The coin stays still on the parapet. The camera makes one slow, smooth tilt down past the stone edge to reveal the long hazy drop to the streets far below. A slight focus pull from the coin to the city. No people, no birds, no text.

### Shot 3 | 0:08-0:13 | 5 s (render 6 s, trim) | 9:16 | ESCALATION: the scary number
- **Covers VO:** "With no air, it would hit at about two hundred eight miles per hour."
- **Still (Nano Banana 2, image2image, ref = still 1 for lighting and render style only, 9:16, 1K, 20 cr):**
  Match the lighting, colour grade and render style of Image 1, but with no coin in this shot. Photorealistic 3D render of a single chrome analog gauge with a completely blank black dial, no numerals, no tick labels and no markings at all, and a thin red needle resting at the far left. A dark studio with a single hard spotlight from the upper left, a crisp cool rim light on the chrome bezel from behind on the right, glossy reflections, black background. Shallow depth of field. Vertical 9:16, gauge in the upper-middle third. No text, no numbers, no logos.
- **Motion (Veo 3.1 Lite, 6 s, 720p, 9:16, no audio, 120 cr; fallback PixVerse V6 5 s 720p, 70 cr):**
  The red needle sweeps smoothly from far left all the way to far right and quivers there. The camera makes a slow, small orbit to the right around the gauge. The dial stays blank, with no numbers appearing. Lighting constant.

### Shot 4 | 0:13-0:19 | 6 s | 9:16 | PATTERN BREAK: the flip
- **Covers VO:** "But a penny weighs two and a half grams. After about fifty feet, it stops speeding up."
- **Still (Nano Banana 2, image2image, ref = still 1, 9:16, 1K, 20 cr):**
  Use the exact same coin as Image 1. Photorealistic 3D render: the coin rests on one pan of a small antique brass balance scale on a white seamless studio backdrop, the pan very slightly lower than the other. Soft diffused light, with the same warm key from the upper left and a subtle cool rim on the coin's edge from behind on the right. Gentle soft shadows. Shallow depth of field. Vertical 9:16, coin and scale in the upper-middle third. No digital display, no weights with markings, no text, no logos.
- **Motion (Veo 3.1 Lite, 6 s, 720p, 9:16, no audio, 120 cr; fallback PixVerse V6 6 s 720p, 84 cr):**
  The pan holding the coin dips very slightly and settles with a tiny gentle sway. The camera makes a slow lateral dolly from left to right. No new objects, no text.

### Shot 5 | 0:19-0:24 | 5 s (render 6 s, trim) | 9:16 | PAYOFF: the real speed
- **Covers VO:** "It flutters like a leaf. About twenty-five miles per hour, says one physicist."
- **Still (Nano Banana 2, image2image, ref = still 1, 9:16, 1K, 20 cr):**
  Use the exact same coin as Image 1. Photorealistic 3D render: the coin floats in midair, tilted at about 30 degrees, against a soft blue-grey gradient studio backdrop. Faint translucent white air wisps curl around its rim. Same warm key from the upper left and crisp cool rim light from behind on the right. Slow-motion feel, crisp coin, shallow depth of field. Vertical 9:16, coin in the upper-middle third. No text, no other objects.
- **Motion (Veo 3.1 Lite, 6 s, 720p, 9:16, no audio, 120 cr; fallback Veo, 120 cr):**
  Slow motion: the coin gently rocks side to side like a falling leaf as it drifts slowly downward, and the faint air wisps curl off its rim. The camera tracks down with it, keeping the coin in the upper-middle of frame. Gentle motion only, no fast tumbling, no new objects.

### Shot 6 | 0:24-0:29 | 5 s (render 6 s, trim) | 9:16 | PAYOFF, then a new open loop
- **Covers VO:** "It would sting. It would not kill. And it may never reach you."
- **Still (Nano Banana 2, image2image, ref = still 1, 9:16, 1K, 20 cr):**
  Use the exact same coin as Image 1. Photorealistic 3D render: a plain navy baseball cap with no logo and no stitching text sits on a dark studio table under soft top light. The coin hangs in the air just above the brim, about to land. Same warm key from the upper left and cool rim light from behind on the right. Shallow depth of field, dark background. Vertical 9:16, cap brim and coin in the upper-middle third. No person, no head, no logos, no text.
- **Motion (Veo 3.1 Lite, 6 s, 720p, 9:16, no audio, 120 cr; fallback PixVerse V6 5 s 720p, 70 cr):**
  The coin drops lightly onto the cap brim, makes one tiny bounce and settles flat. The camera is locked off with a subtle slow push-in. No person, no other objects, no text.

### Shot 7 | 0:29-0:34 | 5 s (render 6 s, trim) | 9:16 | TWIST (the real-life test)
- **Covers VO:** "MythBusters found updrafts and lower roofs keep it off the street." (reworded by the fact-checker, same length)
- **Still (Nano Banana 2, image2image, ref = still 1, 9:16, 1K, 20 cr):**
  Use the exact same coin as Image 1. Photorealistic 3D render: the coin lies flat on a weathered pale stone setback roof of an Art Deco skyscraper. Behind it, a tall limestone facade with vertical Art Deco piers rises out of focus. Golden-hour sun from the upper left as the warm key, a bright cool sky rim behind on the right. Faint dust motes in the air. Shallow depth of field. Vertical 9:16, coin in the lower-upper third and the facade rising above. No people, no signs, no logos, no text.
- **Motion (Veo 3.1 Lite, 6 s, 720p, 9:16, no audio, 120 cr; fallback PixVerse V6 5 s 720p, 70 cr):**
  Faint dust motes drift upward in a soft swirl of air around the still coin. The camera slowly cranes up and back, revealing more of the tall stone facade rising above. Golden light constant. No people, no birds, no text.

### Shot 8 | 0:34-0:40 | 6 s | 9:16 | SAFETY LINE + CTA
- **Covers VO:** "Please don't throw things off buildings. What should we drop next? Comment."
- **Still (Nano Banana 2, image2image, ref = still 1, 9:16, 1K, 20 cr):**
  Use the exact same coin as Image 1. Photorealistic 3D render: the coin stands upright on its edge on a small matte-black cylindrical pedestal, its Lincoln-profile face toward the camera. A deep purple-indigo backdrop with a soft starry bokeh, and a warm orange-gold rim light from behind on the right outlining the coin (brand colours), with a soft warm key from the upper left. Shallow depth of field. Vertical 9:16, coin in the upper-middle third. No text, no logos, no readable lettering on the coin.
- **Motion (Veo 3.1 Lite, 6 s, 720p, 9:16, no audio, 120 cr; fallback PixVerse V6 6 s 720p, 84 cr):**
  The coin stays still on the pedestal. The camera makes a slow, smooth push-in toward the coin's face, ending on a clean close-up, with the orange-gold rim light glinting along the edge. No text, no new objects.

---

## Per-shot cost summary

| Shot | Script length | Still | Primary clip (Veo 3.1 Lite 720p) | Primary shot total | Fallback clip | Fallback shot total |
|---|---|---|---|---|---|---|
| 1 | 4 s | 20 | 80 (4 s) | 100 | Veo 4 s, 80 | 100 |
| 2 | 4 s | 20 | 80 (4 s) | 100 | PixVerse 4 s, 56 | 76 |
| 3 | 5 s | 20 | 120 (6 s, trim) | 140 | PixVerse 5 s, 70 | 90 |
| 4 | 6 s | 20 | 120 (6 s) | 140 | PixVerse 6 s, 84 | 104 |
| 5 | 5 s | 20 | 120 (6 s, trim) | 140 | Veo 6 s, 120 | 140 |
| 6 | 5 s | 20 | 120 (6 s, trim) | 140 | PixVerse 5 s, 70 | 90 |
| 7 | 5 s | 20 | 120 (6 s, trim) | 140 | PixVerse 5 s, 70 | 90 |
| 8 | 6 s | 20 | 120 (6 s) | 140 | PixVerse 6 s, 84 | 104 |
| **Total** | **40 s** | **160** | **880** | **1,040** | **634** | **794** |

Balance 1,364. Never go past the approved amount. If credits run out partway, stop and report which shots are done.

## Results (fill in after approved generation)

| Shot | Still link | Clip link | Notes |
|---|---|---|---|
| 1 | - | - | not generated |
| 2 | - | - | not generated |
| 3 | - | - | not generated |
| 4 | - | - | not generated |
| 5 | - | - | not generated |
| 6 | - | - | not generated |
| 7 | - | - | not generated |
| 8 | - | - | not generated |
