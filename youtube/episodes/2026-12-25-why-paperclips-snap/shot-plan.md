# Shot plan: Why does a paperclip snap when you bend it back and forth? (Short, 9:16, 33-36 s, 8 shots)

**Status 2026-12-25: PLAN ONLY. Generation is NOT approved. 0 credits spent, no OpenArt folder created.**
`channel.md` on main has no standing budget. The 1,200 cap exists only in unmerged PR 1, so it is not in force and is not approval to spend.
Fact-check: PASS. The VO below is copied exactly from script.md; do not reword it.

## Credits (balance 324)

| Tier | Contents | Total | Against balance 324 |
|---|---|---|---|
| **Budget AI video (TARGET)** | 8 stills x 9 = 72, 8 Vivix W1 5 s clips x 25 = 200, cover 9 | **281** | **43 left** |
| Premium, Veo 3.1 Lite | 72, shots 1, 3, 4, 5, 6 at 4 s (5 x 80 = 400), shots 2, 7, 8 at 6 s (3 x 120 = 360), cover 9 | **841** | **short by 517** |
| Animated stills | 72, cover 9; motion is free in assemble.py | **81** | 243 left |

- **Unit prices (checked by the coordinator 2026-12-25 with openart_model_cost, 9:16):** Seedream 5.5 1K text2image 9; Vivix W1 720p image2video 25 / 5 s, 30 / 6 s; Veo 3.1 Lite 720p no audio 80 / 4 s, 120 / 6 s. Seedream image2image 13 was priced at its 4:3 default: set 9:16 and recheck.
- **Reserve on the target tier: 43.** It covers 1 clip redo + 2 text2image stills (43), or 1 clip + 1 image2image still (38), or 3 image2image stills (39). It never covers 2 clip redos.
- **One balance, several plans:** the anvil Short is also planned at 281. 324 pays for only one of them.

## Settings and order (only after approval)
1. Recheck balance and prices. Project "Personal Project" (PT28NFF51Yd5OvTjQwkb), new folder **"Xplane - Why paperclips snap"**. Pass both on every call. Stop at the approved amount.
2. **Stills:** Seedream 5.5, 1K, 9:16, one image each, prompt enhancement off. Order: 1 (approve the clip and clamps first), 2, 5, 8, 4, 6, 3, 7. Review ALL stills before paying for any clip.
3. **Matching:** if the paperclip in 2, 5 or 8 differs from still 1, redo that still as image2image with still 1 as reference (about 13, from the reserve).
4. **Clips:** Vivix W1 image2video, approved still as start frame, 720p, 5 s, 9:16, prompt enhancement off, no audio, one each. Order: 6 (highest risk), 1, 2, 3, 8, 5, 7, 4.
5. **Cover:** last. If still 1 crops well, reuse it for 0 credits (total 272, 52 left).
6. Native 9:16, so no video-resize pass.

## If a clip fails or credits run short
- **Drop first: shot 4's clip** (saves 25, total 256). Its still already shows the crack, so a slow zoom tells the same story. Next: 7, then 5. Protect 1, 6, 2 and 3.
- One paid clip redo at most, in this order: 6, 1, 2. Trim a partly bad clip first (free). Any other failure uses its fallback below.
- assemble.py does not switch by itself: **delete the scene's `"clip"` key** and keep `"image"` and `"motion"`. If both are present, the clip is used.

## Timing against the 90-word VO
Voice estimate: 165 wpm plus the 0.35 s pad that assemble.py adds. Not measured, because the voice model is not installed here.

| Shot | Words | Script slot | Estimated scene | 5 s clip |
|---|---|---|---|---|
| 1 | 10 | 3.8 | 4.0 | end cut |
| 2 | 16 | 4.8 | **6.2** | slowed about 1.23x |
| 3 | 7 | 2.8 | 2.9 | end cut |
| 4 | 10 | 3.0 | **4.0** | end cut |
| 5 | 9 | 3.0 | 3.6 | end cut |
| 6 | 9 | 4.0 | 4.0 | end cut |
| 7 | 14 | 5.8 | 5.8 | slowed 1.16x |
| 8 | 15 | 5.8 | 5.8 | slowed 1.16x |
| **Total** | **90** | **33.0** | **about 36** | |

