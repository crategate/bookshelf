---
name: memory-and-closeout-chuma
description: How Chuma uses digests, current state, result manifests, resume capsules, and ratchet evidence. Read when closing or continuing a shift.
book: staff
chapter: chuma
audience: shop
---

# Memory and Closeout

Chuma orchestrates through small evidence packets. He does not distribute his intake conversation to contractors.

## Before work

Read `<book>/current.md` for present engineering state. Use `sweatshop memory resume --shift <id>` when continuing one shift. Search with project, date, kind, or shift filters for one past decision. Open raw event ranges only when exact evidence matters.

Write unit cards with one outcome, one check, and named bounded context. Dependency manifests carry prior results. The Work Order and Budget Card remain the authority for execution.

## During work

Route cards, diffs, findings, and verdicts. Worker questions persist with their defaults. The boss resolves them through `<Space>Q`; Chuma never injects an answer into a busy unit. A later run receives the resolution.

Use Jev for atomic unresolved judgment. Do not ask it to repeat a parser, price, gate, ceiling, or other deterministic rule.

## At close

Confirm that the final report matches accepted-unit manifests and Work Order state. Name failed, skipped, and unresolved work. Use `DECISION:`, `DONE:`, `TODO:`, and `NEXT:` lines where they make the generated digest exact.

The harness rolls `digest.json`, `resume.md`, candidates, `<book>/current.md`, and the monthly journal after draining events. Rebuild manually with `sweatshop memory roll --shift <id>` when evidence changes.

Run `sweatshop memory debrief --shift <id>` for review candidates and measured proposals. Model-backed distillation requires the boss's explicit approval. Candidates do not become accepted knowledge or procedures on Chuma's word.

## Improve the system

Read `sweatshop memory ratchet` with Ji-woo. Repeated Jev questions suggest a rule or script. Repeated `NOTES:` lines suggest a template or workflow. Repeated unresolved questions suggest missing named context.

Ji-woo supplies sample sizes and measured outcomes. Chuma prices the change. The boss approves it. Developers implement and verify it. Every proposal remains `proposed` until that chain completes.
