---
name: launch-fee-lp-growth-assessment
description: 2026-10-21 kev can't fund the planned LP; temporary "launch fee
  grows the pool" assessed — mint transfer tax REJECTED, protocol fee collides
  with audit-freeze→renounce; recommended 1% CPMM tier + USDC_TO_LP absorbs; go
  PENDING
metadata:
  node_type: memory
  type: project
  originSessionId: sess_c1a1287b-73ea-4766-b28c-99c18bb16182
---

2026-10-21: kev said he can't put as much of his own money into the LP launch as planned; asked how hard a temporary protocol "launch fee" that directly grows the CPMM pool would be. Assessment delivered, kev's go PENDING (nothing built):

1. **Mint Token-2022 TransferFee tax — AVOID**: taxes AFHO's own stake/unstake/claim transfers, TAX badge on scanners, Jupiter already wary of Token-2022 (recurring/DCA out), and "temporary" requires a KEPT transfer-fee authority to zero it later — contradicts the revoke-everything-in-bundle brand ([[upgrade-authority-renounce-decision]]).
2. **Protocol-level fee** (launch_fee_bps + end_day on AmmState, calendar-style self-expiry — fits the architecture; jev best-fit of 4 options at 0.61 conf, not decisive): days of code BUT any program change to the already-stripped-and-gated mainnet tree extends external-audit scope and collides with audit → full code freeze → renounce, the launch-critical path. If kev wants it anyway: his rule = branch + plan + STOP for review, in the sister repo ([[kev-no-changes-on-main]]).
3. **Zero-code levers**: the desk's 80%-proceeds → dex_buyback ALREADY pushes USDC into pool reserves on every bond sale (split lives in code — make_offers/distribute_staker_rewards math — NOT an authority-settable field, so rebalancing it is also a program change); **CPMM fee tier** at scripts/launch/create-pool.ts:85 pins `tradeFeeRate === 2500` — 1% tier = one-line change, and since LP is burned all fees auto-compound into reserves (4× depth-accumulation rate), permanent not temporary; USDC_TO_LP remains the one knob for own capital.

**Recommendation given**: 1% tier + leave the protocol alone + USDC_TO_LP absorbs the shortfall. Honest limit stated: nothing user-side fixes day-0 thin depth — fees only accrue with volume; the opening book is still whatever kev funds.

**2026-10-26 UPDATE**: budget tightened to ~$5k TOTAL (LP + dev buy + rent + tips) → LP lands ~$3.5-4k vs the $5-6k plan. kev asked about small-LP risk/advantages, partnerships, contests, and a stake/bond-desk-fee → LP variant. jev: extra risk of ~$4k LP = 5-6 band "meaningful, strategy adapts" (0.58; only 8% at/above severe → NOT launch-breaking); fee-before-launch again FALSE at 0.15; LaunchLab re-route FALSE at 0.39. Advice given: launch small on the built CPMM chain, 1% tier, price vrfd first (1000 JUP ≈ $280 @ $0.28), keep rent/tip buffer, remainder = USDC_TO_LP. NEW ANGLE (the part that changes the picture): pool size is NOT a one-way door — post-launch add-liquidity-then-burn-the-received-LP permanently deepens reserves with no withdrawable claim ("ratchet"); zero-code bridge = published schedule of add-and-burn from desk proceeds, announcer posts txs; programmatic version with on-chain sunset = v2 only if it earns its audit. If ever built, fee goes on the DESK leg, never the stake leg. Partnerships judged dead end at this scale (allocation-for-LP trades away the burned-LP/solo brand). Contests judged wrong venue (judges fund products, not narratives). kev's go still PENDING.

Related: [[cpmm-launch-tier-decision]], [[afho-launch-plan]], [[afho-buyin-holdings-management]].
