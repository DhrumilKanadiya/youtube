# Shot plan: 584 million miles without leaving home

**Total OpenArt credits: 0.** Made in Blender (Cycles, code-built 3D scenes), 9:16, 8 shots, 33.1 s final cut, 1080x1920.

- **Status:** MADE in Blender. **Not uploaded**; uploading needs the owner's explicit OK for this video.
- **Why Blender:** `channel.md` on main has no standing OpenArt budget (PR #1 is unmerged) and no spend is approved for this Short. No OpenArt folder was made and nothing was generated there.
- **Fact-check:** PASS (`factcheck.md`).

## What the AI-video route would cost

Default-setting prices from `openart_model_cost` on 2026-12-31, one take each, no retries. Balance: 324 credits. 9 stills (8 shots + cover) and 8 clips.

| Route | Sum | Total | Fits 324? |
|---|---|---|---|
| **Blender (used)** | none | **0** | Yes |
| Animated stills (Seedream 5.5, 9 each) | 9 x 9 | 81 | Yes |
| Stills + Vivix W1 720p 5 s (25 each) | 81 + 8 x 25 | 281 | Yes, 43 left. Shot 1 (5.45 s) would be slowed slightly |
| Stills + PixVerse V6 540p 5 s (50 each) | 81 + 8 x 50 | 481 | No |
| Stills + Veo 3.1 Lite 1080p 4 s (120 each) | 81 + 8 x 120 | 1,041 | No |

## Shots as built

Scenes are in `blender/scenes.py`, small labels in `blender/make_clips.py`, durations and titles in `edit.json`. Voiceover lines are in `script.md`.

| # | Length | Picture and camera | Title |
|---|---|---|---|
| 1 | 5.45 s | Armchair, lamp and rug fly at the camera, stars streaking. Starts close, pulls back and round. | 584 MILLION MI |
| 2 | 4.6 s | Earth spins; gold equator line with bright darts riding it. Slow push in. | 1,000 MPH |
| 3 | 3.0 s | Earth circles the Sun and draws a blue trail. | 67,000 MPH |
| 4 | 3.1 s | Globe over North America; gold arc from New York to Los Angeles (true map positions). | JUST OVER 2 MIN |
| 5 | 4.2 s | Spiral galaxy; gold dot (the Sun) moves along its orbit. | BILLIONS A YEAR |
| 6 | 3.3 s | The Sun moves on while Earth draws a corkscrew away from a START marker. Orbit tilted 60 degrees, so Earth sometimes leads. | NEVER BACK |
| 7 | 4.85 s | Slim three-toed print in cracked mud, low light sweeping round it. | 1 LAP AGO |
| 8 | 4.6 s | Shot 1 in reverse; the last frame meets shot 1's first frame for the loop. | 584M x YOUR AGE |

Simplified on purpose: planet and Sun sizes, the galaxy (procedural, not a photo), the squeezed corkscrew (really about 48 orbit radii per lap), and the speed of every motion.

## Sound

- **Effects:** made in code by `blender/sfx.py` from filtered noise and sine waves. No samples.
- **Music:** none. `edit.json` lists `sfx.wav` in its `music` field only because that is the background-track slot.
- **Voice:** Kokoro `am_puck`, speed 1.1, run locally for free. Captions: `word-pop`.

## Rebuild

Run from this episode folder. `<tex>` and `<frames>` are scratch folders; an interrupted render resumes. `bmng.jpg` is NASA's Blue Marble from the `basemap-data` Python package.

```bash
python3 blender/textures.py <tex> <path/to/bmng.jpg>
bash blender/render_all.sh <tex> <frames> s1 s2 s3 s4 s5 s6 s7 s8 cover
python3 blender/make_clips.py <frames> clips
python3 blender/sfx.py sfx.wav
python3 ../../../tools/assemble.py edit.json      # writes render/584-million-miles-short.mp4
python3 blender/cover.py <frames>/cover/0000.png upload/cover-final.jpg
```
