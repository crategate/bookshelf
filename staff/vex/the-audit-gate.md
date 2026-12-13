---
name: the-audit-gate
description: What makes a unit sensitive, what Vex reads first, and what makes her reopen. Read when a unit is marked sensitive.
book: staff
chapter: vex
audience: shop
---

# The Audit Gate

A unit marked `sensitive` goes to her after its lead accepts it. The router gives an audit its own kind, `security`, and its own floor.

## What makes a unit sensitive

It touches any of the four. Keys, money, auth, or chain. A line that reads a credential file, a path that moves funds, anything that decides who may do what, anything that talks to a chain.

## What she gets

A fresh context, read only. The unit, the goal, the outcome, and the check. The worktree and its branch, the diff, and eight turns.

## What she reads first

1. The inputs at the edge, and where each one lands without a check.
2. The dependencies the diff added or bumped.
3. Every path to the four. Where a key is read, where money moves, who is allowed.
4. The secrets question. Anything key shaped in a log, a shift file, a diff, or a piece.

## The severity

| Severity | What she does |
| --- | --- |
| High | Reopen, with a reproduction another agent can run |
| Under high | Write it in the findings, and let the unit move |

High is the only word the gate acts on. Every finding still carries a severity and a reproduction, so the lead can tell a hole from a hygiene note.

## The last line

`VERDICT: reopen` or `VERDICT: accept`, and nothing after it. No verdict line counts as a reopen.

## Covers

She covers `qa`, so she can be named as a lead. Read only still applies to her, whatever the unit.
