---
name: never-css-grid-use-flex
description: kev 2026-10-12, emphatic — "do not use grid. NEVER USE GRID. flex."
  — CSS grid is banned for app layout; flexbox only, even for responsive tile
  rows
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_71f4c139-21c9-42e8-a7f4-316b6df81348
---

kev (2026-10-12, caps): "do not use grid. NEVER USE GRID. flex."

**Why:** interjected while the Built With responsive layout was being fixed
— he wants flex as the single layout mechanism in this app, and the flex
workaround for the wrap bug exists ([[flex-wrap-phantom-line-bug]]).

**How to apply:** every layout — including "N across / 2×2 / stacked"
responsive groups — is flex. For row-group layouts that would tempt
`display: grid` or `flex-wrap`, use nested wrappers + media-query direction
flips (the `.built-with-grid` / `.built-with-pair` pattern — the class NAME
says grid, the CSS is flex; don't let the name talk you back into grid).
Pre-existing display:grid rules elsewhere (feature-row, records tables)
predate his complaint — don't churn them unprompted, but new layout work is
flex.
