---
name: ecosystem-logos-authority-taste
description: kev (2026-10-12) loves crypto/Solana ecosystem logos on the site —
  "plugged in" + authoritative signal for a wallet-native audience; apply
  sparingly at commitment points, never repeated across list items
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_71f4c139-21c9-42e8-a7f4-316b6df81348
---

kev 2026-10-12: "I really love integrating logos from the crypto/solana
ecosystem players on the website. I think visually, it sends a 'plugged
in' and authoritative signal."

**Why:** his audience is wallet-native Solana degens; recognized marks
(Raydium, Solscan, Solana, the wallets themselves) borrow credibility the
young token doesn't have yet. Already earning it: Raydium logo on the nav
buy link, Solscan + Solana marks on the tx-result modal's explorer buttons.

**How to apply:** lean YES on ecosystem logos, but scarce — one mark per
flow at the point of commitment (money button / signing moment); never
repeat the same logo across list items or per-card buttons (repetition
turns signal into wallpaper; jev 7-8/10 noise on the every-button wallet
variant). Simple brand marks get hand-drawn inline SVG with exactly-sampled
colors (logo-sourcing facts in [[tx-result-modal-system]]); wallet marks
come free via adapter.icon ([[wallet-logo-placement-decision]]).
Logo-source rule (proven 2026-10-12): NEVER trust a GitHub org-search guess
without viewing the fetched bytes — fake orgs and personal avatars look
plausible in listings; prefer the project's OWN site assets / official
CDN / its own API (provenance traps + what shipped in
[[ecosystem-logo-buildout]]). Squares with his barely-there visual-taste
rule in [[user-kev-sol-launcher]] — when in doubt, fewer marks.

**Post-buildout state (all 2026-10-12):** only logos of infra ACTUALLY used —
fake-partnership walls are a scam tell he's conscious of. SHIPPED (see
[[ecosystem-logo-buildout]]): Authority-page Squads badge; BuiltWith Helius
tile (mark + nameplate, no public lockup exists) + Solana-with-Anchor
combined tile with its OWN docs links (anchor docs on the sub-row, Solana
docs on the tile) + pair-flex 4/2/1 responsive + BuiltWith moves into the
staking slot when no wallet; footer Jupiter chip (copy flip to "Verified"
post-vrfd flagged in code); Oracle-page SPYx/xStocks pane ("at launch"
phrasing); DESK SUCCESS BANNER pills BUILT. Records page BLOCKED:
records.json rows carry no signatures/addresses (vault fields are balances)
so day-level tx proof needs the keeper (record-day.ts) to capture sigs; the
account-links row also collided with another session's live edit of
Records.tsx ([[parallel-sessions-shared-repo]]); `accountUrls` helper is
exported + waiting. The Features-dropdown/wallet-bar link tasks were
cross-session noise (Records already sits in the dropdown). Wallet-modal
logos + nav Raydium button need nothing.

**Button-theming taste (2026-10-12 PM, after the activity wallet-trigger
fix):** "Theme the buttons appropriately for the project, but its good for
the wallet button to be distinct as long is its on theme" — i.e. project
buttons speak the site vocabulary (mono, weight 400, never thick 600,
neon-bordered, subtle glows) and ONE distinct control per page is welcome
if built from the same tokens. Chosen for the wallet trigger:
violet-accent-distinct (jev 0.94 over cyan-ghost-standard and stock
react-purple) — bg-elevated + --neon-purple border key, see
[[activity-page-the-tape]]. Also: always size-check EVERY icon added
against its host button (kev asked for a full re-audit after one
overflow); the audit table lives in [[wallet-logo-placement-decision]].
