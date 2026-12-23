# Shot plan: 3 Holes Through Earth. Only 1 Works. (Short, 9:16, 40 s, 8 shots)

**Status 2026-12-23: PLAN ONLY. Generation is NOT approved. 0 credits spent, no OpenArt folder created.**
Fact-check: PASS WITH FIXES, all already in script.md. VO below is copied from that fixed script; do not reword it.

## Credits (prices quoted 2026-12-23, supplied to this plan and not re-quoted; balance 324)

| Tier | Contents | Total | Against balance 324 | Against 1,200 cap |
|---|---|---|---|---|
| **Budget AI video (TARGET)** | 8 stills x 9 = 72, 8 Vivix W1 5 s clips x 25 = 200, cover 9 | **281** | **43 left** | 919 under |
| Premium, Veo 3.1 Lite | 72, clips for shots 2 and 8 at 4 s (160), other six at 6 s (720), cover 9 | **961** | **short by 637** | 239 under |
| Animated stills | 72, cover 9; motion free in assemble.py | **81** | 243 left | 1,119 under |

The 1,200 cap was given with the brief and is not written in channel.md. It is a ceiling, not approval to spend.

Unit prices, 9:16:
- Seedream 5.5, 1K: text2image **9**, image2image about **13**.
- Vivix W1 image2video, 720p: 5 s **25**, 6 s 30. Making shots 4 and 7 at a true 6 s costs +10 (total 291, reserve 33).
- Veo 3.1 Lite image2video, 720p, no audio: 4 s **80**, 6 s **120**.

**Reserve on the target tier: 43.** It buys 1 clip redo + 2 text2image stills (43), or 1 clip + 1 image2image still (38), or 3 image2image stills (39). **It never covers 2 clip redos.** Stop at the approved amount.

## Settings and order (only after approval)
1. Re-quote and check the balance first. Project "Personal Project" (PT28NFF51Yd5OvTjQwkb), folder **"Xplane - Hole through Earth"**. Pass both on every call.
2. Stills: Seedream 5.5, 1K, 9:16, one image each, prompt enhancement off. Make shot 1 first and check the ball, then 2-8. Review ALL stills before paying for any clip.
3. Clips: Vivix W1 image2video, approved still as start frame, 720p, 5 s, 9:16 set explicitly (the default is 16:9), prompt enhancement off, one video each. Order: 6 (highest risk), 1, 5, 3, 4, 8, 2, 7.
4. Cover: prompt at the end of this file. If shot 1's still has clean dark space above the ball, reuse it for 0 credits (total 272, reserve 52).
5. Native 9:16, so no video-resize pass.

## If a clip fails: Ken Burns
- **Shot 7 (borehole cap) is the designated Ken Burns shot.** It is a static object, runs last and is dropped first if credits run short (saves 25).
- One paid clip redo at most. Priority: 1 (hook), then 6 (payoff), then 5. Any other failed clip uses its still with the fallback motion below. If only part of a clip is bad, trim it first (free).
- assemble.py does not switch by itself: **delete the scene's `"clip"` key** and keep `"image"` and `"motion"`. If both keys are present, the clip is used.

## What tools/assemble.py does (checked in the code)
- Scene length = max(`duration`, voice + 0.35 s). A shorter clip is slowed to fill; a longer one is cut at the end. So 5 s clips slow 1.2x for shots 4 and 7, and lose their last second in shots 2 and 8.
- **Shot 4 may run long:** 18 words at 150 wpm is about 7.2 s, which would slow its clip 1.4x. It is a slow, floating shot, so that is acceptable. Time the real voice before choosing clip lengths; if needed, use the script's approved cut, "dodging the spin".
- Clip audio is dropped. There is no start-trim, so cut a bad opening with ffmpeg first.
- Output is 1080x1920, so 720p clips are upscaled 1.5x. Use `caption_style: "word-pop"`.
- Motions are zoom_in, zoom_out, pan_left, pan_right, shake, still. There is no vertical pan.

## Consistency bible (already written into the prompts)
- **BALL:** one polished steel ball: a perfect plain sphere, seamless mirror finish, neutral silver, no holes, seams, engraving or scratches. It is always solid, never glowing, melted or dented. Width is about one third of the shaft's width.
- **SHAFT, same geometry everywhere:** one perfectly round, straight, smooth bore, intact, three ball-widths across. Never a cave, a brick well or a crater. Only the wall material changes:

