# Shot plan: how thick must spider silk be to lift a car?

**Total OpenArt credits: 0.** Made in Blender (Cycles, code-built 3D scenes), 9:16, 8 shots, 30.9 s final cut, 1080x1920.

- **Status:** MADE in Blender. Final cut 30.9 s, 1080x1920. **Not uploaded**; uploading needs the owner's explicit OK for this video.
- **Why Blender:** `channel.md` on main has no standing OpenArt budget (PR #1 is unmerged) and no spend is approved for this Short. No OpenArt folder was made and nothing was generated there.
- **Fact-check:** see `factcheck.md`; its "Must hold downstream" list applies to the picture, titles and cover.

## What the AI-video route would cost

Prices from `openart_model_cost` on 2027-01-01 at the settings shown, 9:16 (PixVerse follows the still's shape), one take each, no retries. Balance: 324 credits. 9 stills and 9 clips: one per shot, two for shot 7 (spool, then cloth). The cover would reuse shot 1's still.

| Route | Sum | Total | Fits 324? |
|---|---|---|---|
| **Blender (used)** | none | **0** | Yes |
| Animated stills (Seedream 5.5 1K, 9 each) | 9 x 9 | 81 | Yes, 243 left |
| Stills + Vivix W1 720p 5 s (25 each) | 81 + 9 x 25 | 306 | Yes, 18 left: no room for retakes |
| Stills + PixVerse V6 540p 5 s, no audio (50 each) | 81 + 9 x 50 | 531 | No |
| Stills + Veo 3.1 Lite 1080p 4 s, no audio (120 each) | 81 + 9 x 120 | 1,161 | No |

Shots over 5 s: shot 5 (5.35 s) would be slowed about 7%; shot 7 (5.8 s) is the one split into two clips. With Veo's 4 s clips, shots 1, 5 and 6 would all need slowing (shot 5 by about a third).

## Shots as built

Scenes are in `blender/scenes.py` (`s1` to `s8`). Voiceover lines are in `script.md`; each shot covers the line with its number.

| # | Length | Picture and camera | Title |
|---|---|---|---|
| 1 | 4.3 s | Car hangs nose-up from one golden cord, turning slowly. Slow push in and round. | HOLDS A CAR? |
| 2 | 3.25 s | Macro: scaly brown hair beside a thin golden strand. Camera slides up along them, easing back. | 1/15 OF A HAIR |
| 3 | 2.85 s | Copper "1 CENT" coin (our own design) turns on one strand; a glint runs up it. Slow push in. | ABOUT 1 PENNY |
| 4 | 2.8 s | Loose strands zip together from the bottom up into one twisted cord. Push in. | ~1,000,000 |
| 5 | 5.35 s | Cord beside a yellow pencil, with 4.7 mm then 7 mm markers. Rises to near top-down, then tilts lower. | ~4.7 MM |
| 6 | 4.4 s | Under a fixed beam, the cord stretches 27% and the car sinks between two dashed lines. Slow, no bounce. | STRETCHES ~27% |
| 7 | 5.8 s | Nearly empty spool; camera pulls back and up as a golden cloth unrolls behind it. | 1M+ SPIDERS |
| 8 | 2.1 s | Low angle under the car, drifting back to shot 1's opening framing for the loop. | WOULD YOU? |

**To scale:** hair and strand widths (70 : 4.86 micrometres, shot 2); cord and pencil (4.7 : 7 mm, shot 5). The pencil is drawn 7 mm corner to corner, its full visible width from above.

**Simplified on purpose:**
- Car shots (1, 6, 8): the cord is drawn about 5x too thick so it shows on a phone; the cover's is nearly 7x.
- Shot 3: the strand is far too thick (about 35x) next to the coin.
- Shot 4: 520 strands stand for roughly a million, and the bundle is not to scale.
- Shot 6: the cord lengthens but is not drawn getting thinner.
- The car is our own design, not a real model. The cloth's pattern is ours, not a copy of the 2009 textile.

## Sound

- **Effects:** `sfx.wav`, made in code by `blender/sfx.py` from noise and sine waves. No samples.
- **Music:** none. `edit.json` lists `sfx.wav` in its `music` field only because that is the background-track slot.
- **Voice:** Kokoro `am_puck`, speed 1.1, run locally for free. Captions: `word-pop`.

## Rebuild

Run from this episode folder. `<frames>` is a scratch folder; an interrupted render resumes.

```bash
bash blender/render_all.sh <frames> s1 s2 s3 s4 s5 s6 s7 s8 cover
python3 blender/make_clips.py <frames> clips
python3 blender/sfx.py sfx.wav
python3 ../../../tools/assemble.py edit.json
python3 blender/cover.py <frames>/cover/0000.png upload/cover-final.jpg
```
