---
name: schema-and-files
description: Every native memory file, its owner, and its provenance. Use when reading or changing the memory schema.
metadata:
  type: reference
  verified: 2026-12-12
---

# Schema and Files

Raw events are canonical. Everything in the generated rows can be rebuilt without a model.

| File | Owner | What it proves or carries |
| --- | --- | --- |
| `shifts/<id>/events.jsonl` | Shift recorder | Ordered user, assistant, tool, file, question, Jev, and Work Order events |
| `shifts/<id>/tools/<call>.txt` | Tool recorder | Full tool output when prompt history holds only a cap |
| `usage.jsonl` | Harness | Model usage and charge per call |
| `ledger.jsonl` | Harness | Model, effort, unit kind, attempt, check kind, pass state, and charge per run |
| `shifts/<id>/digest.json` | `memory roll` | Versioned shift summary with source event ranges |
| `shifts/<id>/resume.md` | `memory roll` | Continuation brief capped at 1,200 estimated tokens |
| `shifts/<id>/memory-candidates.json` | `memory roll` | Unaccepted decision and correction candidates |
| `shifts/<id>/debrief.json` | `memory debrief` | Candidates and measured ratchet proposals, with an optional model draft |
| `shifts/<id>/units/<unit>.json` | Swarm acceptance | Outcome, checks, changed files, artifacts, and handoff for one accepted unit |
| `<book>/current.md` | `memory roll` | Latest project focus, verified checks, active failures, questions, and next actions |
| `<book>/journal/` | `memory roll` | Monthly engineering logs and their generated map |
| Mapped shelf pieces | Reviewed agent edit | Accepted facts and decisions with trigger lines and dates |
| Rules, scripts, skills, templates | Approved promotion | Procedures that replace repeated interpretation |

Digest evidence carries first and last raw event line numbers. A candidate also carries source shift, creation date, verification state, and an optional supersession target. These links make a small statement auditable without loading its whole session.

`current.md` replaces older status. Journals append one generated entry per shift during rebuild. Accepted pieces change only through review. These three update rules prevent current status, history, and knowledge from becoming one stale pile.
