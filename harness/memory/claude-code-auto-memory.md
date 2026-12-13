---
name: claude-code-auto-memory
description: How Claude Code's auto memory works. An index that loads first, one file a memory, and four kinds of note. Use when designing what loads at the start of a session.
metadata:
  type: reference
  verified: 2026-12-12
  source: https://code.claude.com/docs/en/memory
---

# Claude Code Auto Memory

Claude Code keeps a memory folder a project, at `~/.claude/projects/<project>/memory/`. The project path is derived from the git repository, so every worktree of one repo shares one memory.

## The shape

- A `MEMORY.md` index and one topic file a memory.
- At session start, the first 200 lines or 25KB of `MEMORY.md` load, whichever comes first. Topic files do not load. They are read when needed.
- Near the limit after a write, the model is asked to shorten the index. Over it, an error asks for a rewrite, because everything past the limit is dropped on the next load.

## What it stores

Four kinds, marked by `type` in the front matter.

| Type | Holds |
| --- | --- |
| `user` | Who the user is, their role and preferences |
| `feedback` | Corrections, and how to work from now on |
| `project` | Ongoing work and decisions |
| `reference` | Pointers out, such as dashboards and tickets |

It skips anything it can derive from the codebase, and anything `CLAUDE.md` already covers. Saving is not guaranteed each session.

## CLAUDE.md against auto memory

| | CLAUDE.md | Auto memory |
| --- | --- | --- |
| Written by | The user | Claude |
| Holds | Rules and instructions | Learnings and patterns |
| Loads | Every session | Up to the index cap |

Both are context and neither is enforced. For a hard block the docs point at hooks.

## What this shelf takes from it

An index that loads and files that wait. Four kinds of note, which are the same four the zcode memory uses and this shelf imports. And the line that matters most. A memory is not a record of the code, because the code already is one.
