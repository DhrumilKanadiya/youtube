# Script: Voyager 1, one light-day from Earth

**Format:** long video, 16:9, animated cartoon style (Bulby + the orange character), English
**Target length:** 6-7 minutes at about 150 words per minute
**Working title (from research):** "We Texted the Farthest Robot Ever. The Reply Takes 2 Days."
**Thumbnail (from research):** cartoon Voyager waving alone in a purple starfield, bold orange text "1 DAY TO SAY HI"
**Angle:** "Text Voyager". Bulby sends Voyager 1 a "hi!" at 0:00. A counter stays on screen the whole video and barely moves.

**Fact rule:** every number below comes from the "Key facts" list in research.md. The research notes say those facts came from search-result summaries, not from the pages themselves, so check the on-screen numbers against the cited URLs before rendering. Anything I could not source is flagged under "Unverified / left out" at the bottom.

---

## Hooks (5 written, scored with hookscore.py)

All five are scored with `hookscore.py` from the yt-script skill (pinned commit a2feb21). The scorer weights the verdict 60% mean and 40% weakest property. My first set of five all scored WEAK (38-50) because of low curiosity, so I rewrote them. These are the five rewrites.

| # | Formula (intended) | Hook | Spec | Addr | Stakes | Curio | Brev | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | The Question | "Your hello to Voyager 1 needs 24 hours to arrive. How is a 49-year-old robot still answering before its power dies?" | 100 | 76 | 62 | 76 | 100 | **74 STRONG** |
| 2 | The Clock | "You just texted this robot hi, but the reply takes 48 hours, and it might die before it answers." | 51 | 76 | 88 | 58 | 100 | 65 WORKABLE |
| 3 | The Impossible Claim | "How is a robot with a fridge-bulb radio still calling you from 25.9 billion kilometers away, before it goes dead?" | 56 | 46 | 88 | 76 | 100 | 62 WORKABLE |
| 4 | The Superlative | "This is the farthest thing humans ever built, but you'd wait 2 days for it to say hi, and it's dying." | 56 | 46 | 62 | 41 | 100 | 53 WEAK |
| 5 | The Comparison | "Your fridge light bulb has about the same power as the radio on the farthest robot ever. So why can you still hear it?" | 35 | 96 | 22 | 59 | 100 | 46 WEAK |

