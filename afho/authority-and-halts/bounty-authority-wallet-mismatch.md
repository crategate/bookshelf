---
name: bounty-authority-wallet-mismatch
description: "RESOLVED 2026-09-17: devnet bounty authority rotated id.json→la.json;
  launch chain hardened (check-authorities step). Root cause was initialize.ts
  hardcoding id.json + devnet RPC; vault funding needs no authority. KEEPER≠AUTHORITY
  facts (2026-09-26): VPS keeper never needs la.json — set_keeper→hot wallet is the
  mainnet flow; no set-keeper script exists yet"
metadata:
  node_type: memory
  type: project
  originSessionId: sess_550cd92a-67cf-484b-b88d-8c1179fe4d98
---

Diagnosed 2026-09-17 (devnet): `anchor run fund-bount` failed `0x1773` (6003) = CrankError::InvalidAuthority because devnet `bounty_config.authority` = `DQ6AdHxGRYsUE7q7AT8DDqSsfwzh4bFZAga1sFfyFLnT` (= `~/.config/solana/id.json`) while Anchor.toml's provider wallet is `la.json` = `8wUKTo4JPCv5aWjxigez2cSqRHX6ok7BUvCcUA2iHE9W`. **Root cause found: `scripts/initialize.ts` hardcoded `id.json` + public devnet RPC (would have hit devnet on a mainnet launch), and init-bounty.ts swallowed the "already initialized" error — bounty_config is program-global (seeds=["bounty_config"], NOT per-mint), so re-launches kept the old authority silently.**

**RESOLVED same day:**
- Rotated devnet crank-oracle authority → la.json (tx 2XXSSKKN…); all three authorities (crank/amm/staking) + amm keeper now = la.json, verified via new check-authorities step.
- `initialize.ts` now uses `AnchorProvider.env()` (one wallet source for all launch steps).
- `init-bounty.ts` verifies the on-chain authority invariant instead of swallowing errors.
- New `anchor run check-authorities` (scripts/check-authorities.ts) is the LAST step of `anchor run launch`; supports `EXPECTED_AUTHORITY=<multisig>` for post-rotation re-checks.
- `fund-bounty.ts` preflights the authority and prints the `solana transfer` alternative on mismatch.

- The bounty vault PDA `6JSuXmCMkeFXy5VscbhxuB7ioqdYjGAwD24wzgpixhY1` can be funded by ANY wallet via plain `SystemProgram.transfer` (no authority gate) — that's how the keeper's bounty_top_up refills (sells AFHO → SOL → transfer).
- `0x1776` (6006) = BountyExhausted is expected, not a bug, when vault < one payout + rent floor: payout = $0.50 (bounty_usd_raw 500000, +5%/yr from base_year 2026) ÷ SOL price, plus minimum_balance(1) ≈ 0.00089 SOL. Test harness (test_collect_bounty) drains the vault on purpose to exercise the refill loop.
- Wallet map (local keypairs → pubkeys): id.json = DQ6A…, la.json = 8wUK…, lotto-vault.json = J6J9SuxEfe9aiMLha7ERX3uQhHXaD4Y7bFkJYQGP4guR. crank_oracle program = HkA18DxZU3RSg2cJfC1vZEkkRmDnSWuXjHim2NXbao7U, bounty_config = 7t49p9CAqmkvJk4b7PmkskXckuBXYdr9NMjLa5SX1rkK, market_status = CUugGr25QqgZVLj5hV27WkmRRLE8v6MKrdPP39EscHAJ, pinned SOL/USDC pool = GoZmddUBTdiyRoGZSfxwX8p5ZNoVhDo42YN996JdDwoi.
- Watch item: keeper crank txs get a zero-headroom CU limit (21,160 = 610 oracle CPI + 20,550 crank) — if "Computational budget exceeded" ever shows up from the keeper, that tight limit is the place to add margin.

Related: [[afho-launch-plan]], [[user-kev-sol-launcher]].
