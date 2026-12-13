---
name: powerpacks-interview-project--part-01
description: Kev passed the HR screen (~2026-11-05) for a React Native developer role on
metadata: node_type: memory type: project originSessionId: sess_2784ab5f-2558-4a14-87bc-ab39fc2e2a1b
part_of: powerpacks-interview-project
part: 1 of 8
---
Kev passed the HR screen (~2026-11-05) for a React Native developer role on
GameStop's PowerPacks team (recruiter says it's a 2-dev team). Next round is
the dev interview; he's preparing a live 5-minute walkthrough of his own
**remix** (explicitly not a clone) of the PowerPacks concept, scoped to
Pokémon.

**Why:** PowerPacks = digital packs you rip online to reveal a real
PSA-graded card (vault/ship/buyback after; 9 levels $25–$10k, one graded
item per pack). Kev wants the demo to show modern-RN fluency and dope
animations (Skia holo shaders, Reanimated 4, gesture tilt on a PSA-style
slab — the slab is the signature component).

**How to apply:** Repo is `~/dev/power-packs-remix` (Expo SDK 58; stack and
rationale live in its DECISIONS.md — read that first). As of 2026-11-06 the
Packs main view is built and committed through `46d35af`: level carousel +
odds panel + buy flow (wallet wired to zustand), floating 4-tab bottom nav
(Packs/Collection/Market/Account), phone-width column on every view except
Market (Kev's explicit constraint), and Rive installed —
`@rive-app/react-native` 0.5 (Nitro "RN 2.0", state machines only) +
`@rive-app/react-canvas` for web via platform-split wrapper, `.riv` as Metro
assets, `/rive` playground route, `(tabs)` route group with root Stack for
out-of-tab screens (rip/reveal flow will live there). Kev plans to have Kimi
(another AI) make animated SVGs for the reserved hero slot on Packs —
HeroSlot takes children whenever those arrive.

Card art source RESOLVED (commit `11aa044`, 2026-11-06): one-shot snapshot
from the free keyless Pokémon TCG API v2 via `scripts/fetch-card-pool.mjs` →
72 real cards (8 per tier, log-spread across each level's odds band),
`assets/cards/*.jpg` (2.4 MB, ImageMagick q82), generated
`src/data/cards.ts` behind React Query. est values: real TCGPlayer market ×
grade uplift where comps exist (`market`), rescaled onto advertised bands
for Diamond+ (`modeled`, labeled per slab via `valueSource`). API is flaky
(5xx flaps — script retries; re-running rebuilds deterministically; Metro
needs `--clear` after a re-run because the script wipes the image dir
mid-run). UI: possible-pulls strip under odds panel + "Just pulled" feed
(Chases/Best/Recent tabs, mirrors real product) on Packs screen.

Still to build, in priority order: pack-rip flow, PSA slab component. Build
only when Kev directs — see [[remix-not-clone-setup-first]].

Lazy animated lists LANDED 2026-11-06, RETUNED 2026-11-07 after Kev's
feedback (couldn't see entrances at slow scroll, fast scroll slammed all
rows at once, tuning edits seemed dead): "Just pulled" feed rows
lazy-mount as skeletons then slide in from alternating left/right per row
(199px travel, Kev's pick) as the user scrolls down. Reveals QUEUE
one-after-another on a shared clock (`takeTiming()` called at each item's
mount effect; queue gaps 280ms slow / 110ms fast) so a fast-flick burst
cascades as a wave instead of animating in lockstep. Exposure buffer is
8px — the old 96px buffer finished animations off-screen before the row
was visible at slow scroll speeds. ALL animation numbers live in ONE `REVEAL_TUNING` table at the top of
src/hooks/use-in-view-list.ts — durations (baseMs 1200, minMs 400,
startDelayMs 200 flat hold-before-start, added when Kev asked for a
delay knob), speed thresholds, queue gaps, feed rowSlidePx 199 +
rowFadeShare, strip rollTravelPx/rollBouncePx/rollMainShare/
rollFadeShare; grep-verified the two components carry zero animation
constants of their own (2026-11-07, after Kev's "how many places do I
have to go" rant). Tune there and FULL-RELOAD (hot refresh keeps sticky
exposure + recorded timings, and the strip used to override hook numbers
— both reasons Kev's edits looked dead). Scroll speed = average over a
trailing 500ms window measured oldest-sample-to-now, NOT per-frame EMA
(a single wheel tick spikes frame velocity to flick level and a stale EMA
never decayed after stopping). Possible-pulls strip rolls in as ONE row
from the left (ease-out decelerate, +10px overshoot bounce), settling at
the strip start, exactly one roll per tier switch (suppressed while React
Query placeholder data shows). Machinery: `useInViewList` + ScrollViewport
Provider context (src/hooks/scroll-viewport.tsx); feed rows report a base
offset (section y + list y, onLayout is parent-relative); sticky exposure
with demotion on layout shifts; keepPreviousData on useCardPool.
Verified via transform-timeline sampling (slow: staggered ~220ms starts;
flick: all mount at start poses then cascade), lint+tsc clean.
