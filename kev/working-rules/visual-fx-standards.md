---
name: visual-fx-standards
description: Kev's overlay/animation visual standards — real transparency via
  clear blend, hot-swaps must replace the static asset, approved effects are
  frozen, per-entity variants themed by name
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_191a8c33-e009-4274-be4b-dfac98e70db1
---

From Kev's 2026-11-08 review round on the nav logo swap + tier effects
(round 1 shipped, these were his corrections):

- **Transparency must be real.** "The gap separators between the cards must
  be transparent. Even when they shrink down." An opaque stroke painted in
  a background color that merely *looks* see-through is not acceptable —
  punch actual holes (Skia `blendMode="clear"`) so the real backdrop shows
  through at every size.
- **A swap must replace, not stack.** He could still see the static icon
  "behind the animation". When an animated asset hot-swaps over a static
  one, hide/unmount the static one for the whole duration — layering alone
  always leaks somewhere.
- **"Fine as is" means frozen.** "The gold & silver tier selectors are fine
  as is, don't alter those." When Kev approves a visual, later refactors
  around it must resolve to pixel-identical output (same numbers, same
  defaults) — restructure the engine, never the approved look.
- **Variant effects are themed by name.** "Find a way to tastefully theme
  these effects depending on the name." Diamond sparkles, lunar slow glow,
  neutronium discharge — the flourish should read as the tier's identity,
  tasteful rather than literal.

**Why:** dope animations are the demo's selling point; these are his
quality bars for them.

**How to apply:** when building any overlay, swap, or transparency effect
for Kev, start from real alpha (never faked with opaque colors), fully
remove the replaced asset during the swap, treat approval as a freeze
order, and derive per-variant flavor from the entity's name. Related:
[[centralize-tuning-teams-demo]], [[powerpacks-interview-project]].
