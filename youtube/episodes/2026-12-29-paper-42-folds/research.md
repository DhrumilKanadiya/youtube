# Research: What if you folded a piece of paper 42 times?

Format: **what-if** Short, English, ~30 s. One hero object: a sheet of office paper. No gore, no weapons. Not a repeat (past: Geminids, Voyager 1, Empire State penny, Christmas tree).
Viewer's core question: **"How can a sheet of paper possibly reach the Moon?"**
Researched 2026-12-29. "Computed" = our own Python arithmetic. Pages were read through a fetch tool that summarises, so wording is paraphrased unless in quotes.

## 1. Demand check
- **TED-Ed, "Exponential growth: How folding paper can get you to the Moon"**: about 6.1 million views per a third-party page, date of count unknown (https://glasp.co/youtube/AmFMJC45f1Q). Uses very thin paper (0.001 cm), so its fold counts differ from ours.
- **Best outlier: Math Mango, "One Sheet of Paper vs. The Universe"** (8:12, Nov 4 2026): 71,250 views vs channel median 3,611 = 19.7x. Weak sample (only 7 videos), content not viewed; vidIQ data, unverified against YouTube (https://vidiq.com/youtube-stats/channel/@mathmango1/videos/).
- Hydraulic Press Channel's 7-fold paper video got wide press in 2016 (https://www.yahoo.com/news/happens-piece-paper-folded-seven-141000353.html). View count not found.
- Not found: any Short on exactly this topic with a confirmed view count. Demand is proven for the idea, **not proven for a Short**.

## 2. Key facts
1. **Thickness ~0.1 mm.** 80 gsm office paper data sheets: 98 microns, ISO 534 (Evolution Business: https://www.paper.co.uk/wp-content/uploads/2026/01/P0158-Evolution-Business-Data-Sheet.pdf) and 108 microns (Explorer 80: https://www.paper.co.uk/wp-content/uploads/2021/12/Explorer-80-iPerformance-data-sheet-11-21.pdf). 0.1 mm is a fair round figure; say "about".
2. **Each fold doubles the thickness.** Thickness = 0.1 mm x 2^n. 42 folds = 4,398,046,511,104 layers (computed).
3. **Moon: average 238,855 miles (384,400 km)**, NASA (https://spaceplace.nasa.gov/s/moon-distance). 42 folds = 439,805 km, so it passes the Moon by about 55,000 km. 41 folds = 219,902 km, only 57% of the way.
   Same 42-fold answer in Scientific American (https://www.scientificamerican.com/article/how-many-paper-folds-would-get-you-to-the-moon/).
4. **Real record: 12 folds, Britney Gallivan**, high school student, Pomona, California, 27 January 2002, tissue paper 4,000 ft (1,219 m) long (Guinness: https://guinnessworldrecords.com/world-records/494571-most-times-to-fold-a-piece-of-paper).
   Toilet paper: https://www.mentalfloss.com/article/62865/how-many-times-can-you-fold-piece-paper
5. **13 folds is a claim, not an accepted single-sheet record.** St. Mark's School students at MIT, Dec 2011, about 53,000-54,000 ft of paper. See section 4.
6. **Ordinary paper stalls at about 6-7 folds** (https://www.scienceabc.com/eyeopeners/can-you-really-fold-a-piece-of-paper-only-7-times.html). See section 5.
7. **Footprint after 42 folds: about 0.0001 mm across** (computed, section 6).

## 3. Milestones (computed, 0.1 mm start)
| Folds | Thickness | Safe comparison |
|---|---|---|
| 7 | 12.8 mm | about 1.3 cm, 128 layers |
| 10 | 10.24 cm | about 10 cm, 1,024 layers |
| 20 | 104.9 m | over 100 m |
| 23 | 839 m | first to pass Burj Khalifa (828 m) |
| 27 | 13.42 km | first to pass Everest (8.849 km); 26 folds = 6.71 km, falls short |
| 30 | 107.4 km | first to pass the 100 km Karman line; 29 folds = 53.7 km |
| 41 | 219,902 km | 57% of the way to the Moon |
| 42 | 439,805 km | first to pass the Moon (384,400 km) |
| 103 (optional) | 1.01 x 10^27 m | first to pass ~92 billion light-years (8.7 x 10^26 m) |

Heights: Burj https://burjkhalifa.ae/en/the-tower/facts-figures ; Everest 8,848.86 m https://www.aljazeera.com/news/2020/12/8/mt-everest-nepal-china-announce-revised-height-at-8848-metres ; 100 km https://www-2025.fai.org/news/statement-about-karman-line ; universe https://www.space.com/24073-how-big-is-the-universe.html
**Sensitivity:** with 98 or 108 micron paper the Everest, space and Moon fold counts do not change. The Burj does: at 98 microns, 23 folds = 822 m, just short. Say "about as tall as the Burj Khalifa", or use Everest instead.
**Trap:** ZME Science says 20 folds is about 10 km, taller than Everest. That is wrong for 0.1 mm paper (it is 105 m). Do not copy it. https://www.zmescience.com/feature-post/natural-sciences/mathematics/folding-a4-paper-103-times-5345

## 4. How reliable are the folding records?
- **Gallivan, 12: strong.** Guinness lists it, with independent coverage in Science News (https://www.sciencenews.org/article/folding-paper-half-twelve-times). Small conflict: a 2025 Guinness article says 2001 (https://www.guinnessworldrecords.com/news/2025/10/how-many-times-can-you-actually-fold-a-piece-of-paper-student-busts-myth); she started in 2001, and the record page says January 2002. Use 2002.
- "One strip" is reasonable but its construction was not checked in a primary account. Safe line: "a strip of toilet paper 4,000 feet long."
- **St. Mark's, 13: weaker.** NPR calls it "unofficial": rolls were taped together and stacked in 64 layers, counted as the first 6 folds (https://www.npr.org/sections/thetwo-way/2011/12/05/143150449/record-folders-54-000-feet-of-paper-13-folds-one-new-standard).
  MIT alumni page gives 53,000 ft and no Guinness category at that time (https://alum.mit.edu/node/1612). Live Science reports Gallivan saying some 12+ claims broke the rules (https://www.livescience.com/how-many-times-can-paper-be-folded).
- **Recommendation:** say "The record for a single sheet is 12." Avoid "nobody has ever done 13". MythBusters did 11 with a 52 x 67 m sheet, a steamroller and a forklift (Scientific American, above).

## 5. Why real folding stops near 7
- Thickness doubles while the length left to fold halves: "once the stack becomes thicker than it is long, there is nothing left to fold" (Live Science, above). A4 folded 7 times: 12.8 mm thick on a patch about 19 x 26 mm (computed).
- Paper is also used up in the rounded curves. Minimum length for n folds one way: L = (pi x t / 6)(2^n + 4)(2^n - 1) (https://mathworld.wolfram.com/Folding.html). For 0.1 mm paper: 0.88 m for 7 folds, 3.5 m for 8, 879 m for 12 (computed). Each extra fold needs about 4x the length.
- 7 is a typical limit for ordinary sheets, **not a law of physics**.

## 6. Honest caveat: the footprint
A4 is 0.06237 m2. Divided by 2^42 that is 1.42 x 10^-14 m2, a square about 0.00012 mm (0.12 micron) per side (computed). Scientific American agrees: about 0.1 micron, smaller than a bacterium. So the tower is a thought experiment: impossible to fold, unimaginably thin, no extra paper created. The visual must not pass off a sheet-wide tower to the Moon as real; use an on-screen "not to scale".

## 7. Angles
Competitors: (1) TED-Ed: pure exponential maths; (2) articles: list of milestones ending at the Moon or universe; (3) press / MythBusters: brute-force the 7-fold limit.
**Gap (we found no example, not proof none exists):** the *last fold*. After 41 folds you are only about halfway; one more fold covers the rest. Then the sting: the tower is thinner than a bacterium, and the real record is just 12.

## 8. Unverified / blocked
- No page was fully blocked. The Yahoo pages redirected and were read there. YouTube itself was not checked, so all view counts are third-party.
- Comparisons not sourced here, do not use: "width of a hand", "football field", "Statue of Liberty", "size of a virus".

## Brief for the scriptwriter
Write a ~30 s what-if Short, second person, one hero sheet of paper. Open mid-action with the promise, for example "Fold this paper 42 times and it passes the Moon." Escalate fast on the doubling: 7 folds, about 1.3 centimetres, and your hands give up; 27, taller than Everest; 30, the edge of space; 41, only a little over halfway to the Moon. Pause, then the last fold: 42, past it, about 440,000 kilometres. Give the reason in one line: every fold doubles everything before it. End on the honest twist: you could never do it, because the stack would be narrower than a bacterium, and the single-sheet record is 12 folds, set by a high school student in 2002 with 4,000 feet of toilet paper. Say "about 0.1 millimetres", keep "not to scale" on the tower shots, skip the 13-fold claim and the 103-fold universe unless there is spare time, and close with "How many folds can you get? Comment."
