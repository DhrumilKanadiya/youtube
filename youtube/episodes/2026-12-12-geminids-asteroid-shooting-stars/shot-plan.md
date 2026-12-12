# Shot plan: Geminids Short (2026-12-12)

**Generation status: only the animated-stills route is approved (cap 255 credits). All 14 images (2 sheets, 11 stills, 1 cover) are generated, for 210 credits. No video has been generated. See "Result links" at the end.**

## Route: animated stills (recommended for budget)

**Total: 225 credits for 15 images (3 character reference sheets + 11 shot stills + 1 cover). Account balance: 1,574 credits, so this fits with 1,349 left over.** Quoted 2026-12-12 with openart_model_cost.

| Item | Count | Model / mode | Config | Credits each | Credits |
|------|-------|--------------|--------|--------------|---------|
| Character reference sheets (Bulby, Pebble, orange character) | 3 | Seedream 4.5 (`byte-plus-seedream-4-5`), text2image | 9:16, 2K, 1 image | 15 | 45 |
| Shot stills S1-S11 | 11 | Seedream 4.5, image2image (character sheets as references) | 9:16, 2K, 1 image | 15 | 165 |
| Cover (thumbnail.md Concept A, "Bulby sees it") | 1 | Seedream 4.5, image2image (Bulby sheet as reference) | 9:16, 2K, 1 image | 15 | 15 |
| **Total** | **15** | | | | **225** |

- **Why Seedream 4.5:** it's what was asked for, thumbnail.md already uses it, and OpenArt says it's strong on 2D-animation styling. image2image accepts up to 14 reference images, so the character sheets keep Bulby, Pebble and the orange character looking the same in every still. Adding references doesn't change the price: a 3-reference quote came back at 15 credits, the same as no references.
- **Cheaper option, not recommended:** Seedream 5.5 costs 9 (text2image) or 13 (image2image) credits per image, but it only renders 1K, which is below the Short's 1080x1920. The same 15 images would cost 3 x 9 + 12 x 13 = 183 credits. Use it only if 1K upscaled in the editor is acceptable.
- **Optional saving:** the orange character appears in only one still (S11). Dropping its sheet and describing it in words saves 15 credits (210 total), with a small risk it looks off-model.
- **Retries:** if a still comes out off-model, re-running it costs another 15 credits. Even 10 retries keeps the total at 375, well under the balance.
- **Batch order:** generate the 3 character sheets first and check them, then submit the 11 stills and the cover in one batch, each with the sheets it needs as Image 1, 2, 3.
- **Where to save:** channel.md leaves the OpenArt project and folder blank. Choose one before generating.
- **Text:** no lettering is generated in the stills, except the short labels "3200 PHAETHON" (S3) and "SOHO" (S6). Every caption is added in the editor. If a label comes out garbled, cover it with an editor text label.

### Style block (paste into every still prompt)
"Vertical 9:16 cartoon illustration, bold clean 2D animation style with thick black outlines and flat cel shading, cute friendly kids-cartoon look, deep purple and indigo starry night palette with orange-gold accents and bright yellow meteor streaks, high contrast, saturated. Keep the top third of the frame calm and uncluttered for captions added later. No text, no letters, no logos, no watermark unless stated."

### Character sheets (text2image, 9:16, 2K)
- **Ref 1, Bulby:** "Character reference sheet on a plain light-purple background: full body front view and a large face close-up of a cute cartoon lightbulb character: round glowing warm-yellow glass bulb head with big friendly black oval eyes and a small smile, grey screw-thread base as a neck, thin black stick-figure arms and legs, wearing blue striped pyjamas. Bold clean 2D animation style, thick black outlines, flat cel shading. No text."
- **Ref 2, Pebble:** "Character reference sheet on a plain deep-purple background: front view and three-quarter view of a small round lumpy grey-gold space rock with big shiny cartoon eyes and tiny stubby arms, cute and friendly, closed smiling mouth, orange-gold rim light. Bold clean 2D animation style, thick outlines, flat cel shading. No text."
- **Ref 3, orange character:** "Character reference sheet on a plain light-purple background: full body front view of a small round bright-orange cartoon character with big eyes, a cheerful smile and thin black stick-figure arms and legs. Bold clean 2D animation style, thick black outlines, flat cel shading. No text."

