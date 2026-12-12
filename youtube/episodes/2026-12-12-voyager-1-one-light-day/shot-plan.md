# Shot plan: Voyager 1, one light-day from Earth

**Status: PLAN ONLY. Generation NOT approved. Nothing has been generated, uploaded or charged.**

## Credit totals (OpenArt, priced 2026-12-12 with openart_model_cost)

| Item | Jobs | Credits |
|---|---|---|
| Reference sheets (Seedream 4.5 text2image, 2K) | 4 | 60 |
| Long video: start frames + still shots (Seedream 4.5 image2image, 2K, 16:9) | 46 | 690 |
| Long video: motion clips (Kling 3.0 image2video, std, no sound, 290 s at 25 cr/s) | 33 | 7,250 |
| **LONG VIDEO TOTAL** | 83 | **8,000** |
| Shorts: new 9:16 stills (Seedream 4.5 image2image, 9:16) | 3 | 45 |
| Shorts: 1 new native 9:16 clip (Short 2 bulb-to-Voyager morph, 5 s) + start frame | 2 | 140 |
| Shorts: resize-video of 10 long-video clips to 9:16 (90 s of source, 768p) | 10 | **not priceable yet** (see note) |
| **SHORTS TOTAL (known part)** | 15 | **185 + resize cost** |
| **OVERALL (known part)** | 98 | **8,185 + resize cost** |

- **Account balance: 1,574 credits (Starter plan).** The plan costs about 5.2x the balance. Only about 19% of the long video could be made with current credits. Top-up / upgrade: https://openart.ai/pricing?utm_source=mcp
- **Resize note:** `resize-video` is priced only against a real source video (the free price check refused a placeholder), so it cannot be quoted until the long-video clips exist. Upper bound if resizing turns out dearer than re-generating: regenerate those 10 clips natively in 9:16 with Kling 3.0 = 90 s x 25 + 10 start frames x 15 = **2,400**, making Shorts **2,585** and overall **10,585** at most.
- Prices are for one take per shot. No retakes are included; budget about 20% extra (about 1,600) for rejected takes.
- Prices quoted: Kling 3.0 image2video std, no sound: 5 s = 125, 10 s = 250, 15 s = 375. Seedream 4.5: 15 per image (text2image 2K 4:3 and image2image 2K 16:9).
- Compared and rejected on cost: Seedance 2.5 Draft (480p) is about 60 cr/s, 10 s = 605, 30 s = 1,810 (more than the balance on its own). 290 s would be about 17,500. Wan 3.0 480p = 20 cr/s but lower 2D-cartoon fidelity; Kling 3.0 pro = 35 cr/s.

## Decisions and assumptions

- **Format chosen: shot-plan (b-roll / story).** It is narrator-led cartoon animation with no presenter to camera, so talking-head does not fit. The openart:shot-plan method applies, using its "longer films" route (many segments, a reference set, a cut list).
- **Models:** Seedream 4.5 for all reference sheets, start frames and still shots (it is strongest at 2D animation and cartoon styling and costs 15 credits). Kling 3.0 image2video, std, `generateSound: false`, 5/10/15 s clips, each animated from its Seedream start frame. Characters stay consistent because every start frame is made by image2image from the reference sheets.
- **Audio is not generated in OpenArt.** The narration is one continuous voice-over recorded or TTS'd outside OpenArt. Music and SFX are laid under the whole edit in the editor, because music generated per clip would restart at every cut. All clips are silent.
- **On-screen text, numbers and the counter are NOT generated.** Video models garble text, and every number must be checked against research.md URLs before rendering. All labels ("ARRIVES IN 23:59:59", "25.902 BILLION KM", "~22 W", "69 KB", "LECP", dates and so on) are added as editor overlays in channel colours (orange-gold on purple). Prompts ask for blank panels or screens where text will go.
- **Still shots (S)** are single Seedream images animated in the editor (slow push/pan, overlay animation), used for diagram and label-heavy beats. That saves 125 s of Kling video (about 3,125 credits).
- **Shorts reuse the long video:** the motion clips are resized 16:9 to 9:16 with `resize-video` (roughly two thirds of each vertical frame is AI-filled, so the subject sits smaller; review joins). Stills are re-made natively at 9:16 by image2image, because that is cheaper than a resize (15 credits). Only one new clip is needed (the Short 2 morph).
- **OpenArt project/folder:** channel.md leaves "OpenArt project + folder" blank. Before any generation, the user must name the project and folder (suggestion: project "Xplane", folder "2026-12-12 Voyager 1"). None was created.
- **Real person:** the script's "cartoon Carl Sagan" is drawn as a generic, non-likeness cartoon astronomer chairing a committee. The narration names him; the picture does not imitate him.
- **Long runtime:** 6:55 including CTA (415 s) = 290 s of motion clips + 125 s of stills. 46 shots.
- **Delivery:** OpenArt does not join clips. Delivery is numbered clips plus this cut list, for assembly in an editor along with the VO, music, SFX and overlays.

