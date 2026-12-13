---
name: proposal-covers-is-dead-data
description: Every profile declares covers and nothing reads it. Use when a plan needs a gate and the member who runs it is gone.
status: proposed
filed: 2026-12-12
by: zcode session, at the boss's brief
---

# Covers Is Dead Data

## The judgment it replaces

None. A field is declared and nothing reads it.

## The count

Ten of ten profiles declare `covers`. The field is read in no file in the repo, as of 2026-12-12.

## What it would do

Today any member of staff can be named as a lead. A plan that marks a unit `polish` fails validation if Peter is not on the payroll, and one marked `sensitive` fails without Vex. Nothing steps in.

`covers` could let that gate fall to someone who covers the role. Peter covers `developer`, Vex covers `qa`, Zelda covers `design-lead`, and Grace covers `qa`.

## The replacement

One of two, and the boss picks.

- **Read it.** In `validate`, a `polish` unit passes when Peter is on the payroll or someone who covers `qa` is, and the swarm names that someone as the reviewer.
- **Delete it.** Ten lines out of ten files, and the docs stop implying a pivot that cannot happen.

## The risk

A gate falls to someone weaker at it and nobody is told. If it is read, the plan should name the substitute on its own line.

## The price

An hour either way.
