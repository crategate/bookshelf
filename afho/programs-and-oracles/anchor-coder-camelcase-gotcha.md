---
name: anchor-coder-camelcase-gotcha
description: anchor Program camelCases IDL account names for the coder —
  coder.accounts.decode("BountyConfig") fails, use
  program.account.bountyConfig.fetchNullable
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_550cd92a-67cf-484b-b88d-8c1179fe4d98
---

In @coral-xyz/anchor 0.31.x, `new anchor.Program(idl, provider)` transforms the IDL before handing it to the coder: account struct names get camelCased (`BountyConfig` → `bountyConfig`). Direct `program.coder.accounts.decode("BountyConfig", data)` therefore throws `Account not found: BountyConfig` even though the raw IDL JSON and the on-chain discriminator both use the PascalCase name.

**Why:** `BorshAccountsCoder.accountDiscriminator()` looks up `idl.accounts.find(acc => acc.name === name)` against the *transformed* idl, and the namespace keys/decode names are camelCase.

**How to apply:** In consolidated-testy-token scripts (and anywhere else), fetch typed accounts via `(program.account as any).bountyConfig.fetchNullable(pda)` (returns decoded object or null) instead of raw coder decode. Verified 2026-09-17 against devnet crank_oracle. See also [[afho-launch-plan]].

**Second gotcha (2026-10-02, freeze UI — systemic misdisplay):** BorshAccountsCoder-decoded **u64 fields come back as BN objects, not numbers** — every `field !== 0` check lies (`BN(0) !== 0` is true, so a zero u64 reads as "set"). Symptom: all staking positions displayed as frozen because frozenUntilDay=BN(0) passed `!== 0` (pills on bonds, "Freeze ended" on fresh stakes, freeze button never eligible, state flipping at the open-bell day roll). Fix pattern: coerce at the decoder boundary — `Number(v?.toString?.() ?? 0)` — and never compare BN-valued fields against JS numbers. Related: [[freeze-lockup-feature-design]].