(The classifier matched #1 and #3 to The Question, #4 to The Receipt, and #2 and #5 to nothing it recognised. The "intended" column is the formula each one was written from.)

**Winner: #1 (74, STRONG).** Weakest property is stakes (62). The script backs it up straight away with "running out of power".
**Runner-up: #2 (65, WORKABLE).** This becomes the Short 1 hook.

Why #1 fits: the 24-hour number confirms the "light-day" news the title promises. "How is it still answering?" opens the question the whole video answers. "Before its power dies" adds the emotional clock.

---

## Full script

### 0:00-0:15 | HOOK
[VISUAL: Black screen. A phone keyboard clicks. Bulby, the lightbulb character, types "hi!" into a chat window. The contact name is "VOYAGER 1" with a little cartoon probe avatar. He hits SEND. A counter appears in the top corner, orange on purple: "ARRIVES IN 23:59:59 / REPLY IN 47:59:59". The bubble shoots off screen into a starfield.]

**NARRATOR:** Your hello to Voyager 1 needs 24 hours to arrive. How is a 49-year-old robot still answering, before its power dies?

### 0:15-0:40 | THE PROMISE
[VISUAL: Pull back. The message bubble flies past the Moon, then Mars. The counter has barely moved (23:59:35). The orange character taps the counter, confused.]

**NARRATOR:** On November 18th, 2026, Voyager 1 became the first human-made object ever to reach one light-day from Earth. That's so far that light, the fastest thing there is, needs a whole day to get there. So while our little "hi" crawls across space, let's tell Voyager's story: how it got there, how it still talks to us, and what happens as it slowly goes quiet. Keep an eye on that counter.

### 0:40-1:40 | WHAT "ONE LIGHT-DAY" MEANS
[VISUAL: A cartoon ruler stretches out from Earth. The label ticks up: "16.094 BILLION MILES / 25.902 BILLION KM". Then a row of tiny Suns-and-Earths lined up end to end with a label "about 173 x Earth-to-Sun (approx.)".]

**NARRATOR:** Here's the official number. At 2:16 in the morning, Pacific time, on November 18th, Voyager 1 hit about 25.9 billion kilometers from Earth. That's about 16.1 billion miles.

To picture it: take the distance from Earth to the Sun, the one that gives us our whole year, and line it up about 173 times. That's how far Voyager is. And no other thing humans have ever made has gone this far. Not one. Voyager 1 is out there completely on its own.

[VISUAL: Split screen. Left: Bulby on a phone with "CALLING..." on screen. Right: a calendar flips "DAY 1... DAY 2".]

**NARRATOR:** So when NASA sends a command, it takes about a day to get there. And the answer takes about another day to come back. Voyager's project manager, Suzy Dodd, put it simply: it now takes another day for Voyager to respond. A phone call to Voyager is a two-day phone call. Imagine asking a friend "how are you?" on Monday and hearing "good, thanks!" on Wednesday. If something goes wrong out there, the team can't just fix it fast. Every single fix is a two-day round trip.

**[RETENTION BEAT: pattern break]**
[VISUAL: Hard cut to the counter, zoomed in, with a dramatic drum hit. It reads 23:58:20. The orange character sighs and puts on a tiny pair of pajamas.]

**NARRATOR:** Our message? Still on its way. It's going to be a long night.

### 1:40-2:40 | THE TWIN THAT TOOK THE SHORTCUT
[VISUAL: 1977. A cartoon launch pad. Two identical probes, "VOYAGER 2" and "VOYAGER 1", with name tags. Voyager 2 launches first with a little wave. Calendar shows "AUG 20, 1977". Then Voyager 1 launches, "SEPT 5, 1977".]

**NARRATOR:** Voyager 1 has a twin. Voyager 2 launched first, on August 20th, 1977. Voyager 1 left about two weeks later, on September 5th.

So the twin that left second should arrive second, right? Nope. Voyager 1 was on a faster path. It overtook its twin and reached Jupiter first. The little sibling won the race.

[VISUAL: Race-track style overhead. Voyager 1 zooms past Voyager 2 with a "beep beep". A giant cartoon Jupiter fills the screen and Voyager 1 snaps a photo.]

**NARRATOR:** And it has never really slowed down. Right now it's moving at about 17 kilometers every second, relative to the Sun.

**[RETENTION BEAT: open loop]**
[VISUAL: Voyager 1 cruising. A small question mark pops up above it.]

**NARRATOR:** Seventeen kilometers a second sounds fast. But hold onto that number, because it creates a weird problem every time NASA checks in. We'll get to it in a minute.

### 2:40-3:40 | THE PALE BLUE DOT AND THE GOLDEN RECORD
[VISUAL: Valentine's hearts drift past. Calendar: "FEB 14, 1990". Voyager 1 turns around in the dark, like someone looking back over their shoulder.]

**NARRATOR:** On Valentine's Day, 1990, about 6 billion kilometers out, Voyager 1 turned its camera back toward home and took a picture of Earth.

[VISUAL: A huge black frame with grainy light rays. Zoom in, zoom in, zoom in until one pixel fills the screen. Inside it, a dot much smaller than the pixel. Label: "EARTH: about 0.12 of a pixel (NASA)".]

**NARRATOR:** And Earth wasn't even one pixel. According to NASA, it was about 0.12 of a pixel, around a tenth. Every person you've ever met, every city, every ocean, every birthday party, all of it fits inside that tiny speck. This picture is called the Pale Blue Dot. And remember, that was at about 6 billion kilometers. Voyager is now more than four times farther than that.

[VISUAL: A shiny golden disc rotates. Floating icons pop out of it: a photo frame with "116", music notes, a guitar, speech bubbles saying "hello" in different scripts. A cartoon Carl Sagan at a table with a committee, holding a record.]

**NARRATOR:** And Voyager isn't flying empty-handed. It carries the Golden Record, a message for anyone who might find it. It has 116 images, sounds from Earth, music, including Chuck Berry's "Johnny B. Goode", and greetings in many languages. A committee chaired by the astronomer Carl Sagan picked what went on it.

**[RETENTION BEAT: pattern break]**
[VISUAL: The orange character drops the needle on the Golden Record and starts air-guitaring. Cut to the counter: 23:57:00. He stops, embarrassed.]

### 3:40-4:40 | HOW IT STILL TALKS TO US
[VISUAL: A fridge door opens. The little bulb inside glows. Bulby looks at it, then at the camera, horrified. Label: "VOYAGER'S TRANSMITTER: about 22 watts".]

**NARRATOR:** So how does something that far away still talk to us? With a radio transmitter that puts out about 22 watts. That's roughly the same as the light bulb in your fridge. Not a stadium floodlight. Not a giant laser. A fridge bulb, shouting across 25.9 billion kilometers of empty space.

[VISUAL: A wavy signal line travels from Voyager to Earth, getting fainter and thinner until it's a dotted line. Label: "Arrives at Earth: less than 1 attowatt = 0.000000000000000001 W".]

**NARRATOR:** By the time that signal reaches Earth, it's less than an attowatt. That's a billionth of a billionth of a watt. Try writing that out: a decimal point, then seventeen zeros, then a one. And NASA still catches it, every time Voyager calls.

[VISUAL: A cartoon 1970s computer with a "69 KB" sticker, next to an 8-track-style tape recorder spinning. Bulby holds up a modern phone; one single photo on it is labeled "bigger than this".]

**NARRATOR:** Its brain runs on about 69 kilobytes of memory, and it stores data on an 8-track-style tape recorder. One photo on your phone takes up more space than Voyager's entire memory. And this is the machine that's doing it.

**[RETENTION BEAT: payoff of the 2:40 open loop]**
[VISUAL: NASA control room (cartoon). A "STATUS CHECK RECEIVED" light blinks. Cut to space: Voyager is already far off to the right with a "1.5 MILLION KM LATER" banner and a little wave.]

**NARRATOR:** And here's that weird problem I promised. Remember the 17 kilometers a second? By the time NASA receives a status check from Voyager, the spacecraft has already moved about 1.5 million kilometers farther away. Every message from Voyager is a message from somewhere it's already left.

### 4:40-5:50 | THE SLOW GOODBYE
[VISUAL: Night mode. Purple tones darken. Voyager's power meter, a cartoon battery, ticks down with a "-4 W / year" label.]

**NARRATOR:** But Voyager has a problem it can't outrun. Its power comes from plutonium, and that supply drops by about 4 watts every year.

[VISUAL: A control panel of instrument switches. A cartoon hand gently flips one labeled "LECP" to OFF. Calendar: "APRIL 2026". A tiny "+1 YEAR" heart floats up.]

**NARRATOR:** Less power means fewer things can stay switched on. Imagine your phone at 5 percent, and you have to choose which apps to close, except the phone is 25.9 billion kilometers away. So NASA has had to make hard choices. In April 2026, the team switched off an instrument called the Low-Energy Charged Particles instrument. That bought Voyager about one more year of breathing room.

[VISUAL: Only two switches still glow: "MAGNETOMETER" and "PLASMA WAVE". Voyager hums quietly to itself.]

**NARRATOR:** Now only two science instruments are still on: the magnetometer and the plasma wave subsystem. The team hopes to keep at least one of them running into the 2030s. But there's no fixed end date. Nobody knows exactly when Voyager will go quiet.

**[RETENTION BEAT: open loop -> twist]**
[VISUAL: Hard cut to the counter. It reads 23:54:10. Bulby stares at it.]

**NARRATOR:** Which brings us back to our message. We've been talking for almost six minutes. Want to guess how close our "hi" is?

### 5:50-6:40 | THE TWIST AND THE WARM ENDING
[VISUAL: Zoom way out. Earth, a tiny bubble just outside it labeled "our 'hi!'", and a very, very long empty dotted line to a far-away Voyager. Counter: "ARRIVES IN 23:54 / REPLY IN 47:54".]

**NARRATOR:** It's not even close. This whole video is about six minutes long. Our message needs 24 hours just to get there, and the reply needs another day to come back. We'll be hearing from Voyager the day after tomorrow.

[VISUAL: Voyager 2 appears in the distance with a "2035" calendar and a thumbs-up: "my turn next".]

**NARRATOR:** And Voyager 1 won't be the only one out there for long. Its twin, Voyager 2, should reach one light-day in November 2035.

[VISUAL: Bulby and the orange character sit on the roof under a purple, starry sky, looking up. Faint text: "Launched 1977. Still saying hello."]

**NARRATOR:** Think about that. In 1977, people built a robot with less memory than a single photo, gave it a radio as weak as a fridge bulb, and threw it at the sky. Almost 50 years later, it's farther away than anything we've ever made, and it's still out there, still saying hello. That's the big idea. And honestly, it's pretty simple: we said hi to the universe, and the universe is still listening.

### 6:40-6:55 | CTA (related video)
[VISUAL: End screen. Left card: our deep-sea diving video, with the cartoon diver sinking into dark blue. Right card: subscribe button with the half-purple, half-orange brain logo.]

**NARRATOR:** We just went 25.9 billion kilometers out. Now find out what happens when humans go down instead: click this video to see how deep a person can dive before the ocean crushes back. And see you the day after tomorrow, when Voyager writes back.

**Estimated spoken length:** about 943 spoken words, about 6:17 at 150 wpm. Add the wordless pattern-break beats (pajamas, air guitar, counter cuts, about 15-25 s) and it comes to about 6:35-6:45.

---

## Shorts (9:16, under 50 seconds each, standalone)

### Short 1: "The 2-day phone call" (about 40-45 s)
[VISUAL: Vertical. Bulby fills the frame, typing "hi!" to "VOYAGER 1". Counter at top: "REPLY IN 47:59:59".]

**0:00-0:02 HOOK:** You just texted this robot hi, but the reply takes 48 hours, and it might die before it answers.

[VISUAL: The bubble flies upward through stars. Distance ruler: "25.9 BILLION KM".]

**0:02-0:15:** This is Voyager 1. On November 18th, 2026, it became the first human-made object one light-day from Earth. Light itself needs 24 hours to reach it.

[VISUAL: Split vertical: calendar flips "DAY 1" (top) and "DAY 2" (bottom).]

**0:15-0:28:** So a message takes about a day to get there, and the answer takes about another day to come back. Every conversation with Voyager is a two-day phone call.

[VISUAL: Battery icon "-4 W / year". A switch labeled "LECP" flips off.]

**0:28-0:40:** And it's running low. Its plutonium power drops about 4 watts a year, and NASA switched off another instrument in April 2026 to keep it going.

[VISUAL: Counter still reads 47:59:20. Bulby shrugs.]

**0:40-0:45:** Our message? Still on its way. Full story on the channel.

(About 105-110 words, about 42-44 s at 150 wpm.)

### Short 2: "A fridge bulb from 25.9 billion km" (about 40-45 s)
[VISUAL: Vertical. A fridge door swings open and the bulb glows. Text: "THIS IS CALLING US FROM 25.9 BILLION KM".]

**0:00-0:02 HOOK:** This fridge bulb is calling you from 25.9 billion kilometers away.

[VISUAL: The bulb morphs into cartoon Voyager 1, waving in a purple starfield. Label "~22 W".]

**0:02-0:14:** Well, almost. Voyager 1, the farthest human-made object ever, talks to Earth with a transmitter of about 22 watts. That's about the same as a fridge light bulb.

[VISUAL: The signal line fades to a dotted thread reaching a tiny Earth. Label: "less than 1 attowatt".]

**0:14-0:24:** By the time that signal reaches us, it's less than an attowatt. That's a billionth of a billionth of a watt.

[VISUAL: Retro computer with a "69 KB" sticker and a spinning 8-track-style tape.]

**0:24-0:34:** It runs on about 69 kilobytes of memory and stores data on an 8-track-style tape recorder. It launched in 1977.

[VISUAL: Voyager drifts off to the right with a "1.5 MILLION KM LATER" banner.]

**0:34-0:44:** And it moves so fast that by the time NASA hears from it, it's already about 1.5 million kilometers farther away. Still saying hello.

(About 105-110 words, about 42-44 s at 150 wpm.)

---

## Unverified / left out on purpose

- **Saturn flyby:** the research brief says Voyager 1 "flew past Jupiter and Saturn", but the sourced Key facts only confirm Jupiter. The script mentions Jupiter only. Add Saturn if someone confirms it against the NASA mission page.
- **"About 173 times the Earth-Sun distance"** is a derived figure. research.md allows it if labelled approximate, so the on-screen label says "approx." and the narration says "about".
- **"49 years old"** in the hook is counted from the September 5, 1977 launch to December 2026. "Almost 50 years" in the ending uses the same count.
- **"Less memory than a single photo"** is how the research brief frames the 69 KB fact. It's true of a typical modern phone photo, but the comparison isn't in a cited source. Treat it as narration, not a sourced claim.
- **"More than four times farther" than the Pale Blue Dot photo** is derived: 25.9 billion km / about 6 billion km = about 4.3. **"Seventeen zeros"** is the written form of 1 attowatt (0.000000000000000001 W).
- **Transmitter power:** sources give 20-23 W. The script uses "about 22 watts", the figure research.md uses.
- **Not used, as research.md instructs:** an end-of-mission date, exact Golden Record language counts, and any "reaches another star in X years" claim.
- **Counter values** on screen are story time (elapsed video minutes subtracted from 24 h / 48 h), not real signal positions.
- **All numbers** came from search-result summaries, because page fetching was blocked during research. Check them against the URLs in research.md before rendering.
- **CTA target:** points to the channel's existing deep-sea diving video. Swap in the actual video link or end-screen card when publishing.
