---
name: wallet-logo-placement-decision
description: 2026-10-12 BUILT + GUI-verified (NOT yet deployed) — WalletMark
  (connected wallet's logo via adapter.icon) on the FIVE signature buttons only;
  per-card triggers stay clean per jev noise verdict; GlitchText single-span +
  react-ui WalletIcon bare-img traps noted; full icon-size audit table inside
metadata:
  node_type: memory
  type: project
  originSessionId: sess_71f4c139-21c9-42e8-a7f4-316b6df81348
---

kev proposed (2026-10-12) the connected wallet's logo on EVERY action
button, asked if too noisy; after the jev assessment (noise 7-8/10 for
every-button; unanimous for signing-moments-only) he approved: "lets keep
the noise down and only use the icon on buttons that are big moments and
signatures sent to the wallet." Shipped same day, build gate green.

**What shipped — `components/WalletMark.tsx`** reads
`useWallet().wallet?.adapter.icon` (`icon: string` is a REQUIRED Adapter
interface field in @solana/wallet-adapter-base, so every adapter exposes
one; same URL the wallet modal + connected button already render, so it
auto-swaps Backpack/Phantom/Solflare). Renders nothing until a wallet is
selected (desk's "Connect wallet to buy" stands alone, no gap) and
self-removes `onError` if the icon URL fails. Decorative: alt="",
aria-hidden. Wired into exactly five buttons: Stake submit 16px, desk Buy
selected offers 18px (the Apple-Pay checkout read, strongest one), Collect
All Claims 16px, freeze-modal "Freeze N days" + exit-all-modal "Confirm:
exit everything" 14px (shared exit-all-confirm-button class covers both).
Per-card Freeze/Exit and the Exit-All opener stay clean — one mark per
flow at the point of commitment.

**Traps proven:** GlitchText wraps ALL letter spans in ONE outer span, so
flex+gap on .buy-button sits between icon and the whole wrapper (making
the button flex does NOT shred the letter-split — verified before wiring).
Flex-centering rules: `.wallet-mark` + host selectors in components.css;
the buy-button's own flex rule lives in AmmPage.css with its other styles.
Bonus property discovered: disconnected landing shows the Connect prompt
instead of StakeForm, so visitors with no wallet see zero signature
buttons at all.

**react-ui WalletIcon trap (2026-10-12 PM):** `WalletIcon` from
wallet-adapter-react-ui renders a bare UNCLASSED `<img src={adapter.icon}>`
with no size constraint — it blows up to the icon's intrinsic size
(Backpack's is huge) and overflows any button. Stock buttons only look
right because Button.js wraps icons in a sized
`<i class="wallet-adapter-button-start-icon">` (styles.css sizes the
wrapper's img). NEVER use WalletIcon outside that wrapper — use WalletMark
(the casualty was the other session's AfhoWalletButton; fixed live, see
[[activity-page-the-tape]]). Full placement audit same day, all green:
WalletMark 16 stake/collect, 18 buy, 14 modal confirms; explorer pills 18
(modal) / 14 (desk banner); activity rows SolscanMark 13; footer Jupiter
16; oracle SPYx 44; authority Squads 96; BuiltWith 56/46(mark)/18(sub).

**GUI verification:** temp /wallet-preview route rendering the five real
button classes, `select(wallets[0].adapter.name)` on mount — selection
WITHOUT connect already exposes adapter.icon (no popup; autoConnect only
fires at provider mount, not on later select). Screenshot confirmed all
five icons left-of-label, centered, sized 16/14/18
(gui-test-screenshots/t3_wallet_mark_buttons.png). Harness deleted, tree
grepped clean, final build green. Side effect to remember: select()
persists `walletName` to localStorage — cleared it from the IAB test
browser after; also Solflare injects a promo iframe in extension-less
browsers (right side, didn't obstruct).

See [[ecosystem-logos-authority-taste]] for the general rule + backlog and
[[tx-result-modal-system]] for the explorer-logo buttons.
