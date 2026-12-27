# Research: What if you poured ALL of Earth's water on the Sun?

Format: **what-if** Short, ~35 s, English, photoreal 3D. Researched 2026-12-27.

## Verdict: workable, with a sharper angle
- **Sharpened topic:** "Pour all of Earth's water on the Sun. The water doesn't cool it. The FALL makes it explode."
- **Core question:** Would it put the Sun out? **Answer:** No. The Sun is not a fire, the water is a speck, and it hits at ~616 km/s carrying about 8 days' worth of the Sun's total energy output.
- **Inspiring outlier:** What If, "What If We Poured All of Earth's Water on the Sun?", 252,835 views on Dec 9, 2026, 8.5x that channel's 36-Short median (29,605). Source: https://vidiq.com/youtube-stats/channel/@whatifscienceshow/videos/ (third-party, unverified; median from `insights.md`).
- **Scores (our judgement):** viral 8 (x2), trend 5, search 6, visual 10 = 37/50. No search-volume data was available. Topic was assigned, so no rival candidates were scored.

## Sourced facts (all pages below were opened)
1. **All Earth's water** (oceans, ice, lakes, rivers, groundwater, air) = about 1,386,000,000 km3, a ball about **1,385 km (860 miles) wide**. USGS: https://www.usgs.gov/special-topics/water-science-school/science/how-much-water-there-earth
2. **Sun:** mass 1.9884e30 kg, mean radius 695,700 km, output 3.828e26 J per second, centre 15.71 million K, visible surface 5,772 K, escape speed 617.6 km/s, matter turned into energy 4.26 billion kg/s. NASA: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
3. **Not a fire.** Chemical burning could power the Sun for only "thousands of years"; hydrogen fusion does it, ~600 million tons of hydrogen per second. NASA: https://spdf.gsfc.nasa.gov/pub/documents/old/websites/sunearthday.nasa.gov/2007/locations/ttt_solarenergy.php
4. **"No amount of water thrown on the sun would cause it to go out."** Extra mass squeezes the core and speeds up fusion; +1% brightness needs roughly 800 Earth masses of water. Dr. C. Baird, West Texas A&M: https://wtamu.edu/~cbaird/sq/2015/06/30/how-large-would-a-bucket-of-water-have-to-be-to-put-out-the-sun/
5. **Fusion is in the core; the churning outer layer reaches only ~200,000 km down.** NASA: https://solarscience.msfc.nasa.gov/interior.shtml So new water would stay in the outer layers for a very long time (our inference; the page does not discuss added water).
6. **Real physics precedent: comets.** Escape speed is ~618 km/s, and a nucleus "absorbs far more energy than needed to vaporize it": https://ar5iv.arxiv.org/html/1107.1857 . Comets that hit are predicted to end in a "localised explosive airburst", with energies comparable to magnetic flares: https://arxiv.org/pdf/1507.05062
7. **Largest space-era flares:** ~1e25 to 1e26 J. https://heliowiki.smce.nasa.gov/wiki/index.php/How_energetic_can_solar_flares_become%3F
8. **Oceans as fusion fuel:** if ALL their hydrogen could fuse, it would equal ~7.7 years of the Sun's output; really this would be spread over billions of years. Univ. of Leicester student paper: https://journals.le.ac.uk/index.php/pst/article/download/4797/4811/17269

Constants: NIST ionization, H 13.5984 eV https://pml.nist.gov/cgi-bin/Ionization/atom.php?element=H and O 13.6181 eV https://pml.nist.gov/cgi-bin/Ionization/atom.php?element=O ; formation enthalpies, H 217.999 https://janaf.nist.gov/tables/H-001.html , O 249.18 https://webbook.nist.gov/cgi/cbook.cgi?ID=C17778802&Mask=57 , steam -241.826 kJ/mol https://janaf.nist.gov/tables/H-064.html ; vaporisation 2,257 kJ/kg https://en.wikipedia.org/wiki/Enthalpy_of_vaporization ; Earth distance 149.6 million km and hydrosphere 1.4e21 kg (cross-check) https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html

## Our calculations (run in Python; label "our calculation")
Assumptions: density 1,000 kg/m3, so mass = 1.386e21 kg (seawater density adds ~2.5%); specific heat 4,186 J/kg/K (standard textbook value, not looked up).

**Size and mass**
- Ball from 1.386 billion km3: 1,383 km wide (agrees with USGS).
- Sun is **~1,005 water balls wide**; ~1.0 billion would fit by volume. If the Sun were 1 metre wide, the water is a **1 mm bead**.
- Sun is **~1.43 billion times heavier**. Water adds 0.00000007% to its mass.
- Spread evenly over the Sun, the water would be about **23 cm deep** (geometry only).

**Energy needed to destroy the water, versus the Sun's TOTAL output in all directions**

| Step | Energy (J) | Sun's total output, this step | Running total |
|---|---|---|---|
| Heat 15 to 100 C | 4.93e26 | 1.3 s | 1.3 s |
| Boil at 100 C (1 atm value) | 3.13e27 | 8.2 s | **~9.5 s** |
| Split steam into H and O atoms | 7.13e28 | 186 s | ~3.3 min |
| Strip one electron from each atom | 3.03e29 | 791 s | **~16.5 min** |