## Shared prompt blocks (paste word for word into every prompt that uses them)

- **STYLE:** "Flat 2D cartoon animation, clean thick dark-indigo outlines, soft cel shading, rounded friendly shapes, deep purple/indigo starry space palette with warm orange-gold accent light, simple stick-figure-friendly world, kid-friendly YouTube explainer look, no text, no letters, no logos, no watermark."
- **BULBY:** "Bulby, a cute cartoon lightbulb character: round glass bulb head glowing soft warm yellow, silver screw base as a neck, big oval black eyes with white highlights, small curved smile, thin black stick arms and legs, white cartoon gloves." (from ref R1)
- **ORANGE:** "Orangey, a small round orange cartoon character: bright orange body with a tiny green leaf on top, dot eyes, rosy cheeks, thin black stick arms and legs, expressive eyebrows." (from ref R2; rename to the channel's actual name for this character if it has one, and replace R1/R2 with the channel's existing character art if available, which saves 30 credits and matches past videos)
- **VOYAGER:** "Cartoon Voyager 1 space probe with a friendly face: a large white satellite dish as its head with two small round eyes on the dish rim, small boxy gold-foil body, one long thin magnetometer boom like an arm, a short antenna, a small round RTG power pod on a short boom, simplified and cute." (from ref R3)

## Reference set (generate first, inspect before anything else)

| Ref | Model | Ratio | Prompt |
|---|---|---|---|
| R1 | Seedream 4.5 text2image | 4:3 | Character turnaround sheet on plain light-purple background, front, 3/4 and side views, neutral pose plus one waving pose: BULBY. STYLE. |
| R2 | Seedream 4.5 text2image | 4:3 | Character turnaround sheet on plain light-purple background, front, 3/4 and side views, neutral and confused poses: ORANGE. STYLE. |
| R3 | Seedream 4.5 text2image | 4:3 | Prop/character sheet on plain dark-purple background, front, side and 3/4 views, plus one waving pose: VOYAGER. STYLE. |
| R4 | Seedream 4.5 text2image | 16:9 | Style frame: empty deep purple/indigo starfield, scattered twinkling stars, faint orange-gold nebula glow at one edge, small cartoon Earth lower left. STYLE. |

Every start frame or still below is Seedream 4.5 image2image using the listed refs, then (V shots) animated by Kling 3.0 image2video std with no sound. "Prompt" gives the picture (start frame) / the motion (Kling). STYLE and the character blocks are added to every prompt.

---

## LONG VIDEO: 16:9, 6:55, 46 shots (33 motion clips V, 13 stills S)

