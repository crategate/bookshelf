---
name: solana-tx-debugging-gotchas
description: Wire-level Solana tx debugging facts — read FULL logs for the
  AnchorError block (account + Left/Right), anchor constraint error codes,
  base58 inner-instruction data, innerInstructions group shape, Squads V2
  MsInstruction raw layout
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_ddc5988a-3801-4c96-9a9d-00d554cbe770
---

Learned 2026-09-30 debugging the Squads rehearsal executes:

- **Read the FULL program logs, never just the tail.** Anchor programs log
  `AnchorError caused by account: <field-name>. Error Code: <Name>. Error
  Number: <n>. Error Message: …` followed by `Left:` / `Right:` — for
  has_one that is the account's stored field vs the passed account, which
  pinpoints wrong-target instructions instantly (the tail-3 lines only show
  "failed: custom program error 0x…"). Anchor constraint codes: 2000
  ConstraintMut, 2001 ConstraintHasOne, 2002 ConstraintSigner, 2003
  ConstraintRaw, 2004 ConstraintOwner, 2005 ConstraintAddress;
  program-specific errors are 6000+.
- **getTransaction RAW inner-instruction data is base58-encoded** (web3.js
  does NOT decode it) — `Buffer.from(i.data).toString('hex')` prints ASCII
  garbage that looks like on-chain data corruption; it is just the base58
  text of the real bytes. Outer compiledInstructions data is base64 and
  decodes fine.
- **meta.innerInstructions shape:** an array of GROUPS
  `{index: <outer ix position>, instructions: [...]}` — not a flat
  instruction list. On v0 messages, compiled ix `.accounts` needs
  Array.from, and pubkeys resolve via
  `message.getAccountKeys({accountKeysFromLookups: meta.loadedAddresses})`.
- **Squads V2 MsInstruction account layout (raw parse):** [8-byte account
  disc][32 program_id][u32 key count][n × (32 pubkey + 1 signer + 1
  writable)][u32 data len][data]. The SDK sets the vault's signer flag
  itself on store. When an execute CPI fails NotEnoughAccountKeys, parse the
  stored account with this — a stored key is missing (the isSigner wirefire,
  see [[trade-days-live-and-set-keeper]]).

- **PDA collision diagnosis ("Create Account: account Address {…} already in
  use", 2026-10-02):** System Program `invoke [2]` inside a program's logs =
  the ix is creating an account; "already in use" = that PDA is permanently
  occupied in THIS program's namespace (no close path in AFHO programs). Which
  PDAs move with what: mint-keyed seeds (amm_state, pool, vaults, metrics…)
  rotate with a new MINT keypair; the crank's globals (market_status,
  market_calendar, bounty_config, halt_state, bounty_vault) are keyed to the
  CRANK PROGRAM ID ONLY — mint rotation does nothing for them; only a new
  program keypair (new namespace) frees them.
- **Anchor hex error codes in SIMULATION failures are unnamed** (client only
  name-maps parsed AnchorErrors): decode by hand — 0x1773 = 6003 =
  ERR_INVALID_AUTHORITY (anchor customs are 6000+index; registry in
  crank constants.rs / the IDL error list).
- **Program key rotation mechanics (2026-10-02):** archive
  target/deploy/*-keypair.json (NEVER delete — needed + upgrade authority to
  `solana program close` orphans later); `anchor build` regenerates missing
  keypairs but does NOT reliably sync references — hand-edit Anchor.toml
  [programs.<cluster>], declare_id! in each anchor lib.rs, and the NATIVE
  crank's `pub const ID` in constants.rs (never auto-syncs, no declare_id!),
  then rebuild (regenerates target/idl → TS clients + app addresses).
  Non-repo pinners: buyer/src/squads.ts consts, useDashData fallbacks,
  alt-sheet tests, VPS keeper/announcer (svps + restart after
  deployment.json rewrite).
- **solana-test-validator resumes a stale ledger and IGNORES --bpf-program
  args** ("--bpf-program argument ignored, ledger already exists" in its log,
  programs silently missing/wrong-era). Wipe test-ledger/ before booting a
  validator for a fresh program set. Also: localnet tests need explicit
  ANCHOR_PROVIDER_URL=http://127.0.0.1:8899 (Anchor.toml [provider] cluster
  = devnet swallows `anchor test`; repo AGENTS.md Commands documents it).

Related: [[squads-devnet-rehearsal-2026-09-30]]
