# Script: What If the Power Went Out for 7 Days? (Short)

- Format: **what-if** (youtube/formats.md): scenario in the first 8 words, escalate every 10-15s, end on the real case, CTA "What would you do first? Comment."
- Target: 30-45 seconds. Spoken words: **112** (about 45s at 150 wpm; about 41s at a brisk 165 wpm Shorts read).
- Style: photoreal 3D render, one hero object per shot, soft studio light, shallow depth of field, slow push-ins. Captions are word-pop (1-2 words, white bold). Digits for captions are shown in brackets; the voiceover reads the spelled-out words.
- Sources: every number comes from research.md section 3 (all marked usable). Nothing comes from the "Not verified" list (cell-tower battery, house cooling rate, exact outage days).

## Hook options (UNSCORED)

The yt-script `hookscore.py` scorer was not run, because auto mode blocked running the downloaded script. These hooks are ranked by hand against the what-if rules: scenario in the first 8 words, a stranger hooked in 2 seconds, and the open question it creates.

| # | Formula | Hook | Notes |
|---|---|---|---|
| 1 | The Direct Address + The Clock | **"You flip the switch. Nothing happens. For seven days."** | Scenario lands in 4 words, and the clock ("seven days") opens the loop. It matches the title and the shot of a dead light switch. **CHOSEN** |
| 2 | The Clock | "Your power just went out. Your fridge has four hours." | Strong runner-up, with a concrete deadline in 2 seconds. Its weakness is that the fridge fact gets spent in the hook. |
| 3 | Contrarian Flip | "In a blackout, the cold is not what you should fear most." | Good curiosity, but it gives away the twist and doesn't open on the scenario. |
| 4 | The Question | "What fails first when your power is out for a week?" | Clear, but it's a question instead of tension, so a stranger can swipe. |
| 5 | The Warning | "Your house is about to fail, one object at a time." | Strong angle line, but abstract with no clock. It could work as on-screen text. |

Why #1: the what-if rule asks for the scenario in the first 8 words, and #1 delivers it in 4 with a built-in countdown, which the timeline then pays off.

## Spoken script with visuals

| Time | Spoken line (voiceover) | Caption digits | VISUAL (one photoreal hero object) |
|---|---|---|---|
| 0:00-0:03 | You flip the switch. Nothing happens. For seven days. | 7 DAYS | Close-up of a white wall light switch, a finger flicks it, nothing. The room's glow dies and the switch sits in near-dark, rim-lit. |
| 0:03-0:07 | Hour four. Your closed fridge stops keeping food cold. | HOUR 4 | Fridge door seal in the dark, with a small fridge thermometer inside creeping toward 40°F. Slow push-in. |
| 0:07-0:12 | Day one, a half-full freezer gives up. Day two, a full one. | DAY 1 / DAY 2 | Ice cream tub on a freezer shelf, frost softening, one drip sliding down the side. |
| 0:12-0:17 | At twenty degrees, southern pipes start freezing. Then they can burst. | 20°F | Copper pipe under a sink, frost crystals creeping along it in macro. No burst shown, just a hairline of ice. |
| 0:17-0:20 | But the cold isn't the only danger. Your fix can be. | | Pattern break: hard cut to black, then a portable generator slowly revealed in a doorway, lit from one side. |
| 0:20-0:26 | A generator indoors means carbon monoxide. Carbon monoxide kills more than five hundred Americans each year. | 500+ / YEAR | Same generator, a faint grey haze drifting from the exhaust across the threshold. No people. |
| 0:26-0:29 | Keep it at least twenty feet from doors and windows. | 20 FT | Generator sits outside on wet ground, far from a glowing window in soft focus. Camera pulls back to show the distance. |
| 0:29-0:33 | Texas, February twenty twenty-one. About four and a half million customers lost power. | FEB 2021 / ~4.5M | Single hero object: a utility pole with an iced-over power line, frost glittering. No houses in focus, no people. |
| 0:33-0:37 | Then water was disrupted for more than fourteen million people. | 14M+ | Kitchen tap, one last drip falling, then nothing. |
| 0:37-0:39 | Two hundred forty-six people died. | 246 | Calm, held shot: a single candle burning on a windowsill, still air. No victims, no bodies, no hospital imagery. VO read slow and level, not dramatic. |
| 0:39-0:42 | What would you do first? Comment. | | Window: neighborhood lights flick back on one by one, softly out of focus. Xplane end card. |

**Read-only voiceover (112 words):**

You flip the switch. Nothing happens. For seven days.
Hour four. Your closed fridge stops keeping food cold.
Day one, a half-full freezer gives up. Day two, a full one.
At twenty degrees, southern pipes start freezing. Then they can burst.
But the cold isn't the only danger. Your fix can be.
A generator indoors means carbon monoxide. Carbon monoxide kills more than five hundred Americans each year.
Keep it at least twenty feet from doors and windows.
Texas, February twenty twenty-one. About four and a half million customers lost power.
Then water was disrupted for more than fourteen million people.
Two hundred forty-six people died.
What would you do first? Comment.

## CTA

"What would you do first? Comment." This is the what-if format CTA, spoken over the end card. Pin a comment with the CDC generator rule (keep it outside, at least 20 ft from doors, windows and vents).

## Fact map (every number to its research.md source)

| Line | Number | research.md fact | Note |
|---|---|---|---|
| Fridge | 4 hours | #1 FoodSafety.gov: about 4 hours if the door is kept closed | "closed" keeps the condition |
| Freezer | 24 h half-full / 48 h full | #2 FoodSafety.gov, if you don't open the door | "Day one / Day two" = 24 h / 48 h |
| Pipes | 20°F, southern homes | #4 DOE citing Weather.com: issues start at about 20°F; risk of the pipe exploding | "can burst" not "will" |
| CO | more than 500 Americans/year; 20 ft | #5 CDC | CO deaths are all causes, not generators only. The line now names carbon monoxide outright (fact-check fix) |
| Texas customers | about 4.5 million (sourced 4.4-4.5 million at the worst point, Feb 16) | #6 NPR | "about" covers the 4.4-4.5 range, matching the research brief's "about 4.5 million" |
| Water | more than 14 million people (1,000+ systems) | #7 NPR, Feb 19, 2021 | |
| Deaths | 246 (77 counties, mostly hypothermia) | #8 NPR, Jan 3, 2022 | Said calmly, with no victims on screen |

Not used: the home-phone backup of 8-24 hours (fact #3, cut for length), the Winter Storm Fern 800,000 figure, and all unverified items.

## Flags

- The timeline days ("Day one", "Day two") come straight from the 24 h / 48 h freezer figures. The pipe and generator beats carry no day number on purpose, because research.md gives no sourced timing for them.
- The hook scorer was not run (blocked). The hooks are hand-ranked and labeled unscored.
- No `~/.claude/youtube/voice.md` exists, so the voice follows channel.md: curious, slightly dramatic, second person.
