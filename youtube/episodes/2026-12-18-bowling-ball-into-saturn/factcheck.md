# Fact-check: What Happens If You Drop A Bowling Ball Into Saturn?

- Episode folder: `youtube/episodes/2026-12-18-bowling-ball-into-saturn/`
- Checked: 2026-12-18
- Inputs: `script.md`, `research.md`, and the original sources
- Source access: direct `curl` to NASA, NSSDC and JPL hosts was blocked by the session proxy (HTTP 403). Every cited NASA, NSSDC and JPL page was opened with the WebFetch tool instead, and the quotes below come from those pages. For the "hotter and denser" claim I also found a second, independent source (Space.com) with web search.

## Verdict: **PASS WITH FIXES**

One line was reworded (claim 4). No claims were cut, and no claims were added. Generation may start.

## Claim table

| # | Claim in script (spoken) | Source | Quote from source | Status |
|---|---|---|---|---|
| 1 | "NASA says Saturn has no true surface." | NASA Science, Saturn Facts, https://science.nasa.gov/saturn/facts | "As a gas giant, Saturn doesn't have a true surface." | VERIFIED |
| 2 | "It never lands." (hook) | Same as #1 and #8 | No true surface (#1). The interior "would crush, melt, and vaporize any spacecraft" (#8), so there is nothing to land on and the object is destroyed first. | VERIFIED (follows from #1 and #8) |
| 3 | "Freezing ammonia-ice clouds." | NASA NSSDC Saturn Fact Sheet, https://nssdc.gsfc.nasa.gov/planetary/factsheet/saturnfact.html ; Space.com, https://www.space.com/18475-saturn-s-atmosphere-composition-climate-and-clouds.html | NSSDC lists Aerosols: "Ammonia ice, water ice, ammonia hydrosulfide". Space.com: "The upper layers of clouds are made up of ammonia ice." (NASA's Saturn Facts page does not mention ammonia ice.) | VERIFIED |
| 4 | Was: "Minus one hundred thirty-nine degrees Celsius," said right after the clouds line. Now: "**Air at** minus one hundred thirty-nine degrees Celsius." | NSSDC fact sheet | "Temperature at 1 bar: 134 K (-139 C)" | CHANGED. The source gives -139 °C as the temperature at the 1-bar reference level. It does not give the temperature of the ammonia-ice clouds, and no source found ties -139 °C to the clouds. The scriptwriter's suggestion, "Near the cloud tops", would also be unsourced. The new wording says only that the falling ball meets air at -139 °C, which is true because it passes through the 1-bar level. Caption changed from "-139 °C" to "Air: -139 °C". |
| 5 | "Winds up to five hundred meters per second." (caption "500 m/s", credit "Source: NASA") | NASA Science, Saturn Facts | "Winds in the upper atmosphere reach 1,600 feet per second (500 meters per second) in the equatorial region." | VERIFIED. Note: the NSSDC sheet gives "Up to 400 m/s (<30 degrees latitude)". The script uses NASA's 500 m/s figure and credits NASA, which is correct. No mph is shown. |
| 6 | "Saturn is less dense than water. It could float in a bathtub." | NASA Science, Saturn Facts ; NSSDC | "Saturn is the only planet in our solar system with an average density that is less than water. The giant gas planet could float in a bathtub if such a colossal thing existed." NSSDC mean density: 687 kg/m³. | VERIFIED. This is NASA's own framing. The "if such a colossal thing existed" part is implied by the bathtub gag visual. |
| 7 | "But this is gas, not water. So the ball keeps sinking." | NSSDC (composition) ; NASA Science, Saturn Facts | NSSDC: "Molecular hydrogen (H2) - 96.3% ... Helium (He) - 3.25%". NASA: the interior is reached only where pressure "squeezes gas into a liquid". | VERIFIED. The outer layers are hydrogen/helium gas. The ball sinks because it is far denser than that gas. The script does not claim a fall time, speed or depth. |
| 8 | "Deeper, it gets hotter and denser." | Space.com (independent second source) ; NASA Science, Saturn Facts | Space.com: "Saturn's temperature and pressure increase from the exterior of the planet toward its center." "The lower layers of Saturn see higher temperatures and pressures." NASA: the pressure "is so powerful it squeezes gas into a liquid". | VERIFIED. This is a qualitative claim only. Rising pressure that turns gas into liquid supports "denser". No numbers are given in the script. |
| 9 | "NASA says it would crush, melt and vaporize any spacecraft." | NASA Science, Saturn Facts | "The extreme pressures and temperatures deep inside the planet would crush, melt, and vaporize any spacecraft" | VERIFIED. This is a direct quote and is correctly attributed to NASA. |
| 10 | "Your ball too." | Inference from #9 | (none: narration) | VERIFIED as narration, not as a NASA claim. The script ends the NASA quote at "any spacecraft". "Your ball too" is a separate sentence in the narrator's voice, so it does not put words in NASA's mouth. It is a fair inference: conditions that destroy any spacecraft also destroy a bowling ball. Do not caption it as a NASA quote. |
| 11 | "In twenty seventeen, NASA dove its Cassini probe in." (caption "2017") | NASA Cassini Grand Finale, https://science.nasa.gov/mission/cassini/grand-finale/overview/ ; NASA release, https://www.nasa.gov/news-release/nasas-cassini-spacecraft-ends-its-historic-exploration-of-saturn ; JPL, https://www.jpl.nasa.gov/news/reconstructing-cassinis-plunge-into-saturn | NASA: "before finally plunging directly into the planet on Sept. 15". NASA release (dated Sep 15, 2017): Cassini "made a fateful plunge into the atmosphere of Saturn". Both NASA and JPL also call it a dive: "the spacecraft's final dive into Saturn", "made its fateful dive into the upper atmosphere of Saturn". | VERIFIED. "Dove" matches NASA's and JPL's own "dive" wording, so no change is needed. |
| 12 | "On purpose." | NASA Grand Finale ; NASA release | "Operators deliberately plunged Cassini into the planet to ensure Saturn's moons remain pristine for future exploration." / "Friday's intentional plunge into the planet" | VERIFIED |
| 13 | "It held on for ninety-one seconds." (caption "91 seconds") | JPL, Reconstructing Cassini's Plunge into Saturn | "the spacecraft held its own for 91 seconds against Saturn's atmosphere" | VERIFIED. This closely paraphrases JPL's wording. |

