---
name: afho-frontend-perf-architecture
description: AFHO app FX performance rework 2026-11-30, compositor-only
  keyframes, burst scheduling, harness tools, measured numbers, remaining levers
metadata:
  node_type: memory
  type: project
  originSessionId: sess_3e5e51ff-51f1-4b22-a5a8-2d98a74e0fc5
---

2026-11-30 sitewide CSS+perf rework (uncommitted on branch `state` at the
time, next to a parallel session's BuiltWith rework, NOT yet deployed to
afho.io, deploy = `anchor run web-dist` chain):

- **Why it was slow**: ~180 infinite animations, most animating paint
  properties (text-shadow/box-shadow/filter), a rAF loop in SplitDonut
  writing a CSS var per frame, dead `--mouse-x/y` writes per mousemove in
  useGlitchBurst, backdrop-filter blur on every glass pane over animated
  blobs, blur(60px) on 55vmax blobs, reduced-motion block commented out.
- **What landed**: all FX keyframes now animate opacity/transform only
  (static glows baked onto bindings), SplitDonut rotation is pure CSS,
  burst scheduling (keyframes compressed into first 20% of a 5x stretched
  cycle, `--fx-base` 16s to 80s, stagger widened 5x), steps() quantization
  on ambient anims (blobs 3fps, traces 30fps), useFxDutyCycle hook pauses
  offscreen sections + hidden tabs via `[data-fx-off]` / `[data-tab-hidden]`
  + `animation-play-state: paused` blanket, will-change promotion on hot
  spans, layout rhythm unified (1rem/1.5rem side padding at a 768px break).
- **Measured (Asahi, idle)**: Chromium headed visible afho.io 187% of a
  core to localhost 59% (-68%). Firefox 122% to 90% (-26%, Firefox runs a
  software render path on this box, GPU process ~0.7%, so compositor wins
  transfer weakly here, expect Chromium-like gains on real-GPU machines).
  Renderer main thread is idle in profiles, cost is compositor/GPU side.
- **Remaining levers (kev's aesthetic call, not taken)**: freeze blob drift
  entirely for software-rendered visitors, drop remaining hover-bounded
  paint keyframes (walletButtonGlitch, priceDiscountTide), reduce
  simultaneously-animated count further.
- **LightningCSS prefix gotcha (2026-12-01)**: NEVER write manual
  `-webkit-backdrop-filter` next to the standard property in source — the
  build minifier dedupes to the PREFIXED one only and Firefox loses the
  blur (the "offer desk paused bar not blurred on afho.io" bug). Write
  standard-only; the minifier re-adds the prefix itself (.stall-banner
  proved it). Same class of risk for any prefixed pair: -webkit- LAST =
  standard dropped.
- **Neon-tube grammar (kev ruling 2026-11-30, re-emphasized with heat)**:
  ALL glow keyframes = fast ramp (~0.4s) + optional sag/re-strike + ~2x
  slower fade, sparse strikes on long dark cycles (20s base), varied per
  variant, NO instant flash-in/out, NO blinking — "a neon sign getting
  poor power". All bindings load DARK (static opacity 0 +
  animation-fill-mode: backwards) so nothing glows at page load (the logo
  lit-at-load bug). Root cause of the earlier "too fast" strobing: the
  neon-glitch::before binding ran a hardcoded `4s` cycle the burst-scaling
  pass missed — when bulk-scaling durations, grep for hardcoded
  animation durations AFTER the var-driven ones, they hide.
- **Tuning knobs (told kev 2026-12-01)**: master clock = `--fx-base: 80s`
  in tokens.css (55s connected); logo's blue flicker = `.neon-glitch::before`
  in fx-border.css (`20s` cycle, `random(0s, 64s)` first-strike delay,
  17s/15s/9s connected/hover/burst overrides); per-section multipliers in
  the "out-of-sync timers" blocks at the bottom of fx-border/fx-shadow;
  strike shape/placement = stage percentages inside each @keyframes (20s
  cycle: 1% = 0.2s); fixed stragglers: danger pulses 15s/6s in
  components.css, spotlight banner fixed 112s mostly-lit.
- **Two follow-up fixes (2026-12-01, both mine)**: (1) footer/desk/demo
  logos fried too big — scoping the global `.logo` rule to `.site-nav .logo`
  unconstrained the SAME bare class in 4 other components (footer, AmmPage
  header, Demo, LogoDemo); restored the global rule. Lesson: before
  scoping a shared class selector, grep ALL usages of the bare class.
  (2) donut label dots removed per kev (circle + its CSS rule deleted —
  labels only).
- **Tools (reuse, don't rebuild)**: `app/tools/cross-shots.mjs`
  (screenshots + alignment probe + console errors, all routes x engines x
  widths, KILL/ONLY env bisection via measure-cpu), `app/tools/measure-cpu.mjs`
  (per-process-tree idle CPU sampling, HEADED=1, KILL=, ONLY= for
  animation-family attribution), `app/tools/headed-verify.mjs` (the one
  approved visible run pattern). WebKit self-skips on linux-arm64, run the
  matrix on x64/CI for Safari coverage.
- **fullPage screenshot gotcha**: Chromium AND Firefox capture-beyond-viewport
  widens the canvas on pages with fixed vmax-scaled ink (the blobs,
  Playwright issue #757 class of bug). Live page measures scrollWidth ==
  viewport, it is capture-only. cross-shots now crops PNGs to viewport width
  post-capture. Trust the in-page alignment probe over PNG widths.
