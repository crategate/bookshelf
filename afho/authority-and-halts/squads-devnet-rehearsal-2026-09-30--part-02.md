---
name: squads-devnet-rehearsal-2026-09-30--part-02
description: The squad:** `3YG9dSoDfWZKuJJJFdo37r2oYeKvo6AtRDNpaTQgi29V`, threshold
metadata: node_type: memory type: project originSessionId: sess_ddc5988a-3801-4c96-9a9d-00d554cbe770
part_of: squads-devnet-rehearsal-2026-09-30
part: 2 of 5
---
- **The squad:** `3YG9dSoDfWZKuJJJFdo37r2oYeKvo6AtRDNpaTQgi29V`, threshold
  **3-of-5**, vault `3iLqKFNDvESgmjRQatJhsbhoYvnkeUZTRAevZL68Kv9V`. Members =
  buyer-0..3 (EYr96…/EoVkL…/4YpJv…/2MhPR… — the current key set) + AAyh8w…
  (kev's Backpack wallet; approved tx 1 via the UI). The FIRST squad
  (5ggK…hzyB, 4-of-5, members = the LOST old buyer keys + la.json) is dead —
  its member keys no longer exist anywhere.
- **kev rotated ALL FOUR authorities onto this vault in one go** (not the
  phased plan) — amm/staking/crank-bounty/calendar now sit on 3iLqKFND…;
  only squad proposals can move them back. la.json is hands-off until the
  rotate-backs execute.
- **Wallets funded 2026-09-30 (TWICE):** all 4 buyer wallets hit 0 SOL —
  first the never-funded key set, then AGAIN after the fresh launch flow
  reclaimed them (buyer-0 keeps a ~0.09 remainder). Symptom both times:
  fee-payer can't pay → nodes drop the tx → web3's 30s
  TransactionExpiredTimeoutError. Refilled 0.5 SOL each from la.json
  (4vt4XpSs…, then 3BvNM8hP… for wallets 1–3). RULE: the launch flow's
  reclaim DRAINS the buyer wallets — refuel before squad ops. They are
  squad SIGNERS only, never used for buys (see
  [[afho-buyin-holdings-management]]).
- **Gotcha 1 — Helius devnet signature lookups LIE:**
  getSignatureStatuses(searchTransactionHistory:true) returned NOT FOUND for
  a tx that actually landed (the first propose = squad tx 1 exists
  on-chain). NEVER conclude "didn't land" from a signature lookup — verify
  the on-chain EFFECT (proposal exists / approved list / status) instead.
- **Gotcha 2 — devnet RPC intermittently DROPS submitted txs** even when
  funded (attempt 2: propose ✓, approve buyer-0 ✓, approve buyer-1 dropped).
  Confirmation timeouts ≠ failure; effect-check, then retry.
- **CLI hardening (buyer/src/squads.ts):** send() now does effect-verified
  retries — fresh blockhash each attempt, confirmTransaction via the
  blockhash/lastValidBlockHeight+30 expiry strategy (no fixed 30s guess),
  then probes the on-chain effect (proposal created / member in approved
  list / status=executed); 3 attempts; a late-landing duplicate fails
  benignly inside the Squads program (second approve/execute rejected — fee
  only). Plus creator-balance preflight in propose, loadWalletsStrict
  everywhere (never silently create keys), MEMBER=auto for find, generated
  stub wallet for read-only paths, and an IX=bounty-usd USD=<raw> builder
  (crank-authority exercise op, same wire as set-bounty-usd).
- **09-30 EVENING — THE REHEARSAL WAS BRICKED + RESET IN PROGRESS:** the four
  authorities had been rotated to 3YG9dSoD… = the MULTISIG PDA (authority
  index 0), NOT the vault 3iLqKFND…. Squads V2 index-0 proposals can only
  carry squads-program instructions (enforced at add_instruction AND execute)
  → the squad can neither exercise those authorities nor rotate them away
  (rotate needs a Ms-PDA signature on our programs — forbidden). IRRECOVERABLE
  without a program upgrade (jev 0.90 + source-verified); old deployment
  ABANDONED. kev chose the full fresh-chain re-test. THREE CLI bugs found in
  buyer/src/squads.ts (all fixed on PC, VPS sync PENDING kev): (1) @sqds/sdk
  pins member/creator = client-wallet pubkey → every approve ix demanded
  wallets[0] (EYr96G9) as signer, so other members' approvals failed on-chain
  (the "dropped" txs); fix = per-member/creator squadsClient. (2) Stored
  proposals lacked the vault-signer account — Squads V2 rebuilds the CPI from
  STORED keys (never inserts the vault; invoke_signed seeds only), and every
  target op takes authority at accounts[0]; fix = authorityIx prepends
  vault(isSigner) at index 0. (3) staking SetAuthority declares its Signer
  #[account(mut)] → ConstraintMut unless vault stored isWritable (rotate
  WHICH=staking passes signerMut=true). Old squad tx 1–6 are inert garbage
  (old crank program + no vault account; tx 2–6 were five duplicate
  bounty-usd proposes from the failed attempts, tx 6 briefly at 2/3 after a
  home-side diagnostic approve) — ignore/Reject in UI.
- **Fresh-chain state (set up by agent, kev drives the rest):** crank
  redeployed at NEW ID 2qsD9Hx4euBa1fqSmT7Tktq321iC6GU9Tch7c6iqMaz7
  (frees bounty_config/market_calendar PDAs; repinned in Anchor.toml,
  constants.rs, idl_spec.rs, buyer/src/squads.ts); staking upgraded IN PLACE
  (the owed penalty fix shipped); new mint claimed 2eQm78DN39TzMsGvnWTBo8rXY4o7fWiS9dUyN6pNarzK;
  new buy wallet EuFDjbhXfE8KrkqLqaq6gtSGtMQJUmzzDuFVdttmvECS funded 180
  USDC + 0.1 SOL; USDC_TO_LP=1000 (la.json only had 1866 USDC) and
  BUYER_WALLET_KEY set in consolidated .env. LAUNCH NOT RUN (kev: "I will do
  it"). KEV'S RUNBOOK: (1) anchor run launch; (2) rotate to the VAULT:
  NEW_AUTHORITY=3iLqKFNDvESgmjRQatJhsbhoYvnkeUZTRAevZL68Kv9V anchor run
