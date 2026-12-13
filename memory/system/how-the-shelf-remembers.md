---
name: how-the-shelf-remembers
description: The five kinds of memory, where each one lives, and the one direction they move in. Use when deciding where something belongs.
metadata:
  type: reference
  verified: 2026-12-12
---

# How the Shelf Remembers

Memory here is not one store. It is five, and each answers a different question.

| Kind | Answers | Lives in | Written by | Loads |
| --- | --- | --- | --- | --- |
| Working | What is in front of me | The shift, or the session | The harness | Always, until it is compacted |
| Raw | What exactly happened | `~/.local/share/sweatshop/`, append only | The harness | Never whole. Indexed by the digest and journal |
| Journal | What happened, when, and what it cost | `<book>/journal/`, one box a month | `sweatshop memory roll` | Searched and read. Never injected |
| Pieces | What is true, what was decided, what bites | `<book>/<chapter>/` | Reviewed agent edit after debrief | Top three on a match |
| Procedures | How it is done here | Profile rules, scripts, skills, templates | Measured, priced, and approved promotion | By rule, or by trigger |

Generated digests, current project state, resume capsules, and unit result manifests sit between raw evidence and these durable classes. They rebuild by rule and never become accepted knowledge on their own. See [schema and files](../data/schema-and-files.md).

## One direction

A thing only moves up. Raw becomes a digest, journal entry, current state, and resume capsule by rule. A candidate becomes a piece only after review shows it will change a future action. Repeated evidence can propose a procedure after three matching observations, but promotion still needs measurement, pricing, and boss approval.

Each step up makes it smaller, truer, and cheaper to load. Generated artifacts rebuild rather than accumulate. A procedure that turns out wrong is retired, with a pointer to what replaced it.

## Why the split

- The raw log is exact and unreadable. One shift is half a megabyte, and none of it belongs in a prompt.
- A journal is readable and dull. It says what was asked and what it cost, and it is wrong for every task except one that needs history.
- A piece is one idea with a trigger on it. It is the only kind small enough to load on a guess.
- A procedure is memory that stopped being text. A rule runs without a model, and that is the whole point.

## What the others do

Claude Code keeps an index and one file a fact. Anthropic's memory tool keeps a progress log, a feature checklist, and a startup script. Codex extracts and consolidates in the background, and waits until a chat has gone idle. Each of those is one row of the table above. [shelf: harness/memory/claude-code-auto-memory] [shelf: harness/memory/anthropic-memory-tool] [shelf: harness/memory/codex-memories]

## The rule that holds it together

A fact carries the date it was true. An undated fact is a rumor. Check anything dated before you rely on it.
