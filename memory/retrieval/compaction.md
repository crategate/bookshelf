---
name: compaction
description: How long direct threads shrink while independent units stay isolated. Use when changing history retention or debugging missing context.
metadata:
  type: reference
  verified: 2026-12-12
---

# Compaction

Direct history compacts when its estimated size exceeds 6,000 tokens. The replacement contains:

- Stable rules, which remain in the system prompt.
- A freshly rebuilt resume digest capped at 1,200 estimated tokens.
- About 3,000 tokens of recent complete turns.
- Every tool result paired with its originating assistant call.

Retention moves backward to a user-message boundary. Earlier reasoning is not replayed. A fresh digest is built from raw events rather than recursively summarizing an older capsule.

Composer drafts, queued boss input, and live-only streaming state stay outside compaction. Async memory work cannot change input mode, move focus, or open a view.

Independent units do not inherit direct-thread history or its resume capsule. Their prompt contains the unit card, named shelf pieces, named skills, declared reference files, and selected dependency result manifests within `context.max_tokens`, which defaults to 2,000. Review stages compile fresh contexts with the same named material plus the diff.

Question resolutions join later direct history as short resolution messages. The earlier run kept its default. A busy unit never receives an injected answer mid-run.
