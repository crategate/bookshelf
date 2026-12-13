---
name: design-skills-and-tightness-proposal--part-02
description: chart pass (SupplyStakeChart, kev's live rulings on the preview):
metadata: node_type: memory type: project originSessionId: sess_3c673106-f843-4e9d-90e4-e5c7ba625ce0
part_of: design-skills-and-tightness-proposal
part: 2 of 2
---
2026-10-31 chart pass (SupplyStakeChart, kev's live rulings on the preview):
- Liquid Supply headline number + in-graph LIQUID band label → neon gold
  #ffd60a (--gold in rev-next.css, glow recolored to match); bottom "Liquid"
  legend KEY removed (redundant with number + band label) via rev-gated
  `.supply-chart-key:has(.swatch-liquid){display:none}`.
- FROZEN LINE was doubly broken: (1) ledger rows without frozenAmount → null
  y → stepPath emitted a literal "Vnull" → the SVG renderer SILENTLY drops
  the rest of the path (line stopped on no-new-freeze days); (2) stepPath
  sliced the y-array from firstFrozen but kept indexing xs from ZERO → line
  drawn shifted left, ending short of the right edge. Fixed with forward-fill
  (a freeze persists until it ends, so carrying last value = real data, nulls
  only BEFORE the first recorded freeze) + stepPathFrom(start, ys) offset
  indexing; hover dots + tooltip Frozen row use the filled values; the
  live-append `moved` condition now includes frozen deltas (was avail/locked
  only → right edge went stale on freeze-only days). Verified: frozen path
  ends at x=546 = plot right edge, no null/NaN.
- Chart subtitle em dash → "=" with "&" — UNGATED (live-site copy violation).
- GATING PRINCIPLE now established: defect fixes (frozen line, em dash) go
  ungated in the worktree so the current site inherits them on merge; taste
  rulings (gold, label removal) stay rev-gated to keep before/after honest.
- Market flipped CLOSED mid-session (freeze CTA needs state 0) → that's why
  previewfreeze exists; desk posted its sheet after the close so the dual
  USDC·SOL price is visible on /offer-desk?rev=next.
- kev efficiency pushback ("why is this taking so long / so many tokens"):
  setup costs were one-time (deps drift, harness bug, retired mockups) — keep
  the loop at edit→HMR→one capture; no debugging spirals, skip vision checks
  when deterministic evaluate verifies the same fact.

2026-11-02 SHIPPED: branch `design-tightening` in consolidated-testy-token
(3 commits on top of the sibling session's `frontend` commit: 675ecd0 design
pass, d76e54d web-dist stale-zip guard, e99bbd6 rev-next made DEFAULT render,
?rev=current = old presentation escape hatch; A/B pill flips). Fresh
dep.zip built + validated (129 files). Chart fixes + em-dash fix are ungated.
Web-dist trap found+fixed: failed build used to leave the previous dep.zip
in place (the missed-recent-changes kev hit); now rm-before-build + 10-min
index.html freshness guard inside the script. Worktree
consolidated-testy-token-preview still on disk (branch design-preview, can
be deleted after merge). Freeze drawer is the live design now; modal retired.
Not yet merged to main / not deployed, kev packages.
