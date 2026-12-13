---
name: activity-page-the-tape--part-02
description: How to apply:**
metadata: node_type: memory type: project originSessionId: sess_8385a988-d6bc-4394-b147-a9e3a0a8a3a3
part_of: activity-page-the-tape
part: 2 of 2
---
**How to apply:**
- web3.js 1.98 + Helius: `getTransaction` with `encoding:'jsonParsed'`
  CRASHES its own superstruct validation (accountKeys objects); default
  json encoding has TWO runtime shapes — legacy decomposed
  (accountKeys + instructions with programIdIndex) vs v0 compiled
  (staticAccountKeys + compiledInstructions with Buffer data); keys may be
  PublicKey instances. lib/activityDecode.ts normalizeInstruction tolerates
  all shapes — copy it, don't re-derive.
- Signature universe = wallet sigs MERGED with AFHO ATA sigs (incoming
  transfers never mention the wallet pubkey). Failed txs dropped at the
  signature stage; batches of 25 sequential getTransaction against
  free-tier 429s; "Load older prints" pages deeper. Raydium-program txs
  classify as DEX fills and hide behind the same toggle as transfers.
  Old-instance history is correctly invisible (program-ID + mint filter).
- GUI wallet harness (extends [[frontend-tasks-use-gui-testing]]):
  app/src/guiTestWallet.ts registered DEV-only in main.tsx as
  window.__guiWallet; connect(pk) from browser JS = connected wallet with
  no extension; read-only (sendTransaction throws). Verified
  tree-shaken from prod dist by grep "GUI Test Wallet". eventemitter3
  v4/v5 typing mismatch worked around by casting the constructor.
- Records sticky thead trap: ResizeObserver default box is CONTENT-box,
  so the stuck-state padding shrink never fired it and the thead parked
  21px low (caught in GUI pass). observe(el, {box:'border-box'}) + rAF
  re-measure on the stuck toggle.
- Solscan links + SolscanMark reuse from [[tx-result-modal-system]];
  cluster param from deployment.json. Buyer devnet wallet
  EuFDjbhXfE8KrkqLqaq6gtSGtMQJUmzzDuFVdttmvECS is the richest GUI-test
  tape (launch buy + 30M stake + freeze + settle + swaps; ~121 USDC,
  72,425 AFHO, 8 positions, 6 protocol prints) — connect it via
  `?gui=<pubkey>` (see [[iab-gui-testing-traps]]).
- 2026-11-04: useWalletActivity rewritten from the epoch-counter state
  machine to a useInfiniteQuery (pages carry their own merged-sig queue +
  before-cursors; AbortSignal replaces the epoch guard; progress streams
  via an onProgressRef setter wired in an effect). WalletActivityState
  interface unchanged so Activity.tsx didn't move. GUI-verified on the
  buyer wallet (first page, classification, "That is the whole tape."
  exhaustion footer). Part of [[frontend-state-mgmt-assessment-2026-11-04]].
- Wallet-trigger fix (2026-10-12 PM, kev: "icon way too big, overflows
  the button" + drop thick weight): AfhoWalletButton had used react-ui's
  `WalletIcon` directly — it renders a BARE UNCLASSED `<img>` (no size
  constraint → intrinsic size, huge). Fixed with `<WalletMark size={16}/>`
  (component carries an explanatory comment). Trigger themed
  violet-accent-distinct per jev 0.94 (kev: wallet button may stay
  distinct if on-theme): bg-elevated, 1px rgba(211,0,249,0.4) border,
  SF Mono 400 (react-ui ships 600 + 48px height AND line-height — override
  BOTH or the 48px line-height leaks on a 34px button), gap .5rem, glow
  hover; rules scoped to `.afho-wallet-dropdown .wallet-adapter-button-trigger`
  in components.css so the theme travels with the component (Activity.css's
  height-only override removed). Verified icon-state live thanks to
  leftover localStorage walletName (selected-not-connected shows "Connect"
  + icon); computed geometry (16×16 inside 34px) + screenshot t10.
- 2026-10-13 RESTYLE (kev notes): rows flattened to max 2 lines — big
  date/time stacked left (1.12rem mono), one-line ellipsis detail, event
  tag + amount + tx right; SOL leg folded into the detail line; mobile =
  "when when tx" / "event detail afho" areas with inline date+time.
  Glyphs: stake ▼ unstake ▲ collect ✦ settle ✓ bond ⧗ sent ↗ received ↙
  swap ⇄; freeze keeps Snowflake; position/protocol bare. Kind colors
  also drive a 2px left-edge accent per row (dim, lights on hover) plus
  static text-shadow glows; sheet = tinted glass; bar carries the neon
  hairline. Ambient color = STATIC radial-gradient wash on the shell.
  Animated fx-blobs were swapped out during a GUI-session scare; the real
  culprit was the IAB webview OCCLUDING — rAF fully frozen while timers,
  evaluate and screenshots still work, so every Playwright click times
  out on actionability while React itself is fine (dispatchEvent flips
  state). Occlusion workarounds: fresh tabs.new() restores screenshot
  capture; synthetic clicks + geometry probes carry interaction checks;
  report the caveat honestly. DEV-only error sink window.__errs (main.tsx
  DEV block) captures runtime errors the automation browser console
  hides; verified tree-shaken from prod alongside the harness.
