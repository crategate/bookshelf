---
name: no-per-application-folders
description: Kev's 2026-12-06 correction, never create a folder or file per
  application, the tracker row is the whole record, keep scratch out of the repo
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_61e2d7cf-90d2-4c05-9671-c9a7978b6acc
---

On 2026-12-06 Kev said "Stop making fucking files and folders everywhere ffs. I don't need a fucking folder for every single application i send out, wtf are you thinking?" The same day the working tree showed all 61 application folders under `applications/` deleted and uncommitted, and the directory held only `tracker.csv` and `form-answers.md`. Two zero-byte stray files (`2026-09-01`, `2026-10-01`) sat at the repo root from a 12-05 session.

**Why:** The old rule in AGENTS.md (every application gets a folder) produced 61 folders of cover letters and tailored resumes that nobody read again. Kev wants a flat workspace, the tracker is the record he actually uses.

**How to apply:**
- An application gets a tracker row and nothing else. No folder, no cover letter file, no tailored resume copy on disk. This is now AGENTS.md rule 5 and the Layout section.
- Scratch output from scans goes to `/tmp`, never into the repo. One leads file per scan at `leads/YYYY-MM-DD.md` is still expected, he reads those.
- Before creating any file in the repo, ask whether it is the scan output or a tracker edit. If not, do not create it. (My interpretation, he only named application folders, the anger was about clutter in general.)
- Where a one-off tailored resume file should live, if one is ever needed, is his call. It is written into AGENTS.md as his call, do not decide it for him.
- Tracker edits, when `applications/.~lock.tracker.csv#` exists the sheet is open in LibreOffice, do not write under it. He adds his own rows by hand in a short form and that is fine.

Related: [[never-quiz-kev-on-pipeline-state]], [[pipeline-state-oct-2026]], [[yc-lane-deprioritized]].
