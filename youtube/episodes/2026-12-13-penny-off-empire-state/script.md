# Script: Can A Penny Dropped From The Empire State Building Kill You?

- Episode folder: `youtube/episodes/2026-12-13-penny-off-empire-state/`
- Format: **what-if** (formats.md), YouTube Short, 9:16, English
- Target runtime: **40 s** (8 shots, 4-6 s each)
- Narration only, no character voices. Curious, slightly dramatic delivery.
- Visual style: photoreal 3D render (Angelo Motion look). One hero object per shot, soft studio lighting, shallow depth of field, one smooth camera move or one simple action. Every shot is designed as a single 5-second image-to-video clip.
- Captions: `word-pop` (1-2 words at a time, white bold, soft shadow, lower-middle, no colour highlight). Numbers are spelled out in the spoken line and shown as digits in captions.
- No readable text inside any generated image (gauges have blank, unmarked dials; no signs or logos). All numbers reach the viewer through narration and captions only.

---

## Hooks (yt-script method: 5 formulas, scored with hookscore.py)

Scored with `hookscore.py` from Jakeschincariol/youtube-agent-skill at commit a2feb21. The scorer's own classifier tagged most of these "The Question" because they end in "?"; the formula column shows the intended formula.

| # | Intended formula | Hook | Score |
|---|---|---|---|
| 1 | **The Question** | **You drop one penny off the Empire State Building. Before it lands, what could it do to someone below?** | **61 WORKABLE** (spec 52, address 76, stakes 48, curiosity 76, brevity 100) |
| 2 | The Statistic | You drop one penny from 1,454 feet. Without air, it would hit at 208 mph. But what happens with air? | 60 WORKABLE (spec 90, stakes 36) |
| 3 | The Warning | You drop one penny off the Empire State Building. Could someone below die? Why not? | 59 WORKABLE |
| 4 | Contrarian Flip | Everyone says a penny off the Empire State Building can kill you. Why is that wrong? | 42 WEAK |
| 5 | The Deadline | The U.S. no longer makes pennies. But could one dropped off the Empire State Building kill you? | 42 WEAK |

Note: a variant of #1 ending "...what could it do to you?" scored 64, but it was rejected because it doesn't make sense: "you" are the one dropping the penny, not the person below.

**Winner: #1 (61).** It opens on the scenario in the first 8 words, as the what-if rule requires. It confirms the title. It leaves the danger question open for the viewer. The runner-up (#2) gives away the 208 mph number too early, and that weakens the shot 3 escalation.

---

## Script (beat by beat)

Spoken word count: about 98 words in 40 s (about 147 wpm, comfortable for word-pop captions).

### Shot 1 | 0:00-0:04 (4 s) | HOOK, part 1
**VO:** "You drop one penny off the Empire State Building."
**Captions:** YOU DROP / ONE PENNY / OFF THE / EMPIRE STATE / BUILDING
[VISUAL: Macro of a shiny copper Lincoln penny spinning on its edge on a glossy black studio surface. Warm key light and a crisp rim light, shallow depth of field, dark background. Slow push-in as the coin spins. No text, no hands.]

### Shot 2 | 0:04-0:08 (4 s) | HOOK, part 2 (open loop)
**VO:** "Before it lands, what could it do to someone below?"
**Captions:** BEFORE / IT LANDS / WHAT COULD / IT DO / TO SOMEONE / BELOW?
[VISUAL: The penny resting flat on the edge of a weathered limestone parapet, high above a soft-focus Manhattan street grid far below in hazy morning light. Single slow camera tilt down past the edge of the stone to reveal the long drop. No people, no signs, no logos.]

### Shot 3 | 0:08-0:13 (5 s) | ESCALATION: the scary number
**VO:** "With no air, it would hit at about two hundred eight miles per hour."
**Captions:** WITH NO AIR / IT WOULD HIT / AT ABOUT / 208 MPH
[VISUAL: A chrome analog gauge with a blank, unmarked black dial (no numerals) in a dark studio, lit by a single hard spotlight. Its red needle sweeps smoothly all the way to the far right and quivers there. Slow orbit around the gauge.]

