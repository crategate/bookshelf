---
name: proposal-nightly-debrief
description: A pass that reads the day's journal and drafts the debrief pieces while the boss sleeps. Use when the debrief keeps not happening.
status: proposed
filed: 2026-12-12
by: zcode session, at the boss's brief
---

# A Nightly Debrief

## The judgment it replaces

The first draft of "what did this day teach", which is the half of the debrief an agent is most likely to skip.

## The count

Zero debriefs filed by hand on the day the duty was written. That is one day and not a trend.

## The replacement

A scheduled run. `journal.py` rolls the day, one cheap model reads the day's entries and the `NOTES:` lines, and it drafts pieces into a staging folder under the book. Nothing lands on the shelf until the boss approves it in the morning.

## The research

Letta's sleep-time compute makes the case and names the condition. An idle pass pays in proportion to how predictable the later questions are. [shelf: harness/memory/sleep-time-compute] Codex waits until a chat has gone idle before it summarizes, and skips the pass near the quota floor. [shelf: harness/memory/codex-memories]

## The risk

Drafted pieces nobody reads are noise on the shelf. The approval step is the whole design, and a draft is never published on its own.

## The price

A day, and a few credits a night.
