# Shot plan: Can Your Car Survive a Tornado? (Short, 9:16)

**Status (2026-12-17): PLAN ONLY. Nothing has been generated and no credits have been spent.** Generation is not approved. The standing budget section is not on main yet, so every credit below needs the owner's explicit approval first.

## Credits (quoted 2026-12-17 with openart_model_cost, OpenArt Starter plan)

Balance: **324 credits**. Cap for this Short: **1,200 credits**.

| Tier | What it is | Stills | Clips | **Total** | Within 1,200 cap? | **Covered by the 324 balance?** |
|---|---|---|---|---|---|---|
| 1. Premium | 12 Seedream 5.5 stills + 8 Veo 3.1 Lite 720p i2v clips (7 x 4 s, 1 x 6 s) | 136 | 680 | **816** | Yes | **No** (short by 492) |
| 1-alt | Same, with Nano Banana 2 stills (the route used for the Penny Short) | 240 | 680 | 920 | Yes | No (short by 596) |
| 2. Budget | 12 Seedream 5.5 stills + 5 Vivix W1 720p 5 s clips + 3 PixVerse V6 540p clips for the motion-heavy shots (3, 5, 8) | 136 | 265 | **401** | Yes | **No** (short by 77) |
| 2-alt | Same, all 8 clips on Vivix W1 | 136 | 200 | 336 | Yes | No (short by 12) |
| 3. Animated stills | 15 Seedream 5.5 stills (one per EF rung), Ken Burns in tools/assemble.py, no clips | 175 | 0 | **175** | Yes | **Yes**, leaves 149 |
| **3 + hook clip (recommended)** | Tier 3 + one Vivix W1 720p 5 s clip for shot 1 | 175 | 25 | **200** | Yes | **Yes**, leaves 124 for retakes |
| 3 + Veo hook | Tier 3 + one Veo 3.1 Lite 4 s clip for shot 1 | 175 | 80 | 255 | Yes | Yes, leaves 69 |

**Recommendation: Tier 3 + Vivix hook clip, 200 credits.** It is the only tier the 324 balance covers with room for retakes. About 124 credits are left over: enough for about 7 still re-rolls plus one Vivix hook retry (7 x 13 + 25 = 116). If the Vivix hook looks soft, redo shot 1 on Veo 3.1 Lite 4 s (80). Worst case is 280 total, still inside the balance. The stills are the same in every tier. Tier 3 now does not waste anything if the owner tops up later and wants Tier 1 or 2 clips: only the clip column would be added.

Note: this goes against the channel's default production route (full AI video, see channel.md). Tier 3 is the "cheaper version" route, so the owner must approve that switch. Tier 1 needs a top-up of at least 492 credits.

### Unit prices quoted (exact configs; other settings cost differently, and the final price is set when a job is submitted)

| Model / mode | Config priced | Credits |
|---|---|---|
| Seedream 5.5 text2image | 1K, 9:16, 1 image | 9 |
| Seedream 5.5 image2image | 1K, 9:16, 1 image, 1 reference (shot 1 still) | 13 |
| Seedream 5.5 text2image | 2K, 9:16 (not used) | 24 |
| Nano Banana 2 text2image / image2image | 1K, 9:16 | 20 / 20 |
| Veo 3.1 image2video | mode lite, 720p, 9:16, generateAudio false, 4 s | 80 |
| Veo 3.1 image2video | mode lite, 720p, 9:16, generateAudio false, 6 s | 120 |
| Vivix W1 image2video | 720p, 9:16, 5 s (minimum length) / 6 s | 25 / 30 |
| PixVerse V6 image2video | 540p, generateAudio false, 4 s / 5 s | 40 / 50 |
| PixVerse V6 image2video | 720p, 5 s (for comparison) | 70 |

### How the totals add up

- **Base stills (all tiers), 12 stills = 136.** text2image (9 each): shots 1, 6, 8, 9, 12 = 45. image2image with the shot 1 still as Image 1, so the same car carries through (13 each): shots 2, 3, 4, 5, 7, 10, 11 = 91. Shot 13 reuses the shot 1 still (0).
- **Tier 3 extra stills, 3 x 13 = 39.** In tiers 1-2, shots 2 and 3 are clips. In Tier 3 each EF rung gets its own still so a cut lands on every rung: 2b mirror, 2c tire, 3b windshield. Tier 3 stills = 175.
- **Tier 1 clips:** Veo shots 1, 2, 3, 5, 6, 10, 11 at 4 s (7 x 80 = 560), shot 8 at 6 s (120) = 680. Veo only renders 4/6/8 s. assemble.py trims a long clip and slows a short one. 4.5 s scenes on a 4 s clip slow down by 1.12x, which is fine.
- **Tier 2 clips:** Vivix 5 s for shots 1, 2, 6, 10, 11 (5 x 25 = 125). PixVerse 540p for the motion-heavy shots: 3 (thick debris, 4 s, 40), 5 (the lift, 5 s, 50), 8 (debris blasting under the overpass, 5 s, 50) = 140. Total 265.
- Vivix W1 always renders a soundtrack. tools/assemble.py drops clip audio (`-an`), so none of it reaches the video. Narration is added there.

