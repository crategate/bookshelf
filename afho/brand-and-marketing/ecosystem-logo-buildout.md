---
name: ecosystem-logo-buildout
description: 2026-10-12 BUILT + GUI-verified (NOT deployed) — ecosystem-logo
  placements: Authority-page Squads badge, BuiltWith 4 tiles (Helius mark+
  nameplate, Solana-with-Anchor linked sub-row, PAIR-FLEX responsive 4/2/1
  after the wrap bug), staking-slot swap when disconnected, footer Jupiter
  chip, Oracle SPYx pane, desk-banner explorer pills BUILT; Records BLOCKED
  (no tx sigs in data + concurrent edit); logo-sourcing provenance traps
metadata:
  type: project
---

Third wave of the 2026-10-12 ecosystem-logo session (after
[[tx-result-modal-system]] and [[wallet-logo-placement-decision]]); kev gave
the go item-by-item. All app/-local, GUI-verified, NOT yet deployed (rides
next web-dist). My files typecheck clean but the tree's build gate ended RED
from the other session's WIP ([[parallel-sessions-shared-repo]]).
Connected-state layout code-verified only (can't sign in the test browser).

**Shipped:**
- **Authority page**: big boxed Squads lockup reusing the homepage
  built-with-tile/built-with-logo classes, sized to a 96px logo
  (`.authority-squads*` in FeaturePage.css), centered between the lede and
  the Mint-authority row, whole badge → docs.squads.so.
- **Built With = 4 tiles**: Raydium (ticker), Solana (ticker) + linked
  sub-row, Squads, Helius. Anchor is NOT a 5th pane: big Solana lockup,
  then the Anchor badge + "with Anchor" as ONE link → anchor-lang.com/docs
  (`.built-with-sub` is an `<a>`); the Solana tile's own stretched link
  moved to solana.com/docs, closing the old logo-links-to-wrong-docs
  mismatch. Helius: NO public lockup exists (helius.co /brand /brand-kit
  /press are parked-domain stubs; docs repo asset paths 404) → sun mark +
  "Helius" nameplate in the site mono (`.built-with-nameplate`), links
  https://docs.helius.dev/.
- **Responsive 4/2/1 = two-tier pair flex, NO wrap** (see
  [[flex-wrap-phantom-line-bug]] + [[never-css-grid-use-flex]]): tiles in 2
  fixed `.built-with-pair` wrappers; pairs column <640 (stacked) / row ≥640
  (2×2) / outer row ≥1024 (4 across). Verified by fresh reloads at
  375/820/1030/1280. The original flex-wrap + calc-basis version was
  GENUINELY broken (3+1 at all wide widths, singles at tablet, fresh loads
  too) — kev called it; engine wrap bug confirmed, not a CSS typo.
- **BuiltWith placement**: renders in the STAKING slot when no wallet
  connected, bottom position when connected, never twice (LandingPage
  conditional on `connected`). Disconnected order DOM-verified live.
- **Footer**: "AFHO on Jupiter" pill chip between logo and address →
  jup.ag, purple-keyed like the tx-modal Solana button. FLAGGED: post-vrfd
  flip copy to "Verified on Jupiter" + swap deep-link (code comment marks
  the spot in SiteFooter.tsx).
- **Oracle page**: glass pane below the states table — SPYx badge +
  breaker-source copy phrased "At launch the halt layer reads SPYx's
  on-chain pools" (true while the devnet breaker is inert); SPYx link →
  backed.com. (`.oracle-source` in FeaturePage.css.)
- **Desk success banner BUILT** (was stated-not-built): the bare "View
  transaction" link is now the tx-modal branded pills (SolscanMark +
  SolanaMark, `.desk-banner.success` flex row + `.desk-banner-links`),
  cluster-aware via deployment.json using the exported `explorerUrls()`.
  Wallet-gated → code-verified only.

**Logo-sourcing provenance traps (all caught by vision-checking fetched
bytes — ALWAYS view before shipping a logo):** GitHub org-search guesses
were wrong twice: "HeliusDev" is a random person's org (real = the
`helius-labs` org avatar, orange sun mark), and `armaniferrante`'s avatar
is an anime character (real Anchor badge = anchor-lang.com's own
`/icons/anchor.png`, found by grepping their homepage HTML; /img/ and
/favicon.* guesses 404'd). Jupiter: neither GitHub org avatar nor CoinGecko
would verify (jev 0.38, indecisive) — canonical =
`https://static.jup.ag/jup/icon.png`, the URL Jupiter's OWN token API
(lite-api.jup.ag/tokens/v2/search) serves for JUP. SPYx badge via CoinGecko
search API (coin id `sp500-xstock`, /large/ variant of the thumb URL).
simple-icons has no solscan/helius. Assets in app/public/: helius-logo.png,
anchor-logo.png, jupiter-logo.png, spyx-logo.png — bundled locally like
Raydium/Solana.

**Records page BLOCKED twice over (account-links row NOT built):** (1) the
DATA has nothing explorer-linkable — records.json rows are daily metric
snapshots with NO tx signatures and NO addresses (the vault fields are
BALANCES, not accounts); day-level tx proof needs a keeper change
(record-day.ts capturing crank/settle sigs). (2) Records.tsx was being
live-edited by another session — stayed off the file entirely;
`accountUrls(address, cluster)` is exported from TxResultModal.tsx and
waiting for whichever session takes it.

Also skipped per kev ("the link tasks were meant for another session,
ignore that work here"): Features-dropdown / wallet-bar / wallet-menu link
tasks. For the record, Records already sits in the Features dropdown.

Verification evidence: gui-test-screenshots/ t4 (1280 4-across) t5 (820
2×2) t6 (authority badge) t7 (oracle pane) t8 (footer chip) t9 (final row
w/ Helius nameplate + Anchor badge); 375px stack proven by DOM geometry.
See [[frontend-tasks-use-gui-testing]] for the IAB resize/capture
flakiness + fresh-load-per-width verification recipe.