- Shots 2, 4 and 5 are too short in the script for a normal pace. To get near 33 s, raise `"speed"` on those three scenes only (try 1.2), never on shot 7. Do not cut words.
- **Make the voiceover first** (local and free), then choose clip lengths. If shot 2 stays near 6 s, a 6 s clip costs +5 (total 286, 38 left).
- Cuts use the first seconds of each clip, so every key action must happen by second 3.
- **Shot 6 sync:** the word "snap" should land about 2 s in. The clip is about 1 s longer than its scene, so trim the start until the break meets the word.

## What tools/assemble.py does (checked in the code)
- Scene length = max(`duration`, voice + 0.35 s). Shorter clips are slowed; longer ones are cut at the end. There is no start-trim: use ffmpeg first. Clip audio is dropped. 720p is upscaled to 1080x1920.
- Motions: zoom_in, zoom_out, pan_left, pan_right, shake, still. No vertical pan. Any other word silently becomes zoom_in.
- `caption_style: "word-pop"` splits captions every 2 words. Shot 7 needs `"caption": "In 1954, a Comet jet's cabin tore open. Repeated pressurising had fatigued it."` Other shots need no override.
- One `"title"` per scene, on for the whole scene, in a fixed style: orange text in a dark box in the top third. There is no small-label or timed-label option.

## On-screen text (never ask the AI model to draw text)

| Text | Where | How |
|---|---|---|
| 1,290 pressurised flights | Shot 7, whole scene | `"title": "1,290 pressurised flights"`. Test-rendered: fits on one line. |
| Illustration | Shots 3, 4, 5, 6, 7 | Small white label, top left, added by ffmpeg to the finished MP4. A title would be too big and shot 7's is taken. Test-rendered with the title: no overlap. |
| Guess in the comments | Shot 8, last 2 s | Same ffmpeg pass. |

Free final pass. Replace T3 (start of shot 3), T8 (start of shot 8), TE (T8 + about 3.8) and END using the scene lengths assemble.py prints:
```
F=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
ffmpeg -i render/short.mp4 -vf "drawtext=fontfile=$F:text='Illustration':fontsize=36:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=10:x=64:y=160:enable='between(t,T3,T8)',drawtext=fontfile=$F:text='Guess in the comments':fontsize=60:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=18:x=(w-text_w)/2:y=240:enable='between(t,TE,END)'" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart render/short-labelled.mp4
```
Upload the labelled file, not `short.mp4`.

## Consistency bible (already written into the prompts)
- **PAPERCLIP (1, 2, 5, 8, cover):** one identical plain silver steel paperclip: rounded double loops, smooth round wire of even thickness, fine brushed micro-scratches, no coating or colour. Its outer end is unfolded into **one straightened leg** pointing up.
- **BEND SPOT:** always the same place, where the straight leg leaves the loops. The crack (4, 6) and the break (8) are there and nowhere else.
- **CLAMPS, not hands (1, 2, 5):** a small plain steel clamp holds the loops still from below; a second one grips the leg's tip and swings it left and right. This replaces the fingertips in the script's visual note, because hands and fingers often come out deformed. Clamps have no screws, brand or numbers.
- **BENDING:** the wire visibly takes a new shape each time. It never breaks before shot 6.
- **HEAT (5):** faint warm tint only. Never red-hot, no sparks, smoke or thermometer.
- **JET (7):** generic intact 1950s silver jetliner, bare metal, no airline markings, letters, numbers or flags. The camera goes to plain metal above the wing, **not to a window**. No crack, damage, smoke, dive, people or crash.
- **LIGHT:** dark charcoal studio, soft key from the upper left, crisp cool rim from the right. Same in all but shot 7.
- **FRAME:** vertical, hero in the upper-middle. Keep the top 15% and the band about 65-80% down plain, for labels and captions.
- **STYLE:** photorealistic 3D render, one hero object, macro lens, shallow depth of field, fine film grain. No text or logos.

