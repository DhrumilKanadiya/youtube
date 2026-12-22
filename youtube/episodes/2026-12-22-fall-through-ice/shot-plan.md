# Shot plan: What If You Fell Through The Ice? (Short, 9:16, 39 s, 8 shots)

**Status 2026-12-22: PLAN ONLY. Generation is NOT approved. 0 credits spent, no OpenArt folder created.**
Fact-check: PASS WITH FIXES, both already in script.md. VO below is copied from that fixed script; do not reword it.

## Credits (openart_model_cost, 2026-12-22, balance 324, Starter)

| Tier | Contents | Total | Left of 324 |
|---|---|---|---|
| **Budget AI video (TARGET)** | 8 stills x 9 = 72, 8 Vivix W1 clips x 25 = 200, 1 cover x 9 | **281** | **43** |
| Veo 3.1 Lite | 72 + 9 stills and cover, 2 clips of 4 s (160), 6 clips of 6 s (720) | **961** | short by 637 |
| Veo Lite, all 4 s, slowed to fit | 81 + 8 x 80 | 721 | short by 397 |
| Animated stills | 81, motion free in assemble.py | **81** | 243 |

One job each, 9:16:
- Seedream 5.5 (`byte-plus-seedream-5-5`), 1K: text2image **9**, image2image with 1 reference **13**. 2K text2image is 24.
- Vivix W1 (`vivix-w1`) image2video, 720p: 5 s **25**, 6 s 30.
- Veo 3.1 Lite (`veo3-1`, mode lite) image2video, 720p, no audio: 4 s **80**, 6 s **120**.

**Reserve of 43, all it can buy:** 1 clip redo + 2 text2image stills (43), or 1 clip + 1 image2image still (38), or 3 image2image stills (39). **It never covers 2 clip redos.** Re-quote before submitting; stop at the approved amount.

## Settings and order (only after approval)
1. Project "Personal Project" (PT28NFF51Yd5OvTjQwkb). Create folder **"Xplane - Fall through ice"**; pass projectId and folderId on every call.
2. Stills: text2image, 1K, 9:16, imageCount 1, `autoEnhancePrompt: false`. Make shot 1 first and check it, then 2-8. Review ALL stills before paying for any clip.
3. Clips: image2video, approved still as `startFrame`, 720p, 5 s, **`aspectRatio: "9:16"` (default is 16:9)**, `enhancePrompt: false`, `videoCount: 1`. Run shot 5 first (highest risk), then 1, 7, 2, 4, 6, 8, 3. Two jobs at a time was the plan limit last episode.
4. Cover: use Prompt A in thumbnail.md. If shot 1's still has clean dark space above the boot, reuse it for 0 credits (total 272, reserve 52).
5. Native 9:16, so no video-resize pass.

## If a clip fails: Ken Burns
- **Shot 3 (whistle) is the designated Ken Burns shot.** It is a static object, so it loses least. It runs last and is dropped first if credits run short.
- One paid clip redo at most. Priority: 1 (hook), then 7 (twist), then 5. Every other failed clip uses its still with the fallback motion below. If only part of a clip is bad, trim it first (free).
- assemble.py does not switch by itself: **delete the scene's `"clip"` key** and keep `"image"` and `"motion"`. A missing clip file stops the render.

## What tools/assemble.py does (checked in the code)
- Drops clip audio (`-an`), so Vivix's soundtrack never reaches the Short.
- Scene length = max(`duration`, voice + 0.35 s). A shorter clip is slowed to fill; a longer one is cut at the end. Shot 7 is 6 s, so its 5 s clip slows 1.2x.
- It has no start-trim. Cut a bad opening with ffmpeg first, as done for penny c04 and c06.
- Crops and scales to 1080x1920, so 720p clips are upscaled 1.5x. `caption_style: "word-pop"`.
- Do not add `title` text with times or countdowns.

## Consistency bible (already written into the prompts)
- **ICE:** dark, clear, glassy lake ice with fine white bubbles and hairline fractures. **HOLE:** jagged, about one metre wide, thick pale-blue broken edges, near-black water.
- **BOOT:** one brown leather lace-up winter boot, cream fleece lining, dark rubber sole, plain, open vacant top. **GLOVE:** one plain black knit glove, limp and flat. **SLEEVE:** one plain navy woven jacket sleeve, collapsed flat.
- **LIGHT:** cold blue dawn, soft key from upper left. Orange-gold rim only in shots 6 and 8. **SHORE:** low, dark, out-of-focus pines.
- **FRAME:** vertical, hero in the upper-middle; keep the band about 65-80% down the frame plain for captions.
- **STYLE:** photorealistic 3D render, one hero object, shallow depth of field, fine film grain.