| Shots | Hole | Walls | Air |
|---|---|---|---|
| 1, 8 | Generic hero shaft | Dark charcoal rock, black inside | Clean, no haze |
| 3 | One (US) | Same dark charcoal rock, faint warm glow from below | No haze or streaks |
| 4 | Two, at the center | Smooth glassy walls glowing deep orange | **Thick amber haze, visible air streaks** |
| 5 | Three, at the center | Same glassy orange walls as shot 4 | **Airless: perfectly clear, no haze, dust, streaks, sparks or trail** |
| 6 | Three, far end | Same round bore in blue-white polar ice | **Airless: no mist, no blowing snow in the shaft** |

- **LIGHT:** soft studio key from upper left, crisp rim on the steel. Orange-gold rim with deep indigo background in shots 1 and 8.
- **FRAME:** vertical, hero in the upper-middle; keep the band about 65-80% down the frame plain for captions.
- **STYLE:** photorealistic 3D render, one hero object, shallow depth of field, fine film grain. No people, reflected people, text, labels, flags or logos.

## Shots

### 1 | 0:00-0:05 | 5 s | Hook
**VO:** "One steel ball. Three holes straight through Earth. Only one lets it through."
**Still:** Photorealistic 3D render, vertical 9:16, three-quarter view from slightly above. One single polished steel ball, a perfect plain seamless mirror-finish sphere, hangs in midair just above one perfectly round, straight, smooth, pitch-black shaft cut into dark charcoal rock. The shaft is three times as wide as the ball. Deep indigo background, soft studio key light from the upper left, crisp orange-gold rim light on the steel, shallow depth of field, fine film grain. Ball in the upper-middle of the frame, plain dark rock below. Exactly one ball and one hole. No people, no reflected figures, no text, no logos.
**Motion:** Slow, smooth push-in toward the ball. The ball hangs perfectly still, a soft highlight glides across the steel. The shaft stays round and black. Nothing enters the frame. One continuous shot.
**Fallback:** `zoom_in`
**Risks:** Only one of the "three holes" is seen, so the VO carries the count. The mirror surface may reflect a studio, camera or person.

### 2 | 0:05-0:09 | 4 s (5 s clip, end cut) | The rule
**VO:** "Imagine magic holes: nothing melts or collapses."
**Still:** Photorealistic 3D render, vertical 9:16. One planet Earth globe floats in a dark indigo studio with a clean wedge cut out of the front, showing smooth concentric inner layers that glow from dark red at the outside to bright yellow-white at the center. One single thin, straight, glassy shaft runs vertically from the top pole through the exact center to the bottom pole, intact and smooth beside the glowing rock. Soft key light from the upper left, shallow depth of field, fine film grain. Globe in the upper-middle of the frame, plain dark space below. No labels, no lines, no text, no flags, no people.
**Motion:** Very slow, small orbit to the right around the still globe. The inner layers glow softly and steadily. The glassy shaft stays straight, thin and unbroken, and the globe keeps its shape. Nothing enters the frame. One continuous shot.
**Fallback:** `pan_right`
**Risks:** The shaft may bend, stop at the core or multiply. Continents may warp during the orbit. Layers are illustrative; do not call them to scale.

### 3 | 0:09-0:14 | 5 s | Hole one fails
**VO:** "Hole one starts in the US. Earth spins, so the ball hits the wall."
**Still:** Photorealistic 3D render, vertical 9:16, seen from inside a perfectly round, straight, smooth shaft of dark charcoal rock, looking diagonally down. One single polished steel ball, a perfect plain seamless mirror-finish sphere one third as wide as the shaft, falls close beside the curved right-hand wall, a small gap still between them. The shaft drops away into darkness with a faint warm glow far below. Soft key light from the upper left, crisp rim light on the steel, shallow depth of field, fine film grain. Ball in the upper-middle of the frame. Clean clear air. Exactly one ball. No people, no text.
**Motion:** The camera glides smoothly down beside the falling ball, and the rock wall slides upward past it. In the first second the ball drifts sideways to the right, touches the curved wall and scrapes along it, throwing a few small orange sparks. The ball stays round, solid and undamaged. The wall stays smooth and unbroken. One continuous shot.
**Fallback:** `shake`
**Risks:** Sideways drift is hard for the model: the ball may bounce like rubber, sink into the rock or never touch. The ball may seem to rise if the wall moves the wrong way. Sparks must not become an explosion.

