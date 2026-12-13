---
name: sweaty-shop-kickoff-research
description: Verified facts gathered 2026-12-11 for Sweaty Shop, provider
  endpoints and model IDs, toolchain versions, config and memory locations
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_87556c5c-bf54-49a2-9e05-c424ae7398ee
---

Verified 2026-12-11 during the kickoff survey. Recheck before relying on any of it, model lineups change often.

- Z.ai GLM Coding Plan exposes exactly three model IDs, GLM-5.4, GLM-5.3, GLM-5.3-Flash, with low/high/max reasoning. Anthropic Messages base `https://api.z.ai/api/anthropic`, OpenAI Chat Completions `https://api.z.ai/api/coding/paas/v4`. GLM-5.4 has a 1M context, 128K max output, and is documented as prone to long thinking loops. The plan docs say only supported tools may call it.
- Kimi Code, overseas. OpenAI compatible `https://api.kimi.ai/coding/v1`, Anthropic compatible `https://api.kimi.ai/coding/`. Model IDs `k3.1-pro` (thinking required, up to 1M context) and `kimi-for-coding`. `k3` and `k3-256k` retire 2026-12-18. Kimi forbids tampering with the client User-Agent.
- Kev's `~/.config/llm/api-keys.env` held names for Z.ai and DeepSeek keys only, no Kimi key. Kimi CLI logs in by OAuth in `~/.kimi-code`. Creating a Kimi Code API key is a user action.
- Ratatui latest was 0.30.2 with crossterm 0.29 default. pomo-tui used ratatui 0.29 and crossterm 0.28, edition 2024, MIT.
- nvim config lives at `/home/kev/dotfiles/nvim/.config/nvim`, kickstart based. Big ideas there are `<space>` leader with which-key delay 0, telescope fuzzy everything, `Ctrl+hjkl` pane moves, Neo-tree on the right, Solarized Light, auto-save on InsertLeave, auto-session, system clipboard sync, 4 space indent.
- Existing memory stores that can seed the Bookshelf are `~/.zcode/cli/memories/projects/*/memory/` (about 200 files across 13 projects), plus `~/.codex/memories` and `~/.hermes/memories`.
- Each project under `/home/kev/dev` keeps its own git repo. Kev pushes his own git, see [[kev-pushes-his-own-git]].

Related, [[sweaty-shop-design-principles]].
