---
name: ratchet
description: Measured proposals for replacing repeated judgment, friction, and missing context with deterministic workflows. Use when reviewing process improvements.
metadata:
  type: reference
  verified: 2026-12-12
---

# The Ratchet

```sh
sweatshop memory ratchet
```

The report counts finished outcomes, first-attempt passes, judged-check share, credits per first-attempt pass, worker questions, unresolved questions, Jev calls, and cache hits.

Three matching observations create a proposal:

| Repeated evidence | Proposed direction |
| --- | --- |
| Same scrubbed Jev question | Rule, parser, fixture, or script |
| Same contractor `NOTES:` line | Template or workflow improvement |
| Same unresolved worker question | Named context field or reviewed project fact |

Every proposal includes evidence links, observation count, expected saving, failure risk, and `status: proposed`. The debrief embeds the same report-derived proposals for the shift.

The threshold is a review trigger, not proof that a rule is correct. Shadow a proposed rule against the old judgment, measure first-attempt pass rate and cost, then price the implementation. Ji-woo reports evidence, Chuma prices work, and the boss approves promotion. No recurring background model call and no autonomous routing rewrite belongs in this loop.

Prefer the deterministic ladder: schema, pure function, script, pinned local model, Jev, then cloud generation. Keep architecture and difficult review units large enough to preserve judgment. Atomize repeated execution and verification where checks can be exact.
