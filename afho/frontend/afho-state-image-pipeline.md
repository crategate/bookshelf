---
name: afho-state-image-pipeline
description: Tools + gotchas for the AFHO market-status photo pools —
  normalize:images (luma clamp / resize / re-encode, originals backup),
  review:images propose→approve page, focal.json → background-position,
  extension + build-time-manifest gotchas, ImageMagick environment facts
metadata:
  node_type: memory
  type: project
  originSessionId: sess_f6bf4875-1320-41ec-88c2-a175531479e8
---

Curation pipeline for `app/public/state-images/` (pool structure + desk-substate semantics live in [[afho-launch-marketing-stack]]; this file is the tooling), all built 2026-09-18:

- **`npm run normalize:images`** (`app/tools/normalize-state-images.mjs`): backs up each original ONCE to `app/originals-state-images/`, downscales anything >1600px wide, re-encodes (JPEG q82 / WebP q80 / AVIF q60) + strips metadata, and steers mean luma toward 95/255 with the gain clamped to [0.75, 1.35] — kev's spec was "a subtle sameness but not too much". First pass took the 27-image set from luma 34–165 to 47–125 and collapsed the whales (dancing.jpg 2.6MB→360KB, club.jpg 953→552KB). Safe to re-run: the clamp makes it converge, not ratchet.
- **`npm run review:images`** (`app/tools/state-image-review.mjs`, zero deps, localhost:5177): kev's requested propose→approve flow — per-image crop previews at the two real tile aspect ratios (hero 2:1, /oracle 3:2), CLICK a preview to set the focal point, Approve marks curated, Reject benches the file as `*.rejected` (ignored by the site, restorable), Reset returns to the auto proposal. Every action writes `public/state-images/focal.json` (`{rel: {x, y, auto, approved}}`) immediately. As of 2026-09-18: 25 active, all seeded UNapproved — kev's pass was still pending, then a rebuild. He benched the two SMALL-flagged images by hand ("remove the small images": soldout-neon 447×447, empty-chairs 589×339 → `*.rejected` + focal entries pruned) — desk-wait is now thin at 2 images and sold-out has 3; those are the pools to fill if the rotation feels repetitive.
- **Focal wiring:** the vite `stateImagesManifest` plugin merges focal.json into `virtual:state-images` as `{pools, focal}`; MarketStatus sets `--status-pos` → per-image `background-position` (default `50% 42%`), so `background: cover` crops follow the subject instead of dead-centering at any viewport.
- **Tile visual treatment (FINAL after kev's 2026-09-18 QA pass — the earlier accent-colored version was rejected):** plain BLACK/GRAY only — kev: "the tint you used is brown. No color to the tint only black/gray". The vignette is a TRUE border fade: four one-directional linear gradients (to right/left/bottom/top, each sinking in from its own edge, ~15–22% reach, peak ~0.5) — corners stack two of them naturally, center untouched. kev rejected the radial version as "looking through a telescope"; the 4-gradient stack is the house pattern for any fade-in-from-the-borders ask. Flat dim 0.16. Blur plate behind title/subtitle/trading-day: blur(5px) saturate(115%), bg 0.1, masked — the first cut (blur 10px) was "way too intense". Edge ring is NEUTRAL gray `rgba(178,190,205,0.18)` (accent ring also read as color and was removed). Wrapper `.market-tile-frame` rounds the frame to the tile's 20px — `neon-shadow`/`neon-glitch` pseudos are `border-radius: inherit`, so a square wrapper silently squares the entire frame.

**Gotchas:**
- `overflow: hidden` does NOT clip absolutely-positioned children/pseudos unless the element is their CONTAINING BLOCK — `.market-status-bg` had overflow:hidden but no `position`, so the vignette ::after escaped to the frame wrapper and painted SQUARE corners past the tile radius (cost a debug cycle; fixed with `position: relative` + `border-radius: inherit` on the ::after). Verify corner clipping by pixel-sampling the screenshot corners (ImageMagick crop + mean/stddev vs a page-background reference patch), not just computed styles.
- Only ONE vite dev server per port: a second `--strictPort` launch CRASHES while the old server keeps serving stale HMR-patched CSS — the page shows a chimera of old+new rules (some declarations apply, others don't) that looks like a code bug. `ss -tlnp | grep <port>` + kill the old PID (or `fuser -k`) BEFORE starting a fresh one.
- Pool files MUST carry a real image extension — kev dropped 5 extensionless files (bloomberg-terminal, club, soldout-neon, skeleton, watch) that were invisible to the manifest AND unservable with an image content-type; renamed `.jpg`.
- The manifest/focal bundle at BUILD time — prod needs a rebuild/redeploy after dropping images (only the dev server hot-reloads them).
- This machine has ImageMagick (magick/identify/convert), no Python PIL; 10-bit AVIFs break gray-stat math unless `-depth 8` is forced (traders.avif reported luma 25358 until fixed).
- Stop dev servers with `fuser -k <port>/tcp` — `pkill -f "<pattern>"` matches your own compound shell command line and kills your own shell mid-command.

**Why:** the tile is the site's live centerpiece; these gotchas are silent-failure modes (invisible images, squared frame, wrong-scale analysis) that each cost a debug cycle.
**How to apply:** when kev adds images → he runs normalize, then review:images, then rebuild; if a photo tile ever falls back to the SVG scenes in prod, check extensions and the build-time-manifest rule first.
