---
name: market-status-stale-badge-broken
description: Market-status tile "Stale" badge is semantically broken (compares
  wall clock to a bell timestamp) — removal recommended, edit pending kev's go
metadata:
  node_type: memory
  type: project
  originSessionId: sess_d7459ac4-f693-4677-92c6-508f8c9aab80
---

2026-09-28: kev flagged the "Stale" badge on the market-state tile (app/src/components/MarketStatus.tsx + app/src/hooks/useMarketStatus.ts) — it shows ~constantly on the deployed site; he wants it gone ("disconcerting for no value add"; the state itself updates reliably).

Root cause: badge fires when wall clock − `marketStatus.timestamp` > 5 min, but on-chain `last_updated_timestamp` is the **calendar bell when the current state began** (crank-oracle handlers.rs sets it ONLY on state transitions; heartbeat cranks return early and never touch it — they write only bounty_config). So the badge is on from 5 min after every bell until the next state flip regardless of keeper health. `dex_buyback` depends on the bell semantics (reads it as market-open time for first-hour slice weighting) — do NOT "fix" by stamping heartbeat cranks into the market-status account. A true keeper-liveness signal exists in `bounty_config.last_crank_slot` if ever needed.

**Why:** the UI check can never pass against this field — wrong-semantics comparison, not a tunable threshold.

**How to apply:** when kev gives the go — remove the badge + `.stale` pill CSS (`stale` is consumed only in MarketStatus.tsx), reword the misleading "Oracle updated HH:MM:SS" meta line to state-since-bell wording; leave StaleDataBanner and the nav-ticker stale check alone (separate, correctly built). Related: [[state-encoding-restored-0-open]], [[afho-state-image-pipeline]].
