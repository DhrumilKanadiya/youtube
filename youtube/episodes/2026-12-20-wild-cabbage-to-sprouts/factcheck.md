# Fact-check: "This Wild Plant Became Six of Your Vegetables" (2026-12-20)

- Checked: `script.md` (VO, captions, title) against `research.md` sources.
- Method: `curl` to every source was blocked by this session's network proxy (HTTP 403). Every source was then opened with the web-fetch tool, which returned the pages (some as stored copies). The quotes below come from those pages. Live Science and K-State were not needed: the claims they back are covered by Mabry et al. and Nature.
- Verdict: **PASS WITH FIXES** (all four fixes are applied to `script.md`).

## Claim table

| # | Shot | Claim (as originally written) | Status | Source and quote / reason |
|---|---|---|---|---|
| 1 | 1 | "six of your vegetables" (kale, cabbage, broccoli, cauliflower, kohlrabi, Brussels sprouts are one species) | VERIFIED | Mabry et al. 2021, *Mol. Biol. Evol.* (PMC8476135), abstract: B. oleracea crop types "include cabbage, broccoli, cauliflower, kale, kohlrabi, and Brussels sprouts". The six named in VO match this list exactly. Collards are left out, which is fine because "six of your vegetables" does not say "only six". |
| 2 | 1, title | "This **weed** turned into..." | CHANGED | No source calls wild cabbage a weed. Kew, UF/IFAS, Mabry and the Univ. of Missouri summary say "wild" or "feral" (Missouri: "These so-called feral species..."). "Weed" means an unwanted plant in cultivated ground, which is not what the wild coastal ancestor was. **Fix:** "This wild plant became six of your vegetables." (still 8 words). Title changed to match. |
| 3 | 2 | "You're a scrappy wild plant by the **Aegean Sea**." | CHANGED | Mabry: "the Aegean endemic B. cretica as the closest living relative of cultivated B. oleracea ... supporting an origin of cultivation in the Eastern Mediterranean region." The Aegean is home to the closest living *relative*, not shown to be the ancestor's home; the study's conclusion is the wider Eastern Mediterranean. **Fix:** "by the Mediterranean Sea". |
| 4 | 2 | "Then humans find you." | VERIFIED (framing) | Same Mabry passage: origin of cultivation in the Eastern Mediterranean. |
| 5 | 3 | "About twenty-five hundred years ago, Greek writers describe you." | VERIFIED | Mabry: "The earliest literary references to B. oleracea date to Greek scholars 2500-2000 BP"; Theophrastus "refers to three varieties: a curly-leaved type, a smooth-leaved type, and a wild type". No domestication date is claimed. Kew's "10,000 years" (plant domestication in general) is not used. |
| 6 | 4 | Leaves bred huge: kale and cabbage | VERIFIED | Kew, "Taming the savage cabbage": selection "has produced leafy crops" (cabbages, kales, collards). UF/IFAS: "Kale and collards are varieties with larger, longer leaves." |
| 7 | 5 | "Swell your **flower buds**: broccoli and cauliflower." | CHANGED | Kew groups them under "flower development"; UF/IFAS: "Broccoli and cauliflower have huge flowering heads." Broccoli is mostly flower buds, but a cauliflower curd is mostly undeveloped flower-shoot tissue, not buds. **Fix:** "Swell your flower heads", which both sources support. The visual can stay. |
| 8 | 6 | "Those two may have needed just one or two gene changes." | VERIFIED | Kew: "Most of these transformations probably occurred gradually, involving the selection of many genes. Conversely, some transformations would have been quite rapid, involving just one or two gene changes," and Kew gives the flower changes behind cauliflower and broccoli as its example. "May have" is suitably hedged. |
| 9 | 7 | Fatten the stem: kohlrabi | VERIFIED | Kew: enlarged stems (kohlrabi). UF/IFAS: "kohlrabi has been selected for its thickened stems." |
| 10 | 8-9 | Buds along the stalk swell into tiny cabbage heads = Brussels sprouts | VERIFIED | Univ. of Arkansas Extension: "At each node, the juncture of the leaf and main stem, a bud forms and enlarges, much like a tiny cabbage head." Kew: "enlarged side buds" (Brussels sprouts). The 1587 date is not used in the script, so it needs no check here. If it is used later (description, pinned comment), it must be worded as disputed: UArk says "Others contend it was not described until 1587." |
| 11 | 9 | "Just in time for Christmas." | VERIFIED (framing only) | Seasonal framing, not a statistic. No sales or consumption number is given. |
| 12 | 10 | "Taste awful to you? Blame your genes." | VERIFIED (rhetorical, backed by row 13) | Nature News 2006: the gene variant changed how bitter glucosinolate vegetables tasted. It is phrased as a question and the next line gives the evidence. |
| 13 | 11 | "In a two thousand six study, one taste gene mattered." | VERIFIED | Sandell and Breslin, *Current Biology* 2006, "Variability in a taste-receptor gene determines whether we taste toxins in food" (cited by The Scientist). The gene is TAS2R38, the "taster gene" (The Scientist: "everyone has the TAS2R38 gene, also known as the 'taster gene'"). |
| 14 | 11 | "People with two sensitive copies rated these veggies about sixty percent more bitter." | CHANGED | Nature News (18 Sep 2006): 35 volunteers; people with two "sensitive" copies rated the glucosinolate vegetables (including broccoli, cauliflower and Brussels sprouts) about 60% more bitter **than people with two "insensitive" copies**. The non-glucosinolate bitter vegetables were rated equally bitter. Without the comparison group, viewers would read it as "60% more bitter than everyone else", which the study does not say. **Fix:** "...about sixty percent more bitter than people with two insensitive copies." "These veggies" is fine: Brussels sprouts and broccoli were in the tested set. |
| 15 | 12 | "Sprouts: love or hate? Comment." | N/A | CTA, no claim. |