### Shot 4 | 0:13-0:19 (6 s) | PATTERN BREAK: the flip
**VO:** "But a penny weighs two and a half grams. After about fifty feet, it stops speeding up."
**Captions:** BUT A PENNY / WEIGHS / 2.5 GRAMS / AFTER ABOUT / 50 FEET / IT STOPS / SPEEDING UP
[VISUAL: The penny resting on one pan of a small antique brass balance scale on a white seamless studio backdrop, soft diffused light. The pan dips very slightly under the coin's tiny weight. Slow lateral dolly. No digital display, no text.]

### Shot 5 | 0:19-0:24 (5 s) | PAYOFF: the real speed
**VO:** "It flutters like a leaf. About twenty-five miles per hour, says one physicist."
**Captions:** IT FLUTTERS / LIKE A LEAF / ABOUT / 25 MPH / SAYS ONE / PHYSICIST
[VISUAL: Slow-motion shot of the penny floating in midair against a soft blue-grey gradient backdrop, gently rocking side to side as it drifts slowly downward, with faint translucent air wisps curling around its rim. Camera tracks down with it. Simple gentle motion, no fast tumbling.]

### Shot 6 | 0:24-0:29 (5 s) | PAYOFF, then a new open loop
**VO:** "It would sting. It would not kill. And it may never reach you."
**Captions:** IT WOULD / STING / NOT / KILL / AND IT MAY / NEVER / REACH YOU
[VISUAL: Close-up of a plain navy baseball cap (no logo) on a studio table, under soft top light. The penny drops lightly onto the brim, makes one tiny bounce and settles flat. Locked-off camera with a subtle push-in. No person, no head.]

### Shot 7 | 0:29-0:34 (5 s) | TWIST (the real-life test)
**VO:** "MythBusters found updrafts push it back onto the building's lower roofs."
**Captions:** MYTHBUSTERS / FOUND / UPDRAFTS / PUSH IT BACK / ONTO THE / LOWER ROOFS
[VISUAL: The penny lying on a flat, weathered stone setback roof of an Art Deco skyscraper. Faint dust motes drift upward in a soft swirl of air. The camera slowly cranes up and back, revealing the tall stone facade rising above. Golden hour light, no people, no signage.]

### Shot 8 | 0:34-0:40 (6 s) | SAFETY LINE + CTA
**VO:** "Please don't throw things off buildings. What should we drop next? Comment."
**Captions:** PLEASE / DON'T THROW / THINGS OFF / BUILDINGS / WHAT SHOULD / WE DROP / NEXT? / COMMENT
[VISUAL: The penny standing upright on a small matte-black pedestal against a deep purple/indigo backdrop with a warm orange-gold rim light (brand colours). Slow push-in toward the coin's face, ending on a clean close-up. No text in the image.]

---

## Runtime and shot check
- 8 shots: 4 + 4 + 5 + 6 + 5 + 5 + 5 + 6 = **40 s** (inside 38-42 s)
- Every shot is 4-6 s with one hero object: penny, parapet + penny, gauge, scale + penny, falling penny, cap + penny, setback roof + penny, pedestal + penny
- Escalation every 5-10 s: scary 208 mph (0:08), flip (0:13), real speed (0:19), "may never reach you" open loop (0:24), MythBusters twist (0:29)
- Hook lands in the first 2 seconds ("You drop one penny...")

## Fact sources (all from research.md)
| Line | Fact | Source in research.md |
|---|---|---|
| Shot 3 | about 208 mph with no air | Fact 3, Live Science |
| Shot 4 | 2.5 g penny | Fact 1, U.S. Mint |
| Shot 4 | terminal velocity after about 50 ft | Fact 4, Scientific American (Bloomfield) |
| Shot 5 | flutters like a leaf, about 25 mph, credited to a physicist (Louis Bloomfield, UVA) | Facts 4-5, Scientific American |
| Shot 6 | stings, doesn't kill (impact under 1 ft-lb, "just hurts a little") | Fact 6, HowStuffWorks (energy line only, not its ~100 mph figure) |
| Shot 7 | MythBusters: updrafts and lower setbacks keep it from the street | Fact 7 (no MythBusters speed quoted) |

## Flags (unverified or soft)
- **208 mph:** Live Science doesn't say which drop height the figure assumes (antenna tip 1,454 ft vs. a lower floor), so the script gives no height and says "about".
- **MythBusters finding:** it's backed by the Apple TV episode listing plus a secondary forum summary (Straight Dope). The script states only the qualitative result and hedges with "may never reach you". Before publishing, ideally confirm against the episode itself.
- **"Back onto the building's lower roofs":** this simplifies "updrafts and setbacks of the lower floors". It's a fair reading of research.md, but the exact wording is ours.
- **Shot 2:** the real 86th-floor deck has safety fencing. The parapet is a stylised render, not a claim about how the deck looks.

## Not used (for title, description or pinned comment)
- The U.S. Mint struck its last circulating penny on Nov 12, 2025 (232 years of production, 3.69 cents each to make). It doesn't fit in 40 s of narration without pushing the pace past about 190 wpm, so use it in the description or as a pinned comment, e.g. "The U.S. stopped making pennies in 2025. The myth outlived the coin."