## Shots

### 1 | 0:00-0:04 | 4 s | Hook
**VO:** "The ice just broke under you. What do you do first?"
**Still:** Photorealistic 3D render, vertical 9:16, low macro angle. One single empty brown leather lace-up winter boot with cream fleece lining and dark rubber sole stands on dark, clear, glassy lake ice with fine white bubbles. The whole boot is in frame and its open top shows only the hollow lining. One short jagged white crack begins at the sole and points toward the camera. Cold blue dawn light from the upper left, plain dark indigo background, shallow depth of field, fine film grain. Boot in the upper-middle of the frame, plain dark ice below. Exactly one boot. No people, no leg, no text, no logos.
**Motion:** Locked camera. In the first second the white crack shoots quickly through the ice from the sole toward the camera, throwing a few tiny ice chips, then stops. The boot stays upright, empty and completely still. Nothing enters the frame. One continuous shot.
**Fallback:** `shake`

### 2 | 0:04-0:09 | 5 s | First danger
**VO:** "The cold may make you gasp uncontrollably. Keep your mouth above water."
**Still:** Photorealistic 3D render, vertical 9:16, high three-quarter view. One jagged hole about one metre wide in a frozen lake, with thick pale-blue broken edges and near-black rippling water. A soft puff of white mist hangs just above the surface. The water is completely empty and reflects only pale sky. Smooth untouched ice around it. Cold blue dawn light from the upper left, shallow depth of field, fine film grain. Hole in the upper-middle of the frame. No people, no objects in the water, no clothing, no text.
**Motion:** Slow, steady push-in toward the hole. The dark water ripples gently and the white mist drifts sideways and thins out. The water stays empty and nothing surfaces or enters the frame. The ice edges keep their shape. One continuous shot.
**Fallback:** `zoom_in`

### 3 | 0:09-0:14 | 5 s | First action (designated Ken Burns shot)
**VO:** "It may take minutes to ease. Breathe, then shout for help."
**Still:** Photorealistic 3D macro render, vertical 9:16. One plain glossy orange plastic rescue whistle on a thin black cord rests on frosted lake ice, in sharp focus. Its surface is smooth and unmarked. Tiny frost crystals around it, a faint wisp of white mist behind, dark blue blurred background. Cold blue dawn light from the upper left, very shallow depth of field, fine film grain. Whistle in the upper-middle of the frame. No people, no text, no engraving, no logos.
**Motion:** Slow, smooth, small orbit to the right around the still whistle. A faint wisp of mist passes behind it. The whistle and cord do not move and the surface stays unmarked. Nothing enters the frame. One continuous shot.
**Fallback:** `pan_right`

### 4 | 0:14-0:19 | 5 s | Turn back
**VO:** "Your hands may weaken within minutes. Turn back the way you came."
**Still:** Photorealistic 3D render, vertical 9:16, low view across a frozen lake. In the near foreground, the edge of one jagged hole with thick pale-blue broken ice and near-black empty water. A single line of boot prints in thin snow connects the hole to a distant shore of dark, out-of-focus pines, the toes of the prints pointing toward the hole. Undisturbed snow everywhere else. Cold blue dawn light from the upper left, shallow depth of field, fine film grain. No people, no animals, no objects, no text.
**Motion:** The camera glides slowly and smoothly forward, low over the line of boot prints, away from the hole toward the pine shore. A little loose snow drifts over the surface. The prints do not change and no new prints appear. The lake stays deserted. One continuous shot.
**Fallback:** `zoom_in`

### 5 | 0:19-0:24 | 5 s | The way out (highest risk)
**VO:** "That ice is probably strongest. Arms on top, kick flat, and pull."
**Still:** Photorealistic 3D macro render, vertical 9:16. One discarded plain black knit winter glove lies palm-down on thick solid pale ice, limp and collapsed flat like dropped laundry. Its fingers are deflated and creased, and the wide open cuff faces the camera, showing a dark hollow interior. White frost on the knit, water beads glistening on the ice. Behind it, out of focus, the edge of a hole with near-black water. Cold blue dawn light from the upper left, shallow depth of field, fine film grain. Glove in the upper-middle of the frame. Exactly one empty glove. No people, no arm, no wrist, no text.
**Motion:** The limp flat glove slides a few centimetres across the slick ice in one piece, slowly, away from the dark water, then rests. The fingers stay flat and deflated and never bend, and the cuff stays open and hollow. The camera follows with a very slow glide. Water beads glint. Nothing enters the frame. One continuous shot.
**Fallback:** `pan_left`. If the glove still inflates or flexes in the clip, use this rather than paying again.

