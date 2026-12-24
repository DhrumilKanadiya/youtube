# Shot plan: This 110-Pound Anvil Floats on Liquid Metal (Short, 9:16, 40 s, 8 shots)

**Status 2026-12-24: PLAN ONLY. Generation is NOT approved. 0 credits spent, no OpenArt folder created.**
`channel.md` on main has no standing budget section, so this needs the owner's approval first.
Fact-check: PASS WITH FIXES, all already in script.md. The VO below is copied from that script; do not reword it.

## Credits (balance 324)

| Tier | Contents | Total | Against balance 324 |
|---|---|---|---|
| **Budget AI video (TARGET)** | 8 stills x 9 = 72, 8 Vivix W1 5 s clips x 25 = 200, cover 9 | **281** | **43 left** |
| Premium, Veo 3.1 Lite | 72, shots 1 and 2 at 4 s (2 x 80 = 160), other six at 6 s (6 x 120 = 720), cover 9 | **961** | **short by 637** |
| Animated stills | 72, cover 9; motion is free in assemble.py | **81** | 243 left |

**Unit prices, supplied to this plan by the coordinator:**
- Checked 2026-12-24 at 9:16: Seedream 5.5 1K text2image **9**; Vivix W1 image2video 720p 5 s **25**; Veo 3.1 Lite 720p no audio 6 s **120**.
- Quoted 2026-12-23, not rechecked today: Veo 4 s **80**; Seedream image2image about **13**; Vivix 6 s **30**.

- **Reserve on the target tier: 43.** It covers 1 clip redo + 2 text2image stills (43), or 1 clip + 1 image2image still (38), or 3 image2image stills (39). **It never covers 2 clip redos.**
- **One balance, two plans:** the "Hole through Earth" Short is also planned at 281. The 324 balance pays for only one of them.
- **The proposed 1,200 cap exists only in unmerged PR 1.** It is not in force and is not approval to spend.

## Settings and order (only after approval)
1. Recheck the balance and prices. Project "Personal Project" (PT28NFF51Yd5OvTjQwkb), folder **"Xplane - Anvil on mercury"**. Pass both on every call. Stop at the approved amount.
2. **Stills:** Seedream 5.5, 1K, 9:16, one image each, prompt enhancement off. Make shot 1 first and approve the anvil, then 3 and 5, then 7 and 8, then 2, 4 and 6. Review ALL stills before paying for any clip.
3. **Matching:** if the anvil in 3 or 5 differs from still 1, or the lens in 8 differs from 7, redo it as image2image with the good still as reference (about 13 each, from the reserve).
4. **Clips:** Vivix W1 image2video, approved still as start frame, 720p, 5 s, 9:16 set explicitly, prompt enhancement off, one video each. Order: 6 (highest risk), 1, 3, 8, 7, 5, 2, 4.
5. **Cover:** prompt after shot 8. If still 1 already has clean dark space at the top, reuse it for 0 credits (total 272, 52 left).
6. Native 9:16, so no video-resize pass.

## If a clip fails: Ken Burns
- **Shot 4 (mercury in a glass box) is the designated Ken Burns shot.** It is nearly static, has the longest line, runs last and is dropped first if credits run short (saves 25).
- One paid clip redo at most. Priority: 1 (hook), then 6 (the sink), then 3. Any other failed clip uses its still with the fallback motion below. Trim a partly bad clip first (free).
- assemble.py does not switch by itself: **delete the scene's `"clip"` key** and keep `"image"` and `"motion"`. If both are present, the clip is used.

## What tools/assemble.py does (checked in the code)
- Scene length = max(`duration`, voice + 0.35 s). A shorter clip is slowed to fill; a longer one is cut at the end. There is no start-trim, so cut a bad opening with ffmpeg first.
- So 5 s clips slow 1.2x for shots 4 and 8, and lose their last second in shots 1 and 2.
- **Shot 4 may run long:** 17 words at 150 wpm is about 7.2 s with the pad, which slows its clip about 1.4x. Shot 5 (14 words) may reach about 6 s. Total would be about 43 s. Time the real voice before choosing clip lengths. True 6 s clips for 4 and 8 cost +10 at the Dec 23 price (total 291, 33 left).
- Use `caption_style: "word-pop"`. It ignores the script's capitals and splits every 2 words by itself.
- For digits, set the scene's `"caption"`: shot 3 "One YouTuber floated a real anvil weighing 110 pounds."; shot 4 "The secret is density, not weight. Mercury is about 1.7 times as dense as iron."
- Clip audio is dropped. Output is 1080x1920, so 720p is upscaled 1.5x.
- Motions are zoom_in, zoom_out, pan_left, pan_right, shake, still. There is no vertical pan.