## Format and delivery

- Format: **shot-plan (b-roll / story)**. There is no presenter. Narration (Kokoro VO) and word-pop captions are added in tools/assemble.py.
- Aspect ratio: **9:16 native** for every still and clip, so no video-resize pass is needed. PixVerse V6 has no aspect field: it follows the 9:16 start frame.
- Stills: Seedream 5.5, 1K, 9:16, `background: "opaque"`. Clips: `generateAudio: false` where the model has the field.
- **Gate before spending the rest:** generate still 1 first (9 credits) and check that it really looks photoreal. Seedream's model notes say it leans toward illustration/anime. If it fails, switch all stills to Nano Banana 2 Lite (15 each, listed price; Tier 3 = 225 + 25 hook = 250, still inside 324) or Nano Banana 2 (20 each).
- Save location (once approved): OpenArt project "Personal Project" (PT28NFF51Yd5OvTjQwkb), new folder **"Xplane - Car vs Tornado Short"**. **Not created yet.** Create it only after approval, and pass projectId + folderId on every generate call.
- Order of work: still 1 (gate) -> image2image stills with still 1 as Image 1 -> text2image stills -> review all stills -> hook clip (and other clips in tiers 1-2). At most 2 video jobs run at once on this plan.
- **3D illustration label:** shot 1 carries the assemble.py `title` "3D ILLUSTRATION" for its whole scene. Shots 5, 8 and 12 include it in their source-tag title. The video description must also say "3D illustration, not real footage" (for the metadata step).
- Source tags (assemble.py `title`, top third): shot 5 "NOAA NSSL", shot 6 "Mobile Doppler radar, Oklahoma, May 3, 1999", shot 8 "NOAA Storm Prediction Center", shot 12 "NWS Paducah: EF4, 165.7-mile path". Never "318 mph" or "record".
- Timings are estimates at the script's 185-200 wpm plus assemble.py's 0.35 s pad per scene, about 42-45 s in total. assemble.py sets the real length from the TTS. If it runs over 45 s, cut line 14 (shot 10) first, as script.md says. That also drops one clip in tiers 1-2 (-80 Veo / -25 Vivix) and one still (-13).

## Hard rules for every shot

1. **The car never moves during the EF lines (shots 2-4, lines 2-7).** No sliding, rocking, rolling, tilting or lifting, and no damage. Only the antenna, the mirror glass reflection, rain, leaves and grit move. Do not put damage text on these shots. Review every clip frame by frame. If the car shifts at all, reject the clip and use the still with assemble.py `motion: "shake"` or `"zoom_in"` instead (free). The first lift is shot 5 (line 8).
2. **No people anywhere**: no driver, no passengers, no hands, no silhouettes, no figures in doorways or windows. The Penny Short showed that Veo adds hands even when the prompt says "no hands", so check every clip and trim. The seatbelt shot (11) shows a belt *already latched*, with nothing buckling it, so no hand is needed.
3. No injuries, no wreckage, no destroyed buildings, no crash. The lifted car never lands on screen.
4. No readable text, letters, numbers, logos, badges or license plate characters in any image. All text comes from captions and titles in assemble.py.
5. Everything is an AI 3D render, labelled "3D illustration" (see above). The maps (shots 10, 12) are illustrations, not geographic data.

## Consistency bible (paste into every still prompt)

- **CAR:** one ordinary mid-size four-door family sedan, metallic silver paint, generic rounded modern design with no badges, no logos and no brand, blank plate area with no characters, clean tinted glass, empty interior, nobody inside.
- **LIGHT:** soft warm key light from upper left, cool blue-white rim light from behind on the right outlining the car's roof and edges, low fill, faint haze. Storm scenes add cold blue-grey ambient light.
- **STYLE:** photorealistic 3D product render, Angelo Motion style, one hero object, dark charcoal seamless studio floor fading to black, shallow depth of field, 85 mm lens look, subtle film grain. Vertical 9:16 with the hero in the upper-middle two thirds, leaving the lower-middle clear for captions.
- **NEGATIVE (all stills):** no people, no person, no driver, no hands, no text, no letters, no numbers, no logos, no watermark, no damage, no wreckage.

