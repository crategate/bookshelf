---
name: dotfiles-stow-repo
description: mbp-dts dotfiles repo state after 11/27/26 stow restructure and
  security cleanup, per-app packages, secrets convention
metadata:
  node_type: memory
  type: project
  originSessionId: sess_f78c349f-8b45-4dff-a725-a983f672f1f0
---

Kev's dotfiles repo github.com/crategate/mbp-dts was PUBLIC with a live Gemini API key in pushed history (commit 86c683c) until 2026-11-27, when it was flipped PRIVATE (reversible via `gh repo edit crategate/mbp-dts --visibility public`). The Gemini key was deleted from `~/.zshrc.local` on 11/28 per Kev ("idk what that even is i don't use gemini"), no rotation needed, though the value remains in old git history if the repo ever goes public again, scrub with git-filter-repo first. The DeepSeek key never entered git. His VPS root IP, the svps deploy function, and the funded-squads-keys commentary were never committed and live only in gitignored local files, `~/.zshrc.local` (vps alias, svps) and `~/.zshenv.local` (DeepSeek key). Repo convention, `*.local` is gitignored, never put secrets in tracked files. These two files get copied to new machines by hand.

Restructure 2026-11-27: per-app stow packages (sway, zsh, bash, nvim, foot, rofi, flameshot, fastfetch, git, tmux, script, misc), each package mirrors home layout. Bootstrap = clone to ~/dotfiles and run ./install.sh (stows with --restow, moves Debian stock .bashrc/.zshrc aside). Old root-.config stow layout is gone, hypr/i3/nvim-manual/wlsunset source and dauth-* wifi captures are untracked but still on disk and in git history. Kev's actual keybinds (he set them himself 11/28, Print key was not to his taste), $mod+Shift+s = flameshot gui, $mod+Shift+f = flameshot full to ~/Pictures, $mod+Print = grim, daemon autostarts via `exec flameshot`.

Push is SSH (git@github.com) and works fine from his terminal. Agent shells must never push or touch the remote, see [[kev-pushes-his-own-git]].
