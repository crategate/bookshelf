---
name: kev-no-changes-on-main
description: kev 2026-10-15 rule — never commit to the dev repo's main branch;
  feature branches + plan/objections presented first for big mods;
  mainnet-version work lives in the separate repo
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_ffd2112d-b811-4b4b-8b76-fecf854921f1
---

kev corrected twice in one session (2026-10-15): (1) the "mainnet version" must be its own
repo/directory, not a branch inside consolidated-testy-token; (2) NOTHING may be committed
to the dev repo's `main` — other sessions work against it and he merges PRs himself.

**Why:** his main branch is shared infrastructure for parallel sessions; surprise commits
break them and burn trust ("Are you MAKING THESE CHANGES ON THE MAIN GIT BRANCH?").

**How to apply:** land shared fixes on a side branch (e.g. `frontend-residue-fixes`) and
hand kev the branch name; do mainnet-shaped work in [[mainnet-deploy-repo-split]]; for any
big feature, create the branch, present plan + objections/considerations, and STOP for his
review before implementing. Related: [[clean-slate-when-kev-says-new-instance]].