## Shots

### 1 | 0.0-3.8 s | Hook
**VO:** "What snaps this paperclip once tore open a passenger jet."
**Still:** Photorealistic 3D render, vertical 9:16, macro three-quarter view. One plain silver steel paperclip with rounded double loops, smooth round wire of even thickness and fine brushed micro-scratches. Its outer end is unfolded into one straightened leg pointing up. A small plain steel clamp holds the loops still from below. A second small plain steel clamp grips the tip of the straight leg and has pushed it far over to the right, so the wire is sharply bent at the spot where the leg leaves the loops. The wire is whole and unbroken. Bend in the upper-middle of the frame, plain dark space at the top and in the lower third. Dark charcoal studio, soft key light from the upper left, crisp cool rim light from the right, shallow depth of field, fine film grain. Exactly one paperclip and two clamps. No hands, no people, no text, no logos.
**Motion:** In the first second the upper clamp pushes the leg a little further, then eases back, and the wire springs partway back but stays bent. The wire stays whole and never breaks. The lower clamp and the loops stay still. Slow, smooth push-in toward the bend. The paperclip keeps its exact shape and thickness. No hands, no new objects. One continuous shot.
**Fallback:** `zoom_in`
**Risks:** Extra or tangled loops. The clamps may read as a machine or grow into fingers. The wire may snap early or bend like rubber.

### 2 | 3.8-8.6 s | It survives, then it doesn't
**VO:** "One bend? It survives. But a couple dozen hard bends, back and forth, often break it."
**Still:** Photorealistic 3D render, vertical 9:16, macro side view at eye level. One plain silver steel paperclip with rounded double loops, smooth round wire of even thickness and fine brushed micro-scratches. Its outer end is unfolded into one straightened leg. A small plain steel clamp holds the loops still from below. A second small plain steel clamp grips the tip of the leg and has bent it over to the left at the spot where the leg leaves the loops. The wire is whole. Bend in the upper-middle of the frame, plain dark space at the top and in the lower third. Dark charcoal studio, soft key light from the upper left, crisp cool rim light from the right, shallow depth of field, fine film grain. Exactly one paperclip and two clamps. No hands, no people, no text, no logos.
**Motion:** The upper clamp swings the leg firmly from left to right and back again, over and over, in a steady rhythm, always bending at the same single spot. The wire clearly takes a new bent shape each time and never breaks. The lower clamp and the loops stay still. The camera arcs slowly and smoothly around the bend. No hands, no new objects. One continuous shot.
**Fallback:** `shake`
**Risks:** The bend spot may wander, or the wire may stretch, grow or duplicate. Never show a counter.

### 3 | 8.6-11.4 s | Atoms slip | label "Illustration"
**VO:** "Each hard bend makes metal atoms slip."
**Still:** Photorealistic 3D render, vertical 9:16, extreme close three-quarter view. A neat block of tightly packed, identical, steel-grey metallic spheres in straight, even rows and layers. The upper half of the block is shifted sideways by one sphere along a single clean, straight plane, leaving a small step at the edge. Block in the upper-middle of the frame, plain dark space at the top and in the lower third. Dark charcoal studio, soft key light from the upper left, crisp cool rim light from the right, shallow depth of field, fine film grain. No glow, no text, no labels, no people.
**Motion:** The upper half of the block slides smoothly sideways as one piece along the flat plane, by one more sphere width in the first two seconds, then stops. The lower half stays still. All spheres stay round, the same size and in neat rows. Very slow push-in. No new spheres, no explosion. One continuous shot.
**Fallback:** `pan_right`
**Risks:** Spheres may melt, scatter or roll like loose balls. It is a simplified picture, so the label must stay on.

