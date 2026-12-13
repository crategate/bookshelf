---
name: kev-pushes-his-own-git
description: Kev pushes to git himself over SSH from his terminal, never switch
  remotes to HTTPS or push on his behalf
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_f78c349f-8b45-4dff-a725-a983f672f1f0
---

On 2026-11-28 an agent session changed his dotfiles remote from SSH to HTTPS and pushed with gh credentials after an SSH push failed from the agent's Bash shell. Kev was furious, "NO don't change it from SSH jfc... I will push. GIVE ME THE FUCKING INSTRUCTIONS."

**Why:** He has pushed over SSH from this machine thousands of times. The agent's Bash shell is not his interactive terminal, it has no SSH agent identity loaded and no askpass available for passphrases, so SSH auth fails inside it. That is a sandbox limitation, not broken auth on his system. A previous session had recorded the wrong conclusion ("push works only via gh HTTPS") which reinforced the mistake.

**How to apply:** Never change his git remote URLs. Never push for him. When a push is needed, leave the commits or working tree ready, hand him the exact commands, and he runs the push. Treat any SSH failure from an agent shell as sandbox context, do not diagnose his system as broken and do not "fix" auth. Related [[dotfiles-stow-repo]].