---

## Shots

Columns per shot: VO lines covered, estimated scene length, still prompt, motion prompt, model per tier, credits.

### Shot 1 | 0:00-0:03 | 3.0 s | HOOK
- **Covers:** line 1, "Your car versus a tornado. Who wins?"
- **Title:** "3D ILLUSTRATION"
- **Still 1 (Seedream 5.5 text2image, 9 cr), the car reference for all later shots:**
  Photorealistic 3D render of one ordinary mid-size four-door family sedan, metallic silver, generic design with no badges or logos and a blank plate area, three-quarter front view, parked alone on a dark charcoal seamless studio floor. Soft warm key light from the upper left, cool rim light outlining the roof. Far behind it, out of focus, a dark grey funnel cloud is starting to form and drop from a low storm ceiling, faint blue-grey haze. Empty car, nobody inside. 85 mm lens look, shallow depth of field, subtle film grain. Vertical 9:16, car in the upper-middle of the frame. No people, no text, no logos, no damage.
- **Motion:** Slow, steady camera push-in toward the parked silver sedan. The car stays perfectly still. Behind it, the out-of-focus funnel cloud slowly lowers and tightens, haze drifting. Lighting steady. No people, no text, no cuts.
- **Model / credits:** T1 Veo 3.1 Lite 4 s (80) | T2 Vivix W1 5 s (25) | **T3 Vivix W1 5 s hook clip (25)**, fallback Veo 4 s (80).

### Shot 2 | 0:03-0:07.5 | 4.5 s | EF0-EF2 (car stays still)
- **Covers:** lines 2-4, "EF-zero. Sixty-five to eighty-five mile-per-hour gusts. / EF-one. Up to one hundred ten. / EF-two. Up to one hundred thirty-five."
- **Still 2 (Seedream 5.5 image2image, ref = still 1, 13 cr):**
  Same silver sedan as Image 1, close-up of its side from door height, the thin roof antenna sharp in the foreground. Wet leaves and fine rain streak horizontally past the car, motion-blurred. The car is parked, level and undamaged, on the dark studio floor. Storm-blue ambient light, warm key from the upper left, shallow depth of field. Empty car. Vertical 9:16. No people, no text, no logos, no damage.
- **Motion:** The car stays completely still and level: it does not move, rock, slide or lift. Only the roof antenna trembles, and leaves and rain streak past faster and faster. Very slow lateral camera drift. No people, no text.
- **Model / credits:** T1 Veo 4 s (80) | T2 Vivix 5 s (25) | T3 still, `motion: "shake"` (0 extra).
- **Tier 3 only, extra rung stills (image2image, ref = still 1, 13 cr each):**
  - **2b (line 3, ~1.3 s, `zoom_in`):** Macro of the same sedan's side mirror, rain beading and streaking sideways across its glass and housing, the mirror reflection smeared by the wind, very shallow focus, dark storm background. No people, no text, no damage.
  - **2c (line 4, ~1.4 s, `pan_left`):** Low angle at floor level on the sedan's front tire, grit and small twigs skidding across the dark floor past the tire, motion-blurred. The tire is planted firmly. No people, no text, no damage.
  - In Tier 3, still 2 covers line 2 only (~1.8 s).

### Shot 3 | 0:07.5-0:10.5 | 3.0 s | EF3-EF4 (car stays still)
- **Covers:** lines 5-6, "EF-three. Up to one hundred sixty-five. / EF-four. Up to two hundred."
- **Still 3 (Seedream 5.5 image2image, ref = still 1, 13 cr):**
  Same silver sedan as Image 1, wide shot of the whole car parked on the dark studio floor, thick swirling rain and small leaf and twig debris filling the air around it, a huge dark funnel cloud filling the background. The car is level, intact and undamaged. Cold blue-grey storm light with the warm key still catching the bodywork. Empty car. Vertical 9:16. No people, no text, no logos, no wreckage.
- **Motion:** The car stays completely still and level and does not move at all. Debris and rain swirl faster around it, and the funnel churns in the background. Slight handheld camera shake. No people, no text.
- **Model / credits:** T1 Veo 4 s (80) | T2 **PixVerse V6 540p 4 s (40)**, motion-heavy | T3 still, `motion: "shake"` (0 extra).
- **Tier 3 only, extra rung still 3b (line 5, ~1.5 s, `zoom_in`, image2image, 13 cr):** Close-up of the same sedan's windshield from outside, rain sheeting sideways across the glass, the reflection on the glass warped and streaked, dark funnel blurred beyond. Intact glass. No people visible inside, empty seats, no text. In Tier 3, still 3 covers line 6 (~1.5 s).