### 4 | 0:14-0:20 | 6 s (5 s clip slowed 1.2x or more) | Hole two fails
**VO:** "Hole two runs pole to pole, dodging the spin. But air eventually traps the ball at the center."
**Still:** Photorealistic 3D render, vertical 9:16, seen from inside a perfectly round, straight, smooth shaft with glassy walls glowing deep orange. One single polished steel ball, a perfect plain seamless mirror-finish sphere one third as wide as the shaft, floats in the exact middle, touching nothing. The shaft is filled with thick, hazy amber air, with soft wispy streaks of haze curling around the ball. The steel is cool, solid and silver, reflecting the orange glow. Shallow depth of field, fine film grain. Ball in the upper-middle of the frame. Exactly one ball. No flames, no lava, no people, no text.
**Motion:** Slow push-in toward the ball. The ball hovers almost motionless, with only a tiny, slow up-and-down drift that settles. Fine amber haze drifts slowly past it. The ball stays solid, silver and round. Nothing enters the frame. One continuous shot.
**Fallback:** `zoom_in`
**Risks:** The ball may look molten or lit from inside. Haze may read as fire or water. It must look stopped, as the contrast with shot 5.

### 5 | 0:20-0:25 | 5 s | Hole three: pattern break
**VO:** "Hole three: pole to pole, no air. The ball shoots past the center."
**Still:** Photorealistic 3D render, vertical 9:16, seen from directly behind the ball, looking along a perfectly round, straight, smooth shaft with glassy walls glowing deep orange. One single polished steel ball, a perfect plain seamless mirror-finish sphere one third as wide as the shaft, is in razor-sharp focus. Ahead of it, one section of the wall glows brighter yellow-white. The wall surface is motion-blurred along its length, and the empty space around the ball is perfectly clear vacuum with crisp visibility. Orange reflections on the steel, fine film grain. Ball in the upper-middle of the frame. Exactly one ball. No haze, no dust, no smoke, no wind streaks, no trail, no sparks, no people, no text.
**Motion:** Fast, smooth follow from directly behind the ball as it races straight down the middle of the shaft. The glowing wall rushes past in motion blur. The bright section sweeps past the ball in the first two seconds and is left behind, and the ball does not slow down. The space around the ball stays perfectly clear and empty. The ball stays sharp and centered and never touches the wall. One continuous shot.
**Fallback:** `zoom_in`
**Risks:** **Must look airless.** Only the wall may blur; streaks, trails or a shock wave around the ball imply air and break the fact. The ball may look static, or lag and brake at the bright section.

### 6 | 0:25-0:30 | 5 s | Payoff (highest risk)
**VO:** "About thirty-eight minutes in, it reaches the other side. Then it falls back."
**Still:** Photorealistic 3D render, vertical 9:16, clean side-on cutaway of thick blue-white polar ice, showing one perfectly round, straight, smooth vertical shaft in cross-section, open at the top. The rim and a flat snow surface are clearly visible in the top fifth of the frame, under soft pale daylight. One single polished steel ball, a perfect plain seamless mirror-finish sphere one third as wide as the shaft, hangs inside the shaft at about two fifths of the way down the frame, clearly below the rim with a wide empty gap above it. Below it the shaft fades into deep blue darkness. The space in the shaft is perfectly clear. Crisp rim light on the steel, shallow depth of field, fine film grain. Exactly one ball. No mist, no blowing snow, no people, no flags, no text.
**Motion:** Locked camera. The ball glides up only a very small distance, slows and hangs for a moment, still far below the rim. By the middle of the shot it sinks straight back down the shaft, gathering speed, and disappears into the dark. The ball never reaches the rim, never leaves the shaft and never touches the sides. The ice stays still and the shaft stays clear. One continuous shot.
**Fallback:** `zoom_out` on the still (the ball stays below the rim, but the fall is only spoken)
**Risks:** **Image-to-video models may finish the rise and pop the ball out.** Reject any clip where it reaches the rim, or trim before that frame. If the opening rise fails but the fall is good, keep only the hang and fall. Other risks: hovering forever, frost or mist suggesting air, a cutaway that looks like an open trench. The fallen ball leaves the late frames empty, which is fine under "falls back".

