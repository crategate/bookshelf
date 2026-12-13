---
name: the-ledgers-jiwoo
description: What the Shop records on every call and every run, and how to read it. Read when a model went to the wrong unit or a price looks wrong.
book: staff
chapter: jiwoo
audience: shop
---

# The Ledgers

Two files, one line each. Nothing in either is an opinion.

## `usage.jsonl`

`~/.local/share/sweatshop/usage.jsonl`. One line per model call. The rolling credit windows are computed from it.

| Field | Says |
| --- | --- |
| `ts`, `shift`, `agent` | When, in which shift, who |
| `provider`, `model`, `effort` | What ran |
| `usage` | Input, cached, output. `estimated` is true when the provider sent none |
| `charge` | Credits against a quota, or dollars against a balance. Never converted into each other |

## `ledger.jsonl`

`~/.local/share/sweatshop/ledger.jsonl`. One line per finished run, so a unit with a lead gate has two. The router reads it.

| Field | Says |
| --- | --- |
| `unit` | The unit id and its stage, such as `stats-functions#work` |
| `kind` | The router's kind for that line |
| `model`, `effort` | What ran |
| `usage`, `charge` | What it cost |
| `persona` | The persona weight the unit ran at |
| `check_kind` | `command` or `judged`, so opinion-only work stays measurable |
| `attempt` | Which attempt produced this result |
| `passed` | The check cleared on the work stage, or the verdict was accept on a gate |

Jev evidence lives in shift `events.jsonl`, not these two global ledgers. It records scrubbed questions, outcomes, confidence, hashes, cache state, unit kind, and optional charge. `sweatshop memory ratchet` joins all three evidence sources without reading raw Jev state.

## Reading them

`python3 -I ~/dev/bookshelf/_tools/journal.py --routing` groups the second ledger by kind and model and prints `n`, the pass rate, and the credits a run. Under `min_samples` runs in a group, eight in `router.toml` today, she reads it as a prior and not as a result.

## What the ledger has already settled

Measured on three live orders on 2026-12-12, off peak.

| Model and role | Turns a run | Credits a run |
| --- | --- | --- |
| GLM-5.3-Flash, high, contractor | 5.5 | 1.70 |
| GLM-5.4, high, reviewer | 6.1 | 13.05 |

A flagship review cost more than the work it reviewed. So the lead gate became a first pass review and Flash took it. That is the ledgers changing the router, and it is the only way the router changes.

## What she cannot see

Why a run failed. The ledger says `passed: false` and nothing else. The reason is in the shift log, and the journal points at the shift.