### 0:00-0:15 HOOK
| # | Time | Dur | Type | Refs | Prompt (frame / motion) | Script lines covered | Overlay (editor) |
|---|---|---|---|---|---|---|---|
| 1 | 0:00-0:05 | 5 s | V | R1 | Frame: dark room, close-up of BULBY holding a smartphone, screen shows a blank chat window with a small cartoon probe avatar, his glow lighting his face. / Motion: Bulby's thumbs tap the screen eagerly, he grins. Static camera. | "Your hello to Voyager 1..." | chat name "VOYAGER 1", typed "hi!", keyboard clicks SFX |
| 2 | 0:05-0:10 | 5 s | V | R1 | Frame: over-the-shoulder on BULBY's phone, a round speech bubble on the screen. / Motion: his thumb presses send, the bubble pops off the screen and flies up out of frame leaving a sparkle trail. | "...needs 24 hours to arrive." | counter appears top corner: ARRIVES IN 23:59:59 / REPLY IN 47:59:59 |
| 3 | 0:10-0:15 | 5 s | V | R3, R4 | Frame: deep purple starfield, a glowing white speech bubble in the foreground, a tiny VOYAGER far in the distance. / Motion: the bubble streaks away from camera toward the distant probe, camera slowly pushes forward. | "How is a 49-year-old robot still answering, before its power dies?" | counter |

### 0:15-0:40 THE PROMISE
| # | Time | Dur | Type | Refs | Prompt | Script lines | Overlay |
|---|---|---|---|---|---|---|---|
| 4 | 0:15-0:25 | 10 s | V | R4 | Frame: wide space shot, the glowing speech bubble beside a cartoon grey Moon, a small red Mars further ahead. / Motion: camera pulls back and tracks as the bubble glides past the Moon, then past Mars. | "On November 18th, 2026... light... needs a whole day to get there." | counter 23:59:35 |
| 5 | 0:25-0:35 | 10 s | V | R2 | Frame: ORANGE standing in front of a big blank floating screen panel (purple with orange rim) in space. / Motion: Orangey taps the panel twice with one finger, tilts his head, eyebrows raised in confusion. Medium shot, static. | "So while our little 'hi' crawls across space, let's tell Voyager's story..." | counter on the panel, barely moving |
| 6 | 0:35-0:40 | 5 s | S | R3, R4 | Still: VOYAGER alone, small, centred in an enormous empty purple starfield, soft orange rim light. Editor: slow push in. | "...and what happens as it slowly goes quiet. Keep an eye on that counter." | "1 LIGHT-DAY" |

### 0:40-1:40 WHAT "ONE LIGHT-DAY" MEANS
| # | Time | Dur | Type | Refs | Prompt | Script lines | Overlay |
|---|---|---|---|---|---|---|---|
| 7 | 0:40-0:50 | 10 s | S | R4 | Still, extra-wide 16:9: cartoon Earth at the far left, a long yellow cartoon tape-measure ruler stretching right across space to a tiny VOYAGER at the far right edge. Editor: pan left to right along the ruler. | "Here's the official number... about 25.9 billion kilometers... about 16.1 billion miles." | 16.094 BILLION MILES / 25.902 BILLION KM, ticking up (verify) |
| 8 | 0:50-1:00 | 10 s | S | R4 | Still: a long tidy row of identical tiny cartoon Sun-and-Earth pairs lined up end to end, receding into the distance across a purple starfield. Editor: slow pan along the row. | "...line it up about 173 times." | "about 173 x Earth-to-Sun (approx.)" |
| 9 | 1:00-1:05 | 5 s | V | R3, R4 | Frame: VOYAGER drifting alone, nothing else in sight. / Motion: Voyager slowly looks left and right, alone, and gives a tiny lonely wave. Slow pull back. | "No other thing humans have ever made has gone this far... completely on its own." | none |
| 10 | 1:05-1:15 | 10 s | V | R1 | Frame: BULBY on the left half of a split frame holding a phone to his ear, the right half an empty purple wall with a large blank flip calendar. / Motion: Bulby waits on the phone, taps his foot, the calendar pages flip once. | "So when NASA sends a command... another day to come back." | CALLING... / DAY 1... DAY 2 |
| 11 | 1:15-1:20 | 5 s | S | none | Still: a large cartoon flip desk calendar, blank pages, on a purple background with orange shading. Editor: animate page flip. | "Suzy Dodd... it now takes another day for Voyager to respond." | DAY 1 -> DAY 2, quote card "it now takes another day..." (verify wording) |
| 12 | 1:20-1:30 | 10 s | V | R1, R2 | Frame: BULBY and ORANGE side by side on a couch, Bulby holding a phone. / Motion: Bulby speaks into the phone and waits; Orangey checks a blank wall clock; both slump in boredom; time-lapse light change on the wall. | "A phone call to Voyager is a two-day phone call... 'good, thanks!' on Wednesday." | MON -> WED |
| 13 | 1:30-1:35 | 5 s | V | R1 | Frame: a cartoon mission-control desk, BULBY in a headset holding a giant wrench. / Motion: Bulby sends a fix by pressing a big button, then sits back and taps his fingers, waiting. | "If something goes wrong... a two-day round trip." | "2-DAY ROUND TRIP" |
| 14 | 1:35-1:40 | 5 s | V | R2 | Frame: ORANGE next to a big blank counter panel, night-time purple. / Motion: Orangey sighs and pulls on a tiny pair of striped pajamas and a nightcap. | RETENTION BEAT pattern break: "Our message? Still on its way. It's going to be a long night." | zoomed counter 23:58:20, drum hit SFX |