### Stills (image2image, 9:16, 2K, each prompt = Style block + the text below)

| Still | Time | On screen | References | Prompt (after the Style block) | Editor motion |
|-------|------|-----------|------------|-------------------------------|---------------|
| S1 | 0:00-0:02 | 2 s | Image 1 = Bulby | "Bulby from Image 1, in blue striped pyjamas, stands at a cosy bedroom window seen from inside the room, medium shot, his bulb flickering bright in surprise, eyes wide. Through the window, a deep purple sky with one huge bright yellow shooting star ripping diagonally across it." | Hard open, no fade. Quick 2-frame white flash at 0:00, then a fast 105% to 110% zoom-in. Small 3-frame shake on the flash. Optional yellow streak overlay crossing the window. |
| S2 | 0:02-0:07 | 5 s | none needed (text2image is fine) | "Wide view of a deep purple starry night sky full of many bright yellow shooting-star streaks, seen as if just pushed out through a window frame at the bottom edge. A cute cartoon comet with a soft dusty tail floats in the middle right." | Slow zoom-out 115% to 100% (the "push out through the window"). At about 0:05 a red X sticker stamps onto the comet with a scale-bounce (130% to 100%) and a small shake. |
| S3 | 0:07-0:10 | 3 s | Image 1 = Pebble | "Deep space. A lumpy grey asteroid with a small name tag reading 3200 PHAETHON hangs in the centre. Pebble from Image 1 sits on top of it and waves happily at the viewer." | Fast zoom-in 100% to 120% over the first 0.5 s, then hold with a slow drift. Gentle 2-degree wobble on Pebble if your editor can mask him. |
| S4 | 0:10-0:14 | 4 s | Image 1 = Pebble | "Split-screen composition with a thin glowing vertical divider. Left half: a neat row of four small cute cartoon comets with dusty tails. Right half: one lumpy grey asteroid alone, with Pebble from Image 1 sitting on it, pointing proudly at himself." | Static. Slide the left half in from the left and the right half in from the right (0.3 s each), then a slow 100% to 104% zoom. |
| S5 | 0:14-0:15 | 1 s | Image 1 = Bulby | "Extreme close-up of Bulby's face from Image 1 at the bedroom window, bulb buzzing and glowing extra bright, eyes huge, mouth open in a surprised O, small comic surprise lines around his head." | Snap zoom-in (100% to 125% in 4 frames) and a strong shake for the whole second. "?!" sticker pops in. Buzz SFX. |
| S6 | 0:15-0:20 | 5 s | Image 1 = Pebble (for the asteroid look) | "Wide space scene: a glowing cartoon Sun at the left; the lumpy grey asteroid with Pebble from Image 1 swings close past it, with a thin glowing orange-yellow tail streaming behind it. A small cute cartoon spacecraft labelled SOHO floats in the upper right, pointing a camera at the asteroid." | Slow pan right to left (about 8% of the width) over 5 s. At about 0:16 a white camera-flash frame plus shutter SFX. At about 0:18 a "ROCK COMET?" sticker slaps onto the asteroid with a bounce. Hold to 0:20. |
| S7 | 0:20-0:25 | 5 s | Image 1 = Pebble | "Wide space view: a dotted white elliptical orbit loops around a glowing cartoon Sun, with the lumpy grey asteroid on the orbit. A small chip has just broken off: Pebble from Image 1 tumbles away from the asteroid, eyes wide, among a trail of other tiny rocks following the dotted orbit." | Slow zoom-in 100% to 112% towards Pebble while tracking him slightly (keyframed pan). "Tink" SFX at about 0:22. Optionally rotate Pebble a little if he can be masked. |
| S8 | 0:25-0:28 | 3 s | Image 1 = Pebble | "Planet Earth fills the bottom of the frame, a curved blue limb with a glowing atmosphere. Pebble from Image 1 dives head-first towards it, glowing red-orange at the front turning yellow, a fiery tail behind him and white speed lines all around. A small cartoon speedometer in the corner with its needle pinned at max." | Fast zoom-in 100% to 130% over 3 s, continuous light shake (speed feel), red-to-yellow colour glow pulse. Needle "clack" SFX at about 0:26. |
| S9 | 0:28-0:32 | 4 s | Image 1 = Bulby | "Low-angle view from the ground of a deep purple night sky over cartoon rooftops: one bright yellow meteor streak and a bigger, brighter fireball cross the sky. Bulby from Image 1, in pyjamas, stands on a rooftop at the lower right, gasping with delight, bulb glowing." | Slow tilt-up feel (pan the image downward 6%). Add an animated yellow streak overlay crossing at about 0:29 and a brighter fireball overlay at about 0:30 with a short glow flash. |
| S10 | 0:32-0:37 | 5 s | none needed (text2image is fine) | "Wide night landscape: a dark purple rolling hill in the foreground, a thin crescent Moon low over the hill with a cute cartoon face waving goodbye, and a deep indigo starry sky above with a few yellow shooting-star streaks." | Hold, with the crescent-Moon layer (cut out in the editor, or use a mask) sliding down behind the hill over 2 s. Darken the sky with a 0% to 25% black overlay. Add extra streak overlays as it darkens. Counter text ticks 40 to 50. |
| S11 | 0:37-0:43 | 6 s | Image 1 = Bulby, Image 2 = orange character | "Bulby from Image 1 and the orange character from Image 2 lie side by side on a picnic blanket on a grassy hill at night, looking up and smiling. Above them, many yellow shooting-star streaks rain across a deep purple and indigo starry sky; the upper half of the image is open starry sky with one streak crossing it." | Slow pan upward from the characters to the open sky over 6 s, so the last frame is just purple sky and a streak, matching S1's sky for the loop. Several thin streak overlays; one tiny streak "winks" (a quick scale pop) at about 0:40. |