## Consistency bible (already written into the prompts)
- **MERCURY:** opaque, mirror-bright silver, heavy, with slow rounded ripples. Nothing is ever visible below the surface. It does not wet the iron, tungsten or glass: **the surface bends down into a narrow, smooth, rounded dent where it meets an object.** It never climbs, coats, drips from or splashes over it.
- **ANVIL (1, 3, 5, cover):** one plain dark iron blacksmith's anvil: single tapered horn on the left, flat top face, narrow waist, wide flared base, lightly worn matte surface, no marks. Always upright.
- **WATERLINE (1, 5, cover):** base and waist hidden, top face and horn above. A bit more than half the *bulk* is hidden. This is volume, not height, so never label it 58%.
- **HANDLING:** the anvil is lowered on a chain, never dropped. No falling, plunging or splash.
- **TUNGSTEN CUBE (6):** about 8 cm wide, never a tiny die. The script's visual note says "small"; the fact-check asks for a clearly larger cube, so this plan follows that.
- **LENS (7, 8):** one giant generic lighthouse lens: tall beehive of stacked clear glass prism rings in a plain brass frame, base riding in a narrow ring-shaped trough of mercury.
- **LIGHT:** dark studio, soft key from the upper left, crisp rim. Orange-gold and deep indigo in 4, 7, 8 and the cover.
- **FRAME:** vertical, hero in the upper-middle; keep the band about 65-80% down plain for captions.
- **STYLE:** photorealistic 3D render, one hero object, shallow depth of field, fine film grain. No people, hands or reflected people, no text, no logos, **no visible vapour, smoke, steam or mist**.

## Shots

### 1 | 0:00-0:04 | 4 s (5 s clip, end cut) | Hook
**VO:** "You'd bet this anvil sinks. You'd lose. It floats."
**Still:** Photorealistic 3D render, vertical 9:16, three-quarter view from slightly above. One plain dark iron blacksmith's anvil with a single tapered horn on the left, flat top face, narrow waist and wide flared base, lightly worn matte surface, floats upright in a deep pool of liquid mercury. Its base and waist are hidden below the surface; only the top face, horn and upper body show. The mercury is completely opaque, heavy, mirror-bright silver, reflecting the anvil. Where it meets the iron, the surface bends down into a narrow, smooth, rounded dent and does not wet or climb the metal. Slow, thick, rounded ripples spread out. Dark studio, soft key light from the upper left, crisp rim light, shallow depth of field, fine film grain. Anvil in the upper-middle of the frame, plain calm mercury below. Exactly one anvil. Clear air. No people, no text, no logos.
**Motion:** Slow, smooth push-in. In the first second the anvil rocks gently by a few degrees, then settles upright and stays afloat at the same level. Slow, heavy, rounded ripples spread out. The mercury stays opaque and mirror-bright. The anvil keeps its exact shape. Clear air, no splash. One continuous shot.
**Fallback:** `zoom_in`
**Risks:** The anvil may look parked on solid metal, or sink. The mercury may turn into clear water or chrome plate. The model may stamp letters on the anvil.

### 2 | 0:04-0:08 | 4 s (5 s clip, end cut) | Safety
**VO:** "That's liquid mercury. Never try this: the vapour is toxic."
**Still:** Photorealistic 3D render, vertical 9:16, low extreme close-up across a pool of liquid mercury, completely opaque, heavy, mirror-bright silver. One fat, round, shiny mercury droplet hangs just above the surface in the upper-middle of the frame, mirrored below it. Cold soft studio light from the upper left, dark plain background, very shallow depth of field, fine film grain. Smooth plain silver surface in the lower part of the frame. Exactly one droplet. Perfectly clear air. No vapour, no smoke, no people, no text.
**Motion:** Slow, low glide forward across the surface. In the first second the droplet lands, dents the surface, bounces once very slightly, then merges and sends out slow, rounded ripples. The liquid stays opaque and mirror-bright. The air stays perfectly clear. One continuous shot.
**Fallback:** `pan_right`
**Risks:** A tall water-like crown splash. Added smoke because of the danger mood. More droplets. Reflections of a studio or person.

