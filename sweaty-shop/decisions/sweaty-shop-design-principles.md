---
name: sweaty-shop-design-principles
description: Kev's 2026-12-11 brief for Sweaty Shop, his own Rust agentic
  harness, the requirements and design principles he laid out
metadata:
  node_type: memory
  type: project
  originSessionId: sess_87556c5c-bf54-49a2-9e05-c424ae7398ee
---

Kickoff brief from Kev on 2026-12-11. Sweaty Shop is his own agentic harness, named after a sweatshop and sweaty try-hard gaming.

- Rust based, Ratatui for the TUI, for portability, verifiability, and multithreading when it comes home to locally run models.
- Keyboard event driven TUI with responsive dimensions, no mouse. Vim default behaviors and keybinds, three modes (Command, Normal, Insert). Solarized Light theme. Big text body on the left, menus and explorer in the right gutter (explorer on the left only in code-editing views).
- Metaphor, humor, and proven UX psychology so he keeps more in his head and enjoys the work.
- Subagents are technical workers with specialties who can pivot into each others' roles, quick memorable backstories. "The minute it distracts from the Sweaty Shop, they're fired."
- "Bookshelf" is a modular collection of past ideas and selective contexts used automatically in the background, never shown in the UI.
- General use, configurable for any project. First big customer is the NFT project (see [[passport-nft-project]]).
- Boss level control, big picture that gets granular only when advantageous. Must scream, MVP only, modular and reversible, don't overcommit on assumptions.
- Models for now are his Z.ai and Kimi subscriptions. Hugging Face is newly installed and will be part of it.
- He wants me to do intern level work at machine speed and not push back with "it won't work because xyz" reasoning. My interpretation, this is about empty feasibility pushback, not about honest one-line risk flags, since [[kev-idea-stress-testing]] shows he values named failure modes.

**Why:** his results with zcode have been frustrating and inspirational, and everyone is building their own tools.

**How to apply:** keep every piece modular and easy to reverse, ship MVP scope, and carry his standing feedback into the design ([[no-ceremony-flags-unless-irreversible]], [[no-research-subagents]], [[token-efficient-agent-context]], [[kev-no-polish-loops]], [[zcode-cli-lost-input-recovery]]).
