# Shot plan: How Dangerous Is a Champagne Cork? (Short, 9:16)

**Status: MADE in Blender, 0 credits.** Finished video: `upload/champagne-cork-short.mp4` (31.5 s, 1080x1920, -14.4 LUFS). Not uploaded.
**Why Blender:** There is no "Standing OpenArt budget" in `youtube/channel.md` on main, so no credits may be spent.
OpenArt balance: **324 credits** (checked 2026-12-28).

## Cost comparison (8 shots + cover)
Unit prices from `openart_model_cost` on 2026-12-28 at the default settings shown.

| Route | Unit price | Total | Fits 324? |
|---|---|---|---|
| **Blender (used)** | Local CPU render | **0** | Yes |
| Animated stills | Seedream 5.5, 1K: 9 | 81 | Yes, 243 left |
| Vivix W1 clips | 720p, 5 s: 25, plus 9 stills | 281 | Yes, 43 left |
| PixVerse V6 clips | 540p, 5 s: 50, plus 9 stills | 481 | No |
| Veo 3.1 lite clips | 1080p, 4 s, audio on: 120, plus 9 stills | 1,041 | No |

## Shots
Built in `blender/scenes.py` at 720x1280, 30 fps, upscaled to 1080x1920. Voiceover and facts: `script.md`.

| # | Clip | Visual as built | Title | Label |
|---|---|---|---|---|
| 1 | 3.45 s | Cork just clear of the neck on frame 1, mist and drops, camera rises with it | THE SLOW PART | Slow motion. Illustration |
| 2 | 3.7 s | Caged bottle in ice; ice melts, light goes blue to amber, bar climbs | ~2x PRESSURE | Calculated pressures. Liger-Belair et al. |
| 3 | 4.1 s | Camera flies with the cork, evenly spaced light marks rush past | ~30 MPH (counter) | Measured: ~25 mph at 4 °C, ~34 mph at 18 °C. Liger-Belair 2013 |
| 4 | 4.5 s | Gas parts around the cork and shoots ahead | GAS WINS | Simulated: gas up to 400 m/s, cork ~20 m/s. TU Wien. Illustration |
| 5 | 3.2 s | Bright shock disk between mouth and cork, then it fades | SHOCK WAVE | Filmed at 12,000 fps, 2019 study. Visual: illustration |
| 6 | 3.3 s | Blue haze with white crystals, temperature bar drops | −90 °C (counter) | Gas only. Calculated for a 20 °C bottle, 2019 study. Illustration |
| 7 | 3.2 s | Cork streaks in side-on and freezes as a ring timer closes | 0.05 SECONDS (counter) | Approximate. Rare, but can cost sight. Source: BMJ, 2023 |
| 8 | 5.6 s | Bottle at 45° in an ice bucket; towel settles, bottle turns under it; flute | TWIST THE BOTTLE | Chill to 7 °C. Hold the cork down. Aim 45° away from everyone. Source: AAO |
| Loop | 0.4 s | Whip to shot 1's framing: cork seated, then lifting | | Slow motion. Illustration |

## Changes from the script's visuals
- Shots 1 and 3 fly upward instead of sideways, which suits the vertical frame.
- Shot 2 shows ice around the bottle, not a bucket. Only the two sourced pressures are printed, at the start and the end.
- Speeds, spacing, colours and the size of the shock disk are illustrations, not to scale.

## Sound
`sfx.wav` is made by `blender/sfx.py` from noise and sine waves. No samples and no music.

## Rebuild (run from this episode folder)
1. `bash blender/render_all.sh <frames_dir> s1 s2 s3 s4 s5 s6 s7 s8 loop cover` (skips finished frames)
2. `python3 blender/make_clips.py <frames_dir> clips`
3. `python3 blender/sfx.py sfx.wav <scene start times>`
4. `python3 ../../../tools/assemble.py edit.json`
5. `python3 blender/cover.py <frames_dir>/cover/0000.png upload/cover-final.jpg`