### 3 | 0:08-0:13 | 5 s | It really happened
**VO:** "One YouTuber floated a real anvil weighing one hundred ten pounds."
**Still:** Photorealistic 3D render, vertical 9:16, eye-level three-quarter view. One plain dark iron blacksmith's anvil with a single tapered horn on the left, flat top face, narrow waist and wide flared base, lightly worn matte surface, hangs upright and level from one plain taut steel chain wrapped around its waist. Its flat base is a finger-width above a pool of liquid mercury that is completely opaque, heavy and mirror-bright silver and reflects the anvil. The surface is calm. Dark studio, soft key light from the upper left, crisp rim light, shallow depth of field, fine film grain. Anvil in the upper-middle of the frame, plain mercury below. Exactly one anvil and one chain. Clear air. No people, no hands, no text, no logos.
**Motion:** The chain lowers the anvil very slowly and steadily, and the camera tracks gently down with it. By the middle of the shot the base touches the mercury and presses a smooth, rounded dent into the mirror surface. Slow, small ripples spread out. The chain stays taut and the anvil stays upright. It never drops, plunges or splashes. One continuous shot.
**Fallback:** `zoom_in`
**Risks:** The model may drop or fully sink the anvil: trim before that frame. The chain may melt into the iron or go slack. This is an illustration, not the YouTuber's footage: never caption or describe it as his.

### 4 | 0:13-0:19 | 6 s (5 s clip slowed 1.2x or more) | The reason (designated Ken Burns shot)
**VO:** "The secret is density, not weight. Mercury is about one point seven times as dense as iron."
**Still:** Photorealistic 3D render, vertical 9:16, three-quarter view from slightly above. One perfect cube of liquid mercury fills a thin, clear, open-topped glass box on a plain dark studio plinth. The mercury is completely opaque, heavy, mirror-bright silver, and its top surface curves gently down at the glass edges. Warm orange-gold rim light, deep indigo background, soft key light from the upper left, shallow depth of field, fine film grain. Cube in the upper-middle of the frame, plain dark plinth below. Exactly one box. No scales, no labels, no people, no text.
**Motion:** Very slow, small orbit to the right around the still glass box. The mercury surface trembles faintly. The box keeps its shape and the mercury stays opaque and level. Nothing enters the frame. One continuous shot.
**Fallback:** `zoom_in`
**Risks:** It may look like a solid chrome block, so the curved top edge and glass walls must be visible. Glass may warp in the orbit.

### 5 | 0:19-0:24 | 5 s (slows if the voice runs long) | The waterline
**VO:** "So over half the anvil's volume sits below the surface. The rest rides above."
**Still:** Photorealistic 3D render, vertical 9:16, very low side view just above the liquid. One plain dark iron blacksmith's anvil with a single tapered horn on the left, flat top face, narrow waist and wide flared base, lightly worn matte surface, floats upright and still in liquid mercury. The base and waist are hidden below the surface; only the top face, horn and upper body show, with a sharp mirror reflection. The mercury is completely opaque, heavy, mirror-bright silver, so nothing is visible below the surface. Along the waterline it bends down into a narrow, smooth, rounded dent around the iron and does not wet it. Dark studio, soft key light from the upper left, crisp rim light, shallow depth of field, fine film grain. Anvil in the upper-middle of the frame, plain mercury below. Exactly one anvil. Clear air. No people, no text, no logos.
**Motion:** Slow, smooth sideways slide at surface level. The anvil floats steady and still, and its waterline does not move. The mercury is almost flat, opaque and mirror-bright. The reflection moves naturally with the camera. One continuous shot.
**Fallback:** `pan_left`
**Risks:** Base or waist showing through clear liquid. The reflection may read as the hidden half. If too much shows above the surface, it contradicts "over half": reject the still.

### 6 | 0:24-0:29 | 5 s | Pattern break: one sinks (highest risk)
**VO:** "A tungsten cube would fail. It's denser than mercury, so it sinks."
**Still:** Photorealistic 3D render, vertical 9:16, slight downward view. One large, solid, dull-grey tungsten metal cube, about 8 centimetres wide like a heavy paperweight, with sharp, finely machined edges and plain blank faces, sits level and one third sunk in a pool of liquid mercury. The mercury is completely opaque, heavy, mirror-bright silver. Around the cube it bends down into a dent that is very narrow compared with the cube, and does not wet the metal. Dark studio, cool soft key light from the upper left, crisp rim light, shallow depth of field, fine film grain. Cube in the upper-middle of the frame, about a third of the frame width, plain calm mercury below. Exactly one cube. Clear air. No dots, no numbers, no people, no text.
**Motion:** Locked camera. From the first moment the cube sinks straight down, smoothly and steadily, staying level. By the middle of the shot its top face goes under, and the silver liquid closes over it and settles flat like a mirror. The cube never rises, floats back or melts. No splash. One continuous shot.
**Fallback:** `zoom_in` on the still (the sink is then only spoken)
**Risks:** **The cube may bob, stop half-way or dissolve.** Reject any clip where it does not go fully under. It may look like a tiny die, or stay visible through the liquid. The late frames are empty, which fits "so it sinks".

