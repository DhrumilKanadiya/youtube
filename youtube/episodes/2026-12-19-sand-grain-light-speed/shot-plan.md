# Shot plan: How Dangerous Is One Grain of Sand at 99% Light Speed? (Short, 2026-12-19)

**Status: planned, not generated.** Nothing was generated and no credits were spent. Generation is not approved for this run, and the standing budget section is not on main, so this is a plan only.

## Credits (live prices from openart_model_cost, 2026-12-19)

| | Credits |
|---|---|
| OpenArt balance today | **324** |
| Cap per Short | 1,200 |
| **Tier 2 "Budget AI video (OpenArt)" total (planned)** | **288** = 63 stills + 225 clips |
| Left after tier 2 | 36 on the balance (about 1 retake: one Vivix 5 s clip plus its still is 34) |
| Tier 1 comparison (Veo 3.1 Lite image2video, 1080p) | **1,143** = 63 stills + 1,080 clips. Under the 1,200 cap, but 819 more than the balance, and only 57 left under the cap for retakes |

**Prices quoted today (each is one job at exactly this config; other settings cost differently and the final price is set at submission):**

| Model | Mode | Config | Credits |
|---|---|---|---|
| Seedream 5.5 (`byte-plus-seedream-5-5`) | text2image | 1K, 9:16, 1 image | 9 |
| Seedream 5.5 | image2image (option, see below) | 1K | 13 |
| Vivix W1 (`vivix-w1`) | image2video | 720p, 9:16, 5 s (minimum length) | 25 |
| Vivix W1 | image2video | 720p, 9:16, 6 s | 30 |
| Vivix W1 | image2video | 720p, 9:16, 10 s | 50 (5 per second) |
| PixVerse V6 (`pixverseV6`) | image2video | 540p, 5 s, no audio | 50 |
| PixVerse V6 | image2video | 540p, 4 s, no audio | 40 |
| Veo 3.1 (`veo3-1`) | image2video | lite, 1080p, 9:16, no audio, 4 s | 120 |
| Veo 3.1 | image2video | lite, 1080p, 9:16, no audio, 6 s | 180 |
| Veo 3.1 | image2video | lite, 1080p, 9:16, no audio, 8 s | 240 (Veo renders only 4, 6 or 8 s) |

**Option:** to lock the same grain across shots, stills 2-7 can be Seedream 5.5 image2image with still 1 as the reference, at 13 instead of 9. That adds 6 x 4 = 24, for a tier 2 total of 312 (12 left on the balance, so no retake room). The plan below prices text2image at 9, as briefed.

## Format and delivery