## Visual / media checks

| Item | Status |
|---|---|
| Shot 7: Cassini entering the atmosphere is a 3D render | OK only with the corner tag "Illustration" kept on screen for the whole shot. It must never be called NASA footage. The heat glow fits NASA's description that Cassini "burned up and disintegrated like a meteor" (research.md, Grand Finale page). |
| Shot 4: the bathtub with a tiny Saturn | It is a clear gag visual, not a claim about scale. OK. |
| Shot 6: the ball cracking and vaporizing | This is a dramatization of the NASA quote (#9). No depth, temperature or time is shown on screen. OK. |
| Shot 3 credit "Source: NASA" | It covers 500 m/s (NASA Science). The -139 °C figure is from NASA's NSSDC, so the credit still holds. |

## Not checked because the script doesn't use them
These are not in the final script: the unused hooks, the 12 lb floating bowling-ball aside, the metallic-hydrogen layers, diamond rain, any mph conversion, and the competitor view counts. If any of these is brought back (for example hook #3 "Saturn could float in a bathtub. Your bowling ball still sinks.", or the "SATURN FLOATS" thumbnail line), it needs its own check. Hook #3's wording is consistent with claims #6 and #7.

## Changes made to script.md
1. Shot 3 voiceover: "Minus one hundred thirty-nine degrees Celsius." became "Air at minus one hundred thirty-nine degrees Celsius." (2 words added)
2. Shot 3 caption: "-139 °C" became "Air: -139 °C".
3. The clean voiceover (TTS) text was updated to match.
4. The header word count changed from 103 to 105 words (about 42 s at 150 wpm, about 38 s at 165 wpm). This is still inside the Shorts window, and Shot 3 keeps its 0:06-0:13 slot.
5. Row 3 of the script's fact list was annotated with the change.

## Sources
- NASA Science, Saturn Facts: https://science.nasa.gov/saturn/facts
- NASA NSSDC, Saturn Fact Sheet: https://nssdc.gsfc.nasa.gov/planetary/factsheet/saturnfact.html
- NASA Science, Cassini Grand Finale overview: https://science.nasa.gov/mission/cassini/grand-finale/overview/
- NASA news release, Sep 15, 2017: https://www.nasa.gov/news-release/nasas-cassini-spacecraft-ends-its-historic-exploration-of-saturn
- JPL, Reconstructing Cassini's Plunge into Saturn: https://www.jpl.nasa.gov/news/reconstructing-cassinis-plunge-into-saturn
- Space.com, Saturn's Atmosphere: All the Way Down (independent second source): https://www.space.com/18475-saturn-s-atmosphere-composition-climate-and-clouds.html
