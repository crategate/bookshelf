---
name: kimi-models
description: Kimi Code model IDs with context, thinking rules, effort levels,
  quota weights, and what each is for
metadata:
  type: reference
  verified: 2026-12-11
  source: https://www.kimi.com/code/docs/en/kimi-code/models.html
---

# Kimi Code models

Both the OpenAI and Anthropic compatible endpoints accept these IDs. Max output tokens are not published on the page.

| Model ID | Context | Thinking | Quota | Notes |
| --- | --- | --- | --- | --- |
| `k3.1-pro` | up to 1M on Pro and above | required, cannot be disabled | 1x | 3T-class. Effort `low`, `high`, `max`, default `high`. Thinking off returns HTTP 400 |
| `k3.1-pro-highspeed` | up to 1M | same as k3.1-pro | 2x | about 2 to 3x output speed. Only model output is faster, not tool calls |
| `k3` | up to 1M | `low`, `high`, `max` | about 2x `k3-256k` | retiring 2026-12-18. 2.8T parameters. Best for large codebase analysis, multi-file refactoring, long documents |
| `k3-256k` | 262,144 | `low`, `high`, `max` | half of `k3` | retiring 2026-12-18. Everyday tasks and small edits |
| `kimi-for-coding` | up to 1M | `low`, `high`, `max`, default `max` | 1x | K2.8 Preview. "Performance close to K3 with more efficient thinking". Code completion and routine dev. Also the fallback for mistyped IDs |
| `kimi-for-coding-highspeed` | 262,144 | always on, no effort control | 3x | K2.7 Code HighSpeed. About 6x speed |

## Routing notes

- `kimi-for-coding` is the routine dev model.
- `k3.1-pro` is for the hardest problems and for work that needs the 1M window.
- Highspeed variants cost 2x or 3x quota for speed, so they only pay off when waiting is the expensive part.
- `k3` and `k3-256k` retire on 2026-12-18, so do not build on them.
