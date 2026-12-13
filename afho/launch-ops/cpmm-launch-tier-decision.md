---
name: cpmm-launch-tier-decision
description: 2026-10-15 CPMM launch assessment — pool type confirmed right;
  0.25% vs 1% fee tier is kev's open one-way-door call
metadata:
  node_type: memory
  type: project
  originSessionId: sess_a1bb361a-3adc-4626-836b-dcd83f079534
---

2026-10-15 analysis (sourced from Raydium docs + jev): AFHO's vanilla CPMM launch is the CORRECT choice (jev 0.86 TRUE) — Raydium positions CPMM as the launch default, LaunchLab graduates to CPMM, CLMM = managed liquidity not launches, Token-2022 needs CPMM. KEY MECHANIC: **CPMM LP fees auto-compound into pool reserves** (84% of fee lands in vaults, no claim action) → burned LP ≠ dead fee income; it permanently deepens the pool. Raydium recommends the **1% tier for long-tail launches** (21 tiers exist, 0.005%–4%; verified list in the raydium skill). OPEN DECISION for kev: 0.25% (current, `tradeFeeRate 2500`, config D4FPEru on mainnet; scanner-standard optics, volume-friendly, protocol taxes already punish churn visibly) vs 1% (4x reserve-compounding, costlier oracle manipulation, reinforces HOLD brand; but non-standard optics, docs' volume-suppression caveat). jev: decide 0.55 TRUE (coin flip), score says genuine toss-up (0.84) — surfaced to kev, NOT decided. Tier is IMMUTABLE for pool life and LP is burned → true one-way door at launch; dev-buy curve check keeps ~1% headroom so 1% passes the 30M floor. Compensations already built: atomic create+buy bundle, buybacks through pool, staking/freeze as sell-side sink, fee compounding. Future option (not launch): managed CLMM position from vault post-stabilization (fees claimable → harvestable to reward vault; Raydium CLMM lock exists). Full writeup in the raydium skill `resources/cpmm-launch-playbook.md`.

2026-10-21 UPDATE: kev's LP-funding shortfall (can't put in as much own money as
planned) gives the 1% tier decisive new weight — it's the zero-code "users fund the
pool" substitute (one line in create-pool.ts `tradeFeeRate 2500` → 10000) and was
recommended as such in the launch-fee assessment; see
[[launch-fee-lp-growth-assessment]]. Still kev's one-way-door call.

Related: [[afho-launch-plan]], [[launch-buy-bundle-plan]], [[freeze-lockup-feature-design]]
