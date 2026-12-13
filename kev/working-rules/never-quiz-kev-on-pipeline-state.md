---
name: never-quiz-kev-on-pipeline-state
description: Never ask Kev which applications he submitted or other pipeline
  state the system should already know, derive it from tracker plus session
  evidence
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_d9fb7830-bc50-48d1-a483-d6ccfebbe737
---

On 2026-10-27 I asked Kev which applications he had submitted and he was furious. He runs submissions himself in browser instances that ZCode sessions stage for him, and he expects the workspace to know what was staged where, so the submission identity is derivable without asking him.

**Why:** The whole point of the agentic setup is that the tracker carries pipeline state across sessions. Quiz-style questions read as the system losing its own state, and he does not want to be the database.

**How to apply:** Before ever asking about pipeline state, derive it. Read tracker.csv rows in staged state with their next_action dates, check rollout transcripts in ~/.zcode/cli/rollout/ and artifacts in ~/.zcode/cli/artifacts/ for what the last session's browser held, check file atimes on resume PDFs, check git log. Since 2026-12-05 the fastest source is a read-only copy of the Brave History database, portal confirmation URLs and Gmail URL fragments (mailbox, search query, compose id, subject in the page title) are all in there, the method is written up in sources.md under "Browser history as submission evidence". Recipients and bodies never land on disk, so for email applications open a Gmail tab in the in-app browser, mark it handoff, and ask once for a sign-in instead of naming recipients from inference (on 12-05 four 12-04 Gmail sends stayed unlogged for this reason). Only when state is genuinely unknowable from all of that, state plainly what is known and what is not, without turning it into a multiple choice quiz. Related [[pipeline-state-oct-2026]] [[portal-submission-mechanics]].
