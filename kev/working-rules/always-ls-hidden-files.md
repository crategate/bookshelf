---
name: always-ls-hidden-files
description: User requires ls -hal (show dotfiles) for every directory listing;
  bare ls once hid buyer/.env and caused a missed edit
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_a9b1249c-ca3f-4fed-ad55-b61eb2b40b9e
---

Always use `ls -hal` / `ls -la` when listing directories — never bare `ls`.

**Why:** In the testy-token buyer work (2026-09-16), a bare `ls` hid `buyer/.env`, so config edits went only into `.env.example`; the user had to point out the real `.env` was never changed. Dotfiles (`.env`, `.gitignore`, `.anchor`) are routinely the target of edits in this project.

**How to apply:** Default to `ls -hal` for any directory listing in shell. Also recorded in the user-global `~/.zcode/AGENTS.md` and the project `AGENTS.md`.
