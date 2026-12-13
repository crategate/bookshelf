---
name: routing-log
description: What the ledger says about each model and kind, with its sample size. Use before you claim a model is cheaper or better at something.
verified: 2026-12-12
---

# Routing Log

Every line is from `python3 -I ~/dev/bookshelf/_tools/journal.py --routing`, run on the real ledger. A group under eight runs is a prior and not a result.

## 2026-12-12, 40 runs

| Kind | Model | Effort | Runs | Passed | Credits a run | Credits a pass |
| --- | --- | --- | --- | --- | --- | --- |
| review | glm-5.3-flash | high | 12 | 100% | 2.47 | 2.47 |
| test | glm-5.4 | high | 8 | 88% | 10.40 | 11.88 |
| code | glm-5.3-flash | max | 6 | 100% | 1.16 | 1.16 |
| code_small | glm-5.3-flash | high | 6 | 67% | 3.49 | 5.24 |
| review | glm-5.4 | high | 3 | 100% | 13.05 | 13.05 |
| write | glm-5.4 | high | 3 | 67% | 5.68 | 8.52 |
| verify | glm-5.4 | high | 2 | 50% | 5.85 | 11.70 |

## What it says

- **The lead gate on Flash is settled.** 12 runs, all passed, 2.47 credits a run. The three flagship reviews cost 13.05. See [done-lead-gate-went-to-flash](done-lead-gate-went-to-flash.md).
- **`test` is the costliest kind that has a result.** 8 runs on the flagship at 11.88 credits a pass. Nothing cheaper has been tried on it.
- **`code_small` at high is the one to watch.** 4 of 6 passed, at 5.24 credits a pass. `code` at max passed 6 of 6 for 1.16. Both are under the sample floor. See [proposal-code-small-at-max](proposal-code-small-at-max.md).
- **`verify` failed half of two.** A sample of two says nothing. The next six decide.

## How to add a line

Run the report, copy the table, and date it above. Do not round a number and do not drop the Runs column.