### Shot 4 | 0:10.5-0:13 | 2.5 s | EF5 pattern break (still in every tier)
- **Covers:** line 7, "EF-five. Over two hundred miles per hour." The hard cut to a near-black frame is the pattern break. assemble.py starts the voice at the start of each scene, so the script's half-second of silence would need a manual pause in a later edit pass. Otherwise the cut alone carries the beat.
- **Still 4 (Seedream 5.5 image2image, ref = still 1, 13 cr):**
  The same silver sedan, front view, almost lost in near-total darkness. Only its two headlights glow, with soft light beams cutting through dense rain and haze. The rest of the frame is nearly black. Level, intact, parked. Vertical 9:16. No people, no text, no damage.
- **Motion (all tiers, assemble.py):** `motion: "still"` (a hard stop after the shaking shots), or a very slow `zoom_in`.
- **Credits:** 13 (still only).

### Shot 5 | 0:13-0:17.5 | 4.5 s | The answer: the lift
- **Covers:** line 8, "A tornado can easily lift a vehicle and toss it through the air."
- **Title:** "NOAA NSSL | 3D illustration"
- **Still 5 (Seedream 5.5 image2image, ref = still 1, 13 cr):**
  The same silver sedan, three-quarter view, back in clean soft studio light on the dark seamless floor, a faint grey haze and a distant funnel shadow behind it. The car is intact and level. Empty. Vertical 9:16, car in the lower-middle with empty dark space above it. No people, no text, no damage.
- **Motion:** Slow orbit around the still car. Then the empty car lifts gently off the floor and rises upward in slow motion, turning slowly, intact, no crash and no landing. Rain and leaves drift upward with it. No people, no text.
- **Model / credits:** T1 Veo 4 s (80) | T2 **PixVerse V6 540p 5 s (50)**, motion-heavy | T3 still, `zoom_out` (0 extra). For Tier 3, change the still so the car already hovers a little above the floor, tilted slightly, with the shadow left below it.

### Shot 6 | 0:17.5-0:20.5 | 3.0 s | Radar
- **Covers:** line 9, "Radar once clocked one near three hundred miles per hour."
- **Title:** "Mobile Doppler radar, Oklahoma, May 3, 1999"
- **Still 6 (Seedream 5.5 text2image, 9 cr):**
  Photorealistic 3D render of a weathered white dish-shaped weather radar antenna mounted on the bed of a generic plain pickup truck with no badges or logos, on a dark charcoal seamless floor. Soft warm key light from the upper left, cool rim light, light rain haze, a faint green radar-sweep glow reflected on the dish. Shallow depth of field, 85 mm look. Vertical 9:16. No people, no text, no numbers, no logos, no screens with readings.
- **Motion:** The radar dish slowly rotates. A soft green sweep of light passes across the haze. Slow camera push-in. The truck stays still. No people, no text, no numbers.
- **Model / credits:** T1 Veo 4 s (80) | T2 Vivix 5 s (25) | T3 still, `pan_right` (0 extra).

### Shot 7 | 0:20.5-0:22.5 | 2.0 s | Airborne (still in every tier)
- **Covers:** line 10, "Winds like that can make cars airborne."
- **Still 7 (Seedream 5.5 image2image, ref = still 1, 13 cr):**
  The same silver sedan, small and high in the frame, floating intact in a dark stormy sky, turned slightly, surrounded by slow-moving leaves, rain and small twig debris, dark funnel walls around it. No ground visible. Vertical 9:16. No people, no text, no wreckage, no damage.
- **Motion:** assemble.py `zoom_out`.
- **Credits:** 13.

### Shot 8 | 0:22.5-0:27.5 | 5.0 s | Overpass myth
- **Covers:** lines 11-12, "Your car loses. Hide under an overpass? / No. Forecasters say overpasses have proved deadly."
- **Title:** "NOAA Storm Prediction Center | 3D illustration". The red "X" stamp from the script is an edit overlay. assemble.py has no overlay option, so leave it out or add it in a later edit pass (it must not be generated into the image).
- **Still 8 (Seedream 5.5 text2image, 9 cr):**
  Photorealistic 3D render of one empty concrete highway overpass, rain-soaked, seen from the road beneath, dramatic cool underlight on the wet concrete, the dark gap under the bridge in the centre of the frame, rain falling, dark storm sky beyond. No vehicles, no people, no signs, no text, no damage. Shallow depth of field. Vertical 9:16.
