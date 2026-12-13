---
name: buyer-devnet-test-status
description: OBSOLETE 2026-09-29 (buyer retired — see launch-buy-bundle-plan); history: Devnet buyer GREEN — 5/5 landed round 1, Δ4 slots (2026-09-16);
  timing attribution + mainnet upgrade map; Δ1 = first-block goal
metadata:
  node_type: memory
  type: project
  originSessionId: sess_a9b1249c-ca3f-4fed-ad55-b61eb2b40b9e
---

Buyer devnet state as of 2026-09-16 (late). **Run 3 SUCCEEDED: 5/5 wallets landed in round 1**, all buys in slot 499530887, Δ4 slots (~1.6s) behind creation. Earlier failures (kept for pattern recognition — all three produce identical 0/5 logs):

1. **Run 1** — Helius free-tier 10 RPS death spiral from per-wallet blockhash/reserves/status polling → coordinated-round restructure.
2. **Run 2** — processed sighting vs confirmed reserves-read race + 429 backoff ate the window → processed read, in-round retries, seed fallback on vault-not-found.
3. **Never-fired cause found in .env** — `PRIORITY_FEE_MICRO_LAMPORTS=3100000000` with 0.1 SOL wallets = insufficient-funds on any landed swap; now 100M µL. Mainnet must raise fee and `SOL_PER_WALLET_LAMPORTS` together.

**Run-3 timing attribution (ground truth via `getSignatureStatuses` on create-pool vs buy sigs):** create-pool tx slot 499530883 == WS sighting slot exactly → **detection was already perfect**; all Δ4 was buyer pipeline (getSlot RTT + 5 send RTTs) + devnet inclusion (slot skips, slow TPU). Post-run instrumentation added: sighting-slot fetch parallelized off the hot path, `firstSentAt` tracking, log now ends with `pipeline: sight→send Xms, landed ΔN–M slot(s)` + a 🎉 5/5 line (user-requested; also marks process exit — the apparent "hang" after is just start.sh's `tail -f`, by design).

**How to read timing going forward:** Δ1 slot = first block after creation = the realistic goal (Δ0 needs create+buy same-slot bundling — rejected for optics, see [[buyer-screener-optics]]). Devnet Δ3–5 is the floor for plain RPC sends — don't tune against devnet numbers. Mainnet upgrade map: **Jito bundle = the dominant lever** (auction-won next-slot inclusion replaces wait-for-inclusion); paid Helius = faster sends/WS; Laserstream = reliability under load, not speed (detection already perfect). Expect Δ1–2 on mainnet with paid RPC + Jito.

**Frontrun semantics (as built):** wallets always spend their full fixed USDC; token out floats with price, floored by worst-case minOut (final-reserves quote × SLIPPAGE_BPS). Small frontrun = fewer tokens; frontrun past minOut = atomic revert + retry at refreshed reserves; lost auction ≠ failure. `MIN_OUT_RAW` is a hard cap but one global value across wallet sizes, so SLIPPAGE_BPS is the practical knob.

**Still open:** .env Helius key says "paid" but devnet runs got `-32429` rate-limited — kev to verify plan in dashboard. Cluster-tuned defaults live in config.ts (devnet 30s/750ms/8s/1s + hardcoded 2000 USDC/200m seed fallback; mainnet 15s/250ms/3s/500ms, seeds required) — .env must NOT carry timing overrides. Step-1 launch "already in use" errors are benign idempotency noise.

**Desk cold-start + relaunch test plan (2026-09-18):** the bond desk needs **5 NONZERO close→close samples** (first close only seeds the baseline) → the first real sheet lands ~end of **trade day 6**; each fresh devnet mint/reset therefore needs 5 cycles of close→open with ≥1 pool swap per cycle before the desk opens (momentum ≥1500 bear gate applies on top). Agreed to KEEP 5 days (one trading week — explainable cadence; week 1 = pure price discovery for snipers; extend risks boring early adopters). kev plans ~a week of real-cadence devnet cycling to test the whole announcer/desk surface before mainnet.

**Why:** the green-run attribution and upgrade map drive the mainnet launch decision; the 0/5 failure taxonomy prevents re-diagnosing known causes.
**How to apply:** judge every run from the `pipeline:` log line (detection vs submission split); on mainnet ensure USE_JITO=1, seeds set, SOL/wallet ≥ fee+tip budget. See [[afho-launch-plan]], [[env-edits-go-in-real-dotenv]].

**2026-09-29 — upgrade map superseded (kev's go pending):** if the launch buy moves into the launch bundle ([[launch-buy-bundle-plan]]), the Δ1-mainnet goal and the Jito-bot lever are moot — the bot machinery retires for the launch buy. This file remains the failure taxonomy + timing-attribution record.
