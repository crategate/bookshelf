---
book: kev
chapter: machine-and-tools
audience: shop
imported_from: zcode memory store 1796605398936-c765e3b1-c20d-492c-9927-9bac0178e3-add1bd9570d3e86f, zcode memory store default-7901ac0070fc067d, zcode memory store jobhunt-bef113cfcf9999ff, zcode memory store power-packs-remix-acb1b3add27cbd1a, zcode memory store testy-token-292fe30c97ab47b3
imported_on: 2026-12-11
---

# machine and tools

The machine, dotfiles, editors, harnesses, and their traps.

Imported on 2026-12-11. Facts are as of the dates stated inside each piece.

## Pieces

- [nvim-kill-swap-recovery](nvim-kill-swap-recovery.md): super+q hard-closes foot and takes unsaved nvim buffers with it, swap dir path, verified headless recovery recipe
- [jev-mcp-zcode-setup](jev-mcp-zcode-setup.md): Jev MCP (typesafe.ai judgment tools) installed at user scope for ZCode; where everything lives and how to maintain it
- [zcode-cli-lost-input-recovery](zcode-cli-lost-input-recovery.md): /compact eats trailing prompt text; where ZCode CLI stores transcripts/input queue locally and how to recover or avoid losing a message
- [nvim-undo-autosave-fix](nvim-undo-autosave-fix.md): Kev's nvim (kickstart, ~/dotfiles) undo bug — auto-save TextChanged + conform format_on_save interleaved formatter undo states; fixed 2026-11-07, residual format_on_save...
- [simply-conserve-ss-15a1-hardware](simply-conserve-ss-15a1-hardware.md): Verified hardware facts for Kev's SimplyConserve SS-15A1-WiFi-BLE smart socket (his unit is Tuya CB2S / Beken BK7231N, other runs T1-2S-NL / BK7238) and the open...
- [dotfiles-stow-repo](dotfiles-stow-repo.md): mbp-dts dotfiles repo state after 11/27/26 stow restructure and security cleanup, per-app packages, secrets convention
- [web-search-fallbacks](web-search-fallbacks.md): WebSearch MCP rate-limits (429) in this workspace; DuckDuckGo HTML via web_reader is the working fallback; Agent-tool subagents also break here, do web research directly
- [zcode-mcp-server-registry](zcode-mcp-server-registry.md): ZCode MCP servers register in ~/.zcode/cli/config.json (jev = local stdio python script); `zcode mcp list` just launches the Electron desktop app
