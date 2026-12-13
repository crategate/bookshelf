---
name: gme-portfolio-roll-plan
description: State of user's GME options book and roll plan as of Oct 8 2026 —
  GMEWS warrant deadline 10/30/26 at $32 strike, roll triggers by strike
metadata:
  node_type: memory
  type: project
  originSessionId: sess_77eebd62-8f99-4485-97dc-348527e5700e
---

Snapshot as of 2026-10-08 (GME ≈ $25.5): ~$10.4k across 10 GME call lines (NOV'26→DEC'27 expiries, strikes $23–$35), plus 2,811 GMEWS warrants (~$6.0k, ~37% of account, two lots) and a NOV 06 $35C lottery position. Book is ~100% single-name GME.

Key dates and levels from the Oct 8 analysis:
- GMEWS warrants: $32.00 strike, expire **10/30/2026** — need roughly +26% by then or the ~$6k expires worthless; decision window ~10/23–24 before spreads widen.
- NOV 06 $35C expires 11/6/26 (binary; needs GME > $35).
- First saturation roll: JAN 15 '27 $23C at GME **$28–30** (delta 0.80–0.85 / extrinsic <10%); APR 16 '27 $23C next at $31–33.
- Weakest leverage in book: DEC 17 '27 $25C (omega ~2.5x, 93% extrinsic) — flagged as the natural funding source for the user's planned roll into shorter-dated calls.
- 10/23/26 expiry board (via maximum-pain feed): call-heavy (P/C 0.17), biggest standing call OI at $35 (8.5k), $30 OI mostly opened same-day, ATM IV ~65% vs ~96% at $30 strike.
- 10/23/26 $30C ticket (12x @ ~$0.64, bought 10/8): breakeven $30.64 (+19% in 15 days); checkpoints given — by 10/16 needs GME ~$27+ on momentum; 10/20–21 is the salvage window unless GME ≥ $28 (theta ~8%/day and accelerating into expiry).

Nov 6 2026 corporate context (moves the stock, relevant to the calls): GME bid ~$56B for eBay 5/3/26 at $125/sh, rejected 5/12, never withdrawn, holds ~9.8% of eBay (~$5B, ~41% of its own mcap) and reportedly weighs a JV pivot; GME -28% since the bid. Treasury runs BTC covered calls (4,709 of 4,710 BTC pledged to Coinbase Credit). Full fact set in [[gme-interview-solana-pitch]].

**Why:** user is actively managing toward these deadlines and triggers; follow-up questions will likely reference these positions.
**How to apply:** on future GME questions re-pull live spot/chain and ask for a fresh positions CSV (holdings change fast); use these dates/triggers as the baseline plan. See [[kev-gme-options-trader]] and [[maximum-pain-api]].