### Cover (Concept A, from thumbnail.md), image2image, 9:16, 2K, Image 1 = Bulby
Use thumbnail.md's Concept A prompt word for word, with this line added at the start: "Bulby is the character in Image 1; keep his design exactly." The overlay text "UP TO 120/HR" is added in the editor (orange-gold, thick dark outline), as thumbnail.md specifies.

### Editor assembly guide (CapCut or similar)

1. **Project:** 9:16, 1080x1920, 30 fps. Import S1-S11, the cover, and the voiceover.
2. **Order and timing:** put S1-S11 on the main track at the times in the table above (2, 5, 3, 4, 1, 5, 5, 3, 4, 5, 6 s = 43 s). Use straight cuts. The only transition effect is the white flash on S1 and S6.
3. **Motion:** apply the "Editor motion" column with keyframes on scale and position. CapCut's built-in "Zoom in", "Shake" and "Pan" animations work as a quick substitute. Keep every still at least 105% scale so moves never show the edge. Streak overlays: search CapCut's stickers/effects for "shooting star" or "meteor", or draw a yellow line shape with a glow and keyframe it across.
4. **Captions:** add the on-screen text from script.md's "On-screen text" column, exactly as written, in the top third of the frame. Heavy rounded sans, orange-gold fill (#FFB020-ish), thick dark indigo/black outline, slight shadow.
   - 0:00-0:02 SHOOTING STARS FROM AN ASTEROID?! (on screen from frame 1)
   - 0:02-0:07 UP TO 120 / HOUR, then NOT A COMET
   - 0:07-0:10 3200 PHAETHON
   - 0:10-0:14 GEMINIDS = ASTEROID (plus MOST SHOWERS / GEMINIDS over each half)
   - 0:14-0:15 ?!
   - 0:15-0:20 TAIL OF GLOWING SODIUM (ESA SOHO), "ROCK COMET"
   - 0:20-0:25 1 ORBIT = 1.4 YEARS
   - 0:25-0:28 33.8 KM/S (21 MI/S)
   - 0:28-0:32 OFTEN YELLOW · LOTS OF FIREBALLS
   - 0:32-0:37 40-50 / HOUR (DARK SKIES) · MOON SETS EARLY
   - 0:37-0:43 PEAK: NIGHT OF DEC 13-14 · AFTER MIDNIGHT · @XplaneTV

   Optional: CapCut "Auto captions" for word-by-word subtitles of the voiceover in the lower-middle area, above the Shorts UI. Check every number in them by hand.
5. **Voiceover (pick one):**
   - **Recorded:** read the "Spoken line" column of script.md briskly (about 160 wpm, 42 s). Record Bulby's "Wait. An asteroid?" in a higher, squeakier voice, or pitch it up +4 semitones in the editor.
   - **Text-to-speech:** CapCut "Text to speech" with a friendly, upbeat English voice for the narrator, and a higher cartoon voice (or pitch-up) for Bulby's line. Speed it to about 1.1x if needed to fit 42 s.
   - Either way, line each sentence up with the still times above. Trim stills, not the voice.
