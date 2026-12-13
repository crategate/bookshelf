---
name: trade-days-live-and-set-keeper--part-04
description: Squads CLI in buyer/ (2026-09-27):** `yarn squads …` (buyer/src/squads.ts,
metadata: node_type: memory type: project originSessionId: sess_ddc5988a-3801-4c96-9a9d-00d554cbe770
part_of: trade-days-live-and-set-keeper
part: 4 of 4
---
- **Squads CLI in buyer/ (2026-09-27):** `yarn squads …` (buyer/src/squads.ts,
  dep @sqds/sdk@2.0.4) drives the multisig with the buyer wallets as member keys
  — find/status/propose/approve/execute/run, protocol ixs composed raw from IDL
  discs (halt-pools/tz/holidays/cpmm-pool/sol-usdc-pool/keeper/rotate +
  bounty-usd). CRITICAL: targets the **V2 program SMPLecH…pos4G6…** (what
  devnet.squads.so + public-v3-client use; Ms layout keys[] @ offset 58) — the
  V3 program (@sqds/multisig) is NOT on devnet; mainnet V3 squads will need a
  V3 path added. 2026-09-30: send() hardened to effect-verified retries + the
  live squad/rehearsal state moved to [[squads-devnet-rehearsal-2026-09-30]].
- **2026-09-27 decisions:** ONE ops squad for all 4 authorities; AFHO will NOT
  adopt Arca/NYSE extended hours (classic bells frozen at init, no setter —
  playbook §2/§6b + ORACLE-MIGRATION-PLAN banner updated); set-timezone grew
  --dst-start/--dst-end (moved-DST-months case); set-cpmm-pool grew
  RAYDIUM_POOL/PROGRAM/AMM_CONFIG env overrides (deployment.json is the
  front-end's file — don't hand-edit for rotations).

- **Squads V2 wirefire (2026-09-30): addInstruction DROPS isSigner-flagged
  keys** — proposals composed with the vault marked isSigner store WITHOUT the
  authority account and can never execute (CPI fails NotEnoughAccountKeys;
  Backpack/UI sim shows the same). Compose every protocol ix with ALL keys
  isSigner:false (the program injects the vault sig via invoke_signed +
  key_index_map). Diagnosed by parsing the raw MsInstruction account. Dead
  proposals needing UI Rejects: tx 2–7 on squad 3YG9dSoD… (tx 7 was proposed
  with a STALE VPS script after the fix — see
  [[squads-devnet-rehearsal-2026-09-30]]); composer fixed + verified on the
  VPS (md5 9102ace…) by then.
- **VPS signing mystery RESOLVED (2026-09-30):** "only buyer-0's txs ever
  land from the VPS" was the member-pinned-approve CLI bug — @sqds/sdk
  pinned member/creator = the client wallet's pubkey, so buyer-1/2 approve
  ixs were malformed on-chain and never landed while byte-identical home
  sends (built with the right member) landed instantly. With the per-member
  squadsClient fix, buyer-1/2 approvals land first-try from the VPS; the
  UI/Backpack approve route is no longer required.
- kev boundary (stated twice 2026-09-30): don't run squad ops for him from
  home — the point is testing HIS commands; diagnostics/sims/funding ok.

Related: [[switchboard-shutdown-oracle-migration]], [[bounty-authority-wallet-mismatch]]
