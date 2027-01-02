# Research: Your key could probably open a stranger's door

Format: **did-you-know** (myth vs fact), Short, about 30 s, 8 shots, no people. Checked 2027-01-02.

**Verdict: go, sharpened.** The premise holds as "a stranger's door, *somewhere*". It fails as "your neighbour's door".

## Scores (our judgement; viral counts double, max 50)

| Topic | Viral x2 | Trend | Search | Visual | Total |
|---|---|---|---|---|---|
| **Key opens a stranger's door** | 9 (18) | 7 | 8 | 9 | **42** |
| Pencil vs crayon | 8 (16) | 8 | 5 | 9 | 38 |
| Space cup | 7 (14) | 7 | 5 | 8 | 34 |
| Zipper mechanism | 6 (12) | 6 | 7 | 8 | 33 |

**Outlier (vidIQ, third-party, unverified, Dec 4 snapshot):** Mechanismous, "Pin Tumbler Lock Key Mechanism", 2,326,226 views, 55.6x its 41,875 median (48 Shorts). Caution: a similar title got 30,547 (0.7x). Avoid its lock-picking hits. [S1]

## Key facts

1. **Why a key works.** Two sets of five pins sit in the lock. The right key lifts each bottom pin flush with the plug: "This is called the shear line." Then the plug turns. (Kwikset manual, distributor copy.) [S2]
2. **Kwikset Classic (KW1):** five pin stacks, "six key pin heights", neighbouring cuts limited to a difference of 4. (Lockwiki, a community wiki.) [S3] Supplier chart agrees on the 4. [S4]
3. **Schlage:** cut values 0-9 (ten), limit 7 on conventional keyways (Allegion, Schlage's parent). [S5] Classic cylinders normally come with 5-pin keys. [S6]
4. **Maker's own count:** Kwikset senior brand marketing manager Erik Glassen said KW1 "alone has 10,000 possible key combinations" and Schlage's SC1 "has 72,000" (Marketplace, 22 Mar 2024). [S7]
5. **Homes:** 149,812,000 US housing units, Q3 2026 (Census Bureau via FRED). Includes vacant homes; not "households". [S8]
6. **It happened:** San Antonio area, March 2024. Deputies tested a man's own key in his neighbour's door and it worked. They suspected a home-builder issue. [S9] It involved an assault: do not use as entertainment.
7. **Also:** an Austin apartment complex replaced its locks and two tenants got matching keys (2017). [S10] A Wisconsin driver took the wrong car because "the key actually worked in the wrong vehicle" (2019). [S11]
8. **Age (optional):** the basic idea was used in Egypt about 4,000 years ago; Linus Yale Jr. patented his cylinder version in 1861. [S12] ASME gives 1861 and 1865. [S13] Best left out.

## Our calculation

```python
def f(p,d,m):
    v=[1]*d
    for _ in range(p-1):
        v=[sum(v[j] for j in range(d) if abs(i-j)<=m) for i in range(d)]
    return sum(v)
```

| Type | All patterns | Within limit |
|---|---|---|
| 5 pins, 6 depths, limit 4 | 6^5 = 7,776 | **6,306** |
| 5 pins, 10 depths, limit 7 | 10^5 = 100,000 | **79,666** |

These are ceilings; makers may use fewer. They do not match Glassen's 10,000 and 72,000; his method is not explained. **Use his number, attributed, on screen**; keep ours as a check.

Scale: 149,812,000 / 10,000 = about 15,000 homes per pattern. That is an **illustration only**: it falsely assumes one KW1 lock per home, spread evenly.

## Not supported: wording to avoid

| Avoid | Honest wording |
|---|---|
| "Your key opens your neighbour's door" | "Somewhere, your key probably opens a stranger's door" |
| "15,000 strangers have your key" | "about 10,000 patterns, nearly 150 million homes" |
| "All locks" / worldwide | "one very common US lock type" |

- "Probably" is supported: Marketplace says "Your key will probably work on another home", and that finding it would be tough. It may not hold for restricted or rarer keys.
- No reliable brand share or real-world match rate found.
- Cases 6-7 are not proof of chance matches. Builder or installer causes are likely.
- No picking, bumping, key reading or "try it" lines. Do not show readable cut numbers or a real brand.

## Angles

**Core question:** is my key really unique?

**Used:** (1) lock cutaway; (2) store locks keyed alike [S14]; (3) news scares about matching keys.

**Unused, as far as we found:** the lock as a tiny five-digit code: five pins, six heights, then run out of codes while homes keep multiplying.

## Sources

- S1 https://vidiq.com/youtube-stats/channel/@mechanismous/videos/
- S2 https://s3.amazonaws.com/s3-absupply-net/pdf/vintage-catalogs/kwikset/kwikset-rekeying-manual-bal.pdf
- S3 https://lockwiki.com/index.php/Kwikset_Classic
- S4 https://cdn.shopify.com/s/files/1/0839/9519/files/MACS.pdf
- S5 https://kc.allegion.com/kb/article/what-is-the-maximum-adjacent-cut-specification-or-macs
- S6 https://s3.amazonaws.com/s3-absupply-net/pdf/schlage_key_systems_answer_book.pdf
- S7 https://www.marketplace.org/story/2024/03/22/is-there-a-chance-your-key-could-work-on-another-house
- S8 https://fred.stlouisfed.org/data/ETOTALUSQ176N
- S9 https://www.ksat.com/news/local/2024/03/27/neighbor-mistakenly-enters-wrong-home-with-his-own-house-key-and-beats-79-year-old-man-deputies-say
- S10 https://www.kxan.com/news/local/austin/woman-wakes-to-man-staring-at-her-finds-she-has-same-lock-and-key-as-neighbor/amp/
- S11 https://patch.com/wisconsin/oakcreek/man-borrows-wrong-car-has-key-work-anyway-report
- S12 https://lemelson.mit.edu/resources/linus-yale
- S13 https://www.asme.org/topics-resources/content/linus-yale-jr
- S14 https://www.click2houston.com/news/2013/05/17/low-cost-locks-may-welcome-thieves-into-your-home

## Brief for the scriptwriter

Open on a brass key sliding into a cutaway lock: "Your house key could probably open a stranger's door." Show why it works: five spring-loaded pins, each needing its own height; the right key lines every pin up at one edge, and the cylinder turns. A wrong key leaves one pin blocking. Then the twist: one very common US lock type has about 10,000 possible key patterns, according to a manager at its maker, while America has nearly 150 million homes. Patterns have to repeat. Land on the honest payoff: somewhere, a stranger's door probably fits your key, but you would almost certainly never find it. Keep the lock unbranded, use no people, add no crime story and no how-to, and never invite testing. End on "Did you think your key was one of a kind?"
