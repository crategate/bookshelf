---
book: skills
title: Skills
type: skills
audience: shop
---

# Skills

Skill books. Each is a folder. The map is `SKILL.md` at the top level of the folder, the standard format, so the same skills work in zcode, Codex, and the rest. Load a skill only when its one-liner matches the task.

## Modular imports

For incoming or substantially revised skills, use coherent task-sized modules with small entrypoints and explicit triggers for each reference. Keep every piece below 6,000 characters. Record source URL/commit, import date, API version, local changes, and license status in `inject: never` provenance. Load the router, one matching module, then only a linked reference when its trigger matches. Apply this when a skill arrives or changes substantially; do not rewrite the whole shelf.

## pstack

Poteto's full standalone pstack suite, imported unmodified on 2026-12-15 from `backnotprop/pstack` at `cc58f4ecda4c3206af0026671521da066ff549f8` (MIT). Each upstream skill remains a separate task-sized module. Start with [poteto-mode/](poteto-mode/SKILL.md) for rigorous work, [poteto-help/](poteto-help/SKILL.md) for routing, or load one directly. For rapid experiments, the prototype playbook favors disposable implementations and observed behavior over production structure.

## Ratatui 0.30

Curated from `ZhangHanDong/ratatui-skills` and checked against Ratatui 0.30.2. Load one module, not the whole set.

- [ratatui/](ratatui/SKILL.md): Use to route any Ratatui task to the smallest relevant module.
- [ratatui-basics/](ratatui-basics/SKILL.md): Use for app structure, events, terminal lifecycle, backends, and render tests.
- [ratatui-layout/](ratatui-layout/SKILL.md): Use for constraints, rectangles, flex, spacing, and responsive splits.
- [ratatui-widgets/](ratatui-widgets/SKILL.md): Use for built-in/custom widgets, selection, scrolling, and overlays.
- [ratatui-styling/](ratatui-styling/SKILL.md): Use for styles, colors, modifiers, text primitives, and themes.

## Taken from the ecosystem on 2026-12-11

Vetted by reading each one. No network calls, no destructive commands, no config hooks.

- [verification-before-completion/](verification-before-completion/SKILL.md): Use before claiming anything is done. Evidence before claims. obra/superpowers, 312K installs.
- [writing-plans/](writing-plans/SKILL.md): Use when turning a clear spec into a step by step plan. obra/superpowers.
- [test-driven-development/](test-driven-development/SKILL.md): Use when implementing a feature or a bugfix. Red, green, refactor. obra/superpowers.
- [systematic-debugging/](systematic-debugging/SKILL.md): Use on any bug or test failure, before proposing a fix. obra/superpowers.
- [brainstorming/](brainstorming/SKILL.md): Use before any creative work. Questions until the design is clear. obra/superpowers.
- [tui-design/](tui-design/SKILL.md): Use when designing any TUI. Layout by work, input ownership, terminal restore, animation limits. pedronauck/skills, 648 installs.
- [worktree-isolation/](worktree-isolation/SKILL.md): Use when deciding whether parallel work needs its own worktree. sentimony/skills, 884 installs.
- [prompt-caching/](prompt-caching/SKILL.md): Use when prompt cost matters. Stable prefixes and cache aware ordering. sickn33/agentic-awesome-skills, 879 installs.
- [rust-async-internals/](rust-async-internals/SKILL.md): Use when debugging async Rust or tokio scheduling. mohitmishra786/low-level-dev-skills, 623 installs.

## Already owned by the boss

Copied from `~/.agents/skills`. The originals stay where they are.

- [anti-ai-slop-writing/](anti-ai-slop-writing/SKILL.md): Use on any writing task for the boss.
- [zz-code-recon/](zz-code-recon/SKILL.md): Use when building codebase understanding for a security review.
- [vulnhunter/](vulnhunter/SKILL.md): Use when hunting dangerous APIs and vulnerability variants.
- [solana-dev/](solana-dev/SKILL.md): Use on Solana and Anchor work. For the passport NFT project.
- [testing/](testing/SKILL.md): Light Protocol testing on localnet, devnet, and mainnet. Narrow.
- [agent-dev-orchestrator/](agent-dev-orchestrator/skill.md): Multi-agent orchestration. The map is lowercase `skill.md` here.

## Passed on

No general Rust or tokio skill cleared the 1K install bar. The ccboard Ratatui skill targets 0.28; `rust-cli-tui-developer` bundles unrelated CLI topics and full source trees. `pedronauck/skills@ratatui-tui` did not resolve.
