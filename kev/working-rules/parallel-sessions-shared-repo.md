---
name: parallel-sessions-shared-repo
description: kev runs multiple ZCode sessions concurrently on the same repo —
  files change under you mid-task, build gates go red from another session's
  WIP, and instructions can arrive in the wrong session
metadata:
  node_type: memory
  type: project
  originSessionId: sess_71f4c139-21c9-42e8-a7f4-316b6df81348
---

2026-10-12, mid ecosystem-logo session: (1) Records.tsx gained useRef
sticky-header refs between my Read and my Edit (the Edit tool's
"modified since read" guard caught it) — another session was live-editing
the file; (2) new WIP files activityDecode.ts + useWalletActivity.ts
appeared and broke `tsc -b` with 4 errors while every file I touched was
clean — the build gate went red from THEIR work; (3) kev: "the link tasks
were meant for another session, ignore that work here" (the
Features-dropdown / wallet-bar / wallet-menu links were the other session's
Recent-Activity feature).

**How to work in this repo:**
- Treat "File has been modified since read" as a CONCURRENT-EDIT signal,
  not just linter noise: re-read, see what changed, and if another session
  is mid-feature in that file, stay out of it entirely (I skipped the
  Records account-links row rather than clobber and handed it off).
- When the build gate is red, group `error TS` output by file FIRST — if
  none are in files you touched, your side is clean; report that plainly
  instead of claiming green or "fixing" the other session's WIP.
- Instructions referencing work that doesn't fit this session's thread (a
  link that already exists, a feature you can't find) may be cross-session
  noise — kev corrects it; don't build speculatively.

2026-10-15, the mainnet split: the mainnet-version session first worked
IN this repo (orphan `mainnet` branch, everything staged, zero commits;
built .so + IDLs at 11:56), then kev had it revert to `main` — kev
confirmed it now works "from an orphaned branch in a separate sister
repo". Traps the revert left behind: a git revert restores TRACKED files
only, so gitignored `target/` kept the other session's build artifacts
and repo-root deployment.json was deleted (the full freeze-instance
record survives in app/public/deployment.json + app/dist/deployment.json;
app/dist/dep.zip is also gone). Their mainnet instance appears to REUSE
retired devnet keypairs (crank 2qsD9Hx4 =
archived-keypairs-2026-10/crank_oracle-2qsD9Hx4.json — inferred, not
confirmed).

**Attribution correction (same day):** the stale crank IDL address first
blamed on the sibling's 11:56 build was actually a PRE-EXISTING pin gap
in main (idl_spec.rs declare_id! never synced by the 10-02 rotation —
see [[program-key-rotation-devnet]] / [[halt-drill-readiness-2026-10-15]]);
the sibling's build merely re-emitted it. Before attributing target/
drift to a sibling session, check whether the source pin itself is stale.
kev also explicitly asked whether the auditing session was "making
changes or only reading": default to read-only probes (/tmp script +
NODE_PATH) while a sibling is live — but once kev asks to confirm a
procedure he intends to run ("i just run anchor build then the drill?"),
applying the minimal one-line source fixes + the rebuild he proposed is
in-bounds; disclose them as uncommitted working-tree changes.

