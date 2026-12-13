---
name: done-small-asks-stay-small
description: The clarity gate is a function. No model judges twice whether a brief is small. Use when a model is asked a question a rule already answers.
status: done
done_on: 2026-12-12
---

# Small Asks Stay Small, by Rule

## The judgment it replaces

Whether a brief is small enough to skip the plan.

## The count

Every brief. The question came up on each one, and a model was answering what a flag already said.

## What changed

Chuma's intake ends in a small flag or in an intake with questions. `gate(intake, round)` reads it. Trivial goes back to the draft, clear goes to the plan, and loose opens the questions. Four rounds at most.

## The risk

A brief marked small that was not small. The boss sees it come back to the draft and sends it or rewrites it. [shelf: sweaty-shop/manual/work-modes]
