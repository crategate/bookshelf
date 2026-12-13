---
book: sweaty-shop
chapter: build
audience: shop
generated_by: _tools/publish_shop.py
---

# build

How the Shop is built, for anyone changing it. Read the piece that matches the task and nothing else.

One source, the Shop repo at `.agents/build/`. When the repo and this copy disagree, the repo wins.

## Pieces

- [architecture](architecture.md): Crates, core modules, event flow, threading, and threads. Use when adding a module, a tool, an event, or an agent kind.
- [data-and-build-state](data-and-build-state.md): What lives on disk, and what is built and what is not. Use when adding a path or a ledger, or before assuming a feature exists.
- [memory](memory.md): Native memory modules, generated schemas, extraction rules, closeout flow, and verification. Use when changing memory files, compaction, journaling, zcode import, or ratchet reports.