### 1:40-2:40 THE TWIN THAT TOOK THE SHORTCUT
| # | Time | Dur | Type | Refs | Prompt | Script lines | Overlay |
|---|---|---|---|---|---|---|---|
| 15 | 1:40-1:50 | 10 s | V | R3 | Frame: a 1970s cartoon launch pad at sunrise, two identical VOYAGER probes side by side on small rockets, each wearing a blank name-tag sticker. / Motion: the left probe gives a little wave and its rocket launches upward in a puff of cartoon smoke. | "Voyager 1 has a twin. Voyager 2 launched first, on August 20th, 1977." | name tags VOYAGER 2 / VOYAGER 1, "AUG 20, 1977" |
| 16 | 1:50-1:55 | 5 s | V | R3 | Frame: the same launch pad, one probe left on its rocket. / Motion: the remaining rocket launches upward fast. | "Voyager 1 left about two weeks later, on September 5th." | "SEPT 5, 1977" |
| 17 | 1:55-2:05 | 10 s | V | R3, R4 | Frame: overhead view of a curved cartoon race track drawn in space, two VOYAGER probes on it. / Motion: the rear probe speeds up with speed lines and zooms past the front one. | "...should arrive second, right? Nope... It overtook its twin..." | "beep beep" SFX, tags 1 and 2 |
| 18 | 2:05-2:15 | 10 s | V | R3 | Frame: a giant cartoon Jupiter with swirly orange bands and the Great Red Spot filling most of the frame, small VOYAGER in front. / Motion: Voyager turns its dish toward Jupiter and a camera flash goes off; a small white photo frame pops out. | "...and reached Jupiter first. The little sibling won the race." | none |
| 19 | 2:15-2:25 | 10 s | V | R3, R4 | Frame: VOYAGER flying fast through the starfield with speed lines. / Motion: tracking shot alongside Voyager, stars streak past. | "And it has never really slowed down... about 17 kilometers every second..." | "~17 KM / SECOND (relative to the Sun)" |
| 20 | 2:25-2:30 | 5 s | V | R3 | Frame: VOYAGER cruising, medium close. / Motion: a small orange question mark pops up above Voyager and bobs. | RETENTION BEAT open loop: "Seventeen kilometers a second sounds fast." | none |
| 21 | 2:30-2:40 | 10 s | S | R3, R4 | Still: VOYAGER small in the lower right of a wide starfield, a faint dotted line trailing back toward a tiny Earth. Editor: slow pull out. | "But hold onto that number... We'll get to it in a minute." | none |

