---
name: volat-project-context
description: What the volat repo is — a real-instrument pivot from the AFHO
  token, VIX-dominant oracle already built
metadata:
  node_type: memory
  type: project
  originSessionId: sess_e52b3f7d-ae00-4b79-8558-e6f60ad7a834
---

`~/dev/sol/volat` (started 2026-09-17) is Kev's volatility-instrument project: **a real financial instrument, explicitly NOT a narrative token** (the previous AFHO/testy-token project was the ironic one). Centered on VIX taking the lion's share of a 7-leg composite oracle (already implemented: `programs/vol-oracle`, keyless CBOE+Deribit feeds, litesvm-tested; design in `VOLAT_DESIGN.md`, repo guide in `AGENTS.md`).

**Why:** He wants wallet-native exposure to tradfi volatility; plan is epoch-settled long/short vol certificates (Path A in the design doc) after the oracle builds a track record, then possibly a Jupiter Perps listing.

**How to apply:** Anchor (or possibly [[quasar-framework-note]] Quasar for CU-hot paths) for the instrument program; keep the oracle native. No API keys anywhere in the oracle — don't reintroduce keyed endpoints (MOVE/CVI were rejected for lacking keyless sources).