### 7 | 0:30-0:36 | 6 s (5 s clip slowed 1.2x) | Twist (designated Ken Burns shot)
**VO:** "The deepest hole ever drilled? About zero point two percent of the way to the center."
**Still:** Photorealistic 3D render, stylised studio-quality look, vertical 9:16, low three-quarter close-up. One small, round, rusty metal borehole cap about the size of a dinner plate, held by a ring of heavy bolts, sits on cracked weathered concrete. Its top is plain, blank rusted metal. Cold overcast northern light from the upper left, empty, blurred brown tundra behind, very shallow depth of field, fine film grain. Cap in the upper-middle of the frame, plain concrete below. No writing, no numbers, no welded letters, no signs, no buildings, no people, no logos.
**Motion:** Slow, steady push-in with a slight tilt down toward the still metal cap. The cap and bolts do not move and the metal stays blank. Blurred grass far behind sways faintly. Nothing enters the frame. One continuous shot.
**Fallback:** `zoom_in`
**Risks:** The model may add lettering, because photos of the real cap often show some. Rust patterns can also look like letters. The cap may be drawn manhole-sized. It is a stylised render of the Kola cap: never caption or describe it as real footage.

### 8 | 0:36-0:40 | 4 s (5 s clip, end cut) | CTA, loop
**VO:** "What would you drop in? Comment."
**Still:** Photorealistic 3D render, vertical 9:16, three-quarter view from slightly above. One single polished steel ball, a perfect plain seamless mirror-finish sphere, rests on the rim of one perfectly round, straight, smooth, pitch-black shaft cut into dark charcoal rock. The shaft is three times as wide as the ball. Deep indigo background, soft studio key light from the upper left, warm orange-gold rim light on the steel and the rock edge, shallow depth of field, fine film grain. Ball in the upper-middle of the frame, plain dark rock below. Exactly one ball and one hole. No people, no reflected figures, no text, no logos.
**Motion:** Slow, smooth push-in. In the first two seconds the ball rolls gently a short way toward the edge of the hole, then stops at the very edge without falling. The shaft stays round and black. Nothing enters the frame. One continuous shot.
**Fallback:** `zoom_in`
**Risks:** The ball may drop in, slide without rolling, or roll away. The last second is cut, so the action must come early. The loop into shot 1 needs matching rock, light and angle.
**If the ball or shaft does not match shot 1:** redo as image2image with still 1 as reference (about 13, from the reserve).

### Cover | 9 credits
**Prompt:** Photorealistic 3D render, vertical 9:16. One single polished steel ball, a perfect plain seamless mirror-finish sphere, large in the frame, hangs just above one perfectly round, pitch-black shaft cut into dark charcoal rock, with a deep orange glow rising from far below. Deep indigo starry background, strong orange-gold rim light, high contrast, shallow depth of field. Plain dark space in the top third. Exactly one ball and one hole. No people, no text, no logos.
Add the 1-3 white words locally, for free. Never ask the model for text.

## Review checklist
**Stills, before paying for clips**
- [ ] Same ball in 1, 3, 4, 5, 6, 8: plain, silver, seamless, exactly one, about a third of the shaft's width.
- [ ] Shaft is round, straight and smooth everywhere. Shots 1 and 8 match. Shots 4 and 5 have the same walls.
- [ ] Shot 4 is hazy; shots 5 and 6 are perfectly clear. The difference is obvious at phone size.
- [ ] Shot 6: ball clearly below the rim, with a gap above it.
- [ ] No readable or letter-like marks, especially on the shot 7 cap and shot 2 globe. No people, even in reflections.
- [ ] Hero clear of the caption band. Photoreal, not cartoon.

**Clips: watch in full, then step through frame by frame**
- [ ] Shot 3 touches the wall early. Shot 4 stays put. Shot 5 never slows.
- [ ] Shot 6 never reaches the rim and does fall back.
- [ ] Shot 5 has no trail, haze or streaks around the ball. Shot 8's ball does not fall in.
- [ ] Ball never melts, dents, splits or changes size. No cuts or flicker.

**Finished Short**
- [ ] VO matches the fact-checked script, with "about" and "eventually" kept.
- [ ] Shot 7 is not described as real footage. Length near 40 s after the real voice timing.

## Results (fill in after approved generation)
| Shot | Still link | Clip link | Credits | Notes |
|---|---|---|---|---|
| 1-8, cover | - | - | 0 | Not generated |
