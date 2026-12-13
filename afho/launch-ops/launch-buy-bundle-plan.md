---
name: launch-buy-bundle-plan
description: 2026-09-29 BUILT + DEVNET-VERIFIED — launch-bundle.ts replaced the
  VPS buyer: one Jito bundle [create CPMM → 3% buy (0.18×USDC_TO_LP) → 6×5M
  stake lots → tip]; fund-launch/burn-lp stay outside (sequence unchanged);
  STAKE_LOCK_DAYS=90 + mainnet Jito path still need kev
metadata:
  node_type: memory
  type: project
  originSessionId: sess_acf6d994-2701-426d-9524-db04d1d46930
---

**BUILT 2026-09-29 (kev gave the go) — the buyer repo is retired from the flow.** `scripts/launch/launch-bundle.ts` is a step of `anchor run launch` (replaces create-pool in the STEPS): on mainnet ONE Jito bundle `[create CPMM + deposit (startTime 0) → buy-wallet swap → 6×5M stake lots → tip]`, all-or-nothing; on devnet/localnet the same txs sequential with explicit status.err checking (the 09-25 lesson). `scripts/lib/jito.ts` carries sendBundle/getBundleStatuses/tip-accounts (+ local bs58 encode/decode — pnpm never exposes transitive bs58).

**What shipped (differences from the earlier proposal):**
- Mint/supply NOT in the bundle — `fund-launch` (the 80/20 supply tx) stays a normal step before it; kev asked to keep the launch sequence exactly as-is otherwise: `… fund-launch → launch-bundle → set-pools → check-authorities → burn-lp` (burn-lp is NOT in-bundle; it remains the final step).
- Stakes ARE in the bundle (stronger than the "next block" proposal): 6 lots × 5M (positions 0–5, index-PDA'd), `STAKE_LOCK_DAYS=90` **placeholder — kev must confirm the lock length before mainnet**.
- Buy = **0.18 × USDC_TO_LP** (kev's spec; solves ~15% of the pool AFHO side ≈ 3% of supply, minOut floor fixed at 30M). USDC_TO_LP stays the ONE knob; buy scales mechanically. `BUYER_SUPPLY_PCT`/sync-buyer/TOTAL_USDC all deleted.
- TWO wallets only: launch wallet (Anchor.toml provider; USDC ≥ USDC_TO_LP, pays tip 0.01 SOL default / JITO_TIP_SOL) + buy wallet (`BUYER_WALLET_KEY` in .env, base58 or JSON array, FRESH — no prior stake positions or the script refuses; needs 0.18×L USDC + ~0.03 SOL). Hard preflights with exact numbers before anything sends; buy-wallet AFHO ATA created idempotently by the launch wallet.
- `prep` = mint-create + pool PDA + buy-wallet funding sheet (no buyer/.env, no svps step). `sync-buyer-config.ts` deleted; svps zsh function no longer rsyncs buyer/ (dotfiles/zsh/.zshrc); buyer/ repo left on disk untouched — only live tool in it is the standalone `yarn squads` multisig CLI.
- Devnet e2e GREEN same day (sandbox copy at /tmp/afho-e2e, temp mint, USDC_TO_LP=300 — scale-invariant): pool EJMKqpgV…, buy tx 3r6SzZmj… → 30,443,813 AFHO, stake tx 28MHdJMm… → exactly 30M staked / 443,813 dust. open_time verified fine: startTime 0 + same-block swap works (the 09-25 6000 race does not reproduce in-bundle).

**Still open:** kev to confirm STAKE_LOCK_DAYS=90; provision the REAL mainnet buy wallet (fund + .env); the mainnet Jito submission mechanics (sendBundle + tip tx) are lifted from the buyer's proven code but untested live — exercise at Phase 0 or accept. Disclosure copy (/authority, announcer): "dev bought 3% in the launch block, staked in 5M lots, LP burned same launch" (see [[buyer-screener-optics]], [[afho-buyin-holdings-management]]).
