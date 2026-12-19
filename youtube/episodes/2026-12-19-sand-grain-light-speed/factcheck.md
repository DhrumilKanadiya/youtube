# Fact-check: Sand Grain at 99% Light Speed Short (2026-12-19)

**Verdict: PASS WITH FIXES.** I verified every factual claim against its source or by redoing the math. One wording fix (C10) has been applied to script.md. Generation may start once the hooks are scored (a script flag, not a fact issue).

## Math check (redone independently)

K = (γ − 1)mc², γ = 1/√(1 − v²/c²), m = 1 mg = 1×10⁻⁶ kg, c = 299,792,458 m/s, 1 kWh = 3.6×10⁶ J, one U.S. home = 10,791 kWh/yr (EIA, 2022).

| Speed | γ | K (J) | kWh | Per one home | Script says | Status |
|---|---|---|---|---|---|---|
| 10% c | 1.00504 | 4.53×10⁸ | 126 | 4.25 days | about four days | VERIFIED |
| 50% c | 1.15470 | 1.39×10¹⁰ | 3,862 | 4.29 months | about four months | VERIFIED |
| 90% c | 2.29416 | 1.163×10¹¹ | 32,309 | 2.99 years | about three years | VERIFIED |
| 99% c | 7.08881 | 5.472×10¹¹ | 152,010 | 14.09 home-years | about fourteen American homes for a year | VERIFIED |
| 99.9% c (research only, not in script) | 22.366 | 1.920×10¹² | 533,418 | 49.4 home-years | not used | n/a |

All figures match research.md and the script's claims list.

## Claim table

| # | Claim (as said or shown) | Status | Source and quote |
|---|---|---|---|
| C1 | A sand grain is "about one milligram" (≈1 mg readout) | VERIFIED (as an example) | Physics Factbook: mass range "0.30 μg" to "13 mg" (quartz, World Book diameters 0.06-2.1 mm). 1 mg is inside the range. The script says "about", which is fine for a typical grain. |
| C2 | It "can never get there"; "anything with mass would need infinite energy" | VERIFIED | OpenStax UP3 §5.9: "No object with mass can attain the speed of light." "An infinite amount of work (and, hence, an infinite amount of energy input) is required." |
| C3 | Energy from K = (γ − 1)mc² (method, not spoken) | VERIFIED | OpenStax UP3 §5.9: "K_rel = (γ − 1)mc²" |
| C4 | Yardstick: a U.S. home uses 10,791 kWh a year | VERIFIED | EIA FAQ id=97: in 2022 the average U.S. residential customer purchased "10,791 kilowatthours (kWh)". Note: this counts purchases and may understate use in homes with rooftop solar. That doesn't matter at "about" precision. |
| C5 | ~10% c → about four days of a home's electricity | VERIFIED (own math) | See math check: 4.25 days |
| C6 | ~50% c → about four months | VERIFIED (own math) | 4.29 months |
| C7 | ~90% c → about three years | VERIFIED (own math) | 2.99 years |
| C8 | ~99% c → about fourteen American homes for a year | VERIFIED (own math) | 14.09 |
| C9 | In 1991 a Utah detector caught one cosmic-ray particle; lower-third "Fly's Eye detector · Utah · Oct 15, 1991" | VERIFIED | Wikipedia, Oh-My-God particle: "detected on 15 October 1991 by the Fly's Eye camera in Dugway Proving Ground, Utah, United States." SciAm also names the Fly's Eye detector in 1991. |
| C10 | "It carried about a slow-pitched baseball's energy" | **CHANGED** | SciAm: "this cosmic ray carried 51 joules of kinetic energy, which is about the same as a slow curveball". Wikipedia: "(3.2±0.9)×10²⁰ eV", "equivalent to a 140-gram (5 oz) baseball travelling at about 28 m/s (100 km/h; 63 mph)". Check: 3.2×10²⁰ eV × 1.602×10⁻¹⁹ J/eV ≈ 51 J; ½·0.14·28² ≈ 55 J. The comparison is sound. But "slow-pitched" is not the source's wording and suggests slow-pitch softball. Corrected to the source's wording: "It carried about the energy of a slow curveball." Caption changed from "≈ A PITCHED BASEBALL" to "≈ A SLOW CURVEBALL". |

Framing lines, not factual claims: "You flick one grain of sand. Then it races toward light speed." (a hypothetical, which correctly avoids "reaches light speed"), "How dangerous can it get?" and "Nature does its own version." (an analogy that implies no sand grain and no speed figure, so that's fine). The A/B hooks 2-4 restate the verified C1/C8 figures. Hook 5 is already cut.

## Fixes applied to script.md

1. Beat 7 spoken line and the TTS voiceover: "It carried about a slow-pitched baseball's energy." became "It carried about the energy of a slow curveball."
2. Beat 7 caption: "≈ A PITCHED BASEBALL" became "≈ A SLOW CURVEBALL".
3. Claims list C10 and Flag 3 updated to match.
4. Word count updated from 99 to 100 (+1 word, about 0.4 s). The runtime is still about 36 s, under the 50 s limit. No new claims added.

## Non-fact notes (not blocking)

- The hooks are still UNSCORED (script Flag 1). Run hookscore.py before you lock the hook.
- Shot 7's sky streak is artistic. The real event was seen as fluorescence from an air shower, not as a visible streak. Keep it as an obvious stylised render and don't label it as footage.
- Beats 3-4 glow must stay a stylised trail (no burning, melting or impact). Nothing sourced covers that.

## Sources

- The Physics Factbook, Mass of a Grain of Sand: https://hypertextbook.com/facts/2003/MarinaTheodoris.shtml (opened)
- OpenStax University Physics Vol. 3, 5.9 Relativistic Energy: https://openstax.org/books/university-physics-volume-3/pages/5-9-relativistic-energy (opened)
- U.S. EIA FAQ, How much electricity does an American home use?: https://www.eia.gov/tools/FAQs/faq.php?id=97&t=3 (opened)
- Wikipedia, Oh-My-God particle: https://en.wikipedia.org/wiki/Oh-My-God_particle (opened)
- Scientific American, Where Did the "Oh-My-God" Particle Come From?: https://www.scientificamerican.com/article/where-did-the-oh-my-god-particle-come-from/ (opened)
- HyperPhysics, Relativistic energy: https://hyperphysics.gsu.edu/hbase/relativ/releng.html (cited in research.md, not needed: OpenStax covers C3)
