---
name: mainnet-readiness-audit-2026-10-01
description: Full pre-mainnet audit 2026-10-01 — verdict, blockers, fixes
  shipped (stale staking ID), mainnet-branch/publish plan
metadata:
  node_type: memory
  type: project
  originSessionId: sess_8c6be39c-0d42-489d-a049-84c51d1407bc
---

2026-10-01 full audit (all 3 programs re-read; jev readiness 4/5 "pending known mechanical steps").

**No new Critical/High code vulns.** The one critical-class item: crank-oracle's four UNGATED devnet instructions (`test_set_state`, `test_set_trade_hours`, `test_set_halt_ref`, `test_collect_bounty` — the last lets ANY signer drain the bounty vault to rent floor) are compiled into the devnet binary; they must be DELETED on the mainnet build branch (amm's devnet ixs are authority-gated, lower class). Init front-run window (mint-create→init) = bundle those txs at mainnet launch (jev 4/5).

**Fixed that day:** deployment.json + buyer/src/squads.ts still pointed at retired staking program Fzqz7EK6 → corrected to AR1Wyj3C (live pool owner verified on-chain; stale value would've broken frontend staking AND claim-ALT derivation in create-claim-alt.ts). Dropped dead Switchboard fields (marketStatusFeedId/oracleQuoteAccount). KEV STILL OWES: re-run create-claim-alt on next relaunch + svps re-sync of squads.ts to VPS.

**On-chain authority truth (10-01):** ALL four authorities (amm/staking/bounty/calendar) = Squads vault 3iLqKFND…; amm keeper = AfnKWt4e (VPS) — the squads keeper-rotate LANDED (0x1770 watch resolved). Devnet halt pins = 111…1 (inert by design).

**Open decisions:** STAKE_LOCK_DAYS code=21 vs decision=90 (launch-bundle.ts:75); external audit scope now includes calendar+halt+bundle; holiday file horizon 2028 (refresh via squads IX=holidays).

**MAINNET_CHECKLIST.md rewritten** (54K→9K, open items only; resolved history lives in git).

**2026-10-05 checklist pass:** §6 residue CLEARED — `.env.example` refreshed with every script env name (names-only, grouped launch/ops/devnet/keeper; `SECRET_KEY` = legacy X_CONSUMER_SECRET alias in the announcer; `process.env.N` = calendar-check listing depth) and `raydium-pool-status.ts` made cluster-aware via `usdcMintFor` — both struck. §3 step 3 gained the OPEN-session note (in-bundle freeze legs); step 6 gained screener surfaces: Jupiter express verification (1000 JUP) + rugcheck listing + DexScreener Enhance when volume justifies. §4 rewritten for the 3-frozen-lots + liquid-half split (see [[afho-buyin-holdings-management]]). Cheap-elimination recs still pending kev: /dash posrVault tile removal (~30–45min + `npm run build` gate), strike §5 optional priority-fee item, mark bounty_top_up caps accepted@$7.50, accept sim E2b, floor-discount guard lean REVISED 10-05 toward the ~50bps real-discount listing guard (announcer-copy honesty — see [[bond-desk-e2b-floor-pricing]]), fold the alt-sheet drill into the mainnet Phase-2 drill. §1 ungated crank test ixs remain THE mainnet blocker (program surgery on the mainnet branch).

**Mainnet-version plan (recommended, kev to execute):** orphan branch `mainnet` cut after cleanup = BOTH the mainnet build (devnet ixs deleted there, satisfying the blocker) and the publish surface; publish as a NEW public GitHub repo (afho branding), never push private history (30+ branches, incident narratives); dev work stays on current branch (rename `chainlink`→`dev`?); keep re-derivable via an rsync-exclude script. target/deploy keypairs are gitignored (verified) — no keypair leak. Comment volume trimmed across programs (build + 49/49 tests verified).

Related: [[squads-devnet-rehearsal-2026-09-30]], [[launch-buy-bundle-plan]], [[afho-launch-plan]]
