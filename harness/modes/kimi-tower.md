---
name: kimi-tower
description: Kimi Code's Tower mode. A coordinator agent plans missions, workers
  run them in parallel in their own git worktree without approval prompts, and
  independent reviewers gate merges
metadata:
  type: reference
  verified: 2026-12-11
  source: https://www.kimi.com/code/docs/en/kimi-code-cli/guides/tower.html
---

# Kimi Code Tower mode (experimental)

## Roles

- **Coordinator.** The main agent. Plans missions, routes messages and completion reports, handles merges and rebases. The only role that can ask the user for approval.
- **Workers.** Run missions asynchronously in the background with never-ask permissions. They never request approval and cannot spawn subagents.
- **Reviewers.** Inspect worker branches independently, read only, on build missions. They gate merges.

## Mission kinds

The user sends an objective as a normal chat message, ideally with verification criteria. The coordinator splits it into missions of three kinds.

- **Build.** Code changes. Needs a committed diff, an independent review, and a real merge.
- **Artifact.** A deliverable such as a report. Committed, then merged only after the user accepts it.
- **Survey.** Read only. Closes with zero diff, no review, no merge.

## Isolation

Each mission gets its own branch and git worktree. Workers develop and commit in their worktrees while reviewers inspect the branches read only. Each agent has its own model context, so token consumption is separate. Worktrees isolate writes but are not a security sandbox. Agents can read the repo and run tools with the user's permissions.

## Verification and merge

Build missions need a clean review, merge approval, and an up-to-date branch within scope, with the main checkout on the recorded base. Artifacts need acceptance on the exact branch tip. A new commit forces fresh acceptance. The coordinator rebases stale branches onto the base, preserving build reviews when there are no conflicts, and merges in dependency order. The user should not run git integration commands or edit files under `.tower/comms/`.

## Control

- `/tower` shows missions, roster, inbox, concurrency, and activity without spending a model turn.
- Normal messages redirect, reprioritize, or relay to workers. A worker sees them at its next step.
- `/tasks` inspects or stops background agents. A stopped agent is not replaced unless the user says so.
- `/tower <base-branch>` changes the base. `/tower off` exits the session. `/tower teardown` removes eligible worktrees.

## Limits and costs

Must be enabled explicitly. One coordinator per workspace. Mutually exclusive with goal, plan, and swarm modes. Merges only into local branches. May snapshot uncommitted files into worker branches, so watch for secrets. Extra token consumption per agent plus disk use. Workers can default to a cheaper model to cut costs.

## What Sweaty Shop takes from it

Workers never prompt. They report back to the coordinator instead. Every unit of parallel work gets its own worktree and branch. An independent review gates the merge. The coordinator is the only role that talks to the boss about approvals.
