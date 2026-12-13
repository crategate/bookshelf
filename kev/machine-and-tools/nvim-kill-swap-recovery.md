---
name: nvim-kill-swap-recovery
description: super+q hard-closes foot and takes unsaved nvim buffers with it,
  swap dir path, verified headless recovery recipe
metadata:
  node_type: memory
  type: project
  originSessionId: sess_08ba9e00-7f4d-42b9-838f-a3b502b9e793
---

Kev closes windows with super+q, which is `bindsym $mod+q kill` in ~/.config/sway/config (line 78 on 2026-12-06). foot 1.21 closes without a confirmation option, nvim dies with it, writes nothing, and the buffer survives only in a swap file under ~/.local/state/nvim/swap/ named from the full path with % separators. The E325 (R)ecover prompt gave him an empty buffer on 2026-12-06 while the swap was intact. Cause not determined.

**Why:** on 2026-12-06 a form answer existed only in a swap file after super+q, and recovery took many wrong turns to get right.

**How to apply:** if he reports lost nvim text, go to the swap dir first. Verified recipe on nvim 0.11.3, safe for his real swap files because it works on a copy: copy the swap to a temp dir, then `nvim --clean --headless --cmd 'set directory=/tmp/xyz//' -r <copy> -c 'w! /tmp/xyz/out.md' -c 'qa!'`. Plain `-es` without the directory override exits 2. Never rebuild text with strings, lines sit in reverse physical order in the swap, only nvim's decoder gives the true order and blank lines. An autosave on CursorHold fix was proposed 2026-12-06, applying it is not confirmed.
