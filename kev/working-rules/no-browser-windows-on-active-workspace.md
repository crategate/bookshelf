---
name: no-browser-windows-on-active-workspace
description: kev's rule 2026-11-29, never pop headed browser windows on his
  active sway workspace, test headless first
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_3e5e51ff-51f1-4b22-a5a8-2d98a74e0fc5
---

While perf-testing AFHO with repeated headed Playwright launches, windows
flashed on kev's active workspace every few seconds and he was angry about it
("is there a way to NOT open a fucking browser window every 4 seconds").

**Why:** He works in a focused sway session, the box is his daily driver.
Repeated window flashes interrupt him even when they close quickly.

**How to apply:**
- Default to HEADLESS Playwright runs for all screenshots and CPU sampling.
- Real-GPU headed runs are sometimes needed (headless = software rendering,
  inflates compositor costs). Before any headed run, ask or get explicit
  approval for ONE run. Then: `swaymsg workspace <scratch>` to switch view,
  launch, restore with `swaymsg workspace <previous>` in the same Bash block
  so focus always returns even on failure.
- Never add sway `for_window` redirect rules with unanchored regex like
  `app_id="firefox"`, it matches `firefox-esr` and `firefox-default` too and
  can kidnap kev's OWN browser windows to the scratch workspace. Remove any
  such rules immediately after use.
- Hidden-workspace windows are NOT rendered by sway: measurements taken
  while the window is on a non-visible workspace are invalid (Firefox
  throttles to near 0%, misleadingly good). Visibility-check via
  `swaymsg -t get_tree` mid-run if the number matters. See
  [[afho-frontend-perf-architecture]].
