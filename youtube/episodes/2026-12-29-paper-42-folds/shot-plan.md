# Shot plan: What If You Folded Paper 42 Times? (Short, 9:16)

**Status: MADE in Blender, 0 credits.** Finished video: `upload/paper-42-folds-short.mp4` (34.3 s, 1080x1920, -14.5 LUFS). Not uploaded.
**Why Blender:** there is no "Standing OpenArt budget" in `youtube/channel.md` on main, so no credits may be spent.
OpenArt balance: **324 credits** (checked 2026-12-29).

## Cost comparison (8 shots + cover)
Unit prices from `openart_model_cost` on 2026-12-29 at the default settings shown.

| Route | Unit price | Total | Fits 324? |
|---|---|---|---|
| **Blender (used)** | Local CPU render | **0** | Yes |
| Animated stills | Seedream 5.5, 1K: 9 | 81 | Yes, 243 left |
| Vivix W1 clips | 720p, 5 s: 25, plus 9 stills | 281 | Yes, 43 left |
| PixVerse V6 clips | 540p, 5 s: 50, plus 9 stills | 481 | No |
| Veo 3.1 lite clips | 1080p, 4 s, audio on: 120, plus 9 stills | 1,041 | No |

## Shots
Built in `blender/scenes.py` at 30 fps, finished at 1080x1920. Voiceover and facts: `script.md`.

| # | Clip | Visual as built | Title | Label |
|---|---|---|---|---|
| 1 | 3.3 s | Sheet is already folding on frame 1, then a white column shoots up past the Moon | 42 FOLDS | Thought experiment. Paper about 0.1 mm thick. Not to scale |
| 2 | 8.0 s | Seven folds at true A4 size while the camera moves in; fold eight springs back three times | 1 SHEET, then a counter to 7 FOLDS | 128 layers, about 1.3 cm. A4 sheet, 0.1 mm paper |
| 3 | 3.2 s | Block doubles three times beside a mug about 10 cm tall | 10 FOLDS | 1,024 layers, 10.2 cm. Width not to scale |
| 4 | 2.9 s | Tower doubles beside a snowy peak at sunset; the heights share one scale | 27 FOLDS | 13.4 km vs Everest 8.85 km. Width not to scale |
| 5 | 2.4 s | Tower climbs through the thin blue line at Earth's edge | 30 FOLDS | 107 km. Space line: 100 km (FAI). Not to scale |
| 6 | 3.7 s | Tower stops at 57% of the way to the Moon, just above an orange halfway mark | 41 FOLDS | 219,902 km, 57% of the average distance. Not to scale |
| 7 | 3.9 s | One burst doubles it past the Moon, then the camera drifts in on the tip | 42 FOLDS | 439,805 km vs 384,400 km average (NASA). Not to scale |
| 8 | 6.9 s | Tower thins to a glint; a tissue strip folds beside a roll; back to the flat sheet | REAL RECORD: 12, then YOUR TURN? | Narrower than a typical bacterium. Then: Britney Gallivan, 2002 (Guinness World Records). Illustration: only 5 folds shown |

Shot 8 ends on shot 1's framing with the sheet starting to fold, so the Short loops.

## Changes from the script's visuals
- Shot 1 shows the payoff at once instead of only the sheet and the Moon.
- Shots 6 and 7 are titled 41 FOLDS and 42 FOLDS, so the count never breaks.
- The mountain is a generic peak scaled to Everest's height, not a model of Everest.

## Sound and textures
- `sfx.wav` is made by `blender/sfx.py` from noise and sine waves. No samples and no music.
- Earth: NASA Blue Marble (`bmng.jpg` in the `basemap-data` Python package). Clouds and the Moon's surface are generated illustrations.

## Rebuild (run from this episode folder)
1. `python3 blender/textures.py <tex_dir> <bmng.jpg>`
2. `TEX=<tex_dir> bash blender/render_all.sh <frames_dir> s1 s2 s3 s4 s5 s6 s7 s8 cover` (skips finished frames)
3. `python3 blender/make_clips.py <frames_dir> clips`
4. `python3 blender/sfx.py sfx.wav`
5. `python3 ../../../tools/assemble.py edit.json`
6. `python3 blender/cover.py <frames_dir>/cover/0000.png upload/cover-final.jpg`
