---
name: anthropic-memory-tool
description: Anthropic's memory tool and the session pattern built around it. Use when designing a progress log, a feature checklist, or how memory survives compaction.
metadata:
  type: reference
  verified: 2026-12-12
  source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
---

# The Memory Tool

A memory tool in the API with six commands. `view`, `create`, `str_replace`, `insert`, `delete`, and `rename`. It runs on the client's side. The model asks for a file operation and the application performs it, so memory lives entirely in the application.

## Just in time

The agent records what it learns in memory files and reads them back on demand. Nothing is pushed into its context on a schedule.

## The session pattern

The docs describe how to build software across many sessions with it.

1. An initializer session writes a progress log, a feature checklist, and a pointer to any startup script.
2. Every later session opens by reading those files, which restores the state of the project.
3. Each session ends by updating the progress log.

One feature at a time. A feature is marked complete after end to end verification, not when the code is written.

## Beside compaction

Compaction keeps the active context small without the client keeping books. Memory preserves what has to survive the summary. "Overly aggressive compaction can result in the loss of subtle but critical context."

## The security notes

- Restrict every memory operation to the memory directory.
- Track file sizes and cap how large a file can grow.
- Delete memory files that have not been read in a long time.
- A path such as `/memories/../../secrets.env` reaches outside the directory, so every path in every command is validated.

## What this shelf takes from it

A standing page a book that says where the project is, and a session that opens by reading it. The size cap is already here, at 6,000 characters. The path validation is here too, since `shelf_read` refuses `..` and absolute paths.
