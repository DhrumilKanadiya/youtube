# Shot plan: All of Earth's water vs the Sun (Short, 9:16)

**Status: Blender render, 0 credits.** Rendering in progress on 2026-12-27. No OpenArt generation is approved, and nothing has been spent.
Why Blender: there is no "Standing OpenArt budget" in `youtube/channel.md` on main, so the video is made for free by code.
OpenArt balance: **324 credits** (checked 2026-12-27).

## Cost comparison (8 shots + cover)
Unit prices quoted by `openart_model_cost` on 2026-12-27, all at 9:16. Paid routes include 9 stills (81 credits).

| Route | Settings and unit price | Sum | Total | Fits 324? |
|---|---|---|---|---|
| **Blender (used)** | Local CPU render | - | **0** | Yes |
| Animated stills | Seedream 5.5, 1K: 9 each | 9 x 9 | 81 | Yes, 243 left |
| Vivix W1 clips | 720p, 5 s: 25 each | 81 + 8 x 25 | 281 | Yes, 43 left; shot 6 (5.9 s) would be slowed to fit |
| Veo 3.1 lite, all 4 s | 720p, audio off: 80 each | 81 + 8 x 80 | 721 | No |
| Veo 3.1 lite, 4 s + 6 s | 6 s: 120 each, for shots 6-8 | 81 + 5 x 80 + 3 x 120 | 841 | No |

Paid tiers are unused, so no prompts are written; if one is approved, base them on the Visual column below.

## Shots
Visuals are as built in `blender/scenes.py`: 720x1280, 30 fps, 33.0 s total. VO, titles and labels come from `script.md`.

| # | Clip | VO | Visual as built | Title | Label |
|---|---|---|---|---|---|
| 1 | 3.55 s | All of Earth's water is falling into the Sun. Does it go out? | Glassy ball drops away toward a huge golden Sun; camera follows | ALL EARTH'S WATER | Not to scale |
| 2 | 3.3 s | That's every ocean, lake and ice cap in one ball. | Starts close on the ball, pulls back and arcs to show it above a slowly turning dry Earth | 1,385 KM WIDE | Source: USGS. Sizes to scale |
| 3 | 3.3 s | But the Sun is a thousand times wider. | Starts close on the ball at the Sun's edge, pulls back fast until the whole Sun fits; white ring marks the ball | 1,000x WIDER | Sizes to scale. Our calculation |
| 4 | 3.8 s | Dropped from Earth's distance, it falls for sixty-five days. | Ball leaves dry Earth for a distant Sun on a free-fall curve, trailing a thin blue path line | DAY 65 (counter 0 to 65) | Starts at a standstill. Our calculation. Not to scale |
| 5 | 3.4 s | It hits at over six hundred kilometers every second. | Camera rides behind the ball as the surface rushes up; orange streaks, growing shake | 616 KM/S | Our calculation. Visual: illustration |
| 6 | 5.9 s | That doesn't cool the Sun. The crash carries about as much energy as the Sun makes in eight days. | One local flash at 0.25 s, then a small spreading, fading ring; rest of the disc unchanged; slow pull-back | ~8 DAYS OF SUN ENERGY | Impact energy: our calculation. Flash: illustration |
| 7 | 4.75 s | And the Sun isn't a fire. It's fusion, deep in the core. Water can't smother it. | Sun with one eighth cut away, coloured layers, pulsing white-gold core; push in | NOT FIRE. FUSION. | Source: NASA. Not to scale |
| 8 | 5.0 s | So the Sun keeps shining. Earth is left bone dry. What should we drop in next? | Calm Sun behind a turning dry Earth; ball falls past in the last 0.62 s for the loop | WHAT NEXT? | Illustration |

## Scale notes
- **Shots 2 and 3 use true sizes** (1 unit = 1,000 km): ball radius 692.5 km, Earth 6,371 km, Sun 695,700 km.
- Shot 2: the ball ends about 18% nearer the camera than Earth's centre, so it looks about 22% too large (Earth looks ~7.5 balls wide, not 9.2). **Check before keeping the "Sizes to scale" label.**
- Shot 3: ball and Sun's edge are about equally far from the camera. The ball ends under one pixel wide, so the **ring marks it**; the ring is a marker, not to scale.
- Shot 4: the ball is **drawn enlarged as it recedes** (up to 4.2x) so it stays visible. Distances and sizes are not to scale.
- Shots 1 and 5-8 are illustrations. The look of the crash in shot 6 is unknown, not simulated physics.

## Not in scenes.py: add in the clip or edit step
- Shot 4 day counter, matched to the ball: it reaches day 65 at 95% of the clip (3.6 s).
- Shot 5 cut to black for 3 frames at contact.
- Small labels (`make_clips.py`); titles, voice and captions (`tools/assemble.py`).

## Rebuild (run from this episode folder)
1. `python3 blender/textures.py <tex_dir> <dir with bmng.jpg and etopo1.jpg>` (create `<tex_dir>` first).
2. `bash blender/render_all.sh <tex_dir> <frames_dir> s1 s2 s3 s4 s5 s6 s7 s8` (skips finished frames).
3. `python3 blender/make_clips.py <frames_dir> clips`. **Not in this folder yet:** needs this Short's labels, the counter and 30 fps input.
4. `python3 ../../../tools/assemble.py edit.json` (also still to write). It slows a clip if its voice line runs longer.

## Texture sources
- Dry Earth: NASA Blue Marble (`bmng.jpg`) and NOAA ETOPO1 (`etopo1.jpg`) from the `basemap-data` Python package, recoloured by code. Illustration.
- Sun surface, corona and layers: procedural, made by code, not a photo.
