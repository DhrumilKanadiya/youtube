# Channel profile (every agent reads this first)

**Main goal:** go viral, with every video (Shorts and long-form) aiming for 1,000,000+ views. Every decision — topic, hook, thumbnail, title, length — should be judged by "will a stranger click, watch to the end and share this?"

- Channel ID: UCCJAzdh0nqqocF3XerQCU_Q (https://www.youtube.com/channel/UCCJAzdh0nqqocF3XerQCU_Q)
- Channel name: Xplane
- Handle: @XplaneTV
- Tagline: "Big ideas, explained simply"
- Niche / topic area: OPEN — any topic with the strongest viral potential (curiosity, survival/"what if" scenarios, weird facts, trends, stories, challenges). Not limited to science/tech. Pick whatever is most likely to get clicks and shares right now.
- Example topics already on the channel: "30 days trapped in an airport", deep-sea diving depth & pressure, "Why you sound weird" (hearing your own recorded voice), "Bulby & Ma: The Glow Adventure" (character story)
- Size (Dec 2026): 3 subscribers, 13 videos — early stage, so favour Shorts-friendly, high-curiosity topics that the algorithm can push to new viewers
- Target audience: broad — anyone scrolling Shorts/YouTube; must hook a stranger in 2 seconds
- Tone & style (from Dec 13, 2026): PHOTOREALISTIC 3D-render look, like Angelo Motion: one hero object per shot, soft studio lighting, shallow depth of field, close-ups, smooth camera moves. Curious, slightly dramatic narration. Earlier videos were cute cartoons (Bulby, Pebble); new videos use the 3D look.
- Captions: 1-2 words at a time, white bold with soft shadow, lower-middle of frame, no colour highlight (caption_style "word-pop").
- Production route: full AI video (photoreal still -> image-to-video clip per shot), narration and captions added in tools/assemble.py.
- Language: English only (no Hindi)
- Long-form length target (minutes): 5-8
- Shorts: 1 new Short every day
- Upload cadence: 1 Short every day + 1 long video every 3 days
- Competitor / inspiration channels:
- Topics to avoid:
- Brand colours / thumbnail style: deep purple/indigo starry background with orange-gold accents; logo is a half-purple, half-orange brain Thumbnails/covers for the 3D style: one photoreal hero object, 1-3 white words.
- OpenArt project + folder for generated media: project "Personal Project" (id PT28NFF51Yd5OvTjQwkb); one folder per video named "Xplane - <video>". Geminids Short folder id G11AHqgk94BzVqx34XqF.

## Standing OpenArt budget (set by Dhrumil, Dec 15 2026)
- Daily Short: up to **1,200 OpenArt credits per Short**, one Short per day. The daily scheduled run may spend within this cap without asking.
- Before generating, check the OpenArt balance. If the planned total is over 1,200, or the balance is lower than the planned total, do not generate: stop and report the shortfall.
- Long videos and anything over this cap still need approval.

### Fallback when credits run low (pick the best tier the balance covers, never over the 1,200 cap)
Prices from openart_model_cost on 2026-12-15 (Starter plan). Re-check them every run.
1. **Premium:** Veo 3.1 Lite 720p image-to-video per shot. About 1,040 for an 8-shot Short.
2. **Budget AI video (OpenArt):** Seedream 5.5 stills (about 9 each) + Vivix W1 720p image-to-video (25 per 5 s), or PixVerse V6 540p (50 per 5 s) for shots that need better motion. About 270-470 for 8 shots. Check every clip; redo a bad one once at most.
3. **Animated stills:** Seedream 5.5 stills only, Ken Burns motion in tools/assemble.py, plus one cheap clip for the hook if it fits. About 75-100.
4. **Other generators:** Abracadabrax (Kling 3 Pro is about 630 per 5 s clip; balance 0 on 2026-12-15) only if its balance covers the plan. Higgsfield's connector here is read-only and cannot generate.
5. **Nothing fits:** stop, commit the plan, and tell Dhrumil the balance and the OpenArt top-up link. Never fake or reuse footage.
Say in the final report which tier was used.
- This budget covers credits only. Uploading to YouTube still follows the upload rule in CLAUDE.md.
