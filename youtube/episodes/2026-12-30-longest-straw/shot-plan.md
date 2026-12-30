# Shot plan: Can you drink through a 35-foot straw?

**Total OpenArt credits: 0.** Made in Blender (Cycles, code-built 3D scenes), 9:16, 8 shots, 29.4 s planned.

- **Status:** Blender route, in production. **Not uploaded**; uploading needs the owner's explicit OK for this video.
- **Why Blender:** `channel.md` on main has no standing OpenArt budget (PR #1 is unmerged) and no spend is approved for this Short. No OpenArt folder was made and nothing was generated there.
- **Fact-check:** PASS (`factcheck.md`).

## What the AI-video route would cost

Read from `openart_model_cost` on 2026-12-30. Balance: 324 credits. Prices are for one take, with no retries.
Every route includes 9 stills (8 shots + cover). Clip routes need 9 clips, because shot 7 (7.4 s) is longer than one 4-5 s clip.

| Item | Settings | Credits each |
|---|---|---|
| Seedream 5.5 still | text2image, 1K, 9:16 | 9 |
| Vivix W1 clip | image2video, 720p, 5 s, 9:16 | 25 |
| PixVerse V6 clip | image2video, 540p, 5 s, no audio | 50 |
| Veo 3.1 Lite clip | image2video, 720p, 4 s, 9:16, no audio | 80 |
| Veo 3.1 Lite clip | image2video, 1080p, 4 s, 9:16, no audio | 120 |

| Route | Sum | Total | Fits 324? |
|---|---|---|---|
| **Blender (used)** | none | **0** | Yes |
| Animated stills | 9 x 9 | 81 | Yes, 243 left |
| Stills + Vivix W1 | 81 + 9 x 25 | 306 | Yes, 18 left: no room for a clip retry |
| Stills + PixVerse V6 | 81 + 9 x 50 | 531 | No |
| Stills + Veo 3.1 Lite 720p | 81 + 9 x 80 | 801 | No |
| Stills + Veo 3.1 Lite 1080p | 81 + 9 x 120 | 1,161 | No |

## Shots as built

Scenes are in `blender/scenes.py`, small labels in `blender/make_clips.py`, and durations and titles in `edit.json`.
Times are the planned ones. `assemble.py` lengthens a shot if its voiceover runs longer than its duration.
There are no AI prompts; the picture column describes the scene code.

| # | Time | Length | Picture and camera | Title | Small label | Voiceover |
|---|---|---|---|---|---|---|
| 1 | 0:00.0 | 3.5 s | Dusk city. Starts close on the glass, then cranes back to show the full straw beside a three-storey brick building. Water rises a little and drops back. | 35 FT STRAW | At sea level. Height to scale, widths enlarged | This straw is thirty-five feet tall. You can't drink from it. |
| 2 | 0:03.5 | 3.9 s | Glass close-up in a purple studio. Six gold arrows press on the water surface and water climbs the straw. | AIR PUSHES | Source: Scientific American | You don't pull a drink up. You lower the pressure, and air pushes it up. |
| 3 | 0:07.4 | 3.0 s | Wide city view with a height scale in feet. Water climbs and stalls at 7 m (about 23 ft); a gold marker appears. | ~23 FT | One filmed test (Veritasium), not a record | In one test, someone got about twenty-three feet. |
| 4 | 0:10.4 | 3.1 s | Same view with a steel vacuum pump on top. Water stops at 10.1 m, just below the rim; gold marker, then a push in to the top. | ~34 FT LIMIT | Water at sea level. Source: LibreTexts | Even a perfect vacuum stops at about thirty-four. |
| 5 | 0:13.5 | 2.8 s | Macro of the top of the column: bubbles rise and burst, droplets jump. Slow push in. | BOILING, NOT HOT | Near-vacuum, room-temperature water. Illustration | Up there, the water starts to boil, without heat. |
| 6 | 0:16.3 | 2.7 s | Snowy summit at sunset with drifting snow. Water stops about a third of the way up (3.4 m); gold marker. | EVEREST: ~11 FT | Calculated limit, from summit air pressure / Illustration, straw enlarged | On top of Everest? About eleven feet. |
| 7 | 0:19.0 | 7.4 s | Starts at the small straw and building, pulls back to a 116 m redwood, then moves up to the crown. Glowing blue threads climb the trunk; vapour leaves the crown. | ~380 FT | Hyperion redwood, 2019 height: Guinness / Illustration. Water threads not to scale | But this tree lifts water about three hundred eighty feet. Evaporation from its leaves pulls it up in unbroken threads. |
| 8 | 0:26.4 | 3.0 s | Shot 1 in reverse: the water falls and the camera returns to the glass, matching shot 1's opening framing for the loop. | STRAW OR TREE? | none | So what surprised you more: the straw, or the tree? |

**Cover:** one still (`cover` scene), looking up the full straw from low down, with the words "TOO TALL?" added by `blender/cover.py`.

## Sound

- **Effects:** made in code by `blender/sfx.py` from filtered noise and sine waves: rising water, bubbles, pump, wind, whooshes and soft knocks. No samples.
- **Music:** none. `edit.json` lists `sfx.wav` in its `music` field only because that is the background-track slot (volume 0.5).
- **Voice:** Kokoro `am_puck`, speed 1.1, run locally for free. Captions: `word-pop`.
- **Sync check:** effect times are fixed to the planned durations. If the voiceover lengthens a shot, later effects drift; update `DUR` in `sfx.py`.

## Rebuild

Run from this episode folder. `<frames_dir>` is any scratch folder; an interrupted render resumes.

```bash
bash blender/render_all.sh <frames_dir> s1 s2 s3 s4 s5 s6 s7 s8 cover
python3 blender/make_clips.py <frames_dir> clips
python3 blender/sfx.py sfx.wav
python3 ../../../tools/assemble.py edit.json      # writes render/longest-straw-short.mp4
python3 blender/cover.py <frames_dir>/cover/0000.png upload/cover-final.jpg
```
