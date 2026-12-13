---
name: screener-project-vision
description: Kev's screener project direction, four-report heartbeat spec, and
  repo layout as of 2026-12-01
metadata:
  node_type: memory
  type: project
  originSessionId: sess_3fe580e1-8ed1-4498-b575-970415bdf3cd
---

Kev's project at /home/kev/dev/screener is his personal stock + crypto screening and trading toolsuite. Explicitly NOT a product, no packaging ambitions (he corrected this framing on 2026-12-01).

**Why:** His thesis is that people will assemble their own trading tool suites with AI help instead of using monolithic platforms, because everyone has different styles, goals, and abilities.

**How to apply:** The chosen direction (2026-12-01) is a four-report daily heartbeat, all times ET, weekdays only: premarket brief 09:10 (overnight moves + previous close thunder-dome recap), opening pulse 09:40 (first ten minutes), lunch check 12:00, pre-close 15:40 (before the final 15 minutes). Scope is US stocks/ETFs + blue-chip crypto only. No Telegram or push delivery, web app only. Options and journaling come later. Delivery surface is a React 19 + Vite + Zustand + react-router v8 app with a Node TypeScript server on :8787 handling ingestion, scheduling, and reports. Data spine is DuckDB over date-partitioned Parquet in data/ (gitignored), plus report JSON. Keyless sources: Yahoo v8 charts (stocks, unofficial but fine for personal use) and Coinbase public API (crypto). Treat feature ideas as options to propose, treat Kev's stated scope as fixed. See [[no-research-subagents]] for how to do research here.
