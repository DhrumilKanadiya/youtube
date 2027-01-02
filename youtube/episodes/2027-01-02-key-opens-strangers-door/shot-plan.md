# Shot plan: your key could probably open a stranger's door

**Total OpenArt credits: 0.** Made in Blender (Cycles, code-built 3D scenes), 9:16, 8 shots, 32.15 s planned.

- **Status:** MADE in Blender. Final cut 32.2 s, 1080x1920. **not uploaded**. Uploading needs the owner's explicit OK for this video.
- **Why Blender:** `channel.md` on main has no standing OpenArt budget (PR #1 is unmerged) and no spend is approved for this Short. No OpenArt folder was made and nothing was generated there.
- **Fact-check:** PASS. The "Must hold downstream" list in `factcheck.md` applies to the picture, titles, labels and cover.

## What the AI-video route would cost

Prices from `openart_model_cost` on 2027-01-02 at the settings shown, 9:16 (PixVerse follows the still's shape), one take each, no retries. Balance: **174 credits**. It was 324 on 2027-01-01; this project did not spend the difference, and the cause is unknown.

9 stills and 9 clips: one per shot, two for shot 4. Shot 8's opening fade would reuse the end of shot 7's clip, reversed. The cover would reuse shot 1's still.

| Route | Sum | Total | Fits 174? |
|---|---|---|---|
| **Blender (used)** | none | **0** | Yes |
| Animated stills (Seedream 5.5 1K, 9 each) | 9 x 9 | 81 | Yes, 93 left |
| Stills + Vivix W1 720p 5 s (25 each) | 81 + 9 x 25 | 306 | No, 132 short |
| Stills + PixVerse V6 540p 5 s, no audio (50 each) | 81 + 9 x 50 | 531 | No, 357 short |
| Stills + Veo 3.1 Lite 1080p 4 s, no audio (120 each) | 81 + 9 x 120 | 1,161 | No, 987 short |

A mix also fits: 9 stills plus 3 Vivix clips is 156, leaving 18. Shot 5 (5.6 s) would be slowed about 12% from a 5 s clip; with Veo's 4 s clips, shots 2, 5 and 7 would all need slowing.

## Shots as built

Scenes are in `blender/scenes.py`, lengths in its `DUR`. Shots 4 and 8 are two parts each (`s4a` + `s4b`, `s8a` + `s8b`), joined by `make_clips.py`. Each shot covers the voiceover line with its number in `script.md`, which also holds the small on-screen labels.

| # | Length | Picture and camera | Title |
|---|---|---|---|
| 1 | 3.3 s | Brass key, already moving, slides into a front-door lock and turns. Slow push in. | STRANGER'S DOOR? |
| 2 | 4.6 s | Cutaway lock, no key. Five pin stacks; a small ripple shows the springs are live. Slide along them. | 5 PINS |
| 3 | 2.9 s | Key slides in, pins ride its cuts and settle; a glowing line draws along the cylinder's edge. Push in. | ALL 5 LINE UP |
| 4 | 3.7 s | a (1.05 s): cylinder turns with the key. b (2.65 s): wrong key; the red fourth stack blocks, and the cylinder nudges but stops. Push in on it. | 1 WRONG = SHUT |
| 5 | 5.6 s | Pull back from one hanging key to a wall of them; a wave of glints runs outwards. | ~10,000 PATTERNS |
| 6 | 3.1 s | Camera rises from street level over an evening town reaching the horizon. | ~150M HOMES |
| 7 | 4.85 s | Town dims. Two far-apart houses light up in turn, each under an identical key turning in sync. Slow drift. | A MATCH? |
| 8 | 4.1 s | a (1.7 s): far house and key fade into the crowd. b (2.4 s): key floats to the door lock, ending on shot 1's first frame for the loop. | ONE OF A KIND? |

**Simplified on purpose:**
- **Lock:** our own unbranded, simplified model, cut in half to show the pins. Not a real product's measurements.
- **Key cuts:** invented, not copied from a real key. No cut numbers are shown.
- **Shot 5:** the wall repeats 54 key shapes. It is not 10,000 different keys.
- **Shots 6 to 8:** the houses stand for many homes; they are not a literal count.
- **Shots 7 and 8:** the highlighted far house and its key are drawn larger than true scale so they show on a phone. Both floating keys are far bigger than a real key beside a house.

## Sound

- **Effects:** `sfx.wav`, made in code by `blender/sfx.py`. No samples.
- **Music:** none.
- **Voice:** Kokoro `am_puck`, speed 1.1, run locally for free. Captions: `word-pop`.

## Rebuild

Run from this episode folder. `<frames>` is a scratch folder; an interrupted render resumes.

```bash
bash blender/render_all.sh <frames> s1 s2 s3 s4a s4b s5 s6 s7 s8a s8b cover
python3 blender/make_clips.py <frames> clips
python3 blender/sfx.py sfx.wav
python3 ../../../tools/assemble.py edit.json
python3 blender/cover.py <frames>/cover/0000.png upload/cover-final.jpg
```
