---
name: how-to-propose
description: The four lines a ratchet proposal carries, and its four states. Use when you have a judgment to turn into a rule, a script, or a template.
verified: 2026-12-12
---

# How to Propose

A proposal is one piece in this chapter. Any agent may file one. The boss prices it before anything is built.

## The four lines

1. **The judgment.** One sentence, the call a model is making today.
2. **The count.** How often it comes up, and where you counted. No count, no proposal.
3. **The replacement.** A rule, a parser, a script, or a template. Name the file it would live in.
4. **The risk.** One line. What could go wrong once the model is out of the loop.

## The states, in front matter

`status: proposed`, then `accepted`, then `done`. `retired` when a better proposal replaces it, with `superseded_by:` naming that one.

| State | Who moves it |
| --- | --- |
| proposed | Any agent files it |
| accepted | The boss, after he sees the price |
| done | Whoever built it, in the same change that makes the call stop |
| retired | Whoever filed the better one |

## The order to build them

Ji-woo ranks by count times the cost of a call. The top of her list goes on the next card Chuma writes.

## Where the counts come from

- `journal.py --routing`, for anything about which model took which kind.
- `journal.py --notes`, for friction a contractor reported.
- `journal.py --questions`, for a card that keeps getting asked about.
- The ledger and the shift log, for a judgment that repeats.

## What is not a proposal

A feature. "The Shop should also do X" goes to the boss as a brief. A proposal takes a model call out of the Shop or makes one cheaper, and it says which.
