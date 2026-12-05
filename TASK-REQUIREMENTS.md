# Temple Escape v9.1 — Owner Requirements (from Magdy)

## Working rules — read first
- **Branch: `godot-v9.1` ONLY.** Never commit to, merge into, or modify `main` in any way.
- **Source project:** `Oudi-Temple-Escape-v9.1-audio-source.zip` in this branch's root is the original project source. Work from it.
- **Deliverable: a direct APK file** (installable, e.g. as a release asset / build artifact download) — **NOT a ZIP**.
- `main` and the official v9.0 release stay untouched and final.

## Required work
1. **Replace the player character completely** with a 3D ancient-Egyptian (pharaonic) child matching the reference image the owner provided (the polished temple-runner screenshot: chibi pharaoh kid, blue-and-gold striped nemes headdress, multicolor wide collar, white flared skirt, gold cuffs and sandals, seen from behind while running).
2. **Preserve** the existing 10 campaign stages, the character roster/shop, and all current movements/controls (run, lane switch, jump, slide, skates glide, wings flight) exactly as they are.
3. **Fully upgrade the graphics** toward the reference image's look (world, lighting, materials, environment detail).
4. **HUD must show:** current stage, stage progress, distance, and the ankh (☥) count.
5. **Replace the sounds:** running, jumping, sliding, coin pickup, and background music/ambience — use the audio material in the source zip.
6. Keep everything else from v9 working (wallet, character prices in ankh coins, pause/resume, paid continue, power-ups, dynamic obstacles).

## Acceptance
- The build workflow passes (including the gameplay self-test).
- Final output is a downloadable **APK**, not a ZIP.
- All commits stay on `godot-v9.1`.
