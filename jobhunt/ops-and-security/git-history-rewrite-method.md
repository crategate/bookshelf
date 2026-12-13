---
name: git-history-rewrite-method
description: How the 2026-12-10 rewrite of all crategate repos was done with
  git-filter-repo, including dirty working copies, and the traps that only
  showed up on throwaway copies
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_8f373e04-13f7-4ec5-b0f0-16177c96a3fb
---

Reference from the 2026-12-10 rewrite in [[github-pii-audit]]. Reuse it for the Codeberg push, a future spill, or any "strip X from every repo" request.

**Tool.** git-filter-repo, no install: `uv tool run git-filter-repo` is a shim, the real module is `git_filter_repo.py` inside the uv cache, copy it out and run it with `python3 -I`. `--email-callback` rewrites author and committer emails, `--replace-text` with `literal==>replacement` rewrites file contents only. It removes the `origin` remote, turns `refs/remotes/origin/*` into local branches, expires reflogs and prunes, so old objects really disappear locally. It is deterministic, the same old commit maps to the same new commit across independent runs (confirmed three ways), so separate clones can be compared by SHA as a check.

**Clean clone.** Clone, bundle it to a backup, run filter-repo, `git remote add origin <ssh url>`. A `--no-checkout` clone counts as "uncommitted changes" and needs `--force`.

**Dirty working copy (the hard case).** The order matters.

1. Refuse unless plain. No stashes, no merge or rebase in progress, no unmerged index entries, no detached or locked worktree.
2. Snapshot before touching anything. Status with `--porcelain=v1 -z --untracked-files=all`, a fingerprint (type, mode, sha256 or link target) for every status path, the directory set, and a tar of every changed and untracked file into the backup folder.
3. Record state as commits BEFORE the rewrite so filter-repo keeps those blobs and applies the same text replacement. Staged state is `git write-tree` on the real index. On-disk state is a copy of the index with `git add -u` under `GIT_INDEX_FILE`, then `write-tree`. Commit both with `commit-tree -p HEAD` onto `refs/backup/state/<n>-index` and `-worktree`, one pair per worktree.
4. `git bundle create <file> --all`, then filter-repo with `--force`.
5. Put refs back from `.git/filter-repo/commit-map`: every local branch, every `refs/remotes/origin/*`, other remotes like codeberg, delete the migrated extras, re-add remotes, leave branch tracking config unset.
6. Per worktree: `read-tree` the worktree state into a temp index, restore the paths from `git diff --name-only -z --no-renames`, then force every snapshot path that is not in the on-disk tree back to the snapshot (remove if absent before, copy bytes from the tar if it was an untracked copy), prune empty folders that did not exist before, put the real index back with `read-tree` of the index state.
7. Prove it. Status list equal, every fingerprint equal, masked `git diff --binary HEAD` equal, per branch commit counts equal, then delete the backup refs, `gc --prune=now`, check zero occurrences left.

**Traps, each one caught only because the script ran on an rsync copy first.**

- `git diff` never lists untracked files. filter-repo's own `reset --hard` recreates staged deletions and the old names of staged renames on disk, and git will not report them. Only the snapshot sees them.
- In `--porcelain=v1 -z` the second field of a rename has no `XY ` prefix. Slicing four characters off mangles every rename source.
- A file can be staged for deletion and still sit on disk as an untracked copy. filter-repo's reset overwrites it with the committed version.
- git recreates files with the default umask, so 644 became 664 on a dozen files. chmod from the snapshot.
- Copying a linked worktree pair for a test means fixing the `gitdir:` line in the `.git` file and `.git/worktrees/*/gitdir`.
- `rsync -a src dst` with no trailing slash nests src inside dst.

**Always wrap the real run in an independent check**, a digest of every working file and folder (`find ... -prune -name node_modules -o -name target | sort | xargs sha256sum | sha256sum`) before and after. It flagged every one of the failures above and passed all seven real folders.

**Pushing.** `git push --force -u origin <branches>`. Do not set upstream tracking before the push, a `git pull` would merge the old history back. Old commits stay readable on GitHub by SHA and through pull request refs until Support purges them.

**Side facts.** The gh token cannot read `user/keys`, but `api.github.com/users/<name>/keys` is public and shows which local key file is on the account.
