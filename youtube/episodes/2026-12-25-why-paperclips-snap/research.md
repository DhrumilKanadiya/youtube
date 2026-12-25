# Research: Why does a paperclip snap when you bend it back and forth?

**Source access:** [O] = page opened through a fetch tool that returns summaries and short quotes, sometimes from a stored copy. [S] = search snippet/title only. No PDFs were read directly.

## Verdict
**Go.** Sharpened question: *"One bend doesn't break it. So why does the tenth?"* ("Tenth" is only an example.)

- **Format:** did-you-know (myth vs fact), Short, 25-35 s. Skip the countdown; the hook is the bend itself.
- **Inspiring outlier:** YT Object "Aluminum Bending Until It Breaks", 4,845,462 views, 21.7x median (vidIQ, unverified, from `insights.md`).

Editorial judgement, 1-10; viral counts double (max 50):

| Topic | Viral x2 | Trend | Search | Visual | Total |
|---|---|---|---|---|---|
| **Paperclip** | 8 | 6 | 7 | 9 | **38** |
| Fingerprint zoom | 8 | 7 | 5 | 9 | 37 |
| Anvil in mercury | 8 | 5 | 6 | 9 | 36 |
| Jupiter as Moon | 7 | 5 | 6 | 9 | 34 |
| Water on the Sun | 7 | 5 | 6 | 8 | 33 |

Viewers own one and can feel the effect. Not a past episode.

## Key facts
1. **It is metal fatigue.** Atoms in the stressed zone slip past each other, making "slip bands"; a crack forms, grows with further cycles, and the metal fails. [O] https://news.ucsb.edu/2022/020766/foreseeing-failure
2. **It starts at the surface.** Fatigue failures almost always begin there. Each reversal flips the outer fibres between high tension and compression, past yield. [O] https://www.epi-eng.com/mechanical_engineering_basics/fatigue_in_metals.htm
3. **Bends create dislocations** (atomic-scale crystal defects) that block each other. This is work hardening. [O] https://www.eng-atoms.msm.cam.ac.uk/sites/default/files/Paperclips.pdf
4. **Yes, it warms.** The American Physical Society's home experiment says about five flexes make the bend feel slightly warm. [O] https://site3.auth.aps.commonspotcloud.com/experiment/physicsathome/paper-clip-heat.cfm The University of Iowa shows the same in bent wire with an infrared camera. [O] https://instructional-resources.physics.uiowa.edu/demos/4b6041-mechanical-equivalent-heat-bend-wire
   - Heat is a by-product, **not** why it snaps. No measured temperature was found. Avoid "90% becomes heat": that figure is disputed. [O] https://pmc.ncbi.nlm.nih.gov/articles/PMC6591169/
5. **Bigger bends break it sooner.** A 180-degree bend typically takes less than half as many bends as 90 degrees; wide variation is normal. [O] https://ate.community/downloads/46608/Paper_Clip_Experiment.pdf

## Does it get stiffer? Use care
Cambridge (fact 3) says a repeatedly bent clip feels stiffer. But clips are already partly work-hardened, and tests on cold-worked low-carbon steel found it *softens* under repeated cycles: [O] https://repository.gatech.edu/server/api/core/bitstreams/b4d1193f-9460-463b-9d80-32fc631fdc88/content (axial, 1018 steel) and [O] https://www.scielo.br/j/mr/a/vxP7kZpn4xTSJmhcvFXSnbt/?lang=en (torsion, drawn steel). Neither tested paperclips.
**Safe:** "At first, the metal can fight back." **Avoid:** "every bend makes it stiffer", "it becomes brittle".

## How many bends?
No single number; definitions of "one bend" differ.

| Source | Conditions | Count |
|---|---|---|
| APS (fact 4) | Same spot; angle not given | About a dozen flexes |
| UCSB (fact 1) | Same spot; angle not given | Probably breaks before 15-20 |
| EPI (fact 2) | Straightened, 90 degrees back and forth | About 25 cycles |
| ReliaWiki [O] https://reliawiki.com/index.php/Paper_Clip_Example | Jumbo clips, 45 degrees, constant rate | Mean about 71 cycles, from a model based on 90/180-degree tests |

**Safe:** "often within a couple of dozen hard bends."

## Payoff: the de Havilland Comet
- Comet G-ALYP broke up off Elba in January 1954 after **1,290 pressurised flights**; the inquiry found pressure-cabin failure caused by fatigue. In a water tank, another Comet's cabin failed after about 3,060 total pressurisations (1,230 flights + 1,830 simulated). [O] https://www.faa.gov/lessonslearned/transportairplane/accidents/G-ALYV
- **"Square passenger windows caused it" is a misleading simplification.** G-ALYP's failure is traced to a roof **aerial (ADF) cut-out**, with fibreglass panels instead of glass. [O] https://aviation-safety.net/wikibase/335195 The Science Museum holds that section, with cracks around the ADF hatches. [O] https://collection.sciencemuseumgroup.org.uk/objects/co202453/section-of-upper-fuselage-of-comet-g-alyp-showing-fatigue-cracks-aircraft-fuselage
- Cracks initiated at rivet holes, says Cambridge. [O] https://www.phase-trans.msm.cam.ac.uk/2018/comet/index.html A secondary summary of Withey (1997) says *bolt* hole. [O] https://artwaste.land/strata/the-hole-beside-the-window/ Sources also disagree on forward vs rear ADF opening. Say **"a small hole by a roof opening"**.
- Corner shape still mattered: FAA says testing found high stress at window corners; the tank aircraft failed at an escape-hatch window corner.
- **Not verified:** the official report (FAA scan) had no readable text; Withey's paper would not open.

## Paperclip is not a miniature Comet
- **Paperclip:** visible permanent bending every cycle; low-cycle fatigue.
- **Classic high-cycle fatigue:** mostly elastic strain, more than about 10,000 cycles; low-cycle is below that, with significant plastic strain. [O] https://www.ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/db45866e2fc0cf164d96828936748e8f_lec21_notes.pdf
- **Comet:** its 1,290 flights fall *below* 10,000, so do **not** call it "high-cycle". The cabin was not visibly bent each flight; stress concentrated locally at openings and holes (our inference).
- **Shared:** repeated load, crack start, growth, final break. **Safe:** "same family of failure". **Avoid:** "exactly the same thing".

## Angles
**Viewer's core question:** Why does it survive one bend but not many?

Common angles in articles and lessons found (no competitor videos watched): (1) defining metal fatigue (UCSB); (2) feel the heat (APS); (3) count the bends (ATE).

**Angle not seen in this limited search:** follow *one crack* from bend one to the snap, then cut to a tiny hole in a jet's roof.

## Brief for the scriptwriter
Open mid-bend, no setup: the clip flexes and survives. Use one steel paperclip as the hero; push into the bend as atoms slip, warmth builds, and a surface crack opens a little further with each reversal until it snaps. Core line: "The last bend didn't break it. Every bend did." Label the atomic and crack views as illustration. Spend at most 6-8 seconds on the Comet: after 1,290 pressurised flights, fatigue tore open a jet's cabin, traced to a small hole by a roof opening, not a passenger window. Show only an intact aircraft and a crack in metal; no crash or victims. Cut the stiffness point first if time is tight. End with a comment prompt: "How many bends did yours last?" Suggest eye care, as snapped wire ends are sharp.
