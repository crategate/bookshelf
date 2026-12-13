---
name: freeze-lockup-feature-design--part-01
description: Freeze = voluntary lockup of vested staked positions for a bonus rewards
metadata: type: project
part_of: freeze-lockup-feature-design
part: 1 of 4
---
Freeze = voluntary lockup of vested staked positions for a bonus rewards
multiplier. DESIGN 2026-10-01 → **BUILT + localnet-verified 2026-10-02** on
branch `freeze` (kev committed the feature work). Tests: 16/16 staking TS
(9 freeze e2e), 3/3 trading-days, 9/9 freeze Rust units, 57 workspace units,
frontend builds.

**Locked decisions (kev, final — several OVERRIDE the original design notes):**
- Bonus MULTIPLIES base, never flat-add (anti-churn rule — invariant unit-tested).
- Rate FIXED at freeze time (CD-style), stored {frozen_until_day, freeze_bonus_bps}.
- **Grace-period sweep** (kev's idea, replaces the "accept the smudge" hedge):
  owner claim/unstake after freeze end pays the tail normally and CLEARS the
  freeze; a PERMISSIONLESS settle_freeze (anyone) fires at
  trading_day > frozen_until + grace_days (default 2) — sweeps unclaimed
  pending back into the pool via an index bump (no token movement, tokens stay
  in reward_vault), re-bases position to base weight. No snapshots needed.
- Settle-then-refreeze: position with an uncleared freeze rejects freeze() —
  claim first. freeze() does NOT auto-settle-and-pay (kev approved deviation).
- **No POSR-tax waiver** (kev corrected the perk idea — frozen claims are just
  normal claims). **No decay-day accelerator** (cut, jev 1/5). No announcer
  posts for this feature (kev explicit).
- EXISTING vested non-bond positions only — freeze-at-open on new stakes was
  DROPPED by kev (no stake() wire change). Open-only ix; unstake blocked while
  trading_day ≤ frozen_until; dev's 6 buy-in lots never freeze.
- **Explicit demand-proven popularity term** (kev overrode implicit-only):
  frozen_share ≤ 30% of staked → ×1.00; above → linear down to 0.40 floor.
  Aggregate = StakePool.frozen_amount (inc at freeze; dec at claim-clear/
  unstake/settle_freeze — stale-high only lowers rates = conservative).

**Curve (on-chain in freeze(), params at init, HARD cap 5000bps regardless of
args; defaults in FreezeParams::default + FREEZE_PARAMS consts in
amm-init.ts/pool-init.ts/tests + app/src/lib/freezeCurve.ts — MOVE TOGETHER):**
momentum-only input (NOT stake health) via NEW MarketMetrics.momentum_score
(u64 at ACCOUNT offset 360 — append-only cross-program contract, written daily
by update_tradeday_stats via calculate_momentum_score); regime = clamp lerp
(momentum ≤1500 → 10000, ≥6500 → 1500); max_days = 40 + 80×regime/10000
(52 bull … 120 deep bear), min_days 5; length = concave parabola
10000·d(2M−d)/M² (log-like, integer-exact — chosen over real ln); bonus =
min(cap, cap×regime×length×pop/1e12). **Actual bonus range ≈ +1.4%…+50% — NO
1.1x floor** (5-day bull freeze ≈ +1.4%); kev was told a min_bonus_bps param
is a 5-min add pre-relaunch if he wants the floor.

**Implementation map:** staking lib.rs (FreezeParams struct @ initialize_pool,
freeze + settle_freeze ixs, claim/unstake effective-weight refresh, StakeError
appends FreezeActive/InvalidFreezeDays/FreezeNotActive/GracePeriod/InvalidMetrics);
amm offers_state.rs MarketMetrics appends momentum_score + frozen_share[30] ring
(zero-copy align rules, 392 bytes); frontend: useFreeze hook, ❄ Freeze button in the RIGHT COLUMN under the multiplier pill + perp-style slider modal (endcaps min-left/MAX-right, big days+bonus readout, filled track, preset chips, today's-BEST label — NOT the protocol cap), frozen state line, PoolStats Frozen ❄
tile, Records line, multiplier formula now in THREE places (Rust,
usePositionRewards, charts.tsx) + curve mirror = drift trap. **UI pass
2026-10-03 (kev drove, all landed + gate green):** ❄ INSIDE the multiplier
pill on frozen positions (❄ 2.34x, cool tint — pill removed from badge row
per kev: bonds never co-show); Exit button DISABLED while frozen ("❄ Frozen
— exit unlocks after the freeze", matching on-chain FreezeActive); freeze
pill/ended-note only when frozenUntilDay>0 && bonusBps>0.
