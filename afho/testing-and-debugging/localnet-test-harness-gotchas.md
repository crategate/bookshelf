---
name: localnet-test-harness-gotchas
description: Localnet validator/test-harness gotchas — stale test-ledger resumes
  and IGNORES --bpf-program args; pre-existing tsc noise in staking.test.ts;
  alt-suite's ancient crank const
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_8c6be39c-0d42-489d-a049-84c51d1407bc
---

Learned 2026-10-02 running the freeze e2e suites on a local validator:

- **`solana-test-validator` RESUMES an existing ledger and silently ignores
  `--bpf-program` args** — first log line says `--bpf-program argument
  ignored, ledger already exists`. Symptom: programs "deployed" but wrong
  addresses/old layouts (e.g. 305-byte StakePosition vs 315 expected,
  RangeError in BorshAccountsCoder), or a program missing entirely. FIX:
  `fuser -k 8899/tcp; rm -rf test-ledger` before every boot — a leftover
  ledger from any earlier session poisons the run.
- **tests/staking.test.ts carries ~12 PRE-EXISTING tsc errors** (accounts-literal
  TS2353s) — ts-mocha transpiles without typechecking so they never surface;
  only arity/ArgsTuple errors after an instruction-signature change are REAL.
  Don't chase the old ones as new breakage.
- **tests/alt-sheet-validator.ts + alt-sheet.test.ts pin the ancient crank ID
  `DVqxnBUD…`** (pre-rotation era) in their boot args and CRANK_ID const —
  known-stale on the freeze branch, unfixed; update before next alt-suite run.
- `anchor test` resolves [provider] cluster = devnet (faucet 429s) — run
  suites directly with `ANCHOR_PROVIDER_URL=http://127.0.0.1:8899
  ANCHOR_WALLET=~/.config/solana/id.json yarn run ts-mocha … tests/<file>.ts`
  (also in AGENTS.md + the Anchor.toml notes).
- Freeze-suite position trap: the pre-existing suite CLOSES position 0
  (unstake test) — new describe blocks must stake their own fresh positions,
  not assume index 0 exists.

Related: [[freeze-lockup-feature-design]], [[program-key-rotation-devnet]]
