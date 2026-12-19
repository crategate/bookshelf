---
book: ratatui
title: Ratatui skill import provenance
type: provenance
audience: private
inject: never
---

# Ratatui skill import provenance

- Imported: 2026-12-13.
- Source draft: <https://github.com/ZhangHanDong/ratatui-skills>.
- Source commit: `b413430707a30cf1241c0598b3e4578526a5d009`.
- Upstream declared API baseline: Ratatui 0.30.0. Local baseline verified against the Ratatui 0.30.2, ratatui-core 0.1.2, and ratatui-widgets 0.3.2 crate sources used by Sweaty Shop.
- Upstream license: no license detected on GitHub at import time. These are locally curated working notes, not a claim of upstream licensing or endorsement.
- Official verification: <https://docs.rs/ratatui/0.30.2/ratatui/index.html>, especially `init`, `layout`, `widgets`, `style`, and `text`.

## Local changes

Split the upstream root into a router plus independent basics, layout, widgets, and styling books. Moved references beside each book. Removed mandatory reference reads, sync-command fallback instructions, Claude-specific wording, generic Rust dependency/version prescriptions, duplicated root examples, and unrelated verbose examples.

Split the oversized built-in-widget material into text/selection and visualization/overlay references. Condensed custom widget material. Corrected nonexistent `LightBlack`, `LightWhite`, and `LightGray` enum variants, unsupported constraint chaining, the stale `WidgetRef` guidance, and color serde notes. Added boundaries for Unicode width, terminal restoration, input ownership, responsive verification, and state/effect separation; general design policy remains in `tui-design`.
