---
name: anthropic-long-running-harness
description: Anthropic's techniques for agents that work across many sessions,
  a feature list with pass flags, a progress file, one feature per fresh context
metadata:
  type: reference
  verified: 2026-12-11
  source: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
---

# Effective harnesses for long-running agents

## Agent roles

- **Initializer.** Runs once, on the first session. Scaffolds the environment so later sessions succeed. Creates the init script, the progress file, the feature list, and an initial git commit. Same tools and system prompt as the coding agent. Only the first prompt differs.
- **Coding agent.** Every later session. Makes incremental progress, one feature at a time, and leaves the environment in a clean, mergeable state. No major bugs, orderly, documented.

## Files that carry state

- **Progress file.** A running log of what previous sessions did, so a fresh context gets oriented quickly.
- **Feature list.** A comprehensive set of end to end requirements, 200 plus for their example. Each has steps and a `passes` field that starts false. JSON on purpose, because models are less likely to tamper with it than with Markdown.
- **Init script.** Starts the dev server, so no session has to re-derive how.
- **Git history.** Descriptive commits serve as documentation and as recovery.

## Keeping context clean

Work on one feature per session. That prevents half-implemented, undocumented states when context runs out. End every session with a git commit and a progress-file update. Strongly worded rules forbid editing or removing feature definitions. "It is unacceptable to remove or edit tests."

## Tracking progress and regressions

Mark a feature passing only after careful end to end testing, ideally with browser automation, so the agent verifies behavior the way a user would and not only through unit tests. Each session opens with a routine. `pwd`, read the progress file and the feature list, check `git log`, run the init script, and run a basic smoke test to catch undocumented breakage before touching anything new. Git reverts bad changes to recover a working state.

## Open questions the article names

Whether specialized agents for testing, QA, and cleanup beat a single generalist. Whether the approach generalizes beyond web apps to research or financial modeling.

## What Sweaty Shop takes from it

A feature list with a pass flag per item. One unit per fresh context. A commit after each verified unit. Tests are sacred. An opening routine per unit that checks state before changing anything.
