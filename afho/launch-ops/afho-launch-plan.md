---
name: afho-launch-plan
description: AFHO launch economics — 2026-09-29: buy = 0.18 × USDC_TO_LP (≈3% of
  supply) inside the launch bundle; USDC_TO_LP is the ONE knob; mainnet liquidity
  $5-6k (2000/2500 is devnet-only)
metadata:
  node_type: memory
  type: project
  originSessionId: sess_a9b1249c-ca3f-4fed-ad55-b61eb2b40b9e
---

AFHO (testy-token) launch plan as of 2026-09-15. Devnet testing uses a $2,000 USDC / 200m-token (of 1b supply) Raydium CPMM pool; the mainnet launch will seed **$5,000–6,000 USDC** — the user corrected that 2000 is a devnet-only amount. Buyer targets ~5% of total supply across 5 wallets.

Numbers (Raydium curve, 0.25% fee, 200m tokens in LP): 5% of supply costs ≈ one-third of the seeded USDC — $668 @ $2k pool, $1,671 @ $5k, $2,005 @ $6k. Current `TOTAL_USDC=690` was calibrated to the devnet $2k pool (buys 5.12%); for mainnet it must rise to ~$1,700–2,000 for the same 5%. Sniper headroom: $500 landing ahead on a $5k pool raises the 5% cost to ~$1,838 — budget ~+10%. SOL costs (landed txs only; failed attempts pay nothing): ~0.10 SOL priority fees for 5 swaps + Jito tips (0.001 SOL base/wallet, escalating per retry; 0.01–0.05 realistic under mainnet competition) → fund wallets 0.15–0.25 SOL each. Funding mechanics: the funder (`solana config get` keypair or FUNDER_KEYPAIR) idempotently tops up each buyer wallet's USDC share + SOL_PER_WALLET_LAMPORTS at `npm run start`; each wallet then self-pays its swap fee, priority fee, and tip (funder is never on the hot path). Default SOL_PER_WALLET_LAMPORTS=0.1 is thin once tips escalate — raise to 0.2 for launch day; `npm run reclaim` sweeps leftovers back to the funder.

Mainnet launch day: paid Helius RPC planned — free tier's 10 RPS caused the 429 total failure of the first devnet run; Laserstream gRPC is included in paid tiers. Entry-style constraint: see [[buyer-screener-optics]].

**2026-09-18 — one-source buy sizing implemented (replaces the manual TOTAL_USDC≈pool/3 rule):** the protocol repo's `.env` is now the single source — `USDC_TO_LP`/`AFHO_TO_LP` (the create-pool seeds) + `BUYER_SUPPLY_PCT` (**default 3**, per the 3%+2% split recommendation, see [[afho-buyin-holdings-management]]). `anchor run sync-buyer` (chained in prep) derives `TOTAL_USDC` = exact constant-product solve for the target % of the pool's AFHO side (+2% fee/margin) and auto-writes `EXPECTED_QUOTE_SEED_RAW`/`EXPECTED_BASE_SEED_RAW` (satisfying the mainnet quoting fallback). On the VPS, `npm run start` now runs `preflightAndConfirm` first: reads the funder's live USDC/SOL, computes wallet shortfalls + fee/tip budget (Jito tips + 0.05 SOL margin), prints the full plan, EXITS with exact deficits on shortfall (no prompt, nothing sent), waits for ENTER when sufficient (`NO_PROMPT=1` skips). Flow: change pool amount in ONE place → sync-buyer → svps rsync → start.

**Why:** the spend targets and pool sizes live in the user's head and .env, not the repo; the one-source flow exists so a stale TOTAL_USDC can no longer silently mis-size the mainnet buy.
**How to apply (2026-09-29 rewrite):** the buyer path is gone. Set `USDC_TO_LP` in the protocol .env — the launch bundle derives the buy (0.18 × it) and hard-preflights both wallets' balances. Fund `BUYER_WALLET_KEY` accordingly (numbers printed by `anchor run prep`). History below describes the retired 5%/3% buyer flow.
