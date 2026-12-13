---
name: closeout
description: How a shift becomes a digest, journal entry, current state, resume capsule, and unit handoffs. Use at shift close or before rebuilding memory.
metadata:
  type: howto
  verified: 2026-12-12
---

# Closeout

Headless completion, TUI quit, and TUI shift switch drain the event recorder before rolling memory. No model call runs on this path.

```sh
sweatshop memory roll --shift <id>
```

The roll writes or refreshes:

1. `digest.json`, with evidence ranges and verification results.
2. `resume.md`, capped for continuation.
3. `memory-candidates.json`, separated from accepted shelf knowledge.
4. `<book>/current.md`, replacing stale project status.
5. `<book>/journal/<month>.md` and the journal map.

Use `--book <book>` to override project mapping. Repeating a roll with unchanged inputs produces identical content. Run `memory verify` after repairing old records or changing extraction.

## Unit handoffs

An accepted unit writes `units/<unit>.json` before merge handling continues. Its manifest contains the outcome, harness checks, changed files, declared artifacts, and a short handoff. A dependent unit reads only the manifests named in its `context.dependencies`.

A reviewer receives the same named context as the worker plus the diff and review outcome. No worker or reviewer receives another agent's conversation history.

## Closeout report

Chuma's report names what changed, the checks that passed, unresolved questions, remaining work, and spend against the estimate. `DECISION:`, `DONE:`, `TODO:`, and `NEXT:` lines make those facts deterministic inputs to the digest. Contractors add one `NOTES:` line only when friction should improve a later card or procedure.
