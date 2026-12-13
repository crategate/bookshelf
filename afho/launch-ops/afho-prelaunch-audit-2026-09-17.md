---
name: afho-prelaunch-audit-2026-09-17
description: 2026-09-17 full pre-launch audit verdict — programs clean, 4 new
  launch-seq/script blockers, funding not staged, market research says 5x
  break-even is low-single-digit probability
metadata:
  node_type: memory
  type: project
  originSessionId: sess_f6bf4875-1320-41ec-88c2-a175531479e8
---

Full pre-launch triple-check done 2026-09-17 (solana-auditor-skill, every program file re-read). Results recorded in MAINNET_CHECKLIST.md "2026-09-17 pass" section. Headlines:

- Programs (amm/staking/crank-oracle) re-audited clean — no new Critical inside program code.
- SAME-DAY FIXES LANDED (all typechecked; crank-oracle 15/15 litesvm tests): (1) crank-oracle queue/feed pinning — BountyConfig 165→229 bytes (queue+status_feed_id appended), enforced in permissionless_crank/read_oracle_data with pinned-feed-index read + future-slot guard, legacy devnet config migrates in place authority-gated, errors 6009-6011, launch order now feed-deploy→init; (2) genesis race — amm-init verifies AmmState+StakePool authorities post-init, launch.ts runs check-authorities BEFORE fund-launch; (3) create-pool.ts cluster-aware (mainnet = SDK top-level CREATE_CPMM_POOL_PROGRAM — no MAINNET_PROGRAM_ID export exists); (4) USDC unified via usdcMintFor(cluster) in cpmm.ts + set-sol-usdc-pool mainnet guard + pair preflight; (5) burn-lp EXECUTES by default (DRY_RUN=1 preview, SKIP_BURN=1 launch-level escape); (6) mev-keeper-mainnet day-flow triggers now day-lag driven (restart/lost-race safe). PENDING RUNTIME-VERIFY: deploy crank_oracle to devnet + immediately `anchor run init` (migration), devnet relaunch end-to-end incl. LP burn, keeper restart mid-evening.
- Still open: test_set_state deletion (hard blocker), bounty_top_up caps, mainnet funding (la.json 0.047 SOL), buyer .env mainnet flip.
- Later-pass same-session additions: announcer P1s landed (post retry 5×@20s + all-latch persistence to .announcer-state.json) plus close-bell post; token metadata socials finalized (website/twitter/telegram in additionalMetadata — TG = the CHANNEL t.me/afhoio); buyer one-source sizing (BUYER_SUPPLY_PCT default 3 → derived TOTAL_USDC + EXPECTED seeds) and VPS start-preflight (exact-deficit exit / ENTER gate). Verified: crank-oracle 15/15 litesvm tests, all touched scripts typechecked. Runtime-verify pending on the next devnet relaunch: program deploy + bounty migration, authority-verify lines, LP burn-by-default, announcer state-file resume, preflight refusal on under-funded funder, ~a week of real-cadence desk cycling.
- Market research (agent, 2026-09 sources): macro is a post-cycle bear bounce, not a fresh bull (BTC ~$78k −9.6% YTD, SOL ~half of Jan-2026); manual CPMM at $6k is below screener visibility thresholds; sustained-5x base rate ≈0.5–3% (memecoin-derived — no feature-token dataset exists); dev 5% launch-block buy = worst screener label (dev/sniper); one tailwind: "after hours / tokenized equities" is hot on Solana (63% of tokenized-equity volume after the NYSE bell). Kev's stance: not exiting at break-even (3x+ floor), counting on bull + stealth launch + aged X/TG accounts.

**Why:** these four script/sequence blockers and the funding gap are the real launch date drivers now, not program security; the macro/venue research reframes "can't afford to delay" — the September-2026 tape does not reward launching blind.
**How to apply:** before mainnet launch, work the "2026-09-17 pass" checklist section top-to-bottom; treat [[afho-launch-plan]] economics in light of the base rates above; keep [[buyer-screener-optics]] mitigations (disclosure + staking) and add buy-timing discipline.
