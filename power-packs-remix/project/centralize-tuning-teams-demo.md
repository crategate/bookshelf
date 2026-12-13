---
name: centralize-tuning-teams-demo
description: Kev's correction — every tunable knob goes in ONE table, and demo
  motion defaults slow/staged because he demos over Teams
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_62b03666-1cce-44b6-9dbf-70d4c07e81cb
---

When Kev will tune something himself (animation pacing, demo knobs,
feature dials), consolidate EVERY number into one exported `as const`
table with per-line comments, and make the components read from it with
zero local magic numbers. He was furious ("how many fucking places do i
have to go to configure a fucking animation") after finding animation
values split across a hook, two components, and per-call-site overrides
that silently shadowed the defaults he was editing.

**Why:** He tunes by feel right before a demo and cannot afford an
archaeology dig. Two failure modes that made his edits look dead and are
worth checking whenever he reports "changing the values does nothing":
values captured once per event (sticky, never re-timed) so hot refresh
showed stale behavior, and per-call overrides outranking the defaults he
edited. Also: his demos are streamed over Microsoft Teams (compressed,
low fps) — motion must default SLOW and legible (long durations, staged
one-after-another cascades), and "too quick to see" is a bug report, not
a taste question. "Is there a knob for X" means add X to the table that
same turn.

**How to apply:** One table per tunable system (see REVEAL_TUNING in
[[powerpacks-interview-project]]); when adding a capability he asks
about, put its knob in that table; tell him to full-reload after tuning
(hot refresh preserves sticky state); verify motion changes by sampling
transform timelines in the browser before claiming done.