- Format: shot-plan (b-roll / story), full AI route per channel.md: one photoreal 3D still per shot, then an image-to-video clip of it. No presenter. Narration (Kokoro VO) and word-pop captions are added in tools/assemble.py.
- **7 shots** (one still and one clip each) for the script's 8 beats: beats 3 and 4 are one continuous shot (script.md: "8 beats in 7 renders").
- Aspect ratio: **9:16 native** for stills and clips, so the Short needs no video-resize pass. PixVerse V6 has no aspect-ratio field; it follows the 9:16 start frame. Use video-resize only if a 16:9 version is wanted later.
- Audio: no generated audio on any clip (`generateAudio: false` where the field exists; Vivix W1 has no audio).
- Clips longer than the beat are trimmed in assemble.py. A clip shorter than its scene is slowed down by assemble.py.
- **No numbers or words are generated inside images.** AI text is unreliable, and the numbers carry the facts. Every digit (≈1 mg, 10% c, 4 DAYS, 50%, 4 MONTHS, 90%, 3 YEARS, ×14, 100%, ∞, the Fly's Eye lower-third) is added in assemble.py as a caption or `title` overlay, exactly as script.md and factcheck.md give it.
- Save location (when generation is approved): OpenArt project "Personal Project" (PT28NFF51Yd5OvTjQwkb), new folder **"Xplane - Sand grain at light speed"**. The folder is **not created yet**. Create it only after approval, and pass projectId + folderId on every generate call.
- Order of work once approved: still 1, check the grain; stills 2-7; review all stills; then the 7 clips with each still as `startFrame`.

## Gates before generation

1. Owner approval of the credits (no standing budget on main).
2. factcheck.md verdict is **PASS WITH FIXES** (fixes already applied to script.md). It says generation may start once the hooks are scored: **hookscore.py has not been run yet** (script.md Flag 1). If the A/B hook 2 wins, only the VO changes; the shot 1 visual still fits.
3. Safety from script.md and factcheck.md: no weapons, explosions, craters, people or impacts. The grain never hits anything. The glow is a stylised energy trail, never burning, melting or sparking. Shot 6's sky streak is an obvious artistic render, labelled as an illustration and never presented as footage (the real 1991 event was detected as air-shower fluorescence, not a visible streak).

## Consistency bible (paste into every still prompt)

- **GRAIN:** one single grain of golden quartz sand, about 1 mm, irregular rounded-angular shape, translucent honey-gold with faint frosted surface texture, tiny glinting facets, a slightly brighter inner glow where light passes through.
- **LIGHT:** soft warm key light from the upper left (about 3200K), crisp thin rim light from behind outlining the grain, low fill. Shallow depth of field, macro-lens look, creamy bokeh, subtle film grain.
- **TRAIL (shots 1, 3, 4 only):** a thin, smooth, stylised gold-orange light ribbon behind the grain, like a long-exposure light-painting line. Clean and soft-edged. Not fire, not flame, not sparks, not smoke.
- **STYLE:** photorealistic 3D product render, Angelo Motion style, one hero object, clean uncluttered frame, vertical 9:16 composition with the hero in the upper-middle third (captions sit in the lower-middle).
- **NEGATIVE (all stills):** no text, no letters, no numbers, no logos, no watermark, no people, no hands, no fire, no flames, no smoke, no explosions, no impact, no debris, no extra sand grains.

---

## Shots

### Shot 1 | 0:00-0:04 | 4 s | 9:16 | HOOK (script beat 1)
- **Covers VO:** "You flick one grain of sand. Then it races toward light speed."
- **Captions:** YOU FLICK / ONE GRAIN / LIGHT SPEED
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D extreme macro render of one single grain of golden quartz sand floating in mid-air against pure black. The grain is about 1 mm, irregular rounded-angular, translucent honey-gold with a faint frosted texture and tiny glinting facets, a soft inner glow where light passes through. Warm soft key light from the upper left, crisp thin rim light from behind outlining its edge. Macro-lens look, very shallow depth of field, creamy black bokeh with a few faint warm specks far out of focus, subtle film grain. Vertical 9:16 frame, grain in the upper-middle third. No text, no numbers, no hands, no other objects, no extra sand grains.
- **Motion (PixVerse V6, image2video, 540p, 4 s, no audio, 40 cr):**
  The sand grain hangs perfectly still while the camera makes a slow, gentle push-in for the first two seconds. Then the grain suddenly shoots straight away from the camera into the black distance and the camera snaps back, leaving a thin, smooth, glowing gold light trail like a long-exposure light-painting line that fades softly. No fire, no sparks, no smoke, no impact, no text.
- **Why PixVerse:** the only shot where motion is the point (a sudden launch plus a camera snap). Fallback if it looks soft: Vivix W1 5 s (25 cr), which saves 15.

### Shot 2 | 0:04-0:07 | 3 s | 9:16 (script beat 2)
- **Covers VO:** "About one milligram. How dangerous can it get?"
- **Captions:** ≈1 MG / HOW DANGEROUS? (the "≈1 mg" readout is a `title` overlay, not generated)
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D close-up render of one single grain of golden quartz sand resting at the centre of the round polished stainless-steel weighing pan of a sleek, minimal laboratory micro-balance. The grain is about 1 mm, translucent honey-gold, tiny glinting facets. The balance's small dark display panel is blank and softly glowing, with no digits. Soft warm key light from the upper left, thin rim light on the grain, dark charcoal studio background. Macro-lens look, shallow depth of field, the grain pin-sharp and the balance body softly blurred. Vertical 9:16, grain in the upper-middle third. No text, no numbers, no logos, no hands, no extra sand grains.
- **Motion (Vivix W1, image2video, 720p, 9:16, 5 s, 25 cr; trim to 3 s):**
  A slow, smooth push-in toward the sand grain on the weighing pan. The grain stays still; light glints softly on its facets. Everything else stays still. No text, no hands, no cuts.

### Shot 3 | 0:07-0:17 | 10 s | 9:16 | ESCALATION (script beats 3 and 4, one continuous shot)
- **Covers VO:** "About ten percent light speed? About four days of a home's electricity." / "About fifty percent? About four months. About ninety? About three years."
- **Captions:** ≈10% / ≈4 DAYS / 1 HOME, then ≈50% / ≈4 MONTHS, then ≈90% / ≈3 YEARS
- **Overlays (assemble.py `title`, timed to the VO):** the speed and energy tags are rendered as text, e.g. `10% c\N≈4 DAYS`, `50% c\N≈4 MONTHS`, `90% c\N≈3 YEARS`. The dial in the image has no numbers; the needle position is not relied on to show a value.
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render of one single grain of golden quartz sand flying through dark space, sharp in the upper-middle of the frame, with a thin smooth stylised gold-orange light trail stretching behind it like a long-exposure light-painting line. Far behind it, softly out of focus, floats a minimal glowing semicircular speed-dial gauge made of fine warm-gold light lines with plain unlabeled tick marks and a single slim needle, pointing low on the left. Deep indigo-black background with a few soft distant star specks. Warm rim light on the grain, shallow depth of field. Vertical 9:16. No text, no numbers, no letters on the dial, no fire, no sparks, no smoke, no other objects.
- **Motion (Vivix W1, image2video, 720p, 9:16, 10 s, 50 cr):**
  One continuous shot. The camera orbits slowly and smoothly around the flying sand grain. Behind it, the out-of-focus dial needle sweeps up in three steady steps from low on the left, to the top, to far right. With each step the gold light trail behind the grain grows longer and brighter, staying a smooth, clean light ribbon. The grain keeps its shape. No fire, no flames, no sparks, no smoke, no impact, no text, no cuts.
- **Note:** one 10 s clip keeps the orbit continuous instead of two joined 5 s clips (same price as 2 x 25).

### Shot 4 | 0:17-0:21 | 4 s | 9:16 | PAYOFF (script beat 5)
- **Covers VO:** "About ninety-nine? About fourteen American homes for a year."
- **Captions:** ≈99% / ≈14 HOMES / 1 YEAR (the "×1 ... ×14" counter is a `title` overlay, not generated)
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render of one single miniature model house, a simple modern suburban home about the size of a hand, standing on a dark matte studio table, its windows glowing warm gold from inside. Far behind it, completely out of focus, a thin horizontal gold light streak passes across the dark background, well clear of the house. Soft warm key light from the upper left, rim light on the roof edge, deep indigo-black background, shallow depth of field, creamy bokeh. Vertical 9:16, house in the upper-middle third. No text, no numbers, no people, no hands, no fire, no other objects.
- **Motion (Vivix W1, image2video, 720p, 9:16, 5 s, 25 cr; trim to 4 s):**
  A slow push-in toward the miniature house. Its windows brighten one by one to a warm gold glow. In the far blurred background a thin gold light streak slides smoothly past from left to right, never touching the house. No fire, no impact, no people, no text, no cuts.

### Shot 5 | 0:21-0:27 | 6 s | 9:16 | TWIST (script beat 6)
- **Covers VO:** "Why not one hundred percent? It can never get there. Anything with mass would need infinite energy."
- **Captions:** 100%? / NEVER / ∞ ENERGY (the "100%" and "∞" marks are `title` overlays)
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D macro render of the far-right end of a minimal glowing semicircular speed-dial gauge made of fine warm-gold light lines, unlabeled tick marks. A single slim gold needle rests just short of the final tick, which ends in a small glowing gold padlock. Deep indigo-black background, soft orange-gold glow, shallow depth of field with the needle tip and padlock pin-sharp. Vertical 9:16, needle tip in the upper-middle third. No text, no numbers, no letters, no hands, no other objects.
- **Motion (Vivix W1, image2video, 720p, 9:16, 6 s, 30 cr):**
  A slow push-in on the needle tip. The needle trembles and shivers just short of the padlocked final tick and never touches it. The padlock glows gently. No text, no cuts, no other movement.

### Shot 6 | 0:27-0:33 | 6 s | 9:16 | REAL CASE (script beat 7)
- **Covers VO:** "Nature does its own version. In nineteen ninety-one, a Utah detector caught one cosmic-ray particle. It carried about the energy of a slow curveball."
- **Captions:** 1991 / UTAH / 1 PARTICLE / ≈ A SLOW CURVEBALL
- **Overlay (assemble.py `title`):** `Fly's Eye detector · Utah · Oct 15, 1991\NIllustration` (wording from factcheck.md C9; the "Illustration" tag keeps the streak clearly artistic).
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D render of one single white leather baseball with red stitching floating in the foreground, sharp, lit by a soft warm key light. Behind it, softly out of focus, a clear desert night sky full of stars above a dark low desert horizon with no buildings. A single thin, clean, stylised bright gold-white line, clearly an artistic graphic stroke, slices diagonally down the sky high above the horizon and fades out before reaching the ground. Deep indigo sky with orange-gold accents, shallow depth of field. Vertical 9:16, baseball in the upper-middle third. No text, no logos, no people, no hands, no explosion, no impact, no flash on the ground.
- **Motion (Vivix W1, image2video, 720p, 9:16, 6 s, 30 cr):**
  A slow, smooth dolly-in toward the floating baseball, which turns very slightly. In the blurred sky behind it, the thin stylised light line draws itself diagonally down and fades out high above the horizon, touching nothing. Stars twinkle faintly. No explosion, no flash, no impact, no text, no cuts.

### Shot 7 | 0:33-0:36 | 3 s | 9:16 | END CARD + LOOP (script beat 8)
- **Covers VO:** "What should we speed up next? Comment."
- **Captions:** SPEED UP NEXT? / COMMENT / @XplaneTV
- **Still (Seedream 5.5, text2image, 1K, 9:16, 9 cr):**
  Photorealistic 3D macro render of one single grain of golden quartz sand resting on top of a small matte black cylindrical pedestal under a soft overhead spotlight. The grain is about 1 mm, translucent honey-gold, tiny glinting facets, warm rim light. Background: deep indigo starry space with soft orange-gold bokeh accents. Shallow depth of field. Vertical 9:16, grain in the upper-middle third, framed close so the last frame matches the shot 1 macro grain for a loop. No text, no logos, no hands, no extra sand grains.
- **Motion (Vivix W1, image2video, 720p, 9:16, 5 s, 25 cr; trim to 3 s):**
  A slow, steady push-in until the sand grain nearly fills the upper-middle of the frame against the dark, matching an extreme macro close-up. The grain stays still, light glinting on its facets. No text, no cuts.

---

## Cost table

| Shot | Beat(s) | Script time | Still (Seedream 5.5 1K) | Clip, tier 2 | Tier 2 shot total | Clip, tier 1 (Veo 3.1 Lite 1080p) |
|---|---|---|---|---|---|---|
| 1 | 1 | 0:00-0:04, 4 s | 9 | PixVerse V6 540p 4 s: 40 | 49 | 4 s: 120 |
| 2 | 2 | 0:04-0:07, 3 s | 9 | Vivix W1 720p 5 s: 25 | 34 | 4 s: 120 |
| 3 | 3-4 | 0:07-0:17, 10 s | 9 | Vivix W1 720p 10 s: 50 | 59 | 8 s, slowed to 10 s: 240 |
| 4 | 5 | 0:17-0:21, 4 s | 9 | Vivix W1 720p 5 s: 25 | 34 | 4 s: 120 |
| 5 | 6 | 0:21-0:27, 6 s | 9 | Vivix W1 720p 6 s: 30 | 39 | 6 s: 180 |
| 6 | 7 | 0:27-0:33, 6 s | 9 | Vivix W1 720p 6 s: 30 | 39 | 6 s: 180 |
| 7 | 8 | 0:33-0:36, 3 s | 9 | Vivix W1 720p 5 s: 25 | 34 | 4 s: 120 |
| **Total** | | **36 s** | **63** | **225** | **288** | **1,080 clips, 1,143 with stills** |

- Tier 2 fits the balance (324) with 36 to spare. If PixVerse is swapped for Vivix on shot 1, tier 2 drops to 273.
- Tier 1 fits the 1,200 cap (57 to spare, so about no retakes) but needs 819 more credits than the balance. With the caller's flat "120 per 4 s clip" count (one 4 s clip per beat-shot, shot 3 as two 4 s clips), it would be 8 x 120 = 960 + 63 = 1,023, but shots 5 and 6 would then be slowed from 4 s to 6 s.

## Results

| Shot | Still link | Clip link |
|---|---|---|
| 1-7 | not generated | not generated |