### 2:40-3:40 THE PALE BLUE DOT AND THE GOLDEN RECORD
| # | Time | Dur | Type | Refs | Prompt | Script lines | Overlay |
|---|---|---|---|---|---|---|---|
| 22 | 2:40-2:50 | 10 s | V | R3, R4 | Frame: VOYAGER in dark space, small pink cartoon hearts drifting by. / Motion: Voyager slowly turns around and looks back over its shoulder, like someone glancing home. | "On Valentine's Day, 1990, about 6 billion kilometers out, Voyager 1 turned its camera back..." | "FEB 14, 1990" |
| 23 | 2:50-3:00 | 10 s | V | none | Frame: a huge black frame crossed by soft grainy beams of light, a single faint speck in one beam. / Motion: steady fast zoom in toward the speck, through the light beam. | "And Earth wasn't even one pixel..." | none |
| 24 | 3:00-3:10 | 10 s | S | none | Still: one big square pixel filling the screen, outlined in orange, with a tiny pale blue dot far smaller than the square inside it. Editor: slow push in. | "...about 0.12 of a pixel... Every person you've ever met... This picture is called the Pale Blue Dot... more than four times farther than that." | "EARTH: about 0.12 of a pixel (NASA)", "PALE BLUE DOT" |
| 25 | 3:10-3:20 | 10 s | V | none | Frame: a shiny golden record disc on a purple starfield. / Motion: the disc rotates slowly; small icons float out of it: a blank photo frame, music notes, a guitar, blank speech bubbles. | "It carries the Golden Record... 116 images, sounds from Earth, music, including Chuck Berry's 'Johnny B. Goode', and greetings..." | "116 IMAGES", hello in several scripts on the bubbles |
| 26 | 3:20-3:30 | 10 s | S | none | Still: a generic cartoon astronomer (no real-person likeness) in a tweed jacket at a long table with four cartoon committee members, holding up a golden record. Editor: slow push. | "A committee chaired by the astronomer Carl Sagan picked what went on it." | none |
| 27 | 3:30-3:40 | 10 s | V | R2 | Frame: ORANGE beside a cartoon record player with the golden record on it. / Motion: Orangey drops the needle and starts air-guitaring wildly, then freezes mid-pose, looks at camera, embarrassed, and lowers his arms. | RETENTION BEAT pattern break (no VO) | cut-in counter 23:57:00, guitar riff SFX (licensed or generic, not the real recording) |

### 3:40-4:40 HOW IT STILL TALKS TO US
| # | Time | Dur | Type | Refs | Prompt | Script lines | Overlay |
|---|---|---|---|---|---|---|---|
| 28 | 3:40-3:50 | 10 s | V | R1 | Frame: a cartoon kitchen fridge, door closed, BULBY standing next to it. / Motion: the fridge door swings open, a small bulb inside glows; Bulby looks at it, then turns to the camera, horrified, hands on cheeks. | "...a radio transmitter that puts out about 22 watts... the light bulb in your fridge." | "VOYAGER'S TRANSMITTER: about 22 watts" |
| 29 | 3:50-3:55 | 5 s | S | none | Still: three-panel comparison: a giant stadium floodlight (crossed out), a giant laser beam (crossed out), and a tiny fridge bulb glowing. Editor: panels pop in. | "Not a stadium floodlight. Not a giant laser. A fridge bulb, shouting across 25.9 billion kilometers..." | X marks animated |
| 30 | 3:55-4:05 | 10 s | V | R3, R4 | Frame: VOYAGER on the far right, a tiny Earth on the far left, a wavy orange signal line between them. / Motion: the wavy line travels from Voyager toward Earth, getting thinner and fainter until it becomes a faint dotted thread. | "By the time that signal reaches Earth, it's less than an attowatt." | "less than 1 attowatt" |
| 31 | 4:05-4:15 | 10 s | S | none | Still: a cartoon radio dish antenna on Earth at night catching a faint dotted thread from the sky, ears-cupped pose implied by its shape. Editor: slow push. | "That's a billionth of a billionth of a watt... seventeen zeros, then a one. And NASA still catches it..." | "0.000000000000000001 W" typed out digit by digit |
| 32 | 4:15-4:25 | 10 s | V | R1 | Frame: a chunky 1970s cartoon computer with blinking lights and a blank sticker, an 8-track-style tape recorder beside it; BULBY holding up a modern phone. / Motion: the tape reels spin; Bulby holds up the phone showing one photo and nods knowingly. | "Its brain runs on about 69 kilobytes... One photo on your phone takes up more space..." | "69 KB", "bigger than this" |
| 33 | 4:25-4:30 | 5 s | V | none | Frame: a cartoon NASA-style control room (no real logos) with a big console and one large blank status light. / Motion: the light blinks green twice. | RETENTION BEAT payoff: "And here's that weird problem I promised. Remember the 17 kilometers a second?" | "STATUS CHECK RECEIVED" |
| 34 | 4:30-4:40 | 10 s | V | R3, R4 | Frame: empty starfield where VOYAGER was, a faint outline of where it used to be. / Motion: camera pans right fast to find VOYAGER far off, which gives a little wave. | "...already moved about 1.5 million kilometers farther away... from somewhere it's already left." | "1.5 MILLION KM LATER" banner |