## Wording fixes applied to script.md

1. Shot 1 VO + captions + title: "This weed turned into six of your vegetables." -> **"This wild plant became six of your vegetables."** (captions: THIS WILD / PLANT / BECAME / SIX / OF YOUR / VEGETABLES)
2. Shot 2: "by the Aegean Sea" -> **"by the Mediterranean Sea"** (caption: BY THE / MEDITERRANEAN)
3. Shot 5: "Swell your flower buds" -> **"Swell your flower heads"** (caption: YOUR FLOWER / HEADS)
4. Shot 11: added **"than people with two insensitive copies"** (captions add THAN / TWO / INSENSITIVE / COPIES). The shot grows from 7 s to about 9.5 s (three clips), Shot 12 moves to 0:41-0:46, and the total is about 46 s, roughly 1 s over the 30-45 s target. This is fine for a Short. No new claims were added.

The Full VO block was updated to match. The hooks table in script.md is left as the scriptwriter's record; hooks 1, 2, 4 and 5 still use "weed" or "Aegean" and must not be reused as written.

## Downstream notes (for SEO / thumbnail / description)

- The title, thumbnail words and description must not use "weed" or "Aegean birthplace" either. Use "wild plant" / "wild cabbage" and "Mediterranean".
- If TAS2R38 goes in captions or the description, it is supported (The Scientist).
- If the 1587 date is used, frame it as disputed ("some historians say..."). Do not use the 10,000-years figure.
- No "% of people who hate sprouts" statistic: none is sourced.

## Sources

- Mabry et al. 2021, *Molecular Biology and Evolution* 38(10): https://pmc.ncbi.nlm.nih.gov/articles/PMC8476135/
- Royal Botanic Gardens, Kew, "Taming the savage cabbage": https://www.kew.org/blogs/kew-science/taming-the-savage-cabbage
- UF/IFAS Gardening Solutions, "Cole crop confusion": https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/cole-crop-confusion/
- University of Arkansas Cooperative Extension, Brussels sprouts: https://uaex.uada.edu/yard-garden/resource-library/plant-week/brussels-sprouts-5-17-13.aspx
- Nature News, 18 Sep 2006: https://www.nature.com/news/2006/060918/full/news060918-1.html
- The Scientist, "Greens and genes": https://www.the-scientist.com/greens-and-genes-the-bitter-truth-behind-your-veggie-preferences-72401
- University of Missouri Bond LSC, "A feral past may help chart the future for Brassica vegetables" (checked for the "weed" wording): https://bondlsc.missouri.edu/2021/06/22/a-feral-past-may-help-chart-the-future-for-brassica-vegetables

## Final verdict

**PASS WITH FIXES.** All four fixes are applied in `script.md`. Every remaining claim is VERIFIED against a source opened in this check. Generation may start from the updated script.
