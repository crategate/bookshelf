---
name: proposal-shelf-cite-check
description: A command that fails when a shelf citation in the repo points at nothing. Use when a doc or a source comment cites a piece.
status: proposed
filed: 2026-12-12
by: zcode session, at the boss's brief
---

# A Check for Shelf Citations

## The judgment it replaces

Whether a citation is still any good, which today nobody checks.

## The count

As of 2026-12-12 the repo cites the shelf in two shapes. `[shelf: book/chapter/piece]` in docs and source comments, and relative links in maps. A piece that is renamed or split leaves both pointing at nothing. The agent that follows one gets an error, or worse, a different piece.

The same day a split turned eleven docs into twenty. Every citation was rewritten by one script, and nothing proves that one was not missed.

## The replacement

A script in `_tools/`, or a `shelf check` subcommand.

1. Walk the repo and the shelf for `[shelf: ...]` and for markdown links in maps.
2. Resolve each against the shelf root, with `..` refused.
3. Print the ones that do not resolve, and exit nonzero.

## The risk

None that is not already here. A check that reads and writes nothing cannot break anything.

## The price

An hour. It is one regular expression and a file test.
