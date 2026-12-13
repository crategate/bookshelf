---
name: what-loads
description: What may enter a prompt, in what order, and what never does. Use when adding a piece, a map line, or a front matter key.
metadata:
  type: reference
  verified: 2026-12-12
---

# What Loads

Context is a budget, and memory is where it leaks. Each kind of page on this shelf has one rule for what it costs.

| Page | Costs an agent | Reached by |
| --- | --- | --- |
| `CATALOG.md` | One line a book | `shelf_catalog`, or read |
| A `README.md` map | One line a piece | `shelf_open` |
| A piece | Up to 6,000 characters | `shelf_read`, or the top three on a match |
| A journal box | Up to 6,000 characters | Search and read only |
| A private book | Nothing | The boss opens it himself |

## The reading path

Catalog, then the book's map, then the chapter's map, then the pieces that match. Three steps cost three short reads. An agent that skips straight to search pays for the wrong pieces.

## The three that ride in

Every prompt searches the shelf. Its top three pieces inject under "From the Bookshelf, may be stale", inside a cap of 1,200 tokens. That cap is why a piece must be small, and why its map line must be a trigger.

## Front matter the loader reads

| Key | Does |
| --- | --- |
| `name` | The piece's name. The file stem when left out |
| `description` | The trigger. Search weighs it second, after the name |
| `verified` | The date the facts were checked. Shown beside a search hit |
| `audience` | `private` on a book or a chapter keeps it from loading on its own |
| `inject` | `never` keeps a piece out of the three that ride in. Search and read still work |

## What never loads automatically

- A journal. It is dated, it is long, and it is wrong for every task but one.
- A private book. Jobhunt, the evidence, the dossiers, the positions, the boss's profile.
- A guide. A profile's role card names where its guide is, in one line, and the guide is opened on demand.
- A raw log. It is read by cited event range, through a tool, or not at all.
- Current project state, resume capsules, candidates, and unit manifests. These load through explicit continuation or named unit context, not shelf injection.

Direct history uses a 1,200-token resume capsule only after its 6,000-token compaction threshold. An independent unit instead receives named context within its own 2,000-token default ceiling. See [compaction](../retrieval/compaction.md).

## Retirement

A piece that is wrong is worse than a missing one, because an agent trusts it. When a piece is superseded, set `superseded_by:` to the path that replaced it and take its line out of the map. Leave the file. The history is the point.

## Dates

Facts in a piece are true as of the date in it. A vendor's quota, a model's price, and an endpoint all change. An agent reads the date before it relies on the fact, and says when a fact is stale.
