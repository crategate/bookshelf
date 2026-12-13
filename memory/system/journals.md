---
name: journals
description: What a journal box holds, how a script writes it from the logs, and how to read one. Use when a task needs history, or when you are closing a shift.
metadata:
  type: reference
  verified: 2026-12-12
---

# Journals

A journal is the engineering log of one book. One entry a shift, oldest first, in a box a month.

## Where

`<book>/journal/`. `2026-12.md`, or `2026-12--part-01.md` when a month needs more than one box. `notes.md` beside them is the only hand written page. `README.md` is the map.

## An entry

```
## 2026-12-12 Sat 12:22  shift-18f09b3bb419a8ad
- asked   Grow stats.py into a small statistics package with mean, median, variance
- where   /tmp/ss-live/demo
- order   6 units, done, 6 merged
- runs    12, 12 passed
- cost    47.1 credits in 60 calls, estimated 61
- files   5
```

Native entries keep the same compact shape. `order` reports completed and pending evidence counts, `cost` carries credits and dollars, and `flags` reports raised and resolved questions, `NOTES:` lines, and corrupt log lines. The shift id in the heading points to `digest.json`, `resume.md`, and raw events in the shift folder. Verification commands and failures stay in the digest rather than inflating every journal entry.

## How it is written

```sh
sweatshop memory roll --shift <id>
```

The native command reads `~/.local/share/sweatshop`, and no model is called. It rebuilds the shift digest, resume capsule, candidates, current project state, and journal. The same logs give the same output, and a second roll writes nothing. Journal bodies cap below the shelf loader's 6,000-character piece limit, splitting months into parts when needed.

- `--book <book>` overrides the default project mapping. Without it, an existing shelf book named after the project folder wins; other projects use `sweaty-shop`.
- A roll rebuilds entries for shifts with the same project cwd and month, so stale generated month parts disappear.
- A private book keeps a private journal. The writer reads `audience: private` off the book's map.
- Known secrets and credential shapes are redacted.

`python3 -I ~/dev/bookshelf/_tools/journal.py` remains the older compatibility journal and reporting path. New Shop closeout uses the native command.

## Reading one

- Open the map first. Each line says a date range and how many shifts are in it.
- `shelf_search` finds a box by its words and `shelf_read` opens it. It never loads into a prompt on its own, because its front matter says `inject: never`.
- For native memory, `sweatshop memory resume --shift <id>` prints the small continuation brief and source pointers. The compatibility command `journal.py --shift <id>` prints its older full-shift view.

## The reports

| Command | Prints |
| --- | --- |
| `--routing` | Runs, pass rate, and credits a pass, per model per kind. A group under eight runs says so |
| `--notes` | Every `NOTES:` line a contractor left, with its unit |
| `--questions` | Every question raised mid-work, with the default the agent went on with |

The routing report is the only place a routing claim may come from. Ji-woo reads it before she says anything about a model.

## Limits

- Native rolls know Shop shifts and explicitly imported zcode rollouts. Other harnesses write a short line in `notes.md` by hand.
- The journal says work failed or remains pending, not why. Open the shift digest, cited event range, or saved check output for the reason.
- A shift's title is cut at 80 characters by the Shop. Where a Work Order exists the digest uses its whole goal, capped for display.
