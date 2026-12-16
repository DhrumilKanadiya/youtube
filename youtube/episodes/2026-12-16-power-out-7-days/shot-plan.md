# Shot plan: What If the Power Went Out for 7 Days? (Short, 9:16)

**Status (2026-12-16):** PLAN ONLY. Generation is **not approved**. Nothing has been generated, and no OpenArt folder has been created. Fact-check verdict: PASS WITH FIXES (fixes already in script.md), so generation is not blocked once the owner approves the spend.

## Credits (quoted 2026-12-16 with openart_model_cost, OpenArt Starter, balance 324)

| | Credits |
|---|---|
| Current balance | **324** |
| **Chosen: Tier 2 Budget** (9 Seedream 5.5 stills + 8 Vivix W1 720p clips + 1 Ken Burns shot) | **305** (85 stills + 220 clips). Leaves **19**, enough for 1 clip retake **or** 2 still retakes, not both |
| Tier 1 Premium (9 Seedream 5.5 stills + 9 Veo 3.1 Lite 720p clips) | **1,005** (85 stills + 920 clips). Needs **681 more** than the balance. Within the 1,200-per-Short cap |
| Tier 2 with all 9 shots as Vivix clips | 330. Over the balance by 6, so shot 6 is a Ken Burns still instead |
| Tier 3 Animated stills (9 stills + Ken Burns, plus one Vivix hook clip) | **110** (85 + 25). 85 with no hook clip |

Why Tier 2: it's the best tier the 324 balance covers. Premium is 3x the balance. Tier 2 gives real motion on 8 of 9 shots and keeps the channel's full-AI-video route (channel.md).

### Unit prices (exact configs priced; other settings cost differently, and the final price is set when a job is submitted)

| Model | Mode | Config | Credits |
|---|---|---|---|
| Seedream 5.5 (`byte-plus-seedream-5-5`) | text2image | 1K, 9:16, 1 image | 9 |
| Seedream 5.5 | image2image | 1K, 9:16, 1 image | 13 |
| Seedream 5.5 | text2image | 2K, 9:16 (not used) | 24 |
| Vivix W1 (`vivix-w1`) | image2video | 720p, 9:16, 5 s (minimum length) | 25 |
| Vivix W1 | image2video | 720p, 9:16, 6 s / 9 s | 30 / 45 (5 per second) |
| PixVerse V6 (`pixverseV6`) | image2video | 540p, no audio, 4 s / 5 s | 40 / 50 (not used: one swap pushes Tier 2 to 330, over balance) |
| Veo 3.1 Lite (`veo3-1`, mode lite) | image2video | 720p, 9:16, no audio, 4 / 6 / 8 s | 80 / 120 / 160 |

Vivix W1 has no audio option, so no audio is generated. Veo jobs would use `generateAudio: false`.

## Format and delivery

- Format: shot-plan (b-roll / story). No presenter and **no people or victims in any shot**. One photoreal hero object per shot. Narration and word-pop captions are added in tools/assemble.py.
- Aspect ratio: **9:16 native** for stills and clips, so no video-resize pass is needed.
- Look (every prompt carries this suffix, written out below as STYLE): *photoreal 3D render, Octane/Redshift product-render look, single hero object, soft studio lighting, shallow depth of field, creamy bokeh, cinematic close-up, muted cold blue palette with one warm accent, vertical 9:16 composition, no people, no hands, no text, no logos, no labels, no legible numbers.*
- Stills: Seedream 5.5 text2image 1K 9:16. Shot 6 is image2image from the shot 5 still so the generator matches.
- Clips: Vivix W1 image2video, 720p, 9:16, 5 s (shot 5 at 9 s), start frame = that shot's still. Clips longer than the beat are trimmed in assemble.py.
- **Risk:** Vivix W1 hasn't been used on this channel yet. Once approved, render shot 1 first (25) and check that it looks photoreal before batching the rest. If it looks soft, stop and ask before switching models.
- Save location (when approved): OpenArt project "Personal Project" (PT28NFF51Yd5OvTjQwkb), new folder **"Xplane - Power Out 7 Days"**. **Not created yet.**

## Shots

Total runtime about 42 s (9 shots). Total for the shots: 85 for stills + 220 for clips = 305.

### Shot 1: Light switch (hook), 0:00-0:03, 3 s
- Covers: "You flip the switch. Nothing happens. For seven days." Caption: 7 DAYS
- Still (9): Extreme close-up of a plain white wall light switch on a pale wall at night, toggle in the down position, warm lamp glow washing across the wall from the left, a thin rim of cool moonlight on the switch edge. STYLE.
- Clip (Vivix 5 s, 25): The warm lamp glow on the wall suddenly dies, the room falls to near-dark, only the cool rim light on the switch remains; very slow push-in on the switch. No hands, nothing else moves.
- Assemble: clip, trim to 3 s.

### Shot 2: Fridge thermometer, 0:03-0:07, 4 s
- Covers: "Hour four. Your closed fridge stops keeping food cold." Caption: HOUR 4
- Still (9): Inside a dark, switched-off refrigerator, close-up of a small round analog fridge thermometer hanging on a wire shelf, needle near the edge of the dial, faint cold condensation beads on the glass, dim blue light leaking through the door seal. Dial face has only plain tick marks, no numbers. STYLE.
- Clip (Vivix 5 s, 25): The thermometer needle creeps slowly clockwise; condensation beads gather on the dial glass; slow push-in.
- Assemble: clip, trim to 4 s.