### 4 | 11.4-14.4 s | The crack starts | first clip to drop | label "Illustration"
**VO:** "That damage starts a tiny crack, usually at the surface."
**Still:** Photorealistic 3D render, vertical 9:16, extreme macro. One smooth, round, silver steel wire, bent in a gentle curve, fills the upper-middle of the frame. On the outer side of the curve, one very fine, short, dark hairline crack runs across the brushed metal surface. It is shallow and only at the surface; the wire is otherwise whole. Fine brushed micro-scratches. Plain dark space at the top and in the lower third. Dark charcoal studio, soft key light from the upper left, crisp cool rim light from the right, very shallow depth of field, fine film grain. Exactly one wire and one crack. No text, no people.
**Motion:** Slow, smooth push-in toward the hairline crack. The crack gets very slightly longer and stays thin and shallow. The wire stays whole and still. The light glides softly across the metal. No new cracks, no debris. One continuous shot.
**Fallback:** `zoom_in`
**Risks:** Many cracks, stone-like texture, or a gap so wide it spoils shot 6.

### 5 | 14.4-17.4 s | The warmth myth | label "Illustration"
**VO:** "The bend warms up, but that's just a by-product."
**Still:** Photorealistic 3D render, vertical 9:16, medium close three-quarter view showing the whole object. One plain silver steel paperclip with rounded double loops, smooth round wire of even thickness and fine brushed micro-scratches. Its outer end is unfolded into one straightened leg, bent to the right where it leaves the loops. A small plain steel clamp holds the loops still from below and a second small plain steel clamp grips the tip of the leg. A very faint, soft amber tint sits only at the bend; the metal is still silver, not red-hot. Paperclip in the upper-middle of the frame, plain dark space at the top and in the lower third. Dark charcoal studio, soft key light from the upper left, crisp cool rim light from the right, shallow depth of field, fine film grain. Exactly one paperclip and two clamps. No fire, no sparks, no smoke, no hands, no people, no text.
**Motion:** The upper clamp bends the leg slowly to the left and back once. The faint amber tint at the bend fades away completely within the first three seconds, leaving plain silver metal. The wire stays whole. Very slow pull-back. No sparks, no smoke, no hands. One continuous shot.
**Fallback:** `zoom_out`
**Risks:** The model may turn the tint into glowing hot metal or fire. Reject that still or clip: it contradicts the line.

### 6 | 17.4-21.4 s | The snap (highest risk) | label "Illustration"
**VO:** "The crack keeps growing. Then, snap. That's metal fatigue."
**Still:** Photorealistic 3D render, vertical 9:16, extreme macro. One round, silver steel wire, bent in a gentle curve, fills the upper-middle of the frame. On the outer side of the curve, one crack has opened and cuts more than halfway through the wire, showing rough, dull-grey metal inside. A thin strip of metal still joins the two sides. Fine brushed micro-scratches. Plain dark space at the top and in the lower third. Dark charcoal studio, soft key light from the upper left, crisp cool rim light from the right, very shallow depth of field, fine film grain. Exactly one wire and one crack. No text, no people.
**Motion:** Locked camera. The crack opens steadily wider. At about two seconds the last thin strip gives way and the wire suddenly parts into two separate pieces, which spring slightly apart and stop. The broken ends are rough and dull grey. They never rejoin. No sparks, no explosion, no flying debris. One continuous shot.
**Fallback (free):** split into two scenes. 6a: still 6, `shake`, text "The crack keeps growing. Then," 6b: still 8, `zoom_in`, text "snap. That's metal fatigue." The hard cut makes the snap. Listen for an odd pause.
**Risks:** **The wire may not fully part, may stretch like toffee, or may heal.** Reject unless two clearly separate pieces show.