- **Motion:** Slow push toward the gap under the overpass. Halfway through, rain and leaf debris start blasting much faster through the gap toward the camera. The structure stays intact. No people, no vehicles, no text.
- **Model / credits:** T1 **Veo 6 s (120)** | T2 **PixVerse V6 540p 5 s (50)**, motion-heavy | T3 still, `zoom_in` (0 extra).

### Shot 9 | 0:27.5-0:29.5 | 2.0 s | Sturdy building (still in every tier)
- **Covers:** line 13, "Best move: get inside a sturdy building."
- **Still 9 (Seedream 5.5 text2image, 9 cr):**
  Photorealistic 3D render of one solid red-brick building with a thick, sturdy look, its front door open and warm golden light glowing in the empty doorway, calm rain falling outside, dark blue evening, wet ground reflecting the warm light. Shallow depth of field. Vertical 9:16. No people, no figures in the doorway or windows, no signs, no text.
- **Motion:** assemble.py `zoom_in`.
- **Credits:** 9.

### Shot 10 | 0:29.5-0:33 | 3.5 s | Drive at right angles (cut first if over 45 s)
- **Covers:** line 14, "Far away? Drive at right angles, out of its path."
- **Still 10 (Seedream 5.5 image2image, ref = still 1, 13 cr):**
  Top-down 3D miniature diorama: a small model of the same silver sedan on a straight grey road on a dark matte landscape, at a crossroads. A glowing red translucent band shows a storm's path crossing the scene diagonally ahead of the car, and a small grey funnel cloud model sits far away at one end of the band. The side road leads away at 90 degrees. Soft studio light, tilt-shift depth of field. Vertical 9:16. No people, no text, no arrows with letters, no labels.
- **Motion:** The small model car drives forward along the road, turns 90 degrees onto the side road at the crossroads and drives away from the red path band. The funnel model drifts slowly along the band, far away. Smooth top-down camera. No people, no text.
- **Model / credits:** T1 Veo 4 s (80) | T2 Vivix 5 s (25) | T3 still, `pan_right` (0 extra). In Tier 3 the turn can't be animated, so show the car already on the side road, past the corner.

### Shot 11 | 0:33-0:36 | 3.0 s | Trapped: belted, low
- **Covers:** line 15, "Trapped? Stay belted. Crouch low, below the windows."
- **Still 11 (Seedream 5.5 image2image, ref = still 1, 13 cr):**
  Inside the same silver sedan, empty, macro of a seatbelt already latched into its buckle across an empty grey fabric seat, soft cabin light, rain streaking across the side window above, dark storm outside. Shallow depth of field. Vertical 9:16. No people, no hands, no body, no text on the buckle.
- **Motion:** The camera slowly lowers from the latched buckle to below the window line, so the rain-streaked window slides up and out of frame. The belt and seat stay still. No people, no hands, nothing buckling, no text.
- **Model / credits:** T1 Veo 4 s (80) | T2 Vivix 5 s (25) | T3 still, `pan_left` or `zoom_in` (0 extra).

### Shot 12 | 0:36-0:41 | 5.0 s | Real case, Dec 2021 (still in every tier)
- **Covers:** line 16, "December twenty twenty-one. One tornado ran over one hundred sixty-five miles, Tennessee into Kentucky."
- **Title:** "NWS Paducah: EF4, 165.7-mile path | 3D illustration". The facts come from the captions and title, never from the image.
- **Still 12 (Seedream 5.5 text2image, 9 cr):**
  Photorealistic 3D render of a dark matte relief landscape model seen from high above at an angle, gentle hills and river valleys, no borders, no cities, no labels. One long thin glowing orange line runs across it from the lower left to the upper right, softly lit, fading into haze at both ends. Dark studio surroundings. Vertical 9:16. No text, no letters, no numbers, no map labels, no compass.
- **Motion:** assemble.py `pan_right` along the glowing line.
- **Credits:** 9.
- Accuracy note: an AI image cannot show the real path. This is a mood illustration only. If the owner wants a true map, the NWS Paducah survey map is a US government work (normally public domain), but check its credit line first and confirm the right to use it before using it.
- Script deviation: the script's calendar page ("DECEMBER") is dropped to save a still. The "DEC 2021" caption carries the date.

### Shot 13 | 0:41-0:44.5 | 3.5 s | CTA, loops back to shot 1
- **Covers:** line 17, "Stuck in your car. What would you do first? Comment."
- **Visual:** reuse **still 1** with assemble.py `zoom_out` (the slow pull-back from the script). The last frame lands back on the wide hook framing, so the Short loops into shot 1.
- **Credits:** 0.

---

## Results

None yet: generation is not approved. Record each OpenArt result link here (still and clip per shot) once generation runs.
