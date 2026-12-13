---
name: tx-result-modal-system
description: 2026-10-12 BUILT + GUI-verified — branded TxResultModal replaces
  every alert() in stake/freeze flows (explorer buttons w/ hand-drawn logos, red
  failure variant, refresh-not-refire decision) + positions re-sorted
  freezeable-first then date
metadata:
  node_type: memory
  type: project
  originSessionId: sess_71f4c139-21c9-42e8-a7f4-316b6df81348
---

Shipped 2026-10-12 (app/ only, build gate green, GUI-verified via temp
harness; NOT yet deployed — rides the next web-dist).

**Architecture:** `context/TxResultProvider.tsx` (mounted inside
ChainDataProvider in main.tsx, wrapping BrowserRouter) exposes
`useTxResult()` → `reportTx({ kind, headline, signature?, detail? })`; one
modal instance answers app-wide. `components/TxResultModal.tsx` renders it;
`components/BrandIcons.tsx` holds the explorer marks. Replaced ALL alert()
calls in Positions.tsx (freeze, claim-all, unstake, exit-all) and
StakeForm.tsx. The offer desk's sticky success banner was left alone (already
branded, never used alert). StakeForm's zero-amount alert dropped as dead
code (submit disabled + inline PenaltyReveal already state the rule).

**Success variant:** green "TRANSACTION CONFIRMED" kicker, headline,
signature + copy row (reuses CopyAddress), two pill buttons — "View on
Solscan" and "Solana Explorer", each wearing its own mark as inline SVG.
Cluster suffix is AUTO from deployment.json (`cluster !== mainnet*` →
`?cluster=devnet` etc.) so mainnet launch needs zero changes.

**Failure variant:** red border + redPulse, dark-red gradient pane, BIG
single-line glowing "TRANSACTION FAILED" (1.7rem / 0.06em tracking — first
pass at 1.3rem wrapped to two lines and read small; caught only by
screenshot review), raw error in a monospace box, refresh-first advice copy
("...check that nothing landed before you sign again"), Dismiss + red
Refresh page button. Failures that landed with a signature still show the
explorer buttons (that's how you inspect landed-but-failed).

**Refresh+refire decision (kev asked, my call delivered, no pushback yet):**
NO refire button — after reload the wallet must reconnect/re-sign anyway, so
"refire" means persisting intent and auto-prompting a signature on page load
(the phishing-page pattern; kev is audit-conscious) plus double-fire risk
from stale params. Plain `window.location.reload()` button = the middle
ground. Revisit only if kev asks again.

**Logo sourcing facts:** Solscan is NOT in simple-icons and solscan.io HTML
sits behind a Cloudflare challenge; favicon.ico IS fetchable (16/32/48px) —
mark = teal ring (#00E8B5) broken at 4-5 o'clock w/ diagonal tail + purple
center dot (#C74AE3), sampled exactly, hand-drawn as vector. Solana mark =
simple-icons monochrome path + manual #00FFA3→#DC1FFF gradient.

**Helper exports (2026-10-12 PM):** TxResultModal.tsx now exports
`explorerUrls(signature, cluster)` and `accountUrls(address, cluster)` —
shared deployment.json-cluster-aware link builders (devnet param auto,
mainnet bare). First consumer: the offer-desk success banner's branded
pills; next: the Records account-links row once its blockers clear
([[ecosystem-logo-buildout]]).

**Positions sort (same session):** freezeable cards first, then
entryTradingDay DESC (newest first — my reading of "sort by date"; one-char
flip to asc if kev wants oldest). "Freezeable" = the card's Freeze-button
predicate (claimsOpen + vested + !isFrozen + !freezeEnded + freezeParams),
implemented as ONE shared `isFreezeable` helper used by both sort and button.
REFINED 2026-10-20 into a 3-tier sort (kev's ask): tier 0 freezeable / tier 1
other unfrozen / tier 2 bonds+frozen, entryTradingDay DESC within tiers
(`tierOf` helper next to isFreezeable in Positions.tsx; unfrozen includes
freeze-ended and market-closed liquid stakes; a VESTED bond is tier 0 — Bond
badge + Freeze button on top).
so they can never drift — deliberately broader than kev's literal "not
frozen or bond" (also excludes freezeEnded, hides the lift when claims
closed). Supersedes the 10-03 unfrozen-first sort in
[[freeze-lockup-feature-design]]. Exit-all now also reports final success
with the last signature (was silent); its failure headline reads
"Exit-all stopped at position #N".

Verification: temp unlinked route + kev's already-running 5173 dev server,
screenshots in workspace-root gui-test-screenshots/ — see
[[frontend-tasks-use-gui-testing]] for the updated harness workflow.
