---
book: afho
chapter: testing-and-debugging
audience: shop
imported_from: zcode memory store testy-token-292fe30c97ab47b3
imported_on: 2026-12-11
---

# testing and debugging

Localnet harness, transaction debugging, devnet rate limits.

Imported on 2026-12-11. Facts are as of the dates stated inside each piece.

## Pieces

- [localnet-test-harness-gotchas](localnet-test-harness-gotchas.md): Localnet validator/test-harness gotchas — stale test-ledger resumes and IGNORES --bpf-program args; pre-existing tsc noise in staking.test.ts; alt-suite's ancient crank...
- [raydium-devnet-429-misc-2026-09-26](raydium-devnet-429-misc-2026-09-26.md): Raydium devnet UI/API is chronically unreliable (09-25-26 indexer outage; 11-12-26 REQ_TX_VERSION_ERROR blocks all UI swaps on devnet) — pool itself is fine; UI-less...
- [solana-tx-debugging-gotchas](solana-tx-debugging-gotchas.md): Wire-level Solana tx debugging facts — read FULL logs for the AnchorError block (account + Left/Right), anchor constraint error codes, base58 inner-instruction data...
- [zip-grep-pipefail-gotchas](zip-grep-pipefail-gotchas.md): Two shell traps proven by test while building web-dist.sh — zip -r MERGES onto an existing archive, and `cmd | grep -q` under pipefail false-fails via SIGPIPE
