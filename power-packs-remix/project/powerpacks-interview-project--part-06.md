---
name: powerpacks-interview-project--part-06
description: ROUND 2 same day (Kev feedback, all browser-verified, lint+tsc clean):
metadata: node_type: memory type: project originSessionId: sess_2784ab5f-2558-4a14-87bc-ab39fc2e2a1b
part_of: powerpacks-interview-project
part: 6 of 8
---
ROUND 2 same day (Kev feedback, all browser-verified, lint+tsc clean):
(1) MARKET is real now: 3-column card grid (all 72 snapshot cards,
tier-grouped sections, tier dot + "to $topPull" headers), wallet chip in
header, ScrollView registered to the nav viewport; the old `wide` Market
exception in AppTabs is GONE (strict phone column everywhere — the
overflowing placeholder text was the wide canvas). (2) `/card` expanded
market view (out-of-tab route, self-constrained to ContentMaxWidth):
card art ~230w on its own + PRICE CHART (components/market/price-chart.tsx
— seeded mulberry32 mean-reverting random walk, 32 pts, x = most recent
dates, y = arbitrary $18–108 band; area+line+end dot in tier color, 3 x
+ 3 y mono labels). Collection "Market Data" + market tiles both push
there. resolveSlab/levelOf extracted to data/slab-lookup.ts (reveal
imports them too). (3) SELL RETUNE per Kev: fog now uses the bank's
EXACT backdropFilter (invert(30%) blur(7px) hue-rotate(20deg), NO dark
tint) and SWEEPS UP from the bank's home position in lockstep with the
bar (same 950ms + shared riseEasing [0.65,0,0.35,1]) — reads as the pane
stretching to fullscreen; bar travels the FULL length (top edge flush at
screen top, translateY = -(windowH - NAV - inset)), icons fade out along
the way (20%–75% of the rise); modal enters at 560ms/340ms; exit 560ms.
(4) Sold rows: "Sold 11/10/2026" text (hash-of-pullId days after
pulledAt, capped at now) replaces the SOLD badge. (5) Collection FlatList
now registers the scroll viewport (nav hide/show works there).

ROUND 3 (2026-11-10, Kev: "WHOLE VIEW BLURRED, bank moves up FULL HEIGHT"):
the separate SellOverlay fog layer DESYNCED on Kev's instance (only a
64px blurred strip at top = the parked bar, no fullscreen fog) even
though it verified clean here. Replaced with the literal mechanic: a
fullscreen-height fog pane is physically ATTACHED inside the nav's moving
container, anchored to the bar's BOTTOM edge (top: NAV+inset, height:
windowH, SELL_TUNING.pane.bankBackdropFilter). At rest it hangs entirely
below the viewport (y=844, invisible, free). The ONE translateY stretches
the bank's material from the bar down over the whole screen — sampled
lockstep (pane y = bar y + 64 the whole rise), settles bar 0–64 + pane
64–844 = full coverage, contiguous identical filters, vision-verified no
seam, modal the only readable element. SellOverlay now carries ONLY the
modal + transparent cancel backdrop + green flyer. Cancel retracts the
pane home with the bar; sale keeps it fullscreen through the whole green
count, retracting at idle. Verified: wallet 475+40=515, "Sold 11/10/2026".

**IAB tab + cross-ORIGIN dev-server navigation = duplicate app instances
even on a fresh --clear server** (3 tablists on :8083 after navigating
the same tab through :8081→:8082→:8083 — RN-web HMR sockets from prior
origins survive; probes then hit the BROKEN duplicate's 0×0 nodes while
a healthy copy shows). tab.reload() clears it (1 tablist after). Rule:
one FRESH tab per dev origin; count tablists first when anything looks
insane (legit page: 1 on Collection/Market/Account, 2 on Packs — nav +
Just-pulled feed tabs).

TUNING ROUND 2 (2026-11-10, Kev feedback, lint+tsc clean): sway ±10°→13°,
swayHalfMs 4600→3900 ("more dramatic, speed only slight increase"). Spin
entry de-jarred: removed the quick launch dart; now WIND-UP bounce to the
side opposite spin dir → TAKEOFF (Easing.in(quad), 2400ms, sweeps 180+2×
sway ≈ 206° so it reads as a sway that never decelerates past the pivot) →
SPIN stage with Easing.bezier(0.36,0.36,0.2,1) over 5000ms (initial slope
y1/x1=1 → entry velocity ≈ takeoff exit velocity, ~3% seam; peak ~310°/s
at ~40%; long decelerating tail kept per Kev "slowdown at the end looks
solid"). Knobs: takeoffMs + spinEasing tuple in PSA_SLAB_TUNING (retired
launchShare). CARD BACK: classic TCG back fetched from
images.pokemontcg.io/back.png (same CDN as pool art, vision-verified clean
full-card scan) → magick → assets/images/card-back.jpg (446×622, 56KB —
assets/images NOT assets/cards so fetch-card-pool re-runs can't wipe it),
one shared back for all cards, rendered in the back face where the dark
silhouette was.