### 6 | 0:24-0:28 | 4 s | Pattern break
**VO:** "Once out, don't stand. Roll away, get warm, get medical help."
**Still:** Photorealistic 3D render, vertical 9:16, very low angle. One wide, smooth, shallow flattened track pressed through fresh thin snow on lake ice runs from the edge of a dark hole in the soft-focus foreground toward a distant pine shore. The track has soft, uneven edges and a plain surface. Warm orange-gold sunrise glows behind the pines and rims the snow crystals, with cold blue shadows. Shallow depth of field, fine film grain. No footprints, no tyre or sled marks, no people, no vehicles, no text.
**Motion:** The camera drifts slowly forward, low along the flattened track toward the warm sunrise. Tiny snow crystals sparkle and lift in a light breeze. The track stays unchanged and the lake deserted. One continuous shot.
**Fallback:** `zoom_out`

### 7 | 0:28-0:34 | 6 s (5 s clip slowed 1.2x) | Twist
**VO:** "Can't get out? Pull up high, keep still. Frozen sleeves may help hold you up."
**Still:** Photorealistic 3D extreme macro render, vertical 9:16. One plain navy woven winter jacket sleeve lies collapsed completely flat on dark lake ice, like an empty garment laid on a table. The fabric is wet and creased, and the open cuff faces the camera, flat and hollow, with only dark lining inside. A few delicate white frost crystals begin at the fabric's edge where it meets the ice. Cold blue light from the upper left, very shallow depth of field, fine film grain. Cuff and frost in the upper-middle of the frame. No people, no arm, no glove, no text, no logos.
**Motion:** Locked camera. Time-lapse feel: white frost crystals grow steadily outward from the ice across the wet navy fabric, bonding it to the surface. The sleeve stays flat, hollow and motionless. Nothing enters the frame. One continuous shot.
**Fallback:** `zoom_in`

### 8 | 0:34-0:39 | 5 s | Safety line, CTA, loop
**VO:** "No ice is fully safe. Would you have remembered this? Comment."
**Still:** Photorealistic 3D render, vertical 9:16, low macro angle. One single empty brown leather lace-up winter boot with cream fleece lining and dark rubber sole stands on a snowy lake shore, its toe just short of dark, clear, glassy, unbroken ice. The whole boot is in frame and its open top shows only the hollow lining. Deep indigo sky, warm orange-gold rim light along the boot's edge, cold blue fill. Shallow depth of field, fine film grain. Boot in the upper-middle of the frame. Exactly one boot. No people, no leg, no text, no logos.
**Motion:** Slow, smooth push-in toward the boot, ending on a low close framing with the boot in the upper-middle. The boot stays still and empty, the ice stays unbroken, and a few snowflakes drift past. Nothing else enters the frame. One continuous shot.
**Fallback:** `zoom_in`
**If the boot does not match shot 1:** redo as image2image with still 1 as reference (13, from the reserve). Start the prompt "Use the exact same boot as Image 1."

## Review checklist
**Stills, before paying for clips**
- [ ] Boot, glove and sleeve look empty at phone size: hollow top or cuff, flat fabric, no filled shape.
- [ ] No person, hand, leg, body or shape in the water. Nothing suggests a victim.
- [ ] No readable text, numbers or logos, especially on the whistle and boot.
- [ ] Exactly one boot and one glove. Shots 1 and 8 show the same boot.
- [ ] Shot 4: one line of prints, linked to the hole. Shot 6: no prints or vehicle tracks.
- [ ] Hero clear of the caption band. Photoreal, not cartoon.

**Clips: watch in full, then step through frame by frame**
- [ ] Nothing enters the frame. The penny Veo clips added hands despite "no hands" in the prompt.
- [ ] Shot 5 fingers never flex; shot 7 sleeve never lifts or fills out.
- [ ] Shot 2 water stays empty. Shot 8 ice does not crack.
- [ ] No morphing, cuts or flicker, and the key action happens early (the end may be cut).

**Finished Short**
- [ ] No Vivix audio. VO matches the fact-checked script, with "may" and "probably" kept.
- [ ] No countdown, minute labels or survival promises. Length near 39 s after the real voice timing.

## Results (fill in after approved generation)
| Shot | Still link | Clip link | Credits | Notes |
|---|---|---|---|---|
| 1-8, cover | - | - | 0 | Not generated |
