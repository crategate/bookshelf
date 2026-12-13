---
name: powerpacks-interview-project--part-03
description: Nav logo hot-swap + tier selection effects LANDED 2026-11-08 (uncommitted
metadata: node_type: memory type: project originSessionId: sess_2784ab5f-2558-4a14-87bc-ab39fc2e2a1b
part_of: powerpacks-interview-project
part: 3 of 8
---
Nav logo hot-swap + tier selection effects LANDED 2026-11-08 (uncommitted
on `demo-loop`, lint+tsc clean, NOT browser-verified through two review
rounds; full rationale in DECISIONS.md §10): card-shuffle keeper is **v4**
— v1–v3 deleted, demos.tsx pruned to v4 + the base slab. v4 gained a `loops`
prop (bounded randomized runs resting on the exact static pose) + a Skia-free
timing module (`pp-cards-shuffle-v4-timing.ts`) so the nav can size its swap
window without pulling CanvasKit into the web chunk. Bottom nav detects a
TRUE reappear (hide animation fully settled, not a mid-slide wobble) and
bumps a nonce via `useNavReveal` context in bottom-nav.tsx — more "key
moments" can subscribe later; the Packs tab icon overlays the v4 canvas
(warm-mounted while focused to preload web CanvasKit), plays 3 randomized
loops per reveal, swaps back seamlessly. ROUND-2 FIXES after Kev's review:
v4 separators now stroke with `blendMode="clear"` (genuinely transparent
gaps at every width — the `backgroundColor` prop is deleted from the
component) and the static icon UNMOUNTS while the shuffle plays (he could
see it peeking through the gaps).

Tier pills after round 2: every tier gets a selected-state Skia metal ring
(sweep gradient; instant static ring+glow fallback for web chunk-load and
reduced motion) whose MOTION differs per tier via `TIER_METALS[].border`
kinds in `src/constants/motion.ts` — orbit (silver/gold, FROZEN per Kev
"fine as is, don't alter those"), counter-orbit (platinum), 3 fast comets
(diamond), faster 3-comet churn (riptonium), dotted crawl (starter),
breathing pulse at different periods (sapphire/lunar), unstable flicker
(neutronium). Silver/gold keep Kev's exact anime glare pass (two streak
bands quick right-to-left, band two returns slowly left-to-right fading out
right; fires on select, re-fires randomly 2.8–7s) — glare.tsx untouched.
The other 7 get name-themed one-shot signature flourishes re-fired at
random while selected (starter ignition sweep, sapphire tidal sheen,
platinum twin quick sweeps LTR mirroring silver, diamond star-glint burst,
lunar slow moonrise glow, neutronium 6-jump stutter discharge, riptonium
crossing slashes) — engine `assets/animations/tier-effects/signature.tsx`
(band passes + sparkle glints, fireNonce-driven, render-time-adjust pattern
to satisfy the React Compiler setState-in-effect rule). All knobs in
`src/constants/motion.ts` (BOTTOM_NAV_TUNING, TIER_EFFECT_TUNING,
TIER_METALS) — second table under the REVEAL_TUNING doctrine. See
[[visual-fx-standards]] for the taste rules this round established.

**Kev runs concurrent AI sessions on this repo.** 2026-11-08: another
session was actively adding `assets/animations/slab-tiers/` (tier.tsx,
tier-impl, geometry, tier-styles) and editing Packs index.tsx + hero-slot
while mine shipped the nav/tier effects. Check `git status --short` before
and during edits, keep file sets disjoint, and treat demos.tsx and other
shared screens as collision points. Slab/rip work may already be underway
in another session before it shows up in any "still to build" list.

PSA slab DISPLAY landed 2026-11-09 (uncommitted on `demo-loop`, lint+tsc
clean, browser-verified on :8082): `src/components/slab/psa-slab.tsx` — a
layered SANDWICH in one Reanimated 3D rig (back-chrome SVG → expo-image
card → native-Text label print → front-chrome SVG gloss/sleeve-corners/
weld dots; label typography as native Text over SVG per a deliberate
deviation from PSA-SLAB-SPEC, barcode stays vector from cert digits).
Chosen over embedding the raster inside SVG via react-native-svg `<Image
href>` (which IS possible, require/base64/remote) because the sandwich
keeps expo-image caching, lets the future Skia holo pass sit OVER the card
UNDER the plastic, and allows per-layer parallax. `tiltDegX/Y` shared-value
props are the seam for per-tier reveal choreography + gesture tilt (the
NEXT task Kev named). Entry points: possible-pull card tap →
`/reveal?card=<id>&tier=<levelId>` (full-screen out-of-tab route,
tier-tinted radial glow, est value + market/modeled label) and a stage at
the TOP of /demos. Rip flow will push the actually pulled slab there
later.
