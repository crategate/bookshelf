---
name: iab-gui-testing-traps
description: IAB browser automation traps in this repo's GUI passes (screenshot
  coords, glitch-animation actionability timeouts, wedge recovery)
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_2f0c19b7-d298-4182-8ccb-7e464a00f14f
---

IAB (ZCode in-app browser) automation traps hit during the 2026-10-24 exit-all GUI pass:

- `tab.screenshot({clip})` coordinates are DOCUMENT coords, not viewport — add `window.scrollY` to `getBoundingClientRect()` before clipping, or you capture the wrong region (bit twice).
- The capture pipeline wedges after ~1-2 screenshots per tab ("still completing after timeout" then "activity capture failed for guest"); recovery = close tab + fresh tab + make the FIRST command the screenshot. Full-viewport (no clip) screenshots time out where clip ones succeed.
- Playwright `click()` never passes actionability on this app: page-wide infinite glitch animations keep elements "unstable" → 3s timeout every time. Escape hatch that works: `locator.evaluate(el => el.click())` (same DOM event, React handlers fire) plus read geometry via evaluate for coordinate `cua.click`.
- `cua.scroll` / `dom_cua.scroll` also timed out once the tab degraded; `el.scrollIntoView` inside evaluate is the reliable scroll.
- Harness wallet flow: "Select Wallet" modal → GUI Test Wallet, then `window.__guiWallet.connect('<pubkey>')` re-emits 'connect' and the provider picks the new key (reload wipes provider selection; reconnect via evaluate only works after the modal select, or autoConnect re-runs it from localStorage). SIMPLER (2026-11-04): just navigate with `?gui=<pubkey>` — rev.ts auto-connects the harness adapter, no modal dance; full buyer-wallet pubkey for the richest tape = EuFDjbhXfE8KrkqLqaq6gtSGtMQJUmzzDuFVdttmvECS.
- Read `window.__errs` (DEV error sink in main.tsx) at the end of every pass — zero-setup console evidence.

2026-11-04 additions:
- `screenshot()` can fail with "browser screenshot activity capture failed for guest" on a healthy tab, repeatably (offer-desk + activity tabs) while SUCCEEDING on others (landing, records) — retry once after a short wait; if it persists, domSnapshot + `window.__errs` are the honest fallback evidence, state the caveat in the report.
- A11y-tree `img` ROLE ≠ an `<img>` tag: the supply chart is `[role="img"][aria-label="Liquid supply chart…"]`, so a selector built on `img[alt^=…]`] resolves to 0 despite the snapshot showing 'img "Liquid supply chart…"'. Build locators from role+aria-label when the snapshot names them that way.
- `locator.evaluate("el => ({…object…})")` serialized an object return as `{}` — return primitives (or JSON.stringify) from evaluate.
- IAB cua.scroll jumps are coarse (a 2400px scroll landed past the target; -1100 snapped to top) — for a specific element use evaluate `el.scrollIntoView({block:'center'})` … which itself no-op'd once on a degraded tab; if geometry matters, read the a11y tree's computed values (chart alt-text carries the plotted series numbers) instead of fighting scroll.

**Why:** these cost ~8 wasted tool cycles in one session; every future GUI pass here will hit the same walls.
**How to apply:** prefer domSnapshot + evaluate-click + ONE clip screenshot on a fresh tab per visual checkpoint. See [[frontend-tasks-use-gui-testing]].