- Included: only the steps shown. Excluded: heating the steam/atoms/plasma (just reaching 5,772 K adds ~1.5 min), melting ice, salt, pressure effects, energy radiated away, and oxygen's other 7 electrons.
- Removing all 8 oxygen electrons as well brings the total to ~673 min, about 11.2 hours. This uses CRC values from https://en.wikipedia.org/wiki/Ionization_energies_of_the_elements_(data_page)
- **Crucial caveat:** 9.5 s and 16.5 min are energy EQUIVALENTS, not real durations. Only a tiny share of sunlight would strike the ball: even at the Sun's surface, a ball-sized disc receives ~0.000025% of total output.

**The fall (the new angle)**
- Dropped from rest at Earth's distance (Earth's 30 km/s sideways motion cancelled), ignoring other planets: **~65 days** to arrive at **~616 km/s** (~2.2 million km/h).
- Sunlight absorbed on the way, if the ball stayed whole and absorbed everything: ~2.1e23 J, under 0.01% of what is needed to heat and boil it all. So sunlight alone would not boil the bulk; its surface would still boil/freeze in vacuum.
- Impact energy: **2.6e32 J = ~8 days of the Sun's entire output** (7.96), **~700 times** the 16.5-minute "destroy the water" total. Versus flares: ~26 million at 1e25 J, or ~2.6 million at 1e26 J.
- The energy comes from the Sun's gravity, not from the water.

**After**
- Mass added equals what the Sun turns into light in **~10,300 years** (1.386e21 / 4.26e9 kg/s; ignores solar wind).
- Lasting brightness change if output scales as mass^4: ~+0.0000003% (2.8 parts per billion). Undetectable in practice. Hydrogen added: 1.55e20 kg, ~8 years of fusion fuel IF it reached the core (matches Leicester's 7.7).

## Settled vs speculative
- **Settled:** fusion not fire; size/mass gap; arrival speed; water would become plasma; Sun would not go out; lasting change is negligible.
- **Well supported by comet models, not by a model of this case:** a violent explosion in the lower atmosphere. This ball has over a million times the mass of the biggest example quoted (Hale-Bopp class, ~1e18 g), so depth and plume are extrapolation.
- **Speculative:** what the flash looks like, how long it lasts, whether it reaches Earth, ball stretching by tides. Say "could" or show it without a number.

## Claims to avoid
- "Water puts out the Sun" / "the Sun is burning" / "oxygen makes it burn better".
- "Boils in 9.5 seconds" as a real duration. Say "the energy the Sun makes in about 10 seconds".
- "The Sun gets noticeably brighter forever", "hydrogen feeds the core straight away", "Sun becomes a black hole".
- "The impact makes the Sun 8 days older", or "8 days of sunlight hitting Earth". It is 8 days of the Sun's TOTAL output.
- What If's "500,000 C near the Sun" and "15 billion atomic bombs per second" (uncited, unchecked).
- Any stated effect on people or Earth from the blast.

## Competitor angles
1. **What If** (articles on the same subject): can we cool the Sun, distance and transport trouble, then "splits to hydrogen, burns slightly brighter". https://whatifshow.com/?p=25180 and https://whatifshow.com/?p=26614
2. **Universe Today:** a Sun-sized amount of water makes it bigger and hotter. https://www.universetoday.com/articles/how-much-water-would-extinguish-the-sun
3. **Science ABC:** fusion needs no oxygen, so it can't be smothered. https://www.scienceabc.com/nature/universe/how-much-water-would-it-take-to-extinguish-the-sun

**Fresh angle: "The fall beats the water."** None of the pages above work out the fall. Water that should cool the Sun arrives with ~8 days of its total output as impact energy. We could not check every video.
**Not accessible:** What If's Short itself was not viewed; the Recapio transcript page was only a placeholder; a Dailymotion page returned no details. So we cannot rule out that the Short mentions impact speed.

## Brief for the scriptwriter
Open with the ball already falling: "This is all of Earth's water. It's falling into the Sun." Show scale first (every ocean, lake and ice cap in a ball 1,385 km wide, yet the Sun is about 1,000 of them across, a 1 mm bead beside a 1 m globe). Raise the obvious question, will it go out?, then escalate: the Sun makes enough energy to boil all of it in about 10 seconds (say "makes enough energy", not "boils it in"). Then the twist: it has fallen for about 65 days and hits at over 600 km per second, so the splash releases roughly as much energy as the whole Sun puts out in 8 days. Give the reason in one line: the Sun isn't a fire, it's fusion deep in the core, so there is nothing to put out. End on the quiet irony that the Sun shrugs it off, about 1.4 billion times heavier than the water, while Earth is left bone dry; loop back to the falling ball. CTA: "What should we drop in next?" Hero objects: glassy blue water sphere, boiling golden Sun, dry brown Earth. Keep people and destruction on Earth out, use at most four numbers, and round them as above.
