---
name: nvim-undo-autosave-fix
description: Kev's nvim (kickstart, ~/dotfiles) undo bug — auto-save TextChanged
  + conform format_on_save interleaved formatter undo states; fixed 2026-11-07,
  residual format_on_save interleave known
metadata:
  node_type: memory
  type: project
  originSessionId: sess_cc9b420e-6d40-4efb-a5f7-fbf246f1c951
---

Kev's Neovim is kickstart.nvim-based: `~/dotfiles/nvim/.config/nvim/init.lua`
(symlinked from `~/.config/nvim`), lazy.nvim, plus custom plugins
(codecompanion w/ gemini, mcphub, mcp-diagnostics), auto-session, autopairs,
and conform.nvim with `format_on_save = { lsp_format = 'fallback' }`.

**2026-11-07 undo bug (fixed):** `u` seemed dead unless double-tapped quickly.
Root cause: the `auto-save.nvim` spec had `trigger_events = {'InsertLeave'}` at
the lazy spec top level (silently ignored), so defaults applied —
`{'InsertLeave','TextChanged'}`. `u` fires TextChanged → 135ms-debounced
`silent! write` → BufWritePre → conform format_on_save → formatter edits became
new undo states on top of the undo. Double-tap beat the debounce window. Fix:
pass `trigger_events = {'InsertLeave'}` through `setup()` in a `config`
function, then `off()`/`on()` to re-register (the plugin registers autocmds at
source time with defaults, before lazy applies opts). Change left **uncommitted**
in `~/dotfiles` as of 2026-11-07.

**Residual:** format_on_save still adds one undo state per insert-exit when the
formatter changes anything. If Kev reports undo still "noisy", offer to remove
the `format_on_save` block (manual `<leader>f` stays). Also noticed but not
acted on: tokyonight AND solarized colorscheme plugins both load (solarized
wins), and the mason stylua binary is a broken symlink.

**Why:** his earlier "fixed" commit was a no-op file move — the option was
never actually applied, so placement-level config bugs in his dotfiles can lurk
for months and erode trust.

**How to apply:** for any nvim misbehavior, verify empirically with headless
runs (`nvim --headless` + `redir`, `defer_fn` timers, `feedkeys`) instead of
trusting config reads — that's what pinned this down in minutes. Env context in
[[kev-dev-environment]].
