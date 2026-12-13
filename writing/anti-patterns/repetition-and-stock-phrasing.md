---
name: repetition-and-stock-phrasing
description: The boss's 2026-12-11 writing feedback. Repetition, stock LLM
  phrasing, overwritten characters, and form answers that failed
metadata:
  type: feedback
  stated: 2026-12-11
---

# Repetition and stock phrasing

## What he said, on 2026-12-11

- "everything you come up with is so repetitious and machine coded."
- "You have 'built' 8 times in the left hand scan column of my resume when i had you rewrite that."
- "IVE GIVEN YOU TENS OF THOUSANDS OF WORDS OF WRITING SAMPLES AND THE FORM ANSWERS YOUVE DONE IN THE JOB SEARCH SOUND LIKE CAT TURDS WRAPPED IN RAT TURDS."
- On character descriptions, "Stop overwriting". And "I don't want puns or whatever, thats distracting."

Earlier, in October 2026, he asked for every em-dash to go and for the text not to "sound horribly LLM". That rule is in `../rules/kev-writing-style-no-emdash.md`.

## The rules, in his terms

- No em-dashes.
- Nothing that sounds like an LLM wrote it.
- No repetition. One verb does not get reused across parallel bullets or a scan column.
- No puns.
- Do not overwrite.

## My interpretations, not his words

- Repetition is the loudest tell. Count every verb and adjective in a document before handing it over. Anything that appears twice in a scan column gets replaced.
- Stock phrasing means the triad, the adjective stack, and words like "end-to-end" and "production-grade". A specific number beats three adjectives.
- Overwriting means more words than the idea needs. A character is one role and one trait.
- Form answers failed because they described qualities instead of giving facts. A form answer should carry one concrete thing he did, with a number, and stop.

## A check worth having

Repetition is countable, so it should not need a model. A small script that lists repeated words per document catches the worst of this before a person reads it.
