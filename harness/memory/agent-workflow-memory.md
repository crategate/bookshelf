---
name: agent-workflow-memory
description: Agent Workflow Memory. Reusable routines induced from an agent's own past runs, with no fine tuning. Use when deciding what a contractor gets for a repeated kind of unit.
metadata:
  type: reference
  verified: 2026-12-12
  source: https://arxiv.org/abs/2409.07429
---

# Agent Workflow Memory

Wang and others, 2024, published at ICML 2025. No parameter is fine tuned.

## What it does

- Induces workflows. Routines that recur are read out of an agent's past task trajectories.
- Keeps them in a memory module and supplies the relevant ones to later tasks.
- Runs offline, from examples gathered beforehand, or online, from the queries as they arrive.

## What it reports

On Mind2Web and WebArena, the relative success rate of GPT-4 rose by 24.6% and 51.1%, with fewer interaction steps on average. The online variant did best on websites the agent had not seen.

## What this shelf takes from it

Every unit the Shop runs is a trajectory, and the ledger already keeps its kind. A kind that recurs is a workflow waiting to be induced. The procedural form here is a unit template, a card with its outcome and its check already written. [shelf: sweaty-shop/ratchet/proposal-unit-templates]

## The caution

The gains are on web navigation benchmarks. They are a reason to try templates and not a promise of a number.
