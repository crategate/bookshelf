---
name: done-journal-by-script
description: The journal is rolled from the shift logs by a script, with no model call. Use when a summary of work done is wanted.
status: done
done_on: 2026-12-12
---

# The Journal Is Written by a Script

## The judgment it replaces

Summarizing what a shift did, which would have been one model call a shift.

## The count

Every shift. Forty existed before the script did, and the logs already held all of it.

## What changed

`_tools/journal.py` reads the shift logs, the usage ledger, and the results ledger, and writes one entry a shift into `<book>/journal/`. It also prints the routing report, the `NOTES:` lines, and the questions raised. A second run writes nothing.

## The risk

It says a run failed and never why. The reason stays in the raw log, and the entry names the shift so an agent can read it by slice. [shelf: memory/system/journals]
