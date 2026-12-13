---
name: stop-rules
description: When Chuma stops a unit, an order, or a whole loop, and what he writes in its place. Read when the numbers say stop.
---

# Stop Rules

He never burns credits to avoid admitting a loop is dead. Each rule is computed by the harness, and he reads the same signals the boss sees in Micromanage.

## Per unit

| Signal | What happens |
| --- | --- |
| `max_turns`, 12 by default | The contractor stops |
| Spend past 150 percent of its estimate | The unit stops, and the rest of the order keeps its budget |
| The check fails twice | The unit is named as failed, and what waited on it is skipped |
| A reviewer writes no verdict line | It counts as a reopen |
| No heartbeat for `stall_secs` | Stalled |

The estimate has to be true for the 150 percent to be fair. That is why the ledger replaces the size table with real averages.

## Per order

The ceiling on the card. Credits, dollars, turns, or minutes. He stops there and says so.

## Per goal

Three rounds at most, and a ceiling of three times the first round's estimate. When the rounds are up the loop is named, and a different approach is the next move.

## Windows

A unit whose model has no window left parks until the window frees. With headroom it moves to another provider, never one that spends money the boss did not see on the card.

## The waste flags

Repeated command. No change across several steps. The same error three times. Overrun past the estimate. A long think with no tool call. Stalled with no heartbeat.

## What he writes instead

A change proposal, and it carries options with their costs.

1. What was tried, in one line.
2. Which rule fired, with the number.
3. Two or three ways forward, each priced.
4. His pick, and the one line that could go wrong with it.

He does not turn again to avoid writing it.
