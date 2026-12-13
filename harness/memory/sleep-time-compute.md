---
name: sleep-time-compute
description: Letta on agents that reorganize their memory while idle. Use when deciding whether a background pass should write memory.
metadata:
  type: reference
  verified: 2026-12-12
  source: https://arxiv.org/abs/2504.13171 and https://www.letta.com/blog/sleep-time-compute
---

# Sleep-Time Compute

Published 2025-04-21. The idea is to let a model think during downtime, before any query arrives. An agent uses its idle time to process context and rewrite its memory state, turning raw context into learned context.

## What the paper reports

| Claim | Number | On |
| --- | --- | --- |
| Less test time compute for the same accuracy | About 5x | Stateful GSM-Symbolic and Stateful AIME |
| Accuracy gained by scaling the idle pass | 13% | Stateful GSM-Symbolic |
| Accuracy gained by scaling the idle pass | 18% | Stateful AIME |
| Lower average cost a query, amortized | 2.5x | Multi-Query GSM-Symbolic |

How much it helps tracks how predictable the queries are. The more a later question can be anticipated, the more the idle work pays.

## How Letta ships it

Released in Letta 0.7.0. An agent with it on is two agents underneath. A primary one with no memory editing tools, and a sleep-time one that manages memory for both.

## What this shelf takes from it

The debrief is a sleep pass by hand, run when the work is done and nobody is waiting. The amortization is the part that matters. A pass that serves one question loses, and one that serves every later session wins. The Shop's version is a script for the half that needs no model. [shelf: memory/system/the-debrief]

## The open idea

A nightly pass that reads the day's journal and drafts the debrief pieces, for the boss to approve in the morning. It has not been built, and it is on the ratchet list. [shelf: sweaty-shop/ratchet/proposal-nightly-debrief]