### 4:40-5:50 THE SLOW GOODBYE
| # | Time | Dur | Type | Refs | Prompt | Script lines | Overlay |
|---|---|---|---|---|---|---|---|
| 35 | 4:40-4:50 | 10 s | V | R3 | Frame: VOYAGER in darker, dimmer purple space, a big cartoon battery icon floating beside it, mostly full. / Motion: the battery's charge bars drain one by one, the scene light dims slightly. | "But Voyager has a problem it can't outrun... drops by about 4 watts every year." | "-4 W / year" |
| 36 | 4:50-5:00 | 10 s | V | none | Frame: a cartoon control panel with a row of chunky toggle switches, all on and glowing, blank labels. / Motion: a white cartoon-gloved hand gently flips one switch to off; its glow fades; a tiny heart floats up. | "Less power means fewer things... In April 2026, the team switched off... Low-Energy Charged Particles instrument... one more year..." | "LECP", "APRIL 2026", "+1 YEAR" |
| 37 | 5:00-5:10 | 10 s | V | R1 | Frame: BULBY holding a phone with a red low-battery icon. / Motion: Bulby nervously swipes away app tiles one at a time, sweating. | "Imagine your phone at 5 percent... except the phone is 25.9 billion kilometers away. So NASA has had to make hard choices." | "5%" |
| 38 | 5:10-5:20 | 10 s | V | R3 | Frame: the same control panel, only two switches still glowing, VOYAGER's face reflected softly. / Motion: the two lit switches pulse gently in rhythm, as if humming. | "Now only two science instruments are still on: the magnetometer and the plasma wave subsystem." | "MAGNETOMETER", "PLASMA WAVE" |
| 39 | 5:20-5:30 | 10 s | S | R3, R4 | Still: VOYAGER very small in a vast, dark starfield, its glow faint. Editor: very slow pull out. | "The team hopes to keep at least one of them running into the 2030s." | "into the 2030s (hope)" |
| 40 | 5:30-5:40 | 10 s | V | R3 | Frame: VOYAGER drifting, a blank cartoon calendar floating beside it. / Motion: the calendar pages spin quickly and blur, then stop on a blank page with a question mark. | "But there's no fixed end date. Nobody knows exactly when Voyager will go quiet." | "?" |
| 41 | 5:40-5:50 | 10 s | V | R1 | Frame: BULBY in front of a big blank counter panel. / Motion: Bulby stares at the panel, blinks slowly, then shrugs. | RETENTION BEAT twist: "Which brings us back to our message... how close our 'hi' is?" | counter 23:54:10 |

