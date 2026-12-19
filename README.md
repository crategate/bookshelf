# Bookshelf

Every idea worked on with an agent, and every skill worth keeping, filed so an agent reads only the piece it needs.

## Rules

1. Every book is a folder. A book can be a project, a skill, a person, a reference, anything.
2. The map is `README.md` at the top level of every book folder and every chapter folder. The map lists what is inside, one line per item.
3. Pieces are small. One idea each. Anything over about 6,000 characters gets split.
4. Duplication is fine. If two books need the same piece, copy it.
5. Read in three steps. `CATALOG.md`, then the book's map, then the chapter's map, then only the pieces that match the task.
6. `audience: private` on a book or a chapter means it never loads on its own.
7. Modularize incoming or substantially revised skills by task; the import and reference-loading rules are in `skills/README.md`.

## What the one-liners are for

The one-liner beside each entry tells an agent when to open the piece, not what the piece says. Write it as a trigger. "Use when the task touches X."

## Dates

Facts in imported pieces are as of the date stated inside them. Check anything dated before relying on it.

## Memory

The shelf is also the memory. It keeps five kinds, and each has one home. What is in front of the agent, the raw logs, the journals rolled from them, the pieces an agent distills, and the procedures that replace the calls. The rules are in `memory/system`. Read them before you close a shift.

- A journal box is generated. `_tools/journal.py` writes it from the Shop's shift logs. Never edit one by hand.
- `journal/notes.md` in a book is the one hand written page in a journal. One line a session.
- `inject: never` in a piece's front matter keeps it out of the prompts that ride in. Search and read still work.
- A piece with `status:` in its front matter is a ratchet proposal. `proposed`, `accepted`, `done`, or `retired`.

## Tools

`_tools/import_zcode_memories.py` copies the zcode memory stores in. It rewrites the pieces and maps it owns and leaves hand-written maps alone. Run it with `--list` to preview.

`_tools/publish_shop.py` copies the Shop's own docs in from its repo, `.agents/manual/`, `.agents/build/`, and `staff/`. It writes the two chapter maps and refuses a piece with no trigger, a piece the loader would cut, or an index over its line limit. Run it with `--check` to list drift.

`_tools/journal.py` rolls the Shop's shift logs into journal boxes and prints the routing report. It calls no model.

```
python3 -I _tools/import_zcode_memories.py --list
python3 -I _tools/import_zcode_memories.py
python3 -I _tools/publish_shop.py --check
python3 -I _tools/journal.py
python3 -I _tools/journal.py --routing
```

## Layout

```
CATALOG.md          the shelf
<book>/README.md    the book's map
<book>/<chapter>/   a chapter folder
    README.md       the chapter's map
    <piece>.md      one idea
<book>/journal/     the book's engineering log, generated, plus one hand written notes page
memory/             how the shelf remembers
skills/<name>/SKILL.md   a skill book, standard format
_tools/             the scripts, not a book
```

## Layout

```
CATALOG.md          the shelf
<book>/README.md    the book's map
<book>/<chapter>/   a chapter folder
    README.md       the chapter's map
    <piece>.md      one idea
skills/<name>/SKILL.md   a skill book, standard format
_tools/             the importer, not a book
```
