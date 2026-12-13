---
name: trade-hours-23x5-leave-as-is
description: 2026-10-20 verdict — Dec-6-2026 23x5 exchange-hours launch changes
  nothing for AFHO's traditional NYSE calendar; leave the protocol as-is
metadata:
  node_type: memory
  type: project
  originSessionId: sess_968e7bd9-02bf-4c36-ae32-b11af900423a
---

kev asked 2026-10-20 whether new trading-hours news (NOT the old NYSE Arca item he already knew about) threatened his hardcoded traditional-session calendar — his actual trigger articles turned out to be the CNBC 2026-10-19 OPTIONS-hours pieces, on top of the equities 23x5 story. Assessed both: **leave as-is, no work needed** — and his laziness aligned with correctness here.

The news: coordinated **Dec 6, 2026 launch of 23x5 trading** (23 hrs/day, 5 days/wk; week = Sun 9 PM ET → Fri 8 PM ET, mandatory 1-hr pause 8–9 PM ET Mon–Thu for maintenance/corporate actions) on FIVE exchanges conditionally approved by the SEC: NYSE Arca (first approved; four sessions: Overnight 9p–4a, Early 4–9:30a, Core 9:30–4, Late 4–8p), Nasdaq (approved 2026-04-10; consolidates into one Day Session 4a–8p), Cboe EDGX (overnight 9p–4a), 24X + others. NSCC clearing goes 24x5 the same date; Cboe options C1 extended hours on select single-stock options live since 2026-07-13.

Explicitly UNCHANGED by the filings: the 9:30–4 ET core session; opening/closing crosses still set benchmark prices; Official Closing Price still published at the 4 PM auction; **holidays remain full-day closures** (Cboe filing excludes US market holidays — the 34/40 holiday slots thru 2028 stay valid); corporate-action rules written to preserve the pre-23x5 status quo; overnight volume ~1–2% of daily (thin echo vs regular-session price discovery).

Why AFHO specifically is safe: everything keys off the regular session (day-roll 9:30, announcer bells, holiday calendar, 7.12-style breaker gated by his own calendar — Rule 7.12 itself stays a regular-session mechanism); the protocol already ignores pre-market and after-hours, which carry MORE volume than the new overnight sessions will; the actual price feed (SPYx on-chain pools) trades 24/7 regardless — his calendar, not NYSE's session list, defines his day. jev on divergence risk thru 2027–28: ~87% none/trivial, ~10% moderate; even the tail case is a `set_trade_hours` calendar-authority op, not a code change — the exact scenario calendar-as-data was built for (see [[switchboard-shutdown-oracle-migration]], [[state-encoding-restored-0-open]]).

Watch-item only: consolidated sessions may blur "trading day"/"market close" in contracts/policies — a lawyer problem, not an oracle problem. Optional someday copy tweak (not correctness): market-status tile acknowledging overnight sessions. Nothing owed now.
