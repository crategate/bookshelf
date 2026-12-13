---
name: upgrade-authority-renounce-decision
description: 2026-10-06 upgrade-authority assessment — renounce all 3 at launch
  is RIGHT for AFHO conditional on external audit + code freeze; token side
  already revoked in-bundle; gaps (no renounce automation, devnet ordering trap)
metadata:
  node_type: memory
  type: project
  originSessionId: sess_abc579a8-7638-43ae-942f-85651e5483d4
---

kev asked 2026-10-06 (philosophical, investor-trust motivated) whether to revoke upgrade authority + "as much authority as possible" at launch. Advisory delivered, nothing built. Answer: YES renounce all 3 program upgrade authorities (amm, staking, crank-oracle) at launch — already the documented plan (docs/AUTHORITY-PLAYBOOK.md §6b item 2) — but CONDITIONAL on:

1. **External audit actually happens first** (checklist §6b item 1; only internal audits exist so far). Renouncing on internally-audited custody code converts "dev can patch" into "nobody can patch".
2. **True code freeze before renounce day**: bond-desk claim-gate fix + devnet-ix deletions deployed first. Nothing known is foreclosed — progressive per-lot unlock is ALREADY encoded on-chain (u8 days_to_unlock per position, lazy vesting at entry_trading_day + days_to_unlock).

**Fallback if the external audit slips:** timelocked Squads multisig + publicly committed renounce date (~day 90), NOT open-ended multisig-forever. jev_choose: renounce-now 0.35 / multisig+date 0.32 / per-program split 0.31 / multisig-forever 0.02 — near-tie means execution conditions decide; forever-multisig is the one clearly-bad option (kev would dominate the vault → reviewers discount to dev-controlled + standing key-compromise exposure).

Why renouncing is right for THIS project (not generic advice):
- The 2026-09-19 calendar-as-data redesign exists precisely so no redeploy is ever needed (playbook: "that was the point").
- Immutability IS the brand (rules-based NYSE mechanics; "rules froze at the bells day one").
- Solo-dev protection: renouncing deletes the program-swap-and-drain attack class against kev's own key hygiene — protects him, not just holders.

Token side needs NO new work (all in-bundle already): mint authority revoked in the fund-launch tx (fund-launch.ts ~100-118; supply 1B, 20% LP seed / 80% vault), Token-2022 freeze authority never set at mint-create, metadata immutable at mint-create, LP burned in launch-bundle.

The FOUR in-program authorities (AmmState/StakePool/BountyConfig/MarketCalendar.calendar_authority) must NOT be renounced — load-bearing ops knobs: annual NYSE holiday refresh (34/40 override slots through 2028), keeper rotation = key-compromise response, pool re-pins = Raydium venue-rotation survival; all ownership-validated / fail-safe-only, can't move funds outside program rules. Inventory verified still complete after freeze + bond desk shipped (no new authority fields). tt-hook not part of the deployed protocol (re-confirmed).

Gaps found (open, nothing built):
- Renounce has NO automation/read-back: raw `solana program set-upgrade-authority` CLI in the playbook, no Anchor.toml entry, check-authorities doesn't cover upgrade authorities → should become `anchor run renounce-upgrade` + check-authorities asserting 111…1 post-launch ([[launch-steps-automated-not-manual]]).
- amm's devnet-only ixs (reset_devnet_state, load_test_data — authority-gated, lower class than crank's four) belong in the same mainnet-branch deletion sweep.
- Ordering trap: do NOT rehearse renounce on the current devnet freeze-instance until the bond-desk gate fix deploys there — renounce makes that instance unpatchable in place (recovery = new-address migration).
- Recommended trust artifact: publish a condensed AUTHORITY-PLAYBOOK as a public /authority page + litepaper line ("every key that exists and what each can do at worst") — arguably more trust value than the revocations themselves.

Related: [[mainnet-readiness-audit-2026-10-01]], [[bond-desk-e2b-floor-pricing]], [[freeze-lockup-feature-design]], [[squads-devnet-rehearsal-2026-09-30]], [[user-kev-sol-launcher]]