### 5:50-6:40 THE TWIST AND THE WARM ENDING
| # | Time | Dur | Type | Refs | Prompt | Script lines | Overlay |
|---|---|---|---|---|---|---|---|
| 42 | 5:50-6:00 | 10 s | S | R3, R4 | Still, ultra-wide: cartoon Earth at the far left with a tiny glowing speech bubble just outside it, a very long empty dotted line across space to a tiny VOYAGER at the far right. Editor: pan from bubble to Voyager. | "It's not even close... We'll be hearing from Voyager the day after tomorrow." | "our 'hi!'", counter ARRIVES IN 23:54 / REPLY IN 47:54 |
| 43 | 6:00-6:10 | 10 s | V | R3 | Frame: a second VOYAGER (twin) in the distance with a small blank calendar beside it. / Motion: the twin flies closer and gives a big thumbs-up with its boom arm. | "Its twin, Voyager 2, should reach one light-day in November 2035." | "2035", "my turn next" |
| 44 | 6:10-6:25 | 15 s | V | R1, R2 | Frame: BULBY and ORANGE sitting side by side on a house roof at night, seen from behind, under a huge purple starry sky. / Motion: they look up; a shooting star crosses; Orangey leans his head on Bulby's shoulder; slow tilt up to the sky. | "Think about that. In 1977... still out there, still saying hello." | none |
| 45 | 6:25-6:40 | 15 s | S | R4 | Still: wide night sky, deep purple, one tiny warm orange point of light among the stars. Editor: slow push to the light. | "That's the big idea... the universe is still listening." | "Launched 1977. Still saying hello." |

### 6:40-6:55 CTA
| # | Time | Dur | Type | Refs | Prompt | Script lines | Overlay |
|---|---|---|---|---|---|---|---|
| 46 | 6:40-6:55 | 15 s | S | R4 | Still: end-screen background, purple starfield with two empty soft-glow rectangles (left, right) for end cards. | "We just went 25.9 billion kilometers out... see you the day after tomorrow, when Voyager writes back." | YouTube end cards: deep-sea diving video (left), subscribe + brain logo (right) |

**Long totals:** 46 shots; 33 V clips = 290 s and 13 S stills = 125 s. V split: 5 s clips: #1, 2, 3, 9, 13, 14, 16, 20, 33 (9 clips = 45 s = 1,125 cr); 15 s clip: #44 (375 cr); 10 s clips: the other 23 (230 s = 5,750 cr). Total Kling = 7,250. Images: 4 refs + 33 start frames + 13 stills = 50 x 15 = 750. **Long total 8,000.**

---

## SHORT 1: "The 2-day phone call": 9:16, about 44 s, 7 shots

Built from resized long-video clips plus 2 new vertical stills. VO is the Short 1 script, recorded separately.

| # | Time | Dur | Source | Prompt / action | Script lines | Overlay |
|---|---|---|---|---|---|---|
| S1-1 | 0:00-0:05 | 5 s | resize long #1 to 9:16 | Bulby typing (AI-extended top/bottom) | HOOK: "You just texted this robot hi, but the reply takes 48 hours, and it might die before it answers." | "REPLY IN 47:59:59" at top, "VOYAGER 1" |
| S1-2 | 0:05-0:10 | 5 s | resize long #3 to 9:16 | bubble streaks upward/away into stars | "This is Voyager 1. On November 18th, 2026..." | "25.9 BILLION KM" ruler |
| S1-3 | 0:10-0:15 | 5 s | NEW still, Seedream image2image 9:16 from long #6 frame | VOYAGER alone in a tall purple starfield; editor push | "...first human-made object one light-day from Earth. Light itself needs 24 hours to reach it." | "1 LIGHT-DAY" |
| S1-4 | 0:15-0:21 | 6 s | NEW still, Seedream 9:16 | Vertical split: top half a blank flip calendar, bottom half a second blank flip calendar, purple/orange | "So a message takes about a day to get there..." | "DAY 1" (top) / "DAY 2" (bottom) |
| S1-5 | 0:21-0:28 | 7 s (from 10 s) | resize long #12 to 9:16 | Bulby and Orangey waiting on the phone | "...and the answer takes about another day... a two-day phone call." | none |
| S1-6 | 0:28-0:40 | 12 s (from 10 + 10 s) | resize long #35 and #36 to 9:16 | battery drains, then LECP switch flips off | "And it's running low... 4 watts a year... switched off another instrument in April 2026..." | "-4 W / year", "LECP", "APRIL 2026" |
| S1-7 | 0:40-0:45 | 5 s (from 10 s) | resize long #41 to 9:16 | Bulby stares, then shrugs (use the end of the clip) | "Our message? Still on its way. Full story on the channel." | counter 47:59:20 |

