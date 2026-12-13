---
name: buyer-failed-buys-notapproved-2026-09-25
description: HISTORY (buyer retired 2026-09-29 — both bug classes cannot occur in the launch bundle); 2026-09-25 launch — all 5 buyer swaps failed cp-swap 6000
  NotApproved (open_time race at T+1s) AND bot reported them as landed
  (pollSignatures never checks status.err); pool itself verified
  healthy/funded/swappable; LP burned 18s post-create by design
metadata:
  node_type: memory
  type: project
  originSessionId: sess_ddc5988a-3801-4c96-9a9d-00d554cbe770
---

The 2026-09-25 devnet launch (pool 3qGf…, mint vVMJ…) looked successful in the buyer console but **zero buys landed**. Full on-chain reconstruction (2026-09-26):

- **Pool created + funded correctly** 20:50:34 UTC: vaults hold 201,819,974.8 AFHO + 2477.51 USDC (TOTAL_USDC sizing), LP minted then **burned 18s later** (launch chain burn-lp default → liquidity locked forever, that's intended). Swap status bit ON, open_time = 1790369435 (= creation second, despite create-pool.ts passing startTime 0 — SDK/devnet program maps 0 → now).
- **All 5 wallets fired at T+1s** (detection perfect) and all swaps reverted with cp-swap error 6000 `NotApproved` = swap_base_input.rs:82 — that error means `!status_bit(Swap) || block_timestamp < open_time`, NOT a token-approve problem (misread it as delegate/approval first — wasted an hour). The buys beat the pool's own open_time by ≤1s of clock granularity. Verified the pool **simulates a clean swap today** ( SwapBaseInput success, no approve ix needed) → the race was the launch-night cause.
- **Bot false-success bug (still open as of 2026-09-26):** `bot.ts pollSignatures` marks a wallet done when `confirmationStatus === "confirmed"` but **never checks `status.err`** — failed txs also reach confirmed. All 5 failed buys were logged "landed", removed from pending, so the memo-re-sign retry machinery never fired. Fix: only `done` when `!st.err` (keep failed in pending → next round re-signs). Optional: after sighting, hold fire until wall-clock ≥ pool open_time +1s on devnet.
- Buyer re-run attaches to an existing pool via the poll path (bot.ts:385 `getAccountInfo` initial sight) — wallets still hold their 450 USDC, pool is open/liquid, so buys can just be re-run after the err fix.
- Token-0 flip: this pool has **USDC as token0** (old 73Zm… pool had AFHO as token0) → buyer took the swap_base_input branch for the first time; baseOut path (old pool) is the only one ever green-tested.

**FIXED 2026-09-26 (local, needs VPS rsync):** (1) `pollSignatures` now returns `{ok, err}` per sig — confirmed-with-err = terminal failure, wallet stays pending → re-sign round fires; on-chain error JSON is logged. (2) Open-time gate: `parseOpenTime()` reads u64 LE @ byte **373** of the PoolState (pinned on DRaycpLY devnet; scan-fallback for layout drift) from the WS sighting payload (zero RPC); `fire()` holds until `open_time − OPEN_LEAD_MS` (default 150ms, `OPEN_LEAD_MS=0` disables). tsc clean + parseOpenTime live-verified. Jito bundle path needed no fix (atomic bundles only land if txs succeed; st.err already kept wallets pending). kev's manual re-run bought fine — pool + buys confirmed healthy.

**2026-09-29 — resolution path changed:** the bot launch-buy architecture itself is proposed for retirement in favor of a bundled create+buy ([[launch-buy-bundle-plan]]) — as pool creator, kev controls open_time inside the same bundle (kills this 6000 race class by construction) and Jito atomicity removes the false-landed class. The 09-26 err-check/open-lead fixes remain as bot robustness history; the bot is no longer the launch path pending kev's go.

Related: [[raydium-devnet-429-misc-2026-09-26]], [[buyer-devnet-test-status]], [[afho-launch-plan]], [[launch-buy-bundle-plan]]
