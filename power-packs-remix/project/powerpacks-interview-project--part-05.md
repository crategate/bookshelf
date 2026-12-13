---
name: powerpacks-interview-project--part-05
description: RIP + COLLECTION + SELL FLOW LANDED 2026-11-10 (uncommitted on `demo-loop`,
metadata: node_type: memory type: project originSessionId: sess_2784ab5f-2558-4a14-87bc-ab39fc2e2a1b
part_of: powerpacks-interview-project
part: 5 of 8
---
RIP + COLLECTION + SELL FLOW LANDED 2026-11-10 (uncommitted on `demo-loop`,
lint+tsc clean, END-TO-END BROWSER-VERIFIED including tick-accurate wallet
sampling): (1) RIP: red buy button moved up between HeroSlot and the tier
grid; buy → deduct wallet → uniform random pull from that tier's
bundled CARD_POOL → recordPull → push /reveal with `rip=1`. Reveal screen
gained a simple shared entrance for ALL tiers (RIP_TUNING in motion.ts —
slab scale+fade, facts rise with stagger; shared values not entering
keyframes per the web-pinning gotcha) + "Vaulted" line and Rip Another /
View Collection CTAs. Boutique per-tier reveals deliberately deferred
(Kev: later). (2) COLLECTION redesigned: FlatList rows (100×140 art /
name + set dot / year·PSA grade·Pop / price + Sell This Slab + Market
Data buttons; sold rows dim with SOLD badge), wallet chip (WalletChip
component, shared with Packs) in header. PSA Pop is a REAL collector
metric (pop report) — deterministic hash of id+grade, grade-scaled range,
no persistence needed. (3) SELL CHOREOGRAPHY (SELL_TUNING holds every
knob; phase machine in stores/sell-flow-store.ts: idle→opening→open→
selling→landing→counting→idle, cancel via cancelling): BottomNav
subscribes the store — bar rides up off-screen (translateY -windowH,
420ms) while a fullscreen fog crossfades in (the "pane stretches"
read — crossfade, never animate height), bar contents fade, scroll
reactions freeze (lastY still tracked so resume doesn't fake a flip).
SellOverlay (glass modal over fog) holds-to-confirm: fill sweep =
animated width on an absolute childless layer (the sanctioned width
exception), 1200ms linear, release-early runs back; completed hold =
withTiming callback → scheduleOnRN(fire) once (done state, NOT a ref —
compiler lint rejects refs in render). Sale commits, modal+pane exit UP
off-screen, price text hides same-paint for a GREEN flyer (same spot,
scaled 32→13pt during flight — center-matched translate + scale-about-
center transform order), flies to a measured anchor under the wallet
chip (both boxes fixed 104dp width, right-aligned → pixel-perfect
landing swap), then WalletChip: balance scales to 1.14, green "+ $X"
settles, ~24 stepped ticks over 950ms run green→$0 DOWN and balance UP
in perfect inverse sync (stepped setState ticker, NOT per-frame text —
the ticks ARE the aesthetic; verified: $465↔$15 → $480↔$0 exact),
green fades with progress^1.6, removed from tree, balance shrinks back,
nav returns to standard hide/show. Verified green "+ $12 under $467"
mid-count visually; wallet arithmetic exact ($500−25+250=$725).

**TabList mount host is a collapsed 0×0 container** — anything rendered
inside BottomNav (TabList asChild) that relies on absoluteFill gets a
0×0 containing block (the nav itself only escapes via its own absolute
insets). SellOverlay must stay a SIBLING of `<Tabs>` in app-tabs.tsx
(above the nav in z-order by DOM order). Cost an hour to diagnose —
modal rendered 0×0 with correct styles.

Set-state-in-effect (React Compiler lint): derive in render instead —
WalletChip's landing display is computed from store values, the interval
ticker's first async tick takes over. And `.value=` writes on shared
values now FAIL expo lint — use `.set()/.get()` everywhere in touched
files. Persist key bumped ppr-collection-v1→v2 (pullId added to
PullRecord; old pulls dropped on upgrade).

POST-DELIVERY (2026-11-10): Kev's :8081 Metro serves the SAME working
tree, so uncommitted changes appear live for him mid-session — he saw
buy→reveal and assumed the sell modal/hold button were cut (they're in
Collection → "Sell This Slab", per his spec; buy has no confirm step).
Resolved with a prompt→feature map. STANDING OFFER awaiting his
direction: wire the same fog-modal + hold-to-confirm pattern onto the
BUY path before the wallet deducts.
