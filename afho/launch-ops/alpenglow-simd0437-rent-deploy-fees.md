---
name: alpenglow-simd0437-rent-deploy-fees
description: 2026-10-21 — Alpenglow live but consensus-only ($0 deploy savings);
  SIMD-0437 rent cuts are what lower deploy costs (5,080 lamports/byte current);
  AFHO 3-program mainnet deploy = 6.58 SOL, formula inside
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_c1a1287b-73ea-4766-b28c-99c18bb16182
---

Solana fee facts verified 2026-10-21 (kev asked "how much did Alpenglow lower my deployment fees" — answer: nothing; misattribution corrected):

- **Alpenglow** activated mainnet 2026-10-21, epoch 1064 (~1:54 PM UTC): Tower BFT → Votor/Rotor, finality 12.8s → ~150ms. Consensus ONLY — solana.com/upgrades/alpenglow: "the SVM, transactions, programs, and fees stay the same", "fee mechanics are untouched". Only new fee = 0.8 SOL/epoch VAT (SIMD-0357), validators-only.
- **SIMD-0437 Reduced Rent** is what actually cuts deploy costs (solana.com/upgrades/reduced-rent): 2-yr-exempt lamports/byte 6,960 → 6,333 (epoch 1028, 2026-09-03) → **5,080 CURRENT** (epoch 1033, ~2026-09-11, −27%) → 2,575 step 3 upcoming (−63%) → 1,322 → 696 final target (−90%). No auto-refund: existing accounts keep excess lamports; programdata rent recoverable only by closing the program.

**Deploy-cost formula** per program: `(so_bytes + 45 + 128) × rate` lamports (45 = programdata account overhead, 128 = rent base) + ~0.001 SOL executable accounts + ~0.005 SOL chunked-writer tx fees; buffer-account rent is transient (refunded at finalize); rent is a deposit but effectively sunk.

AFHO stripped mainnet repo, Oct-15 build (amm 702,456 B / crank_oracle 160,912 / staking 431,264 — sizes predate the Q64.64 port, recheck after): old rate 9.018 SOL → current **6.582 SOL** (2.44 SOL ≈ $250 saved @ ~$104/SOL) → step 3 would be 3.336 SOL (another 3.25 SOL). Framing given to kev: real but small vs the $5–6k LP plan — don't let it inflate the LP budget.

Related: [[mainnet-deploy-repo-split]], [[halt-drill-readiness-2026-10-15]] (Q64.64 port owed to mainnet repo).
