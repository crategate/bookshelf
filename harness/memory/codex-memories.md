---
name: codex-memories
description: How Codex turns past chats into memory files, and the guards around it. Use when deciding when a memory pass should run and what it may read.
metadata:
  type: reference
  verified: 2026-12-12
  source: https://learn.chatgpt.com/docs/customization/memories
---

# Codex Memories

Off by default. "Codex can turn useful context from eligible prior chats into local memory files."

## Where

Under the Codex home, `~/.codex` by default. A fresh home uses `$CODEX_HOME/memories_v2/`. One with an older store keeps using `memories/`, and during a migration a chat may read from the old and write to both.

## How it is made

- It skips active or short-lived sessions.
- "Codex waits until a chat has been idle long enough to avoid summarizing work that's still in progress."
- It redacts secrets from the generated fields.
- It updates in the background, and it can skip a pass when the rate limit left is under a configured floor.
- Two models do the work. `memories.extract_model` reads a chat, and `memories.consolidation_model` merges what was read.

## The controls

| Control | Does |
| --- | --- |
| `[features] memories = true` | Turns it on |
| `memories.use_memories` | Whether existing memories go into new sessions |
| `memories.disable_on_external_context` | Keeps chats that used MCP, web search, or tool search out of memory |
| `/memories` | Sets the behavior for one chat |

"Don't store secrets in memories." The files are "generated state". Read them to troubleshoot, and do not hand edit them as the primary control.

## What this shelf takes from it

Three rules. A pass waits until the work has gone idle. A pass that would eat the quota is skipped. Generated pages are never hand edited, which is why a journal box and `notes.md` are two different files. [shelf: memory/system/journals]
