---
name: powerpacks-interview-project--part-04
description: SAME-DAY REVISION after Kev's review (all verified in browser, lint+tsc
metadata: node_type: memory type: project originSessionId: sess_2784ab5f-2558-4a14-87bc-ab39fc2e2a1b
part_of: powerpacks-interview-project
part: 4 of 8
---
SAME-DAY REVISION after Kev's review (all verified in browser, lint+tsc
clean): (1) ONE slab asset for every reveal — NO per-tier slab variants
(removed the /demos tier cycler; tier flavor = reveal-screen glow only).
(2) REAL transparency: opaque plastic body replaced by expo-blur BlurView
(intensity knob glassIntensity in PSA_SLAB_TUNING; web+iOS blur, Android
tint fallback) + SVG thickness chrome — pale welded perimeter seam stroke,
corner boss circles, near-clear window, NO black border on the card (soft
shadow only). The tier glow visibly blurs through the plastic on /reveal.
(3) BACK FACE added (required by full spins): front/back Animated stacks
swapped by derived yaw at ±90° (back pre-rotated 180 so it reads
unmirrored) — back label insert (PSA mark, CERTIFIED AUTHENTIC, mono cert,
deterministic 9×9 QR placeholder w/ finder rings from cert digits) + dark
card silhouette through the plastic. (4) Idle motion = looping cycle with
randomness: 4-5 slow bounces (±10°, swayDeg up from 7), on a RANDOM bounce
(random dir) an accelerating launch into 3 decelerating full 360s
(Easing.out cubic, lands ≡0, callback folds yaw back to 0 before next
cycle), then smooth re-entry. Built as withSequence timelines on a yaw
shared value re-armed via final-step callback + scheduleOnRN; React
Compiler rules: no ref writes in render (useEffect wiring), use `.set()`
not `.value=` after cancelAnimation. Motion verified by sampling yaw 75s:
swaps land exactly in 90-270° back windows and gaps between swaps WIDEN
within a spin (deceleration proof). Kev's earlier "slab looks fine" = the
label/front layout is APPROVED — don't restructure it casually.

Repo hygiene pass same day (interview-proofing): template kit deleted
(themed-text/view, collapsible, external-link, web-badge, hint-row,
use-theme, use-color-scheme*, reset-project), deps pruned to actual
imports (removed @expo/ui, expo-constants, expo-device, expo-font,
expo-linking, expo-status-bar, expo-system-ui, expo-symbols,
expo-web-browser AND the planned-only flash-list/glass-effect/
gesture-handler — DECISIONS §4/§5 mark them "returns when X lands"),
splash + all app icons regenerated from the 3-cards mark on #0F0F0F
(ImageMagick from assets/branding; expo.icon preset dir dropped),
animated-svgs/ → docs/reference/animated-svgs/, .gitignore /docs+example
entries removed, LICENSE → shifkey, README rewritten as front door,
DECISIONS §11 documents the whole pass. Kev should swap his real name
into LICENSE if he wants.

**public/canvaskit.wasm IS LOAD-BEARING** — canvaskit-wasm fetches
`/canvaskit.wasm` by URL convention at runtime; zero code references it so
greps show it dead, but deleting it kills every web Skia surface with
`WebAssembly.instantiate(): expected magic word` (found by
browser-verifying a deletion attempt; restored + documented in
public/README.md). Never prune it again.

Browser-test gotchas from this pass: IAB `cua.scroll` with a big deltaY
(1500px) JUMPS instantly (only fires scroll events at the final offset)
and can leapfrog the strip's lazy-exposure window (item y≈970–1024,
viewport 845 → exposure range scrollTop ≈155–994), making the strip look
broken when it's fine — scroll in ≤300px increments through the range
(strip then mounts 8 Preview buttons correctly). Metro once served stale
transforms after many edits; `expo start --clear` on :8082 fixed it. A
git worktree sharing node_modules via symlink + its own port is a clean
way to A/B the committed HEAD against working-tree changes.