6. **Sound effects:** whoosh (S1, S2 and the streaks), stamp thunk (S2), pop (S4), electric buzz (S5), camera shutter (S6), tink (S7), rising roar plus clack (S8), sizzle and fireball whoosh (S9), soft "whoop" (S10), crickets (S11).
7. **Music:** one light, curious, playful bed under the whole Short (YouTube Audio Library or CapCut's commercial-safe library). Keep it -18 to -20 dB under the voice, duck it further under speech, and end it so the last second loops cleanly into the first.
8. **Loop check:** the last frame (S11's open purple sky with a streak) should cut cleanly into S1. Play the Short on repeat and check the join.
9. **Export:** 1080x1920, 30 fps, high bitrate. Set the cover in YouTube's Shorts cover picker, or upload it if available. Check the number caption at phone size.

---

## Full-video routes (kept from the first plan)

## Credits (quoted 2026-12-12 with openart_model_cost; nothing generated)

**Total for the recommended full-video route (Draft preview): 2,665 credits. Account balance: 1,574 credits (Starter plan). The balance does NOT cover this plan: it is 1,091 credits short.**

| Item | Model / mode | Config | Credits |
|------|--------------|--------|---------|
| Ref image 1: Bulby | Nano Banana 2.1, text2image | 1K, 1 image | 25 |
| Ref image 2: Pebble | Nano Banana 2.1, text2image | 1K, 1 image | 25 |
| Ref image 3: orange character | Nano Banana 2.1, text2image | 1K, 1 image | 25 |
| Segment A (0:00-0:20) | Seedance 2.5 Draft, element2video | 20 s, 9:16, 480p, audio on, 1 video | 1,205 |
| Segment B (0:20-0:43) | Seedance 2.5 Draft, element2video | 23 s, 9:16, 480p, audio on, 1 video | 1,385 |
| **Total (Draft preview)** | | | **2,665** |

Other quotes, same 20 s + 23 s split, 9:16, audio on:

- Seedance 2.5 Flash, 480p (no Draft upgrade path): 785 + 900 = 1,685, or 1,760 with the 3 ref images. Also over the balance.
- Seedance 2.5 at 1080p in one go: 6,415 + 7,375 = 13,790, plus 75 for refs. Not affordable.
- Upgrading the Draft to 1080p: OpenArt shows the price only on the finished Draft result, so it is not quoted here and is not in the total.
- Prices are for the configs above, without reference-image surcharges, and OpenArt fixes the final price when it generates. Adding references may raise the video price a little.
- Pricing / top-up link from OpenArt: https://openart.ai/pricing?utm_source=mcp
- No 9:16 resize is needed. The Short is generated natively in 9:16.

**Generation status (full-video routes): NOT approved. No video has been generated.**
**Where to save:** channel.md leaves "OpenArt project + folder" blank. Fill it in before anything is generated.

---

## Form

- **Format:** one YouTube Short, **9:16**, English, about **43 s** (42 s of script plus a 1 s loop tail), animated cartoon.
- **Method:** openart shot-plan skill. The Short is longer than one Seedance 2.5 generation (30 s max), so it is made as **2 segments** cut between spoken lines and joined with a straight cut.
- **Core:** tomorrow night's shooting stars come from an asteroid, and we follow one rock (Pebble) from Phaethon down to a yellow streak in our sky.
- **Characters (references, word for word in every prompt):**
  - **Bulby:** "a cute cartoon lightbulb character: round glowing warm-yellow glass bulb head with big friendly black oval eyes and a small smile, grey screw-thread base as a neck, thin black stick-figure arms and legs, wearing blue striped pyjamas"
  - **Pebble:** "a small round lumpy grey-gold space rock with big shiny cartoon eyes and tiny stubby arms, never speaks"
  - **Orange character:** "a small round bright-orange cartoon character with big eyes, a cheerful smile and thin black stick-figure arms and legs"
- **Voices (word for word in every segment):**
  - Narrator: "a friendly, quick, curious young adult voice, clear English, upbeat and slightly playful, brisk Shorts pace"
  - Bulby: "a small, bright, slightly squeaky cartoon voice"
- **Look:** flat 2D cartoon, bold clean outlines, simple shapes, deep purple/indigo starry sky, orange-gold accents, bright yellow meteor streaks.
- **Must appear exactly:** 3200 PHAETHON, SOHO (on the spacecraft), the X on the comet, "ROCK COMET?" sticker. All numbers come from script.md (120/hour, 40-50/hour, 33.8 km/s / 21 mi/s, 1.4 years, Dec 13-14).
- **Assumptions:** (1) The bold on-screen captions listed below are added in an editor, not rendered by the model, so the numbers stay exactly right. Each prompt keeps the top third of the frame calm for them. Only the short in-world labels above are in the prompts. (2) Each segment generates its own sound effects and voices. There is no music score across both segments, because music generated per segment restarts at the join (shot-plan skill rule). Add a single music bed in the edit if you want one. (3) OpenArt does not join clips, so the segments are joined in an editor with a straight cut at 0:20. (4) The orange character is drawn from the channel.md description only. Swap in an existing channel image if there is one.

---

## Shots

| # | Time | Dur | Seg | Script line(s) covered | Picture (start, action, end) | Size / camera | Sound and speech | On-screen text (added in edit) |
|---|------|-----|-----|------------------------|------------------------------|---------------|------------------|--------------------------------|
| 1 | 0:00-0:02 | 2 s | A | "Before you sleep on December 13, look up:" | Bulby in pyjamas at a bedroom window. A bright yellow streak rips across the purple sky behind him, the screen flashes, Bulby's bulb flickers in surprise. | Medium, from inside the room, no move | Narrator line / whoosh, flash crackle | SHOOTING STARS FROM AN ASTEROID?! (from frame 1) |
| 2 | 0:02-0:07 | 5 s | A | "you could see up to 120 shooting stars an hour, but they don't come from a comet. Why?" | Push out through the window into a sky full of yellow streaks. A cartoon comet with a dusty tail floats in and a big red X stamps onto it. | Push out to wide | Narrator / streak whooshes, stamp "thunk" | UP TO 120 / HOUR, then NOT A COMET |
| 3 | 0:07-0:10 | 3 s | A | "Meet Pebble. He lives on asteroid 3200 Phaethon." | Deep space. A lumpy grey asteroid with a name tag "3200 PHAETHON". Pebble sits on top and waves at the camera. | Fast zoom in to medium | Narrator / soft space hum | 3200 PHAETHON |
| 4 | 0:10-0:14 | 4 s | A | "Most meteor showers come from comets. The Geminids? An asteroid." | Split screen: left, a row of comets; right, Phaethon alone. Pebble points proudly at himself. | Static split frame | Narrator / pop | MOST SHOWERS / GEMINIDS, then GEMINIDS = ASTEROID |
| 5 | 0:14-0:15 | 1 s | A | BULBY: "Wait. An asteroid?" | Hard cut to Bulby at the window, close on his face, bulb buzzing, comic "?!" pops above him. | Close-up, snap zoom | Bulby line / electric buzz | ?! |
| 6 | 0:15-0:20 | 5 s | A | "A weird one, with a glowing sodium tail. A 'rock comet'." (+1 s hold) | Phaethon swings past a glowing cartoon Sun and grows a thin orange-yellow tail. A small spacecraft labelled "SOHO" snaps a photo (flash). A sticker "ROCK COMET?" slaps onto Phaethon. Hold on it. | Wide, slow drift | Narrator / camera-shutter flash, sticker slap | TAIL OF GLOWING SODIUM (ESA SOHO), "ROCK COMET" |
| 7 | 0:20-0:25 | 5 s | B | "Bits break off as it circles the Sun... and one day, Pebble's knocked loose." | A dotted elliptical orbit loops round the Sun. A chip breaks off with a "tink" and Pebble tumbles away, eyes wide, into a stream of little rocks following the orbit. | Wide, follows Pebble | Narrator / "tink" | 1 ORBIT = 1.4 YEARS |
| 8 | 0:25-0:28 | 3 s | B | "He hits our sky at about 34 kilometres a second," | Earth fills the frame. Pebble dives in head-first, speed lines, glows red then yellow, a speedometer needle snaps to max. | Medium, tracking dive | Narrator / rising roar, needle "clack" | 33.8 KM/S (21 MI/S) |
| 9 | 0:28-0:32 | 4 s | B | "and burns up in a bright, often yellow streak." | Ground view of the night sky: Pebble becomes one bright yellow streak, then a bigger fireball. Bulby on a rooftop gasps. | Low angle wide | Narrator / sizzle, fireball whoosh, Bulby gasp | OFTEN YELLOW · LOTS OF FIREBALLS |
| 10 | 0:32-0:37 | 5 s | B | "Dark skies? 40 to 50 an hour. And the crescent Moon sets early." | A thin crescent Moon slides down behind a hill with a cartoon "bye" wave. The sky darkens and more streaks appear. | Wide, static | Narrator / soft "whoop" as Moon sets | 40-50 / HOUR (DARK SKIES) · MOON SETS EARLY, with a counter ticking 40...50 |
| 11 | 0:37-0:43 | 6 s | B | "Peak: December 13 to 14, after midnight. Go wave bye to Pebble's cousins." (+1 s loop tail) | Bulby and the orange character lie on a blanket on a hill, looking up. Streaks rain across the sky; one tiny streak winks at the camera. Tilt up and end on purple starry sky with a streak, matching frame 1's sky for the loop. | Wide, slow tilt up to sky | Narrator / gentle night crickets, soft whooshes | PEAK: NIGHT OF DEC 13-14 · AFTER MIDNIGHT · @XplaneTV |

11 shots, 2 generation requests, 3 reference images.

---

## Prompts

### Ref image 1: Bulby (Nano Banana 2.1, text2image, 1:1)
Character reference sheet, plain light-purple background, full body front view and a close-up of the face. A cute cartoon lightbulb character: round glowing warm-yellow glass bulb head with big friendly black oval eyes and a small smile, grey screw-thread base as a neck, thin black stick-figure arms and legs, wearing blue striped pyjamas. Flat 2D cartoon, bold clean black outlines, simple shapes, soft cel shading. No text.

### Ref image 2: Pebble (Nano Banana 2.1, text2image, 1:1)
Character reference sheet, plain deep-purple background, front view and three-quarter view. A small round lumpy grey-gold space rock with big shiny cartoon eyes and tiny stubby arms, cute and friendly, closed smiling mouth. Flat 2D cartoon, bold clean outlines, simple shapes, orange-gold rim light. No text.

### Ref image 3: orange character (Nano Banana 2.1, text2image, 1:1)
Character reference sheet, plain light-purple background, full body front view. A small round bright-orange cartoon character with big eyes, a cheerful smile and thin black stick-figure arms and legs. Flat 2D cartoon, bold clean black outlines, simple shapes, soft cel shading. No text.

### Segment A (Seedance 2.5 Draft, element2video, 20 s, 9:16, 480p, audio on)
20-second vertical 9:16 animated cartoon, multi-shot. Image 1 is Bulby, Image 2 is Pebble; keep both exactly as in their images.
Bulby: a cute cartoon lightbulb character: round glowing warm-yellow glass bulb head with big friendly black oval eyes and a small smile, grey screw-thread base as a neck, thin black stick-figure arms and legs, wearing blue striped pyjamas. Pebble: a small round lumpy grey-gold space rock with big shiny cartoon eyes and tiny stubby arms, never speaks.
Look: flat 2D cartoon, bold clean outlines, simple shapes, deep purple and indigo starry sky, orange-gold accents, bright yellow meteor streaks. Keep the top third of the frame uncluttered (captions are added later); no subtitles, no captions.
Narrator voice: a friendly, quick, curious young adult voice, clear English, upbeat and slightly playful, brisk Shorts pace. Bulby's voice: a small, bright, slightly squeaky cartoon voice.
0-2s: Hard open, no intro. Medium shot from inside a cosy bedroom: Bulby in pyjamas at the window. A bright yellow streak rips across the deep purple sky behind him, a quick white flash, Bulby's bulb flickers in surprise. Narrator: "Before you sleep on December 13, look up:"
2-7s: The camera pushes out through the window into a starry purple sky full of yellow streaks. A cartoon comet with a dusty tail floats in and a big red X stamps onto it with a thunk. Narrator: "you could see up to 120 shooting stars an hour, but they don't come from a comet. Why?"
7-10s: Fast zoom into deep space: a lumpy grey asteroid wearing a name tag that reads "3200 PHAETHON". Pebble sits on top and waves at the camera. Narrator: "Meet Pebble. He lives on asteroid 3200 Phaethon."
10-14s: Split screen. Left half: a row of small cartoon comets. Right half: the asteroid alone with Pebble, who points proudly at himself. Narrator: "Most meteor showers come from comets. The Geminids? An asteroid."
14-15s: Hard cut to a close-up of Bulby at the window, bulb buzzing, a comic "?!" pops above his head. Bulby: "Wait. An asteroid?"
15-20s: Wide shot in space: the asteroid swings close past a glowing cartoon Sun and grows a thin orange-yellow tail. A small cartoon spacecraft labelled "SOHO" snaps a photo with a camera flash and shutter click. A sticker reading "ROCK COMET?" slaps onto the asteroid. Narrator: "A weird one, with a glowing sodium tail. A 'rock comet'." Hold on the asteroid and sticker for the last second; the narrator is silent.
Sound: narrator and Bulby lines exactly as written, cartoon sound effects (whooshes, thunk, pop, buzz, shutter click, slap), soft space hum. No music.
Avoid: realistic rendering, extra characters, spoken words not in the script.

### Segment B (Seedance 2.5 Draft, element2video, 23 s, 9:16, 480p, audio on)
23-second vertical 9:16 animated cartoon, multi-shot, continuing the same film. Image 1 is Bulby, Image 2 is Pebble, Image 3 is the orange character, Image 4 is a frame from Segment A showing the asteroid, Sun and night-sky style as they were rendered; match that style and colour exactly.
Bulby: a cute cartoon lightbulb character: round glowing warm-yellow glass bulb head with big friendly black oval eyes and a small smile, grey screw-thread base as a neck, thin black stick-figure arms and legs, wearing blue striped pyjamas. Pebble: a small round lumpy grey-gold space rock with big shiny cartoon eyes and tiny stubby arms, never speaks. Orange character: a small round bright-orange cartoon character with big eyes, a cheerful smile and thin black stick-figure arms and legs.
Look: flat 2D cartoon, bold clean outlines, simple shapes, deep purple and indigo starry sky, orange-gold accents, bright yellow meteor streaks. Keep the top third of the frame uncluttered (captions are added later); no subtitles, no captions.
Narrator voice: a friendly, quick, curious young adult voice, clear English, upbeat and slightly playful, brisk Shorts pace.
0-5s: Wide shot: a dotted elliptical orbit loops around the glowing Sun with the asteroid on it. A small chip breaks off with a "tink" and Pebble tumbles away, eyes wide, joining a stream of other little rocks that follow the orbit. Narrator: "Bits break off as it circles the Sun... and one day, Pebble's knocked loose."
5-8s: Earth fills the frame. Pebble dives in head-first with speed lines all around, glowing red then yellow; a cartoon speedometer needle snaps to max with a clack. Narrator: "He hits our sky at about 34 kilometres a second,"
8-12s: Low-angle view from the ground of the purple night sky over rooftops: Pebble becomes one bright yellow streak, followed by a bigger, brighter fireball. Bulby, standing on a rooftop in pyjamas, gasps. Narrator: "and burns up in a bright, often yellow streak."
12-17s: Wide static shot: a thin crescent Moon slides down behind a dark hill, waving a cartoon "bye". The sky darkens and more yellow streaks appear. Narrator: "Dark skies? 40 to 50 an hour. And the crescent Moon sets early."
17-23s: Bulby and the orange character lie side by side on a blanket on a grassy hill, looking up. Yellow streaks rain across the sky; one tiny streak winks at the camera as it fades. Narrator: "Peak: December 13 to 14, after midnight. Go wave bye to Pebble's cousins." Then the camera tilts slowly up and ends on a clean deep purple starry sky with one yellow streak crossing it; the narrator is silent for the final second.
Sound: narrator lines exactly as written, cartoon sound effects (tink, rising roar, clack, sizzle, fireball whoosh, gasp, soft whoop), gentle night crickets in the last shot. No music.
Avoid: realistic rendering, extra characters, spoken words not in the script.

Note on Image 4 in Segment B: taking a frame from Segment A needs the Segment A result. If no frame can be taken in this environment, drop Image 4 and rely on the written descriptions.

---

## Order of work (once generation is approved and credits cover it)

1. Generate ref images 1-3, check them, then Segment A (Draft). Review it.
2. Take a frame from Segment A, generate Segment B (Draft). Review the join at 0:20 (style, Bulby's look, sky colour, voice).
3. Upgrade both Drafts to 1080p using the upgrade each result offers (price shown then).
4. Join A + B in an editor, add captions and @XplaneTV, add an optional single music bed, and check the loop from the last frame back to frame 1.

## Result links

The animated-stills route was approved via the coordinator: 225-credit budget, 255 hard cap, images only. Results are saved in OpenArt project "Personal Project", folder "Xplane - Geminids Short".

| Item | Status | Link | Credits |
|------|--------|------|---------|
| Ref 1: Bulby sheet | Completed, 1600x2848, not yet visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/02179707326491912014becacfaf8a37949eaec3c81397560bf5d_0_1797073274110_7697f7d4.jpeg | 15 |
| Ref 2: Pebble sheet | Completed, 1600x2848, not yet visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/021797073264919f6062c0432612ee8d02c106a4a4450104e04d2_0_1797073272046_58c38545.jpeg | 15 |
| Ref 3: orange character sheet | Dropped (S11 describes it in words) | - | 0 |
| S1 (0:00-0:02) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/021797073547640c4d1375e87394ab549407fb4b34ce52e43fdf9_0_1797073574405_782fe73b.jpeg | 15 |
| S2 (0:02-0:07) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/02179707354897536582de0ab192f8b1710090b8a2fff5cc4fd0b_0_1797073557336_f4e8b98e.jpeg | 15 |
| S3 (0:07-0:10) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/021797073550655a25d9fd8bbdfc574a90b55d3ae211a62af754a_0_1797073576292_f5c192ba.jpeg | 15 |
| S4 (0:10-0:14) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/0217970735516487701a42f23cc3d37ac47a8e8735f343a7998a1_0_1797073580342_ad950e09.jpeg | 15 |
| S5 (0:14-0:15) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/021797073758752682bfa727eaa8ae907bb4f408e14b63d7655c7_0_1797073779512_8834d4e2.jpeg | 15 |
| S6 (0:15-0:20) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/0217970737606748fef509893d762bd38fa7b39384b5467a5db89_0_1797073784790_099d4a59.jpeg | 15 |
| S7 (0:20-0:25) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/02179707376188449d9e4e345fff0a9cbe1dfa11f8e7ca02dba30_0_1797073785575_39ee4d40.jpeg | 15 |
| S8 (0:25-0:28) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/021797073763849fd3ae808d5ba084b55a7f9e1600032cd523e05_0_1797073789727_f015dbaa.jpeg | 15 |
| S9 (0:28-0:32) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/021797074029757f419ea1e39f9dd10a4a699a297e9c9a1daa794_0_1797074057975_abcb1965.jpeg | 15 |
| S10 (0:32-0:37) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/021797074031942d3ceb3d471ce278cd568773b7d71d639e54fc7_0_1797074049412_1c060575.jpeg | 15 |
| S11 (0:37-0:43) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/021797074032664d82d61e1341a38f1d55b18f5893f198b264a70_0_1797074062551_0fce631a.jpeg | 15 |
| Cover (Concept A) | Completed, 1600x2848, not visually checked | https://cdn.openart.ai/openart-ai/production/2026-12/create-image/yU4PTTh2MkaQTJw9r8vq/02179707403354430d072d337ea6fcc7bbfbe2f0c485be219b31f_0_1797074059512_b38b137b.jpeg | 15 |

Credits spent: 210 in total, matching the quote of 15 per image. That is 30 for the sheets and 180 for the stills and cover. The balance went from 1,574 to 1,364. No re-runs were made. The stills have not been visually checked, because this session cannot reach cdn.openart.ai, so a person needs to review them. Up to 2 re-runs (30 credits) remain within the 255 cap.

The two sheets were checked by the coordinator (Bulby: yellow bulb with stick limbs and blue striped pyjamas; Pebble: grey rock with gold flecks, big eyes and orange rim light). S2 and S10 have no characters, so they were made with text2image. Images 1-11 and the cover used a single sheet as Image 1: the Bulby sheet for S1, S5, S9, S11 and the cover, and the Pebble sheet for S3, S4, S6, S7 and S8.