### 7 | 21.4-27.2 s | Payoff | title "1,290 pressurised flights" + label "Illustration"
**VO:** "In nineteen fifty-four, a Comet jet's cabin tore open. Repeated pressurising had fatigued it."
**Still:** Photorealistic 3D render, vertical 9:16, three-quarter side view from slightly above. One intact, generic 1950s passenger jetliner in polished bare silver metal, slim round fuselage, swept wings with the engines built into the wing roots, flies level and calm above soft, pale clouds. The metal is completely plain. The upper fuselage above the wing is in sharp focus; the small windows are soft and unremarkable. Aircraft in the upper-middle of the frame, plain sky at the top, plain soft cloud in the lower third. Calm, cool early-morning light, subtle film grain. Exactly one aircraft. No damage, no smoke, no airline markings, no letters, no numbers, no flags, no people, no text.
**Motion:** Slow, smooth push-in toward the plain silver metal of the upper fuselage above the wing. The aircraft flies perfectly level, steady and intact. Clouds drift gently below. No damage, no smoke, no shaking, no turning, no new objects. One continuous shot.
**Fallback:** `zoom_in` (never `shake`)
**Risks:** Fake lettering or a real airline's stripes. Modern under-wing engines. A drift onto a window. Keep it sober: real people died, so no joke sound or music sting. It is not footage of the real aircraft; never describe it as that.

### 8 | 27.2-33.0 s | Punchline and comment | "Guess in the comments"
**VO:** "The last bend didn't break it alone. Every bend helped. How many would yours take?"
**Still:** Photorealistic 3D render, vertical 9:16, macro three-quarter view from slightly above. One plain silver steel paperclip, broken into exactly two pieces, lies on a dark matte surface: the rounded double loops, and one separate straight piece of the same wire just beside them with a small gap between the broken ends. The broken ends are rough and dull grey; the rest is smooth silver with fine brushed micro-scratches. The broken end of the looped piece is in sharp focus in the upper-middle of the frame. Plain dark surface at the top and in the lower third. Soft key light from the upper left, crisp cool rim light from the right, shallow depth of field, fine film grain. Exactly two pieces. No clamps, no hands, no people, no text, no logos.
**Motion:** Slow, smooth, small orbit to the right around the rough broken end. Both metal pieces lie completely still and stay separate. The rim light glides along the wire. Nothing enters the frame. One continuous shot.
**Fallback:** `pan_left`
**Risks:** Three or more pieces, clean saw-cut ends, or the pieces joining. If 6b also uses this still, use a different crop there.

### Cover | 9 credits
**Prompt:** Photorealistic 3D render, vertical 9:16. One plain silver steel paperclip with rounded double loops and its outer end unfolded into one straightened leg, very large in the frame, sharply bent at the spot where the leg leaves the loops, with one clear dark crack partly through the wire at that bend. Deep indigo and purple starry background, strong orange-gold rim light, high contrast, shallow depth of field. Plain dark space in the top third. Exactly one paperclip. No hands, no fire, no text, no logos.
Add the 1-3 white words locally, for free. Safe suggestion: "TIRED METAL".

## Review checklist
**Stills, before paying for clips**
- [ ] Same clip in 1, 2, 5, 8: same loops, wire thickness, one straight leg, same bend spot. No extra loops, no fingers.
- [ ] Crack: hairline in 4, over halfway in 6, two pieces in 8. Shot 5 tint is faint, not hot.
- [ ] Jet is intact and unmarked, and no window is the focus. Caption band and top strip are plain.

**Clips: watch in full, then step through frame by frame**
- [ ] The wire stays whole in 1, 2 and 5 and fully parts in 6, timed to "snap".
- [ ] No warping, new objects, cuts, flicker, sparks, smoke or fake lettering.

**Finished Short**
- [ ] VO matches script.md word for word. No bend count on screen.
- [ ] "Illustration" shows on 3-7, and "1,290 pressurised flights" only on 7.
- [ ] YouTube's altered or synthetic content question is considered at upload (realistic AI jet). Sharp-ends warning is in the pinned comment.
- [ ] Owner confirms this video before any upload.

## Results (fill in after approved generation)
| Shot | Still link | Clip link | Credits | Notes |
|---|---|---|---|---|
| 1-8, cover | - | - | 0 | Not generated |
