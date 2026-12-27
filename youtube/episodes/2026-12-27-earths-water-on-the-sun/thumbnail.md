# Cover: All of Earth's water vs the Sun (9:16 Short)

Generation NOT approved, 0 credits spent. All three render free in Blender from `blender/scenes.py` objects.
Pixels below are for 720x1280 (render at 1080x1920: multiply by 1.5). Central square = y 280-1000. Layouts are calculated, not yet test-rendered.

## Recommended: A. "LIGHTS OUT?" (emotion: dread, suspense)
- **Hero:** the glassy blue ball, about half the frame wide, an instant before it meets the Sun.
- **Text:** `LIGHTS OUT?` on two lines, LIGHTS / OUT?, centred. Heavy condensed sans, pure white, soft dark shadow. Cap height ~100 px, block inside x 60-660, y 300-540, on dark starry sky.
- **Object layout (still, one frame):**
  - Camera at (0, -10, 0), aimed level along +Y, HFOV 40.
  - `water(1.9, (0, 0, -1.21), (0, 0.5, -0.9), 1.2)`: centre (360, 760), spans y 570-950.
  - `sun(60, (0, 39.8, -68.9), 1.7, rot=(0, pi/2, 0), micro=24)`: limb peaks at y 800 behind the ball, falls to ~867 at the edges, fills the frame below.
  - `stars(900, 3000, 0.0007)`. No Earth.
- **Contrast:** cold blue on orange-gold; white text on near-black indigo. Keep the corona below y 540; lower `glow` if it washes out the text.
- **Small label:** "Not to scale", y ~1080, outside the square (the real Sun is ~1,005 balls wide).
- **Truth:** a question, not a claim; the video answers no. Do not drop the "?" or show the Sun dimming, steaming or cracking.
- **Why this one:** simplest shape and strongest colour clash at phone size, matches shot 1, and asks the question without giving away the answer. B is less urgent; C needs explaining.

## B. "BONE DRY" (emotion: shock, loss)
- **Hero:** dry brown Earth, ~75% of frame width, centre (360, 720). Blue ball upper right of it at true relative size (Earth ~9.2 balls wide), as in shot 2. No Sun.
- **Text:** one line, centred, y 300-400, above both objects.
- **Contrast:** tiny vivid blue on brown and black. **Truth:** holds, since all surface water has been removed.

## C. "65 DAYS" (emotion: countdown tension)
- **Hero:** blue ball, ~40% of frame width, centre (360, 660). Golden Sun with corona low right at (520, 900), ~25% wide. Small dry Earth at upper left (130, 500).
- **Text:** one line, centred, y 300-410. Small label: "From a standstill. Not to scale".
- **Contrast:** blue between brown and gold on black. **Truth:** our calculation, only for a drop from rest at Earth's distance.

## Fallback AI prompts (only if approved later; 9:16, 1080x1920 or larger, no text in image)
- **A:** Photoreal 3D render, giant glassy blue water sphere falling just above the vast curved golden surface of the Sun, glowing corona, dark starry sky, top 40% empty, shallow depth of field, no text.
- **B:** Photoreal 3D render, dry cracked brown Earth with no oceans, one tiny glassy blue water sphere beside it, black starry space, soft side light, top third empty, no text.
- **C:** Photoreal 3D render, glassy blue water sphere mid-frame, small golden Sun low right, tiny dry brown Earth upper left, deep starry space, top third empty, no text.
