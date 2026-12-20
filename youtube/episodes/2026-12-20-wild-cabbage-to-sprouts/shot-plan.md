# Shot plan: This Wild Plant Became Six of Your Vegetables

**Status (2026-12-20): PLANNED, NOT GENERATED.** Generation is not approved: the standing OpenArt budget is not on main, so no credits have been spent and no OpenArt folder has been created. Every "Result" line below is empty until an approved run fills it.

## Credits (quoted 2026-12-20 with openart_model_cost; balance 324; per-Short cap 1,200, pending)

| Tier | What | Total credits | Fits balance 324? | Fits cap 1,200? |
|---|---|---|---|---|
| **2 - Budget AI video (planned route)** | 14 Seedream 5.5 stills + 12 Vivix W1 clips + 2 PixVerse V6 clips | **532** (162 stills + 300 Vivix + 70 PixVerse) | **No, short by 208** | Yes |
| 2-lite (fits today's balance) | Same 14 stills + AI clips only on the hook and the 4 transformation shots (5 clips); the other 9 clip slots are animated stills in tools/assemble.py | **307** (162 + 145) | Yes, 17 left (one still retake, no clip retake) | Yes |
| 1 - Veo comparison | Same 14 stills + 14 Veo 3.1 Lite clips, 1080p, 4 s, 9:16, no audio | **1,842** (162 + 14 x 120) | No | **No, 642 over** |
| 3 - Animated stills | Same 14 stills, no AI clips (Ken Burns, crossfades and pushes in tools/assemble.py) | **162** (187 with the optional Vivix hook clip) | Yes | Yes |

**Correction to the brief:** tier 2 does **not** fit 324 at full coverage. One AI clip per shot needs 14 clips (shot 11 is three clips), and Vivix W1's shortest render is 5 s (25 cr), so clips alone are 370. With the stills it's 532. To stay inside 324 today, use **2-lite** (307), or top up / approve the 1,200 cap and run full tier 2 (532).

### Prices used (all quoted live today, 9:16 where the form has an aspect ratio)

| Model / mode | Config priced | Credits |
|---|---|---|
| Seedream 5.5 `byte-plus-seedream-5-5` text2image | 1K, 9:16, 1 image | 9 |
| Seedream 5.5 image2image | 1K, 9:16, 1 image | 13 |
| Vivix W1 `vivix-w1` image2video | 720p, 9:16, 5 s (min 5 s; 5 cr/s) | 25 |
| PixVerse V6 `pixverseV6` image2video | 540p, no audio, 3 s / 4 s / 5 s (10 cr/s) | 30 / 40 / 50 |
| Veo 3.1 `veo3-1` image2video, mode lite | 1080p, 9:16, no audio, 4 s / 6 s | 120 / 180 |
| Seedream 4.5 image2image (tier 3 alternative) | 2K, 9:16 | 15 |

Prices are for these exact configs. Other settings (higher resolution, longer durations, audio) cost differently, and the final price is set when each job is submitted.

### Cost breakdown, tier 2 (532)

- **Stills (162):** 5 text2image x 9 = 45 (stills S0, S3, S6, S10, S12) + 9 image2image x 13 = 117 (S2, S4a, S4b, S5a, S5b, S7, S8a, S8b, S9). Shot 11 reuses still S10 (no new still). The cold/bitter colour shift in shot 11 is a grade in assemble.py plus the clip prompt, not an extra still. **14 still jobs** = 5 x 9 + 9 x 13 = 162 (see the stills table).
- **Vivix W1 clips (300):** shots 1, 2, 3, 5, 6, 7, 9, 10, 11A, 11B, 11C, 12 = 12 x 25. Every clip renders at 5 s and is trimmed to shot length in tools/assemble.py.
- **PixVerse V6 clips (70):** shot 4 (3 s, 30) and shot 8 (4 s, 40). These two need real growth/morph motion (leaves ballooning and folding; buds swelling up a stalk), which is where PixVerse is stronger than Vivix. Both use start + end frames.
- **Tier 2-lite (145 in clips):** shot 1 Vivix 25, shot 4 PixVerse 30, shot 5 Vivix 25, shot 7 Vivix 25, shot 8 PixVerse 40. Shots 2, 3, 6, 9, 10, 11A-C, 12 become animated stills from the same stills.
- **Tier 1 (Veo):** Veo renders only 4/6/8 s; all shots are 4 s or less, so 14 x 120 = 1,680 + 162. A cheaper hybrid (Veo on the hook only, the rest as tier 2) would be 532 - 25 + 120 = **627**.
- **Tier 3:** Seedream 5.5 is cheaper than Seedream 4.5 (9/13 vs 15) and is the cheapest photoreal option here, so tier 3 uses the same 14 Seedream 5.5 stills (162). With Seedream 4.5 for all 14 it would be 210. Channel rule: AI clips in tier 3 only on the hook (+25 Vivix) or with owner approval.

## Format and delivery

- Format: **shot-plan (b-roll / story)**, openart:shot-plan method. No presenter. Narration (VO) and word-pop captions are added in tools/assemble.py.
- Aspect ratio: **9:16 native** (YouTube Short) for every still and clip, so no video-resize pass is needed. If a 16:9 version is wanted later, run video-resize on the final clips. PixVerse V6's form has no aspect-ratio field; it follows the 9:16 start frame (check the first result).
- Audio: no generated audio. Vivix W1 has no audio option; PixVerse `generateAudio: false`; Veo (tier 1) `generateAudio: false`.
- Save location (when approved): OpenArt project **"Personal Project"** (PT28NFF51Yd5OvTjQwkb), new folder **"Xplane - Wild cabbage to sprouts"**. **Not created yet.** Create it only after approval and pass projectId + folderId on every generate call.
- Order of work (when approved): S0 first and check the plant look; then the image2image stills with S0 as reference (S4b with S4a too, S5b with S5a, S6 with S5a, S8b with S8a, S9 with S8b); review all stills; then clips with the listed start/end frames.
- Text: **no readable text in any image or clip.** Names and numbers reach the viewer only through VO and captions.
- VO lines are the fact-checked (PASS WITH FIXES) wording from script.md: "wild plant" (not weed), "Mediterranean Sea" (not Aegean), "flower heads" (not buds), and the 60% line names the comparison group.
- No people and no hands anywhere. The shot 2 "humans find you" beat is a soft shadow only.

### Change from the script visuals (one hero object per shot)

- **Shot 1 six-vegetable flash:** the script rings six vegetables around the plinth. That breaks the one-hero-object rule, so the flash is instead six single-crop frames cut in sequence by assemble.py (about 3 frames each, on the word "six"), reusing stills S4a kale, S4b cabbage, S5a broccoli, S5b cauliflower, S7 kohlrabi, S8b Brussels sprouts. No extra credits. Each frame is the same plinth, so it reads as one plant flickering through its six forms.
- **Order of the transformations** (leaves, flowers, stem, buds) is storytelling only (factcheck flag 3). Each transformation starts from the same wild plant (S0) rather than from the previous crop, so the visuals don't imply one crop came from another.

## Consistency bible (paste into every still prompt)

- **PLANT (wild cabbage, *Brassica oleracea*):** a single scraggly wild cabbage plant about knee-high, loose rosette of thick waxy grey-green (glaucous blue-green) leaves with wavy, slightly lobed edges and pale midribs, a thin woody grey-brown stem, one short flower stalk with a few small four-petalled pale-yellow flowers. Sparse, wild, slightly windswept, not a crop.
- **PLINTH:** a matte-black cylindrical plinth, waist-height, with a soft bevelled top edge; the plant grows from a small mound of dark soil on top.
- **LIGHT:** soft key light from the upper left (warm-neutral, about 4500K), a thin cool-white rim light from behind on the right outlining the leaf edges, very low fill. Deep charcoal-to-black studio backdrop with a faint soft gradient behind the hero.
- **STYLE:** photorealistic 3D product render, Angelo Motion style, one hero object, close framing, shallow depth of field (85-100 mm lens look), creamy bokeh, subtle film grain, fine surface detail (waxy bloom, tiny water droplets optional). Vertical 9:16 with the hero in the upper-middle third (captions sit in the lower-middle).
- **NEGATIVE (all stills and clips):** no text, no letters, no numbers, no labels, no logos, no watermark, no people, no hands, no extra plants or vegetables in frame.

---

## Stills (14 jobs, 162 credits)

| ID | Used by | Model / mode | Ref images | Credits |
|---|---|---|---|---|
| S0 | Shot 1 (start), shot 4/5/7 (start), shot 8 ref | Seedream 5.5 text2image, 1K, 9:16 | - | 9 |
| S2 | Shot 2 | Seedream 5.5 image2image | S0 | 13 |
| S3 | Shot 3 | Seedream 5.5 text2image | - | 9 |
| S4a | Shot 4 (mid / flash) | Seedream 5.5 image2image | S0 | 13 |
| S4b | Shot 4 (end), flash | Seedream 5.5 image2image | S0, S4a | 13 |
| S5a | Shot 5 (start), flash | Seedream 5.5 image2image | S0 | 13 |
| S5b | Shot 5 (end), flash | Seedream 5.5 image2image | S5a | 13 |
| S6 | Shot 6 | Seedream 5.5 text2image | - | 9 |
| S7 | Shot 7 (end), flash | Seedream 5.5 image2image | S0 | 13 |
| S8a | Shot 8 (start) | Seedream 5.5 image2image | S0 | 13 |
| S8b | Shot 8 (end), flash | Seedream 5.5 image2image | S8a | 13 |
| S9 | Shot 9 | Seedream 5.5 image2image | S8b | 13 |
| S10 | Shots 10, 11A, 11B, 11C | Seedream 5.5 text2image | - | 9 |
| S12 | Shot 12 | Seedream 5.5 text2image | - | 9 |

Total: 5 x 9 + 9 x 13 = **162**.

---

## Shots

### Shot 1 | 0:00-0:03 | 3 s (render 5 s, trim) | 9:16 | HOOK
- **Covers VO:** "This wild plant became six of your vegetables."
- **Still S0 (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D studio render of a single scraggly wild cabbage plant growing from a small mound of dark soil on top of a matte-black cylindrical plinth with a soft bevelled edge. The plant is a loose, sparse rosette of thick waxy grey-green leaves with wavy, slightly lobed edges and pale midribs, on a thin woody grey-brown stem, with one short flower stalk carrying a few small four-petalled pale-yellow flowers. It looks wild and slightly windswept, not like a crop. Soft warm-neutral key light from the upper left, a thin cool-white rim light from behind on the right tracing the leaf edges, very low fill. Deep charcoal-to-black backdrop with a faint soft gradient behind the plant. 85 mm lens look, shallow depth of field, creamy bokeh, subtle film grain, fine waxy leaf texture. Vertical 9:16 frame, plant and plinth top in the upper-middle third. No text, no letters, no labels, no logos, no people, no hands, no other plants.
- **Clip 1 (Vivix W1, image2video, startFrame S0, 720p, 9:16, 5 s, 25 cr):**
  Smooth, quick camera push-in toward the wild cabbage plant on the black plinth, ending on a medium close-up of the leaf rosette. The leaves stir very slightly as if in a faint breeze. Lighting stays constant, background stays dark. No new objects, no text, no people, no cuts.
- **Assembly:** on the word "six" (about 1.4-2.0 s), cut six single-crop flash frames (about 3 frames each): S4a, S4b, S5a, S5b, S7, S8b, then back to the clip.
- **Result:** (not generated)

### Shot 2 | 0:03-0:07 | 4 s (render 5 s, trim) | 9:16 | SETUP
- **Covers VO:** "You're a scrappy wild plant by the Mediterranean Sea. Then humans find you."
- **Still S2 (Seedream 5.5, image2image, ref S0, 1K, 9:16, 13 cr):**
  Use the exact same wild cabbage plant as Image 1 (same grey-green waxy wavy leaves, thin woody stem, small pale-yellow flowers), but no plinth: it grows from a crack in sun-bleached pale limestone rock on a sea cliff. Far behind, a soft-focus calm blue Mediterranean sea and a hazy pale horizon. Warm low morning sun from the upper left as the key light, a soft bright sky rim from behind on the right. The plant is crisp in the foreground, the background strongly out of focus. Photorealistic 3D render, Angelo Motion style, 85 mm look, shallow depth of field, subtle film grain. Vertical 9:16, plant in the upper-middle third. No people, no boats, no buildings, no text, no logos.
- **Clip 2 (Vivix W1, startFrame S2, 720p, 9:16, 5 s, 25 cr):**
  Slow, low camera orbit to the right around the wild plant on the rock, the blurred sea shifting behind it. The leaves sway gently in a light sea breeze. In the last second, a soft, blurred shadow slides across the plant and the rock from the left, as if someone just out of frame stepped between it and the sun. No person, no hands, no body parts visible. No text.
- **Result:** (not generated)

### Shot 3 | 0:07-0:11 | 4 s (render 5 s, trim) | 9:16 | TIME ANCHOR
- **Covers VO:** "About twenty-five hundred years ago, Greek writers describe you."
- **Still S3 (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D macro render of a single pressed, dried wild cabbage leaf (grey-green fading to olive, wavy slightly lobed edge, pale midrib, flattened) lying on a sheet of aged, completely blank papyrus with visible crossed reed fibres and frayed edges, beside a small unlit terracotta oil lamp. Warm candle-tone key light from the upper left, soft amber glow, deep brown-black background. 100 mm macro look, very shallow depth of field, creamy bokeh, subtle film grain. Vertical 9:16, leaf in the upper-middle third. The papyrus has no writing, no letters, no symbols and no drawings. No text, no logos, no people, no hands.
- **Clip 3 (Vivix W1, startFrame S3, 720p, 9:16, 5 s, 25 cr):**
  Slow, smooth lateral dolly from left to right across the pressed leaf on the blank papyrus, with a slight focus drift along the leaf's midrib. Warm light flickers very gently as if from a nearby flame. The papyrus stays blank, no writing appears. No hands, no text.
- **Result:** (not generated)

### Shot 4 | 0:11-0:14 | 3 s | 9:16 | ESCALATION 1: leaves
- **Covers VO:** "Grow your leaves huge: kale and cabbage."
- **Still S4a, kale (Seedream 5.5, image2image, ref S0, 1K, 9:16, 13 cr):**
  Same matte-black plinth, soil mound, lighting, camera angle and dark backdrop as Image 1. The plant on it is now a tall, lush curly kale: a crown of large, deep blue-green, tightly ruffled and frilled leaves on long pale stalks rising from the same thin stem. Photorealistic 3D render, Angelo Motion style, 85 mm look, shallow depth of field, crisp waxy leaf detail, subtle film grain. Vertical 9:16, plant in the upper-middle third. No text, no labels, no people, no hands, no other vegetables.
- **Still S4b, cabbage (Seedream 5.5, image2image, refs S0 + S4a, 1K, 9:16, 13 cr):**
  Same matte-black plinth, soil mound, lighting, camera angle and dark backdrop as Image 1. The plant on it is now a single dense, round, pale-green cabbage head, its smooth leaves folded tightly over each other with fine veins, a few looser outer leaves curling open at the base. Same render style, depth of field and colour grade as Image 2. Vertical 9:16, cabbage in the upper-middle third. No text, no labels, no people, no hands, no other vegetables.
- **Clip 4 (PixVerse V6, image2video, startFrame S0, endFrame S4b, 540p, 3 s, generateAudio false, 30 cr):**
  The wild plant's leaves balloon outward, growing huge and crinkling into a dark, frilly curly-kale crown, then the leaves curl inward and fold tightly over each other into a dense, round, pale-green cabbage head. One continuous smooth transformation on the black plinth. The camera makes a slow orbit to the right. Studio lighting constant, dark background. No text, no hands, no cuts.
- **Fallback if the morph skips kale:** keep the clip; S4a appears as a flash in shot 1 and can be crossfaded in assemble.py at 0:12.
- **Result:** (not generated)

### Shot 5 | 0:14-0:17 | 3 s (render 5 s, trim) | 9:16 | ESCALATION 2: flowers
- **Covers VO:** "Swell your flower heads: broccoli and cauliflower."
- **Still S5a, broccoli (Seedream 5.5, image2image, ref S0, 1K, 9:16, 13 cr):**
  Same matte-black plinth, soil mound, lighting and dark backdrop as Image 1, closer framing. At the centre of the plant sits a large, domed broccoli head: a tight crown of tiny deep-green flower buds on thick pale-green branching stalks, ringed by a few grey-green leaves. Photorealistic 3D macro render, 100 mm look, very shallow depth of field, crisp bud texture, subtle film grain. Vertical 9:16, broccoli head in the upper-middle third. No text, no labels, no people, no hands, no other vegetables.
- **Still S5b, cauliflower (Seedream 5.5, image2image, ref S5a, 1K, 9:16, 13 cr):**
  Exactly the same framing, plinth, leaves, lighting and render style as Image 1, but the head is now a dense, creamy-white cauliflower curd with a fine bumpy surface, cupped by the same grey-green leaves. No text, no labels, no people, no hands, no other vegetables.
- **Clip 5 (Vivix W1, startFrame S5a, endFrame S5b, 720p, 9:16, 5 s, 25 cr):**
  Slow push-in toward the broccoli head. The tight green crown swells slightly, then its colour drains smoothly from deep green to creamy white as it becomes a dense cauliflower curd. One continuous transformation, leaves unchanged, lighting constant, shallow depth of field. No text, no hands, no cuts.
- **Result:** (not generated)

### Shot 6 | 0:17-0:20 | 3 s (render 5 s, trim) | 9:16 | PATTERN BREAK
- **Covers VO:** "Those two may have needed just one or two gene changes."
- **Still S6 (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D macro render of a single small broccoli floret cut cleanly in half lengthwise, standing on a black surface against a pure black background. The pale-green cut face shows the branching inner stalk structure and glows faintly from inside with a soft green-white light, as if lit from within. Tiny deep-green bud tips at the top catch a thin cool rim light from behind. 100 mm macro look, extremely shallow depth of field, subtle film grain. Vertical 9:16, floret in the upper-middle third. No DNA graphics, no text, no letters, no labels, no people, no hands.
- **Clip 6 (Vivix W1, startFrame S6, 720p, 9:16, 5 s, 25 cr):**
  Locked-off macro camera with a very slow push-in. The focus racks smoothly from the glowing cut face up to the bud tips. The inner glow pulses once, softly. No new objects, no text, no graphics, no cuts.
- **Result:** (not generated)

### Shot 7 | 0:20-0:22.5 | 2.5 s (render 5 s, trim) | 9:16 | ESCALATION 3: stem
- **Covers VO:** "Fatten your stem: kohlrabi."
- **Still S7, kohlrabi (Seedream 5.5, image2image, ref S0, 1K, 9:16, 13 cr):**
  Same matte-black plinth, soil mound, lighting, camera angle and dark backdrop as Image 1. The plant's stem just above the soil is now a smooth, round, pale-green kohlrabi bulb the size of a fist, with a waxy sheen and a few thin leaf stalks sprouting from its top and sides ending in small grey-green leaves. Photorealistic 3D render, Angelo Motion style, 85 mm look, shallow depth of field, subtle film grain. Vertical 9:16, bulb in the upper-middle third. No text, no labels, no people, no hands, no other vegetables.
- **Clip 7 (Vivix W1, startFrame S0, endFrame S7, 720p, 9:16, 5 s, 25 cr):**
  Locked-off camera with a subtle push-in. The wild plant's thin stem just above the soil swells quickly and smoothly into a round, pale-green kohlrabi bulb, a satisfying inflate; most leaves fall away so a few thin leaf stalks remain sprouting from the bulb. One continuous transformation, lighting constant. No text, no hands, no cuts.
- **Result:** (not generated)

### Shot 8 | 0:22.5-0:26 | 3.5-4 s | 9:16 | ESCALATION 4: side buds
- **Covers VO:** "Now swell the buds along your stalk: tiny cabbage heads."
- **Still S8a, bare stalk (Seedream 5.5, image2image, ref S0, 1K, 9:16, 13 cr):**
  Same matte-black plinth, soil mound, lighting and dark backdrop as Image 1. The plant is now a single tall, thick, pale-green stalk rising straight up, with grey-green leaves on long stalks spiralling up it, and a small closed bud at each leaf joint. Taller framing so the whole stalk fits, top tuft of leaves near the top of the frame. Photorealistic 3D render, Angelo Motion style, shallow depth of field, subtle film grain. Vertical 9:16. No text, no labels, no people, no hands, no other vegetables.
- **Still S8b, Brussels sprouts stalk (Seedream 5.5, image2image, ref S8a, 1K, 9:16, 13 cr):**
  Exactly the same stalk, plinth, framing, lighting and render style as Image 1, but at every leaf joint the bud has become a small, tight, glossy green Brussels sprout, like a miniature cabbage head, packed in a spiral all the way up the stalk, with a tuft of leaves at the top. No text, no labels, no people, no hands.
- **Clip 8 (PixVerse V6, image2video, startFrame S8a, endFrame S8b, 540p, 4 s, generateAudio false, 40 cr):**
  Slow vertical camera crane from the base of the stalk up to its top. As the camera rises, the small buds at each leaf joint swell one after another into tight miniature cabbage heads, spiralling up the stalk. One continuous smooth growth, studio lighting constant, dark background. No text, no hands, no cuts.
- **Result:** (not generated)

### Shot 9 | 0:26-0:29 | 3 s (render 5 s, trim) | 9:16 | PAYOFF
- **Covers VO:** "You're Brussels sprouts. Just in time for Christmas."
- **Still S9 (Seedream 5.5, image2image, ref S8b, 1K, 9:16, 13 cr):**
  The exact same Brussels sprout stalk on the same matte-black plinth as Image 1, same framing and render style, but the dark background now holds a soft, warm, out-of-focus string-light bokeh: round golden and amber light circles drifting behind the stalk. A gentle warm glow adds to the key light. Still one hero object, no decorations on the plant. No Christmas tree, no ornaments, no text, no labels, no people, no hands.
- **Clip 9 (Vivix W1, startFrame S9, 720p, 9:16, 5 s, 25 cr):**
  Slow, smooth orbit to the left around the sprout stalk. The golden bokeh circles shift and twinkle softly behind it. Lighting warm and constant. No new objects, no text, no cuts.
- **Result:** (not generated)

### Shot 10 | 0:29-0:32 | 3 s (render 5 s, trim) | 9:16 | TWIST
- **Covers VO:** "Taste awful to you? Blame your genes."
- **Still S10 (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D macro render of a single glossy roasted Brussels sprout speared on the tines of a polished silver fork, held upright in the air with no hand visible (the fork handle exits the bottom of the frame and fades into darkness). The sprout is caramelised golden-brown at the edges, deep green in the leaf layers, glistening with a little oil, a thin wisp of steam curling up from it. Warm key light from the upper left, a cool rim light from behind on the right, deep black background. 100 mm macro look, very shallow depth of field, creamy bokeh, subtle film grain. Vertical 9:16, sprout in the upper-middle third. No text, no logos, no people, no hands, no plate, no other food.
- **Clip 10 (Vivix W1, startFrame S10, 720p, 9:16, 5 s, 25 cr):**
  Slow, smooth push-in toward the roasted sprout on the fork. Steam curls and drifts upward. The fork stays perfectly still. No hands, no new objects, no text, no cuts.
- **Result:** (not generated)

### Shot 11 | 0:32-0:41.5 | 9.5 s in three clips | 9:16 | TWIST PAYOFF
- **Covers VO:** "In a two thousand six study, one taste gene mattered. People with two sensitive copies rated these veggies about sixty percent more bitter than people with two insensitive copies."
- **Still:** reuses S10 (no new credits). The darker, colder "bitter" look comes from the clip prompts plus a cold grade in assemble.py.
- **Clip 11A | 0:32-0:35 | 3 s (Vivix W1, startFrame S10, 720p, 9:16, 5 s, 25 cr):**
  Slow orbit to the right around the roasted sprout on the fork. During the move the warm light slowly cools to a pale blue-white and dims slightly, and the sprout's surface looks a little darker. Steam thins out. The fork stays still. No hands, no text, no cuts.
  - **Covers:** "In a two thousand six study, one taste gene mattered."
- **Clip 11B | 0:35-0:38.5 | 3.5 s (Vivix W1, startFrame S10, 720p, 9:16, 5 s, 25 cr):**
  Slow push-in from the sprout to an extreme macro of its tightly layered leaves, the light turning cool and slightly darker as the camera closes in, revealing the fine veins and waxy surface. The fork stays still. No hands, no text, no cuts.
  - **Covers:** "People with two sensitive copies rated these veggies about sixty percent more bitter"
- **Clip 11C | 0:38.5-0:41.5 | 3 s (Vivix W1, startFrame S10, 720p, 9:16, 5 s, 25 cr):**
  Slow, steady pull-back from the roasted sprout to show the whole sprout and the upper fork against the black background, in cool, slightly dim blue-white light. The fork stays still. No hands, no text, no cuts.
  - **Covers:** "than people with two insensitive copies."
- **Assembly:** apply a progressive cool grade across 11A-11C so the shift reads as continuous. Do not play 11B reversed in place of 11C (the steam would run backwards).
- **Result:** 11A (not generated) / 11B (not generated) / 11C (not generated)

### Shot 12 | 0:41.5-0:46 | 4-4.5 s (render 5 s, trim) | 9:16 | CTA
- **Covers VO:** "Sprouts: love or hate? Comment."
- **Still S12 (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render of a single fresh, raw Brussels sprout, tight glossy green leaves with a pale trimmed base, standing upright on a small matte-black cylindrical pedestal. Background: a deep purple-to-indigo gradient with a very faint, soft scatter of tiny out-of-focus star-like specks. A warm orange-gold rim light from behind on the right outlines the sprout's edge; soft cool key light from the upper left. 100 mm look, shallow depth of field, subtle film grain. Vertical 9:16, sprout in the upper-middle third, clean empty space around it. No text, no letters, no logos, no people, no hands, no other objects.
- **Clip 12 (Vivix W1, startFrame S12, 720p, 9:16, 5 s, 25 cr):**
  Slow, smooth push-in to a clean close-up of the sprout on its pedestal. The orange-gold rim light glints softly along the leaf edges, the faint purple background specks twinkle very slightly. No new objects, no text, no cuts.
- **Result:** (not generated)

---

## Clip summary (tier 2)

| Clip | Shot length | Model | Start / end frame | Render | Credits |
|---|---|---|---|---|---|
| 1 | 3 s | Vivix W1 720p | S0 | 5 s | 25 |
| 2 | 4 s | Vivix W1 720p | S2 | 5 s | 25 |
| 3 | 4 s | Vivix W1 720p | S3 | 5 s | 25 |
| 4 | 3 s | PixVerse V6 540p | S0 -> S4b | 3 s | 30 |
| 5 | 3 s | Vivix W1 720p | S5a -> S5b | 5 s | 25 |
| 6 | 3 s | Vivix W1 720p | S6 | 5 s | 25 |
| 7 | 2.5 s | Vivix W1 720p | S0 -> S7 | 5 s | 25 |
| 8 | 3.5-4 s | PixVerse V6 540p | S8a -> S8b | 4 s | 40 |
| 9 | 3 s | Vivix W1 720p | S9 | 5 s | 25 |
| 10 | 3 s | Vivix W1 720p | S10 | 5 s | 25 |
| 11A | 3 s | Vivix W1 720p | S10 | 5 s | 25 |
| 11B | 3.5 s | Vivix W1 720p | S10 | 5 s | 25 |
| 11C | 3 s | Vivix W1 720p | S10 | 5 s | 25 |
| 12 | 4-4.5 s | Vivix W1 720p | S12 | 5 s | 25 |
| **Total** | **about 46 s** | | | | **370** |

Tier 2-lite keeps only clips 1, 4, 5, 7, 8 (145). Everything else is an animated still in assemble.py: S2 slow orbit-style pan, S3 lateral pan, S6 slow zoom, S9 slow zoom with bokeh parallax, S10 zooms in/out for 10 and 11A-C with the cold grade, S12 push-in.

## Results (fill in only after an approved run)

- OpenArt folder: not created.
- Stills: none generated.
- Clips: none generated.
- Credits spent: 0.
