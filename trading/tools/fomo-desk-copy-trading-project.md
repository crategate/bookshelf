---
name: fomo-desk-copy-trading-project
description: Kev's fomo-desk project, shadow-mode fork of the viral
  copyfomo/Grok copy-trading guide living in the zcode workspace
metadata:
  node_type: memory
  type: project
  originSessionId: sess_470ac3db-1f9c-4ea8-8992-45e49c29e213
---

Built 2026-10-31 at /home/kev/.zcode/workspace/default/fomo-desk. Fork of the @0xNevsky viral X guide (copyfomo Telegram bot + Grok judge funnel for copy-trading fomo.family memecoin traders). Design decisions. Shadow mode default, no code path wires a verdict to a fill. Judge is provider-agnostic (config PROVIDER, one OpenAI-shaped call, works with xAI / Moonshot Kimi / DeepSeek / local Ollama), pennies a month at this volume, subscriptions not needed for the hot path. Edges added over the crowd. outcomes.py reprices every verdict at 5m/1h/6h/24h for measured expectancy per leader, kill reason and confidence bucket, whales.py flags cross-token top-10 holder recurrence. Jupiter endpoint is lite-api.jup.ag/swap/v1/quote (old quote-api domain is dead), priceImpactPct arrives as a fraction.

Desk v2 built same day at /home/kev/.zcode/workspace/default/desk, the unified multi-system UX. One append-only sqlite signal store with dedupe keys, adapters read fomo-desk/checks.csv and freqtrade trades.sqlite (files are the contract), kronos_lane.py logs one daily forecast per pair per backend. Momentum is the control-group baseline, kronos (vendored kronos_model/ from the shiyu-coder repo, Kronos-small + Tokenizer-base, the official combo since the mini-2k HF repo is empty, torch 2.15 CPU installed) is the candidate. Marks are the desk's own ruler (Kraken hourly candles 720h backfill, Coinbase spot, Dexscreener for mints), report.py scores every signal at 1h/6h/24h and renders a self-contained dashboard.html. Cron line for desk.sh every 30 min documented in README. Stance given [[kev-livelihood-no-wages]]. Post-viral copying of the named leaders is crowded and likely negative EV, cap live bankroll at shrug money, shadow two weeks minimum. Offered but not created. A scheduled zcode automation running desk.sh, he should cron it locally instead. Leader discovery can go off-platform via kolscan.io and solanatracker.io PnL boards where wallets have no copier queue.
