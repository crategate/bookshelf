---
name: raydium-sdk-v2-program-id-exports
description: raydium-sdk-v2 has NO MAINNET_PROGRAM_ID export — mainnet CPMM
  program/fee-acc are the top-level CREATE_CPMM_POOL_* constants; devnet lives
  under DEVNET_PROGRAM_ID
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_f6bf4875-1320-41ec-88c2-a175531479e8
---

`@raydium-io/raydium-sdk-v2` (0.2.62-alpha, installed in consolidated-testy-token) exports **no `MAINNET_PROGRAM_ID` object** — destructuring it is a TS2339 (found the hard way in create-pool.ts, 2026-09-17). Cluster-correct CPMM constants:

- **Mainnet:** top-level exports `CREATE_CPMM_POOL_PROGRAM` (`CPMMoo8L3F4NbTegBCKVNunggL7H1ZpdTHKxQB5qKP1C`) and `CREATE_CPMM_POOL_FEE_ACC` (`DNXgeM9EiiaAbaWvwjHj9fQQLAX5ZsfHyvmYUNRAdNC8`).
- **Devnet:** everything under `DEVNET_PROGRAM_ID.*` (its own CREATE_CPMM_POOL_PROGRAM `DRaycpLY…` and CREATE_CPMM_POOL_FEE_ACC).

Also: `Raydium.load({ cluster })` takes `"mainnet" | "devnet"` (not "mainnet-beta"), and `raydium.api.getCpmmConfigs()` follows the loaded cluster. Pattern in use: `const isMainnet = net.cluster === "mainnet-beta"` (from `resolveSolanaConfig()`) → pick the constant pair. Same for withdraw-lp.ts.

**How to apply:** any new Raydium CPMM script should follow create-pool.ts's cluster-aware selection; don't reach for a nonexistent MAINNET_PROGRAM_ID. See [[afho-prelaunch-audit-2026-09-17]] for where this pattern landed.
