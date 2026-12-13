---
name: plotter-stack-direction
description: Delivery and chart library decision for plotter (web-first TypeScript
  on TradingView Lightweight Charts v5, decided by Kev 2026-12-01) and why the
  alternatives were passed over
metadata:
  node_type: memory
  type: project
  originSessionId: sess_e42813e4-f76b-4e2a-b805-ffe5289823ed
---

Decided by Kev on 2026-12-01: plotter is a web-first TypeScript app built on TradingView Lightweight Charts v5 (pnpm, Vite, React, Zustand), with an optional Tauri wrapper later if a native build is wanted. He decided after seeing GitHub star counts plus my comparison and said the stars were all he needed. My reading, not his words: he traded KLineChart's ready-made drawing overlays for full control of the drawing layer, because hotkey and drawing ergonomics are the point of the app.

Passed over, with the reasons given at the time: KLineChart (Apache 2.0, built-in drawing overlays, fastest to a first version, less control over drawing UX), TradingView Advanced Charts (closed source, companies only, not for personal use), forking OpenChart (MIT, Electron, AI-agent focused, heavy), DXCharts Lite (no drawings, small community), egui-charts (Rust, pre-1.0 alpha), Flowsurface (Rust/iced, GPL-3.0, orderflow, desktop only). A Rust desktop app lost because a URL is far easier for a group to adopt than unsigned installers, and Canvas performance is enough for candles plus interactive drawings. Desktop only wins on reserved browser hotkeys, CORS, and local storage.

**Why:** The group already has TradingView muscle memory, and Kev wants a better drawing and hotkey experience, not TradingView parity.

**How to apply:** Do not re-litigate web vs desktop or the library choice unless Kev raises it. Drawing tools are built in-house as chart primitives. Market data licensing is still an open question, since redistributing a paid feed to friends is usually restricted. Related: [[plotter-project-goals]], [[token-efficient-agent-context]].
