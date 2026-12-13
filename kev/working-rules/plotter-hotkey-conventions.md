---
name: plotter-hotkey-conventions
description: Kev's standing hotkey rules for Plotter — Alt+<key> for all
  chart-marking tools, never shadow browser Ctrl/Cmd shortcuts
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_539be26d-78c8-439b-93be-f2d8240a9dcc
---

In Plotter (a web app used in Brave and standard browsers with extensions):
- Every drawing tool that makes a mark on the chart uses an `Alt+<key>` chord (`Alt+T` trendline, `Alt+F` fib retracement, `Alt+Shift+F` fib timezone, `Alt+M` measure, `Alt+X` harmonic XABCD).
- Never bind browser-owned `Ctrl`/`Cmd` shortcuts (`Ctrl+T`, `Ctrl+F`, `Ctrl+W`, `Ctrl+N`, `Ctrl+D`, `Ctrl+R`, `Ctrl+P`, `Ctrl+S`, `Cmd+Y`, etc.) or common extension chords (`Ctrl+Shift+L`, `Alt+Shift+D`).
- Keep universal edit commands (`Mod+Z`, `Mod+Shift+Z`/`Ctrl+Y`, `Mod+C`, `Mod+X`, `Mod+V`, `Delete`/`Backspace`, `Esc`), only calling `preventDefault()` when the app actually handles them.

**Why:** Kev explicitly set this rule on 2026-12-08 after pushing back on shadowing browser shortcuts in Brave and settling the tool convention as `Alt+<key>` for anything that marks the chart (mirroring TradingView).
**How to apply:** When adding any new drawing tool (horizontal line, ray, channel, brush, text, etc.), bind it to `Alt+<key>` in `src/hotkeys/keymap.ts`, verify it does not collide with `TAKEN` in `src/hotkeys/keymap.test.ts`, and match via physical `event.code` for macOS Option compatibility. Related: [[plotter-project-goals]].
