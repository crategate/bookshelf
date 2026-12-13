---
name: minimal-token-housekeeping
description: Kev's 2026-12-08 correction, small mechanical asks like adding
  links to tracker rows must take one edit and minimal tokens, never open a
  browser or fiddle in Brave, skip rows with no link
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_95f8902e-a9f6-4ae0-90be-3a5e0cb4a7a3
---

On 2026-12-08 Kev asked to add the relevant links to tracker rows he had added. The agent read the leads files, then started loading the browser skill and poking at Brave. He interrupted, "JUST ADD THE LINK FROM THE FUCKING LEADS YOU LISTED WHAT ARE YOU WASTING TOKENS FIDDLING IN BRAVE FOR THAT??? if you have link, add it, if not skip it." and "Adding links should be 1 second and minimal tokens of work."

**Why:** Mechanical edits that draw on information already in the repo are trivial to him. Spending tokens and time on tooling for them reads as common sense missing, and he says he should not have to write "use common sense" in every prompt.

**How to apply:** For a small mechanical ask, do the single edit from what is already on disk (leads files, tracker, samples) and move on to the rest of the request. No browser, no skill loading, no verification pass. If a link is not available, leave the row and say so in one line. Keep the next-step questions to the minimum needed.

Reinforced twice more on 2026-12-08 night, "pencils down, minimal minimal token spend. Two lines to csv." then "Add to CSV then STFU. don't waste tokens. you're writing 4 lines, not launching a fucking ICBM assault." A CSV edit and commit deserves about three lines of reply and nothing else, no table, no offer to change LibreOffice settings, no restating what was done beyond one line. Related: [[calc-holds-tracker-rows]]. Related: [[never-quiz-kev-on-pipeline-state]], [[no-per-application-folders]].
