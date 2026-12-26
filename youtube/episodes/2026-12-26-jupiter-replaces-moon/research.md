# Research: What If Jupiter Replaced The Moon?

Researched 2026-12-26. Format: **what-if** Short, 30-40 s, English, photoreal 3D, no gore, no weapons. No repeat of a listed past topic.

## Verdict: keep it, with a sharper twist
**Jupiter doesn't become our moon. We become Jupiter's.** Stronger still: dropped in at the Moon's gentle pace, Earth wouldn't orbit at all. It would fall in within about 6 hours.

| Candidate (scores are our judgement) | Viral x2 | Trend | Search | Visual | /50 |
|---|---|---|---|---|---|
| **Jupiter replaces Moon** | 9 | 6 | 7 | 10 | **41** |
| Fingerprint zoom | 8 | 7 | 6 | 9 | 38 |
| Earth's water on the Sun | 7 | 6 | 6 | 9 | 35 |

No search-volume data. **Outlier behind the pick:** What If, "What If We Swapped Our Moon With Other Moons in the Solar System?", 785,737 views, 26.5x channel median (from insights.md; vidIQ, unverified). Weakness: this exact idea has been covered before, so the twist must carry it.

**Core question:** "What would I see, and would we survive?"

## Sourced facts (all pages opened as fetched text extracts)
1. Jupiter: mass 1,898.13 x10^24 kg, equatorial radius 71,492 km (diameter 142,984), GM 126.687 x10^6 km3/s2, density 1,326 kg/m3. [NASA Jupiter](https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html)
2. Moon: mass 0.07346 x10^24 kg, mean radius 1,737.4 km (diameter 3,474.8), orbit semimajor axis 384,400 km, period 27.32 days. [NASA Moon](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html)
3. Earth: mass 5.9722 x10^24 kg, GM 0.39860 x10^6, equatorial radius 6,378 km, density 5,513 kg/m3. [NASA Earth](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html)
4. Io orbits 422,000 km from Jupiter in 1.8 days, eccentricity 0.004. [NASA Galilean table](https://nssdc.gsfc.nasa.gov/planetary/factsheet/galileanfact_table.html)
5. A tug-of-war between Jupiter and the pulls of Europa and Ganymede flexes Io's surface by up to 100 m (330 ft) and heats its inside. [NASA Io](https://science.nasa.gov/jupiter/jupiter-moons/io/facts)
6. Jupiter's belts are "much more energetic and intense" than Earth's. An astronaut on Europa would get a lethal dose "on a timescale of hours". [ESA](https://www.esa.int/articles/jupiter-s-radiation-belts-and-how-to-survive-them)
7. JPL puts the harshest radiation within about 300,000 km of Jupiter. Earth would sit just beyond that. [JPL](https://www.jpl.nasa.gov/news/jupiter-radiation-belts-harsher-than-expected/)
8. Tidal forces fall with the cube of distance. [NOAA](https://oceanservice.noaa.gov/education/tutorial_tides/tides02_cause.html?os=io....)

## Our calculations (checked in Python)
**Assumptions:** Jupiter's centre at d = 384,400 km from Earth's centre; two bodies only; circular orbit, except in the fall case. Say "our calculation" for each.

- **Sky size:** 2 x asin(71,492 / 384,400) = **21.4 degrees** across Jupiter's equator. Moon: 2 x asin(1,737.4 / 384,400) = 0.518 degrees. Ratio **about 41x as wide**, about 1,700x the area. Centre-to-centre; from the nearest point on Earth's surface it is 21.8 degrees. Roughly two fists at arm's length (rule of thumb), **not** the whole sky.
- **Orbit:** T = 2 pi x sqrt(384,400^3 / (126,687,000 + 398,600)) = 132,833 s = 36.9 h = **about 1.5 days**. Speed 2 pi d / T = **about 18 km/s**.
- **Who orbits whom:** 1,898.13 / 5.9722 = Jupiter is **318x** Earth's mass. The balance point lies about 1,200 km from Jupiter's centre, deep inside it.
- **Tides:** at equal distance the force ratio is the mass ratio: 1,898.13 / 0.07346 = 25,839, **about 26,000x the Moon's**. This is force, NOT wave height.
- **Roche limit:** k x 71,492 x (1,326 / 5,513)^(1/3): rigid (k = 1.26) = 56,000 km; fluid (k = 2.44) = 108,500 km. Earth at 384,400 km is **well outside, so it is not torn apart by tides**. Formulas: [Science Notes](https://sciencenotes.org/roche-limit-definition-formula-physics-and-examples/).
- **Versus Io:** 384,400 / 422,000 = 0.91. Earth would be **closer to Jupiter than Io is**.
- **If Earth isn't given orbital speed:** starting at the Moon's 1.02 km/s sideways, the path's closest point is about 600 km from Jupiter's centre, so Earth hits Jupiter. Time to contact **about 6.3 h** (formula and step-by-step simulation agree; point masses, no tidal distortion).

## Settled vs speculation
**Settled (given the assumptions):** all calculations above, and Io's heating.

**Reasonable inference, say "could" or "likely":**
- Huge ocean and crust tides while Earth still spins under Jupiter. Earth's spin would be braked towards one face always facing Jupiter; we have no sourced timescale.
- Severe quakes and volcanism. Io stays hot because its neighbours keep its orbit slightly uneven. On a perfectly circular, locked orbit the flexing would largely stop, so Io-like volcanoes **forever** are not guaranteed.
- Radiation: Earth would sit inside Jupiter's intense belts, but our atmosphere and magnetic field would block some. Surface dose is unknown.

## Claims to avoid
- "Fills the whole sky." An older viral video's field of view caused exactly this error ([Gizmodo correction](https://gizmodo.com/what-if-you-put-jupiter-where-the-moon-is-5747691)).
- "Tides 26,000 times higher", or any tsunami height.
- "Earth is ripped apart instantly", "everyone dies in X hours", any dose number for Earth.
- "Jupiter orbits Earth", or any fixed volcano count.
- Merging the two cases: 6-hour fall (no orbital speed) and 1.5-day orbit (about 18 km/s) are **alternatives**.

## Competitor angles
1. All planets shown in the Moon's place, then volcanic Earth ([ScienceAlert](https://www.sciencealert.com/this-incredible-video-shows-what-we-would-see-if-the-planets-replaced-the-moon), opened).
2. Overnight disaster list: Earth becomes a moon, quakes, radiation, asteroids ([What If](https://whatifshow.com/?p=22198), opened).
3. Pure sky view (Gizmodo, opened).

Article texts only; no videos watched.

**Fresh angle:** the countdown. "You have six hours, unless Earth runs." Then the orbital speed that saves us makes us Jupiter's moon. Not in the pages above; we cannot prove nobody has done it.

## Scriptwriter brief
Open on the picture: a quiet house at night, Jupiter hanging where the Moon was, 41 times wider ("Tonight, Jupiter replaces the Moon"). Keep it honest: two fists at arm's length, not the whole sky. Escalate fast: it pulls on our oceans and crust about 26,000 times harder than the Moon does (force, not height). Then the jolt: at the Moon's gentle pace, Earth would fall into Jupiter in about six hours. To survive the fall, Earth must race at about 18 kilometres a second, circling Jupiter every day and a half. That is the twist: Jupiter isn't our moon, we are Jupiter's. Close on Io, slightly farther out than we would be, flexed by up to 100 metres and covered in volcanoes, with "could" for Earth's own fate. Show no people harmed and no impact; cut away before contact. End with "Would you want this view for one night? Comment." Suggested spoken numbers: 41 times, 26,000 times, six hours, a day and a half; keep the rest on screen or cut them. Label derived ones "our calculation".
