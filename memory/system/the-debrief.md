---
name: the-debrief
description: The end of a shift or a session, step by step, so that what it taught is on the shelf before it is lost. Use when work is finished and something was learned.
metadata:
  type: reference
  verified: 2026-12-12
---

# The Debrief

A session that taught something and wrote nothing down paid for the lesson twice. Deterministic closeout runs automatically in the Shop. Review and promotion follow five steps.

The native command reference is [debrief](../promotion/debrief.md). This piece covers the judgment that remains after generation.

## 1. Roll the journal

In the Shop, `sweatshop memory debrief --shift <id>` rolls the shift and writes candidates and measured ratchet proposals. It makes no generation-model call by default. Headless completion and clean TUI closeout already perform the roll.

In any other harness, add one line in the book's `journal/notes.md`.

- DATE  HARNESS  BOOK  what was asked  what was learned, as a shelf path

## 2. Ask what would change a future action

Three questions, and a "no" to all three ends the debrief.

- Did the boss correct anything? A correction is a piece in `kev/working-rules`.
- Was a decision made that the code cannot explain? It is a piece in the project's `decisions/`.
- Did something bite that will bite the next agent too? It goes in the chapter where the next agent will look.

## 3. File each one as a piece

- One idea a piece. Under 6,000 characters, and most are under a tenth of that.
- The front matter carries `name`, a `description` written as a trigger, and the date.
- `shift:` or `session:` in the front matter names where it came from, so the journal and the piece point at each other.
- Add the line to the chapter's map. A piece with no map line cannot be found.

## 4. Propose the promotions

- Three matching Jev questions, `NOTES:` lines, or unresolved questions produce a proposed ratchet entry. [shelf: sweaty-shop/ratchet/how-to-propose]
- A fix an agent has now written twice is a script candidate for review.
- A question the same card raised on three units is missing named context or a line in a guide.

## 5. Retire what the shift proved wrong

Mark the old piece `superseded_by:` in its front matter and drop its map line. Never delete a decision. A decision that was reversed is still the record of why.

## What not to write down

- Anything the repo already records. The code, the commit, and the docs are their own memory.
- Status. "Almost done with X" is stale in an hour. A standing piece a book says where the project is, and it is rewritten rather than appended.
- Anything key shaped. A secret never moves, and the scrubber is the last line and not the first. [shelf: sweaty-shop/manual/jev]
