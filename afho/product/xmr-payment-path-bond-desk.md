---
name: xmr-payment-path-bond-desk
description: XMR payment path for the bond desk — 2026-10-03 assessment
  delivered (USDC-credit relay recommended, zero program change); kev's go
  pending, nothing built
metadata:
  node_type: memory
  type: project
  originSessionId: sess_cb7a9304-0bab-48fa-98e0-1ace36723d59
---

kev wants the bond desk to accept Monero "for political reasons" (privacy-coin alignment), "if it's not too much lift"; he specified XMR must convert to USDC for the protocol like the SOL path does. 2026-10-03: assessment delivered via Explore + raydium skill + jev. NOTHING BUILT, go pending.

Load-bearing architecture facts (full exploration):
- Desk = `amm` program: `offer_claim` (USDC) / `offer_claim_sol` (buyer lamports → wSOL ATA → CPMM swap on pinned SOL/USDC pool → USDC, fail-closed vault-delta recheck, offer_claim.rs:528-583). Every claim ends in USDC 80/10/10 vault split + `staking::create_amm_position` CPI (AFHO never touches buyer wallet).
- STRUCTURAL INVARIANT: no instruction can create a bond without concurrent in-program buyer-signed payment; NO admin/OTC issue path exists. The 2026-10-01 audit rests on this.
- UI: /offer-desk = live desk (AmmPage.tsx + OfferLists.tsx + useOfferClaim.ts, ClaimCurrency 'usdc'|'sol'); /bond-desk = marketing-only.
- Verified externally 2026-10-03: NO wXMR SPL on Solana with liquidity (WXMR on other chains ≈ zero volume); Serai has NO confirmed mainnet (announced lineup BTC/ETH/DAI/XMR, Solana only in third-party repos); Kraken US still trades XMR/USD — public ticker (no key, ~$556, ~$2.7M/day notional) = quote source + off-ramp.

RECOMMENDED (jev choose 0.97): USDC-credit relay — desk-side VPS watcher (keeper-daemon pattern; view-only monero-wallet-rpc with spend key cold off-box; pruned monerod ~50GB or remote-node tradeoff) detects buyer XMR at 10 confs (~20 min) → sends buyer USDC from a CAPPED float → buyer signs the NORMAL offer_claim. Zero program change / no re-audit / kev holds XMR sovereignly. Quote = lot USDC cost ÷ Kraken index × ~1.02 buffer, ~30-min validity; buyer must claim same session (sheet rolls nightly); on-chain stays an ordinary USDC claim so screener optics untouched. Fastest v0 for the political signal: publish XMR address + manual quotes first, watcher after.

REJECTED (with reasons, don't re-propose): `desk_issue` ix (jev high-risk 2.65/4 — first-ever no-payment issuance = insider-mint/keeper-compromise surface, needs dedicated re-audit); custodial wXMR + pinned Raydium pool (nothing exists to pin, kev would be sole LP of thin pool, KYC custodian — jev TRUE 0.92 it defeats the political purpose); NOWPayments-style processor (custodial, settles to kev not buyer, off-message). If credible wXMR/Serai ever ships: `offer_claim_sol` + `set_sol_usdc_pool` pattern is the clone template. Monero can NEVER be verified/swapped in-program (opaque chain) — the conversion must happen off-chain before the program.

**2026-10-05 gaps-review: recommended DEFERRING the whole XMR path pre-launch** (zero demand signal; ship the USDC-credit relay post-launch only if anyone asks — the desk is USDC-native at launch). Consumes launch attention disproportionate to demand. kev's call, nothing changed on disk.

Related: [[afho-launch-plan]], [[buyer-screener-optics]], [[user-kev-sol-launcher]].
