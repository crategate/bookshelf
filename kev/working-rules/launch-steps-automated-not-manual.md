---
name: launch-steps-automated-not-manual
description: kev wants one-time setup folded into the launch sequence with
  self-verification — not manual post-steps
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_24865490-be39-48ac-864d-cf460e03adbd
---

When a new mechanism needs one-time on-chain setup (e.g. pinning the SPY breaker feed), kev rejected shipping it as a standalone manual step: "Why is this even a manual step? Shouldn't it just be completed and verified in the launch sequence steps?"

**Why:** manual post-launch steps get forgotten, run out of order, or discovered late by a failing keeper; kev runs launch flows solo and wants the sequence itself to be the complete, verified path.

**How to apply:** add such steps to the `init` chain in Anchor.toml (and the launch.ts step list), make each script verify its own effect with a read-back that hard-fails the launch if it didn't land, and document any env escape hatch inline in the Anchor.toml comment. Same expectation for docs hygiene: after changing scripts, audit Anchor.toml comments + MAINNET_CHECKLIST blockers in the same pass (he asks for that audit explicitly). Related: [[switchboard-shutdown-oracle-migration]], [[afho-prelaunch-audit-2026-09-17]].
