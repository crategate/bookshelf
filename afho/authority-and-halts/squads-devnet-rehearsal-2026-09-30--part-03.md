---
name: squads-devnet-rehearsal-2026-09-30--part-03
description: rotate-authorities; (3) gate: EXPECTED_AUTHORITY + EXPECTED_CALENDAR =
metadata: node_type: memory type: project originSessionId: sess_ddc5988a-3801-4c96-9a9d-00d554cbe770
part_of: squads-devnet-rehearsal-2026-09-30
part: 3 of 5
---
  rotate-authorities; (3) gate: EXPECTED_AUTHORITY + EXPECTED_CALENDAR =
  3iLqKFND… anchor run check-authorities; (4) svps (new crank idl) + MANUALLY
  rsync buyer/src/squads.ts to VPS + set BASE_MINT=2eQm78DN… in BOTH
  buyer/.envs (PC one still old — comment says sync-buyer auto-sets it) +
  restart VPS keeper/announcer units; (5) optional read-only wire pre-flight:
  buyer/src/verify-ix-tmp.ts sims (should go green once authorities = vault);
  (6) VPS exercises: yarn squads run SQUAD=3YG9… IX=bounty-usd USD=750000
  (= $0.75 raw), then IX=keeper NEW=8wUK…, IX=halt-pools A=0 B=0,
  IX=rotate WHICH=… TO=8wUK… ×4, check-authorities between.
- **UI/Backpack = the chosen approve/execute route (2026-09-30):** while the
  VPS only-buyer-0-lands mystery is open, the reliable split is CLI proposes
  (VPS propose always worked) + devnet.squads.so UI approves/executes.
  Backpack import of a member key: export base58 on the VPS
  (`node -e "const k=JSON.parse(require('fs').readFileSync('keys/buyer-0.json','utf8'));console.log(require('bs58').encode(Uint8Array.from(k)))"`),
  Backpack → import account → switch network to devnet → connect to
  devnet.squads.so (hosted UI dies 2026-10-01; then public client /
  backup.v3.squads.so). Executing needs just ONE member wallet once
  approvals hit threshold. NOTE: a Backpack sim failure on execute was REAL
  (the isSigner wirefire — [[trade-days-live-and-set-keeper]]) — don't
  assume wallet/network config when the stored ix itself is broken.
- **Gotcha (bit kev 09-30 night): `rotate-authorities` WHICH=all does NOT
  include the calendar** - calendar is `enabled: WHICH === "calendar"` only,
  so a default rotate-to-vault leaves market_calendar on la.json while
  amm/staking/crank sit on the vault -> squad holiday/tz proposals approve
  fine but EXECUTE fails with crank 6003 ERR_INVALID_AUTHORITY (UI sim +
  Backpack fail the same deterministic way). Fix:
  `NEW_AUTHORITY=3iLqKFND... WHICH=calendar anchor run rotate-authorities`
  (signed by la.json = current holder). Once rotated, an already-3/3
  proposal (tx 19) becomes executable as-is via `yarn squads execute TX=19`.
- **Probe gotcha (V2 SDK):** `sq.getTransaction` returns the tx HEADER only —
  the wrapped instruction lives in a separate account:
  `sq.getInstruction(getIxPDA(txPda, tx.instructionIndex, progId)[0])`.
- **09-30 late — tx 7 ALSO dead (stale VPS script):** kev's re-proposal after
  the wirefire fix STILL stored only 1 key — the VPS was running the OLD
  composer (md5 030882…: no RPC banner, no isSigner fix). Cause: his shell
  kept the pre-edit svps function — **zsh does NOT hot-reload functions;
  `source ~/.zshrc` or a fresh terminal after any svps edit** (rsync -u can
  also skip on mtime skew). Fixed file then pushed + VERIFIED: md5
  9102ace43b5ee0e71b5878c5a78c88e3 on both sides, banner grep = 1. RITUAL:
  before trusting any VPS squads run, the FIRST output line must read
  `squads CLI — RPC …` — if it's absent, stop (stale file). tx 7 was also
  proposed with USD=720000 (not the same-value 750000) — moot, it needs
  Reject along with tx 2–6. The UI grouping tx 7 under "Invalid DateTime"
  is COSMETIC: date headers come from the same unreliable devnet
  signature-history lookups as gotcha 1 — never chase that header. NEXT:
  Reject tx 2–7 → VPS propose (banner check first) → UI approve ×3 +
  execute — the execute sim should now pass, since the missing authority
  account was the entire execution failure.
- **BASE_MINT / per-mint-PDA gotcha (09-30, old-chain root cause):**
  buyer/.env BASE_MINT drives the CLI's PER-MINT PDAs (amm_state, staking
  pool); bounty_config + market_calendar are GLOBAL (mint-independent) —
  which is exactly why crank/calendar phases executed fine while
  amm/staking proposals failed amm ConstraintHasOne 2001 with
  Left=squad-PDA/Right=vault: the ix targeted the previous launch's
  amm_state, whose authority was the Ms PDA from an earlier mis-rotation
  (nothing can EVER sign as the Ms PDA — such rotations are permanent
  orphans). sync-buyer-config was retired with the bot and NOTHING writes
  BASE_MINT now (the "[auto]" comment was a ghost) — set it in BOTH .envs
  after every launch/rebuild. The CLI's propose now prints
  `targets: <pubkeys>` + the derived-from BASE_MINT — read it before
  approving anything.
- **Boundary (kev cancelled a home-side run):** squad ops run ON THE VPS —
  the member wallets "are on the vps from the buyer scripts". Local key
  files match byte-for-byte (same pubkeys), but home stays hands-off on
  squad signing; home only reads (status/find) and funds by address.
- **2026-10-01 KEEPER SLOT RESET by the relaunch (why VPS bount-test-watch
  threw UnauthorizedCaller 0x1770 on every amm day-flow op):** the Sep-30
  relaunch re-initialized amm_state with keeper = la.json (8wUKTo4J…), while
