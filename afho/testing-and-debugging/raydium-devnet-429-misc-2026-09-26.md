---
name: raydium-devnet-429-misc-2026-09-26
description: Raydium devnet UI/API is chronically unreliable (09-25-26 indexer
  outage; 11-12-26 REQ_TX_VERSION_ERROR blocks all UI swaps on devnet) — pool
  itself is fine; UI-less test paths inside; keeper 429 fixed by RPC_URL
  preference
metadata:
  node_type: memory
  type: project
  originSessionId: sess_73506308-8fe3-45bf-82db-a1beec051672
---

Three findings from the 2026-09-26 relaunch debugging:

**Raydium devnet swap page won't take the AFHO mint — Raydium's devnet indexer BROKE 2026-09-25 ~19:40 UTC (OUTAGE, not lag; corrected 09-26 evening after kev challenged the "lag" read).** Proven with getProgramAccounts(dataSlice@373=open_time) over all 12,134 CPMM pools: enrichment works through 19:40 Sep 25, then every pool after is dead — 20:29 stranger's pool bare (BEFORE our 20:50 launch), ours bare→garbage (balances are decoder nonsense: showed 363.99 AFHO/0.09 USDC static while real vaults held 201.8M/2477; price 4044 vs true 1.7e-5), and ~23:00 Sep 25 onward pools aren't even IN the API (17 missing entirely). Launch/creation-side is EXONERATED: DRaycpLY last upgraded Sep 15 06:13 UTC (read from programdata account slot — BEFORE the enriched Sep-16 old pool), both pools byte-identical layout (637B, vaults@72/104, mints@168/200, open_time@373), old pool enriched fine. kev's experience "always listed immediately" was true until the outage. **Readiness check:** `curl "https://api-v3-devnet.raydium.io/pools/info/ids?ids=<poolId>"` — needs price non-null AND mintB name/symbol non-empty (mintA dUSDC symbol alone + price is NOT enriched). Purely devnet UI/API — pool works everywhere else; mainnet unaffected.

**Keeper 429:** `anchor run bount` used `ANCHOR_PROVIDER_URL` (public api.devnet.solana.com, set by anchor run) — the real keeper's transition-loop burst (~30-60 calls) trips 429 while the light watch-mode poll survives. Fixed: mev-keeper.ts now prefers `.env` `RPC_URL` (the funded Helius devnet endpoint, same as announcer/app): `process.env.RPC_URL ?? process.env.ANCHOR_PROVIDER_URL`. Mainnet keeper intentionally unchanged (RPC_URL in repo .env is a devnet URL).

**Stale live bundle:** afho.io was still serving the pre-fix bundle (deployment.json is runtime-fetched so it looked current; the JS was old). After any front-end change, rebuild + redeploy dist — kev's manual step (zip app/dist).

Related: [[state-encoding-restored-0-open]], [[afho-launch-plan]], [[buyer-failed-buys-notapproved-2026-09-25]]

**2026-09-26 correction/addition:** the indexer-lag conclusion for the UI was right, but the API's `mintAmountA:0 / mintAmountB:363.99` on the unenriched record is GARBAGE (direct vault reads: 2477.51 USDC + 201.8M AFHO) — never trust balances on an unenriched devnet record. The missing buys were NOT pool-related: see [[buyer-failed-buys-notapproved-2026-09-25]] (open_time race + bot treating failed txs as landed).

**UI-less devnet testing while the Raydium UI is down (kev asked 2026-09-26):** `anchor run bount-test` (scripted 0→1→2→1→0 market-state cycle + full keeper flow against LIVE devnet), `anchor run halt-drill` (full breaker drill on its own dSPYx/dUSDC CLMM pools — swaps to −7.2%, arms→halts→recovers, ~3 min; WAIT_EXPIRY=1 = real 15-min overlay, ~20 min), `node tools/e2e-buyback.mjs` (real swap through the live AFHO/USDC pool + immediate buyback — quickest pool-health proof, no UI needed). The multi-day harness is `tests/trading-days.test.ts` (`anchor test -- --grep trading-days`, localnet, 12-day loop; swap/bond legs self-skip — no Raydium programs in the fixture). Nothing was lost to git — all on branch market-status, current and synced.

**2026-11-12 — raydium.io devnet UI swap broken again, `REQ_TX_VERSION_ERROR` on the swap button** the moment any From (SOL) amount is typed, SOL→wUn444fU… (freeze-instance mint) on the freeze instance. Diagnosis (not a Raydium outage, not wallet-side): it's a Raydium Route API error — their backend builds the UI's swap tx and rejects the request on tx-version (legacy vs v0) mismatch; fires pre-signing for ANY amount so it's server-side devnet routing, Backpack/refresh/cluster settings irrelevant. Same pattern class as the 09-25 indexer outage: devnet is not first-class in their routing stack. Mainnet UI presumed unaffected.

**Pool health CONFIRMED same day — new permanent tool: `anchor run swap-sol-to-afho`** (scripts/devnet/swap-sol-to-afho.ts + Anchor.toml entry, added to the devnet-only scripts block). Direct two-hop SDK swap through the pinned pools (wrap SOL → wSOL→USDCoct in raydiumSolUsdcPool → USDCoct→AFHO in raydiumPool), dry-run by default, `EXECUTE=1` sends, `SOL_IN=` overrides (default 0.05). First run GREEN 2026-11-12 from provider wallet 8wUKTo4J… (la.json, 30.9 SOL): 0.05 SOL → 4.4056 USDCoct → 55,344.72 AFHO, both txs confirmed — so REQ_TX_VERSION_ERROR is purely Raydium's web-side route API; the pools price and swap fine. Scripting notes for reuse: SDK-v2 `getRpcPoolInfo` returns `configInfo` (getPoolInfoFromRpc does NOT); `poolInfo.mintA/mintB.programId` is a string (wrap `new PublicKey`); output-ATA creation must use the pool mint's program id because AFHO is Token-2022; quote via `CurveCalculator.swapBaseInput` assumes creator fees OFF (same guard as rebalance-sol-pool).