### 7 | 0:29-0:34 | 5 s | Twist
**VO:** "But here's the twist. Some lighthouses floated their giant lenses on mercury."
**Still:** Photorealistic 3D render, vertical 9:16, low three-quarter view looking slightly up. One giant lighthouse lens, a tall beehive of stacked clear glass prism rings in a plain brass frame, stands in a dark round lantern room with tall windows and a deep indigo dusk outside. Its round brass base rides in a narrow ring-shaped metal trough filled with opaque, mirror-bright silver liquid mercury, clearly visible in the middle of the frame. The lens is unlit, with soft orange-gold rim light on the glass and brass. Shallow depth of field, fine film grain. Plain dark floor in the lower third. Exactly one lens. Clear air. No people, no plaques, no signs, no text.
**Motion:** Slow, smooth rise from the bright mercury ring up the glass prism rings. The lens stands still and its rings stay even and unbroken. A soft highlight glides across the glass. Nothing enters the frame. One continuous shot.
**Fallback:** `zoom_out`
**Risks:** The mercury ring may be lost or look like a chrome ring. Prism rings may ripple. It must not look like a named real lighthouse.

### 8 | 0:34-0:40 | 6 s (5 s clip slowed 1.2x) | Payoff, CTA, loop
**VO:** "One finger could set several tons turning. So, would gold float or sink? Comment."
**Still:** Photorealistic 3D render, vertical 9:16, three-quarter view. One giant lighthouse lens, a tall beehive of stacked clear glass prism rings in a plain brass frame, glows warm gold from its bright center inside a dark round lantern room with tall windows. Its base rides in a narrow ring-shaped trough of opaque, mirror-bright silver liquid mercury. Soft golden beams reach out into a deep indigo night sky. Shallow depth of field, fine film grain. Lens in the upper-middle of the frame, plain dark floor in the lower third. Exactly one lens. Clear air. No people, no hands, no signs, no text.
**Motion:** The whole lens turns slowly and evenly in one direction, and the soft beams sweep with it. The camera pushes in slowly and smoothly until the bright golden center fills most of the frame at the end. The glass rings stay even and unbroken. Nothing enters the frame. One continuous shot.
**Fallback:** `zoom_in`
**Risks:** Only the beams may move, not the lens. The turn may reverse or flicker. Haze added to show the beams can read as vapour. The bright end frame is what makes the cut back to shot 1's silver glare work.

### Cover | 9 credits
**Prompt:** Photorealistic 3D render, vertical 9:16. One plain dark iron blacksmith's anvil with a single tapered horn on the left, flat top face, narrow waist and wide flared base, large in the frame, floats upright in opaque, mirror-bright silver liquid mercury. Its base and waist are hidden below the surface, and the mercury bends down into a narrow, smooth, rounded dent around the iron. Deep indigo starry background, strong orange-gold rim light, high contrast, shallow depth of field. Plain dark space in the top third. Exactly one anvil. Clear air. No people, no text, no logos.
Add the 1-3 white words locally, for free. Never ask the model for text.

## Review checklist
**Stills, before paying for clips**
- [ ] Mercury is opaque and mirror-bright everywhere, and dents down at every edge. Nothing shows below the surface.
- [ ] Same anvil in 1, 3, 5 and cover: horn on the left, same proportions, no marks. Base and waist hidden in 1, 5 and cover.
- [ ] Shot 6 cube looks several centimetres wide. Shots 7 and 8 show the same lens, with the mercury ring visible.
- [ ] No people, hands, reflected people, letter-like marks or visible vapour. Caption band is plain. Photoreal, not cartoon.

**Clips: watch in full, then step through frame by frame**
- [ ] Shot 1 stays afloat. Shot 3 is lowered, touches and dents, with no drop or splash. Shot 5's waterline holds.
- [ ] Shot 6 goes fully under and never comes back up. Shot 8's lens itself turns, one way only.
- [ ] No warping, extra objects, cuts, flicker, smoke or mist.

**Finished Short**
- [ ] VO matches the fact-checked script, with "about", "some", "could" and "would" kept.
- [ ] The safety line is clearly heard and readable. Length is near 40 s after real voice timing.
- [ ] The description says the visuals are 3D animation, not a real test, and repeats the safety line.

## Results (fill in after approved generation)
| Shot | Still link | Clip link | Credits | Notes |
|---|---|---|---|---|
| 1-8, cover | - | - | 0 | Not generated |
