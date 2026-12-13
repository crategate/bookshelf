---
name: halt-drill-247-lockout-2026-10-24
description: 2026-10-24 incident — app showed "market open" all weekend;
  halt-drill's last 10-20 run armed 24/7 calendar then died at first drive swap;
  cleanup never ran; restore runbook + latent cleanup bug
metadata:
  node_type: memory
  type: project
  originSessionId: sess_655101e5-6946-4052-a5bf-d409895dfb62
---

2026-10-24 (Sat): kev reported the frontend showing "market open" all weekend. Verdict: the market **never closed after Tue Oct 20** — not a Sunday open, not the keeper, not the crank redeploy.

**Root cause:** the 10-20 halt-drill session's final run (19:47 UTC) armed the drill's 24/7 trade-hours block (activated at the 19:47:09 nudge-bell, trading day forged to 26), set the halt ref (100 / day 20745), then **died at the FIRST drive swap 19:47:12** — Raydium devnet CLMM (`devi51mZ…`) `SwapV2` panicked at `swap.rs:182` unwrap-on-None (tick-array account gap; the uncommitted WIP in halt-drill.ts / lib/clmm.ts was mid-fix on exactly this). Drill step 9 cleanup (clear ref, unpin pools, restore NYSE hours) never ran.

**Consequences:** active calendar = 24/7 → zero bells exist → VPS keeper (alive, healthy, looping every 5 min) correctly logs "No transition due — nothing to crank" → no close bell Fri, day index stuck, bell ts stuck Tue, Wed/Thu/Fri trading-day stats + records rows never ran. Frontend reads on-chain state 0 = open. Day 26 is coincidentally correct (Friday's roll would've been 26; Monday open → 27 either way — leave it).

**Residue on-chain:** halt venues still pinned to the drill CLMM pools (6P7bBrgm… / 9qDq1UQu…), halt ref 100/20745 (inert once unpinned — breaker only runs `if pinned`).

**Restore runbook (kev fires; all via anchor run, devnet-gated test ixs):**
1. `HALT_POOLS=0 anchor run set-halt-pools` (disarms drill pins)
2. `anchor run set-trade-hours` (queues real NYSE rules as PENDING)
3. `anchor run set-oracle -- 1` (nudge stored state ≠ 0 — under active-24/7 the pending can ONLY activate at a crank that sees eval_state(active)≠stored, handlers.rs:201)
4. Wait ≤5 min — the keeper's pending-aware pass (mev-keeper.ts ~368) sees the transition due and cranks it: NYSE activates, market goes CLOSED. Read-back: `anchor run cal-check` (state 2, Monday bells listed, no PENDING line).

**RESTORE EXECUTED + VERIFIED GREEN 2026-10-24 13:58:33 EDT** (same day, ~2h after diagnosis): kev ran the 3 steps at 13:54 EDT; keeper AfnKWt4e cranked 4.5 min later (tx 4eCNMFS8…, "pending calendar v5 activated at the bell", bounty 5.2M lamports paid to itself). Final cal-check: v5 active 3 rules + 34 holiday overrides, derived 2 closed Saturday, on-chain state 2, bell ts = Fri Oct 23 20:00 ET (the correct close), Monday full bell schedule listed with day roll 26→27. Gotchas hit during restore: a re-run of set-trade-hours fails 0x177d = 6013 CalendarPendingExists (benign — queue already in); the app briefly showed "extended" during the 4.5-min nudge→crank window (state 1 was the nudge value; refresh shows closed). VPS journal timestamps are EDT (UTC-4) — pass UTC suffix to journalctl --since.

**Latent bug (fix in the drill WIP):** halt-drill.ts cleanup lines 517-521 can NEVER activate the restored NYSE — it `testSetState(0,…)`s (making stored == eval(active 24/7) == 0, so the activation gate never opens) and swallows the crank result with `.catch(() => {})`. Even a fully completed drill would strand 24/7-active + NYSE-pending forever (keeper would heartbeat-crank "transition due" every 5 min). Fix: nudge [2,1] like the step-5 loop, log the crank outcome. See [[halt-drill-readiness-2026-10-15]].

Side observation: keeper's dex_buyback skips every pass with Raydium `0x1775` (pre-existing, unrelated to this incident).
