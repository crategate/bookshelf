---
name: program-key-rotation-devnet
description: Solana/Anchor program-keypair rotation — why mint rotation can't
  clear crank-global PDAs, how to diagnose "already in use"/0x1773 from raw
  logs, the never-auto-syncs crank const, and the scripted procedure
  (tools/rotate-program-keys.sh)
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_8c6be39c-0d42-489d-a049-84c51d1407bc
---

Why + how of rotating program keys for a clean-slate devnet instance (practice
runs kev does deliberately — he wants to be TAUGHT the process and drive it
himself; hand over commands, don't execute for him).

**Why rotating the MINT keypair alone can't work:** the crank-oracle's global
accounts (`market_status`, `market_calendar`, `bounty_config`, `halt_state`,
`bounty_vault`) are PROGRAM-scoped (seedless `find_program_address([seed], ID)`
— no mint in the seeds). Same program ID = same addresses forever (no close
instructions exist) → every re-init hits "already in use". amm/staking PDAs
(amm_state, pool, metrics, vaults) ARE mint-scoped — a new mint gives them
clean accounts even at the same program ID.

**Diagnosing from raw launch logs:**
- `Program 11111111111111111111111111111111 invoke [2]` = depth-2 CPI into
  the SYSTEM program = the ix is creating an account.
- `Create Account: account Address {…} already in use` = that PDA is
  permanently occupied in this program's namespace → new program ID is the
  only clean path.
- `custom program error: 0x1773` = hex 6003 = anchor custom error 6000+index
  (map against the IDL error list or the ERR_* registry in
  crank-oracle/constants.rs; 6003 = ERR_INVALID_AUTHORITY — that was
  init-calendar's exists-branch trying setHolidays signed by la.json against
  the multisig-held calendar). Simulation-failure logs are NEVER name-mapped
  by the TS client — only parsed AnchorErrors are.

**Rotation procedure (scripted as `tools/rotate-program-keys.sh`, documented in
project AGENTS.md):**
1. Archive `target/deploy/<prog>-keypair.json` (NEVER delete — `solana program
   close` needs the keypair later for rent recovery; upgrade authority =
   the deploying wallet). The keypair IS the program address.
2. `anchor build` regenerates keypairs but does NOT reliably rewrite
   references. FIVE pin sites: Anchor.toml `[programs.<cluster>]`,
   `declare_id!` in each anchor program's lib.rs (`anchor keys sync` covers
   these), and the crank's TWO never-auto-synced hand pins — `pub const ID` in
   constants.rs (runtime) AND `declare_id!` in `idl_spec.rs` (the never-deployed
   IDL-generation shim the anchor CLI extracts target/idl/crank_oracle.json
   from; a stale shim means EVERY rebuild re-emits the OLD address into the
   IDL — bit 2026-10-15, see [[halt-drill-readiness-2026-10-15]]);
   rotate-program-keys.sh seds both since 2026-10-15. Detection asymmetry:
   anchor.workspace/Anchor.toml-pin scripts (launch chain, keeper) are immune
   to IDL-address staleness; only explicit `new anchor.Program(idl, provider)`
   scripts (halt-drill class) read `idl.address` → derive old-instance PDAs →
   clean abort at authority checks. Eyeball `git diff` after.
3. Fresh mint = rotate `afho_token-keypair.json` too (prep/mint-create uses
   it). Preserve `first-mainnet-claimed-token-keypair.json` (mainnet vanity).
4. `anchor deploy` (provider wallet pays ~7 SOL for 3 fresh programs and
   becomes every init-paid authority) → `anchor run launch`.
- ENV/toml ref for the crank const is IMPOSSIBLE: the ID is compiled into the
  deployed binary (PDA namespace + wrong-address rejection); programs read no
  environment.
- Non-repo pinners after rotation: deployment.json (launch rewrites — but see
  the stakingProgram gotcha below), buyer/src/squads.ts consts,
  app useDashData hardcoded fallbacks, alt-sheet test CRANK_ID/validator args
  (stale since an older era), VPS keeper/announcer (svps + announcer RESTART).

**Drift rule (bit twice — Fzqz-class):** after any rotation, re-check
deployment.json fields whose ONLY writers live outside the launch chain.
`stakingProgram` was written solely by standalone pool-init.ts; amm-init (the
launch path) never wrote it → stale ID after EVERY relaunch (2026-10-02: baked
16 wrong claim-ALT keys + broke app staking derivation until fixed; amm-init
now writes it). Claim ALT FzpR9tbF… is reused/extended across instances — dead
keys are inert, cap 256.

**Mainnet note (kev's stance):** the real launch needs NO rotation — fresh
keypairs once, IDs forever. Only a Phase-0 recoverable rehearsal on the FINAL
program IDs would recreate the collision (clean redo = new IDs again), so
either accept in-place state or budget a redo rotation.

Related: [[freeze-lockup-feature-design]] (deployed instance state),
[[clean-slate-when-kev-says-new-instance]], [[dont-finish-kevs-tests-for-him]]
