---
name: kev-dev-environment
description: Kev's hardware/OS context — Apple Silicon Mac running Asahi Linux
  (aarch64 Debian, sway), DeFi background
metadata:
  node_type: memory
  type: user
  originSessionId: sess_2784ab5f-2558-4a14-87bc-ab39fc2e2a1b
---

Kev develops on an Apple Silicon Mac booted into **Asahi Linux**: aarch64
Debian, sway WM, zsh. `/dev/kvm` is present (KVM acceleration exists). No
macOS in the normal loop — iOS simulator is unavailable; EAS Build /
Expo Go / tunnel is the no-Mac story. Background is DeFi (Solana ecosystem);
React Native is the target of his current career move, so he's RN-rusty but
React-strong. Demo device is an **Android phone** (no iPhone mentioned);
for interview screenshares the phone appears on-desktop via scrcpy mirror.

Editor is **Neovim** (kickstart.nvim-based, config lives in the `~/dotfiles`
git repo, symlinked from `~/.config/nvim`; details in
[[nvim-undo-autosave-fix]]). Terminals are **foot** and **kitty**; tmux runs
with the default prefix; no keyd/kanata/xremap remapping daemons.

**How to apply:** Prefer browser-first Expo web workflows; don't assume
Xcode/Android Studio. He likes flat-vector, bold-color animation aesthetics
(see [[powerpacks-interview-project]] reference folder `animated-svgs/`).
