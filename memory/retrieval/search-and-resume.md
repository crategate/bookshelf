---
name: search-and-resume
description: Retrieve the smallest useful memory artifact with deterministic filters and source pointers. Use when resuming a project or finding one past decision.
metadata:
  type: howto
  verified: 2026-12-12
---

# Search and Resume

Choose the smallest artifact that answers the question.

| Need | Read or run |
| --- | --- |
| Present project state | `<book>/current.md` |
| Continue one shift | `sweatshop memory resume --shift <id>` |
| Continue latest shift | `sweatshop memory resume` |
| Find a specific fact | `sweatshop memory search "<terms>"` with filters |
| Audit a summary | Its `digest.json` and event ranges |
| Resolve ambiguous evidence | Only the cited slice of `events.jsonl` or saved tool output |

Search supports `--project`, `--date`, `--kind`, `--shift`, and `--limit`.

```sh
sweatshop memory search "JSONL database" --project sweaty-shop --kind correction
sweatshop memory search "cargo test" --kind check --date 2026-12 --limit 10
```

Kinds are `objective`, `correction`, `decision`, `completed`, `pending`, `check`, `question`, and `next`. All query terms must occur in the same item. Ranking counts term occurrences, then sorts by recency and stable identifiers. No embedding service or model call participates.

The resume capsule caps at 1,200 estimated tokens and points to its digest and raw shift. It is a continuation brief, not a replacement for evidence. Open the source when exact wording or a failed check matters.

Normal shelf reading remains catalog, book map, chapter map, then piece. Journals, current state, raw logs, and resume capsules never join automatic bookshelf injection.