Short 1 cost: 2 stills x 15 = 30 credits + 6 resize jobs (#1, #3, #12, #35, #36, #41 = 50 s of source) at a price that can't be quoted yet.

## SHORT 2: "A fridge bulb from 25.9 billion km": 9:16, about 44 s, 6 shots

| # | Time | Dur | Source | Prompt / action | Script lines | Overlay |
|---|---|---|---|---|---|---|
| S2-1 | 0:00-0:04 | 4 s (from 10 s) | resize long #28 to 9:16 | fridge door swings open, bulb glows (first half of clip) | HOOK: "This fridge bulb is calling you from 25.9 billion kilometers away." | "THIS IS CALLING US FROM 25.9 BILLION KM" |
| S2-2 | 0:04-0:09 | 5 s | NEW native 9:16 clip: Seedream 9:16 start frame (refs R3, R4) + Kling 3.0 image2video std 5 s, no sound | Frame: close-up of a glowing fridge bulb in a tall purple starfield. / Motion: the bulb's glow swells and it morphs into VOYAGER, which waves. | "Well, almost. Voyager 1, the farthest human-made object ever..." | "~22 W" |
| S2-3 | 0:09-0:14 | 5 s | NEW still, Seedream image2image 9:16 from long #29 | vertical stack: crossed-out floodlight, crossed-out laser, tiny glowing fridge bulb | "...a transmitter of about 22 watts... about the same as a fridge light bulb." | X marks |
| S2-4 | 0:14-0:24 | 10 s | resize long #30 to 9:16 | signal line fades to a dotted thread reaching tiny Earth | "By the time that signal reaches us, it's less than an attowatt... a billionth of a billionth of a watt." | "less than 1 attowatt" |
| S2-5 | 0:24-0:34 | 10 s | resize long #32 to 9:16 | retro computer + spinning 8-track-style tape | "It runs on about 69 kilobytes... 8-track-style tape recorder. It launched in 1977." | "69 KB", "1977" |
| S2-6 | 0:34-0:44 | 10 s | resize long #34 to 9:16 | camera finds Voyager far off to the right, it waves | "...already about 1.5 million kilometers farther away. Still saying hello." | "1.5 MILLION KM LATER" |

Short 2 cost: 1 start frame + 1 still = 30, Kling 5 s = 125, so 155 credits + 4 resize jobs (#28, #30, #32, #34 = 40 s of source) at a price that can't be quoted yet.

**Shorts known total:** 3 stills (S1-3, S1-4, S2-3) + 1 start frame (S2-2) = 60, plus Kling 125 = **185**.

**Resize jobs total:** 10 long clips (#1, #3, #12, #35, #36, #41, #28, #30, #32, #34), 90 s of source. Resize keeps full clip length, so the 10 s clips trimmed in the edit are still charged at 10 s.

---

## Generation order (only once approved and a project/folder is named)

1. R1-R4 reference sheets (60 cr), then inspect and fix.
2. Draft pass on one scene first (suggest 0:00-0:40, shots 1-6: 5 images + 5 clips = 75 + 750 = 825 cr, within the current balance) to settle the look before committing the rest.
3. Remaining long-video start frames, stills, then clips, in story order.
4. Review all long clips; then resize the 10 clips for Shorts, plus the Short stills and S2-2.
5. Record every result link in the table below.

## Result links

| Shot | Result link |
|---|---|
| (none yet: generation not approved) | |
