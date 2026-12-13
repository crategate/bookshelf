---
name: debrief
description: Distill a shift without confusing generated candidates with accepted knowledge. Use at closeout or before filing reusable lessons.
metadata:
  type: howto
  verified: 2026-12-12
---

# Debrief

Run deterministic closeout first:

```sh
sweatshop memory debrief --shift <id>
```

This rolls memory and writes `debrief.json` with decision and correction candidates plus measured ratchet proposals. Candidates retain source shifts and event ranges. `boss_stated` marks a direct correction. Other generated decisions remain `unreviewed`.

Review each candidate by asking whether it changes a future action. File accepted knowledge as one small mapped piece with a trigger, verification date, and shift reference. Rewrite `current.md` through the next roll rather than editing generated status by hand.

A wrong old piece receives `superseded_by:` and loses its map line. Keep the file as history. Do not record what code, tests, commits, or existing docs already explain.

## Optional model draft

Only an explicit command with `--approve-model-call` enables one model draft:

```sh
sweatshop memory debrief --shift <id> --approve-model-call --max-credits 5
```

The command prints its estimate, enforces the credit ceiling, refuses dollar spend, and allows at most 12 candidates. Model candidates are `model_unreviewed`. The model cannot promote facts, alter routing, approve procedures, or write shelf pieces.

The default path is sufficient for ordinary closeout. Use the model only when deterministic evidence needs language distillation and the boss has approved that spend.

## Staff responsibilities

Chuma checks that the final report and unresolved work match evidence. Ji-woo reads the metrics and ranks proposals by measured frequency and cost. Developers turn accepted proposals into tested rules or scripts. Vex reviews privacy and sensitive-path changes. The boss approves promotion and spend.
