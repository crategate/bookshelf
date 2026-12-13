---
name: flex-wrap-phantom-line-bug
description: 2026-10-12 — this browser engine's flex-WRAP line-breaking acts as
  if a constant ~200px phantom item rides the row; diagnosed by binary-searching
  the max fitting flex basis; escaped with a two-tier pair flex that never wraps
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_71f4c139-21c9-42e8-a7f4-316b6df81348
---

2026-10-12, Built With tiles (spec: 4 across ≥1024 / 2×2 at 640-1023 /
stacked <640). kev reported "the breakpoints are broken" — 3+1 at every
wide width and singles at tablet, on FRESH page loads too (not only
resized ones).

**Diagnosis method that cracked it:** binary-search the largest
`flex: 0 0 Npx` basis that still puts all four tiles on one row (set inline
styles + forced reflow per step). Result: 225px → implied available line
space ≈ 900px inside a container measuring 1100px — wrap breaks lines as if
a CONSTANT ~200px phantom item rode the row (4×225 + 200 = 1100 exactly).
Ruled out one by one: min-content floor (tiles' min-contents were
50-172px; `min-width: 0` computed on the tile), gap (behaved identically at
`gap: 0`), justify-content, zoom/dpr/visualViewport, stale HMR (fresh
reloads), and calc-percentage resolution (pure px bases wrapped too, though
one px probe was invalidated by reading mid-`transition: .5s` — freeze
transitions before probing).

**The escape:** only wrap's LINE-BREAKING is poisoned — basis-zero items
(`flex: 1 1 0`) in nowrap rows lay out correctly every time (proved by a
nested-column DOM experiment before writing any CSS). So responsive tile
groups = **two-tier flex, direction flips, NO wrap anywhere**: tiles in 2
fixed `.built-with-pair` wrappers; pairs column <640 (stacked), pairs row
≥640 (2×2), outer container row ≥1024 (4 across). Hover flex-grow effects
still work inside pairs. Verified fresh-load geometry at 375/820/1030/1280.

Attached hard rule: [[never-css-grid-use-flex]]. Related trap: stale HMR
after mid-session CSS edits produced a 1-per-row page that the on-disk CSS
provably doesn't produce — hard-reload before believing a layout is broken
([[frontend-tasks-use-gui-testing]]).