### Shot 3: Melting ice cream tub, 0:07-0:12, 5 s
- Covers: "Day one, a half-full freezer gives up. Day two, a full one." Caption: DAY 1 / DAY 2
- Still (9): A plain unlabeled white ice cream tub on a frosted freezer shelf in the dark, frost on its lid softening, a single drop of melted cream sliding down its side. STYLE.
- Clip (Vivix 5 s, 25): The frost on the lid softens and glistens, the single drip slides slowly down the tub's side; subtle slow push-in.
- Assemble: clip, 5 s.

### Shot 4: Freezing copper pipe, 0:12-0:17, 5 s
- Covers: "At twenty degrees, southern pipes start freezing. Then they can burst." Caption: 20°F
- Still (9): Macro of a copper water pipe under a dark sink cabinet, delicate frost crystals creeping along its surface, a hairline of ice along a joint, cold blue light. Pipe intact, no burst, no water spray. STYLE.
- Clip (Vivix 5 s, 25): Frost crystals slowly grow and creep along the copper pipe toward the camera; slow lateral slide along the pipe. The pipe stays intact.
- Assemble: clip, 5 s.

### Shot 5: Generator in a doorway, 0:17-0:26, 9 s
- Covers: "But the cold isn't the only danger. Your fix can be." + "A generator indoors means carbon monoxide. Carbon monoxide kills more than five hundred Americans each year." Caption: 500+ / YEAR
- Still (9): A compact portable gas generator, plain and unbranded, standing just inside an open house doorway at night, lit hard from one side so most of it sits in deep shadow, a faint grey haze beginning at the exhaust. STYLE.
- Clip (Vivix **9 s**, 45): Opens almost black; side light slowly reveals the generator; a faint grey exhaust haze drifts out across the threshold into the room. Slow push-in. Nobody present.
- Assemble: clip, 9 s. Start on a hard cut from shot 4 (pattern break). Add a fade-up from black over the first 0.5 s in assemble.py if the clip doesn't open dark enough.

### Shot 6: Generator outside at a safe distance, 0:26-0:29, 3 s (Ken Burns still, no clip)
- Covers: "Keep it at least twenty feet from doors and windows." Caption: 20 FT
- Still (image2image from the shot 5 still, 13): The same generator now outside on wet ground at night, sharp in the foreground; far behind it a house window glows warm, soft and out of focus, clearly distant. STYLE.
- Assemble: still, motion `zoom_out` (pull-back that shows the distance), 3 s. Upgrade to a Vivix clip (+25) only if credits are added.

### Shot 7: Iced power line, 0:29-0:33, 4 s
- Covers: "Texas, February twenty twenty-one. About four and a half million customers lost power." Caption: FEB 2021 / ~4.5M
- Still (9): Low-angle close-up of the top of a wooden utility pole with a thick coat of clear ice on the crossarm and a sagging iced power line, icicles glittering against a dark winter sky. No houses in focus, no signs. STYLE.
- Clip (Vivix 5 s, 25): Fine snow drifts past, the ice glitters, the iced line sways very slightly; slow upward tilt.
- Assemble: clip, trim to 4 s.

### Shot 8: Kitchen tap, 0:33-0:37, 4 s
- Covers: "Then water was disrupted for more than fourteen million people." Caption: 14M+
- Still (9): Close-up of a chrome kitchen tap in a dim kitchen, one last water drop forming at the spout, cold window light behind. STYLE.
- Clip (Vivix 5 s, 25): The last drop falls from the spout, then nothing more comes; the tap stays dry and still. Slow push-in.
- Assemble: clip, trim to 4 s.

### Shot 9: Candle on a windowsill, then lights return, 0:37-0:42, 5 s
- Covers: "Two hundred forty-six people died." (calm, held) + "What would you do first? Comment." Caption: 246, then none
- Still (9): A single white candle burning on a frosty windowsill at night, still flame, dark neighbourhood beyond the glass in deep soft focus. Calm and respectful mood. No people, no hospital imagery. STYLE.
- Clip (Vivix 5 s, 25): The candle flame burns steadily, completely still; camera static. After about two seconds, out-of-focus house lights in the background come back on one by one as warm bokeh.
- Assemble: clip, 5 s (the 246 line over the held candle, then the CTA as the lights return), then the Xplane end card.

## Running totals

| Item | Count | Credits |
|---|---|---|
| Seedream 5.5 text2image 1K 9:16 | 8 | 72 |
| Seedream 5.5 image2image 1K 9:16 (shot 6) | 1 | 13 |
| Vivix W1 720p 9:16 5 s (shots 1, 2, 3, 4, 7, 8, 9) | 7 | 175 |
| Vivix W1 720p 9:16 9 s (shot 5) | 1 | 45 |
| **Total (Tier 2)** | | **305** |

Premium breakdown, for comparison: Veo 3.1 Lite 720p 9:16, no audio, with durations rounded up to Veo's 4/6/8 s. Shots 1, 2, 6, 7, 8 at 4 s (5 x 80 = 400), shots 3, 4, 9 at 6 s (3 x 120 = 360), shot 5 at 8 s (160, slowed to 9 s). Clips 920 + stills 85 = **1,005**.

## Results

None yet. Generation is not approved. Record each still and clip link here once it's generated.
