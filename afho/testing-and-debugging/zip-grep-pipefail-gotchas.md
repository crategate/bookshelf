---
name: zip-grep-pipefail-gotchas
description: Two shell traps proven by test while building web-dist.sh — zip -r
  MERGES onto an existing archive, and `cmd | grep -q` under pipefail
  false-fails via SIGPIPE
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_a91121d5-590f-43bc-8e34-6b250f38a51f
---

Both proven with live repro tests 2026-10-02 while writing
consolidated-testy-token/scripts/launch/web-dist.sh (the dep.zip build+zip
launch step):

1. **`zip -r dep.zip .` onto an EXISTING dep.zip MERGES** — it updates/adds
   entries but never removes, so files deleted from a later build survive
   into every future archive (stale hashed assets uploaded forever). Always
   `rm -f dep.zip` before zipping. (zip does NOT include itself in the
   archive, so a fresh create needs no exclusion.)

2. **`cmd | grep -q` under `set -o pipefail` false-fails**: `grep -q` exits
   on the FIRST match, the upstream command (e.g. `unzip -l dep.zip`) then
   takes SIGPIPE (exit 141), and pipefail makes the whole pipeline 141 —
   `if ! cmd | grep -q …` reads as "not found" even when the match exists.
   Reproduces deterministically when the match lands early in the output;
   passes without pipefail or without -q. Fix: capture first, then grep the
   variable — `listing="$(cmd)"; grep -Eq pat <<<"$listing"` — no pipeline,
   no early-exit race.

Related: [[freeze-lockup-feature-design]] (the step these bit).
