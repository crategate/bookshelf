---
name: bount-test-watch-demo-mechanics
description: How to demo/cycle market states with bount-test-watch — it idles
  silently by design (looks hung, isn't); run on the PC, drive with set-oracle
  ≥15s apart, and STOP the VPS afho-keeper first or it cranks states back to
  calendar truth every ≤5 min
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_655101e5-6946-4052-a5bf-d409895dfb62
---

2026-10-24 session (kev thought the command "hung"; it was working correctly):

- `anchor run bount-test-watch` (mev-keeper.ts --test-state watch) is a LONG-RUNNING WATCHER: after ~15-20s of ts-node boot it prints "TEST WATCH MODE" + "first observation (state X, day Y)" then goes SILENT on purpose, polling every 15s (default; `--test-interval-ms` overrides). It never writes market status — waiting for you to drive states.
- Drive from a second PC terminal: `anchor run set-oracle -- <state> [day]` (0 open / 1 extended / 2 closed / 3 halted). Pace changes ≥15s apart — faster and a 2→1→0 cycle collapses to one observed 0→0 (only the day-index-roll catch survives). Every 1/2→0 transition rolls trading_day_index +1, so demo cycles inflate it (`set-oracle -- 2 26` pins it back if you care).
- Plain `anchor run bount-test` AUTO-cycles TEST_STATE_SEQUENCE (default 0,1,2,1,0) when manual control isn't needed.
- Each detected transition fires the real handlers (morning/day flows on →0, end-of-day stats + offer sheet on closes) and collects the test bounty on purpose — drains the vault so the bounty_top_up refill loop runs for real.
- RUN IT ON THE PC, not the VPS (VPS is the production afho-keeper's turf).
- CRITICAL: the VPS production keeper FIGHTS manual state nudges — its ≤5-min pass sees calendar-derived ≠ stored and cranks the state back to calendar truth, firing its own transition handlers and paying itself the bounty. For a clean demo: `systemctl stop afho-keeper` on the VPS first, `systemctl start afho-keeper` after (safe when no bells are due soon; the announcer can stay up — its posts are bell-time driven, not state-driven).
- RPC: mev-keeper prefers .env RPC_URL (funded Helius devnet) over anchor run's public api.devnet.solana.com export — no 429 problem on the PC.

Related: [[trade-days-live-and-set-keeper]] (trade-days harness pairs with this mode), [[halt-drill-247-lockout-2026-10-24]] (the same set-oracle nudge drives calendar pending activation; also where the "state flip lands up to ~5 min later via the keeper" expectation came from).
