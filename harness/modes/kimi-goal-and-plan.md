---
name: kimi-goal-and-plan
description: Kimi Code's goal mode, plan mode, swarm mode, and permission levels,
  with what each one stops on and what the user sees
metadata:
  type: reference
  verified: 2026-12-11
  source: https://www.kimi.com/code/docs/en/kimi-code-cli/reference/slash-commands.html
---

# Kimi goal, plan, and swarm modes

## Goal mode

`/goal <objective>` starts a persistent objective that the agent works toward across automatically continuing turns. The user does not re-prompt each turn.

The objective is plain language, for example "Update the checkout docs, run docs build, and stop if still blocked after 20 turns". Users are encouraged to put a stop condition inside the objective.

It stops when the goal completes, when it blocks and stops making progress, or when the user pauses or cancels it. In prompt mode the exit code says which, 0 complete, 3 blocked, 6 paused.

`/goal` or `/goal status` shows the objective, elapsed time, turn count, and token count, even mid-stream. Subcommands are pause, resume, cancel, replace, and next. `next` queues a goal that the agent cannot see until the current one finishes.

## Plan mode

`/plan [on|off]` toggles it. The agent drafts a plan and waits for review before it proceeds. Plans wait for user review even under the never-ask permission mode, and plan approval is not bypassed by yolo. `/plan clear` empties the plan. `/undo` also rolls back plan state.

## Swarm mode

`/swarm <task>` enables it and sends the task. It switches itself off after a normal turn completes. In manual permission mode it asks to switch to ask-when-needed or never-ask first.

## Permission levels

Ask when needed, never ask, plan, and manual. Only plan-mode plans still wait under never-ask.

## Commands worth copying

- `/usage`. Token usage, context consumption, and quota.
- `/btw <question>`. A side conversation in a forked subagent that does not touch the main turn.
- `/worktree`. Manage git worktrees for parallel work.
- `/tasks`. Browse background tasks and running subagents.
- `/secondary-model`. Pick the default model for subagents, so parallel work can run on a cheaper pool.
- `/undo <count>`. Undo recent prompts.
- `/copy`. Copy the last assistant message.

## What Sweaty Shop takes from it

A goal that loops on its own and stops when it completes or blocks. A visible status line of elapsed time, turns, and tokens. Plan approval that no autonomy setting can skip. A cheaper default model for parallel workers.
