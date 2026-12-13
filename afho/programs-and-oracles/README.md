---
book: afho
chapter: programs-and-oracles
audience: shop
imported_from: zcode memory store testy-token-292fe30c97ab47b3
imported_on: 2026-12-11
---

# programs and oracles

Program design, state encoding, oracle buildout and migration.

Imported on 2026-12-11. Facts are as of the dates stated inside each piece.

## Pieces

- [anchor-coder-camelcase-gotcha](anchor-coder-camelcase-gotcha.md): anchor Program camelCases IDL account names for the coder — coder.accounts.decode("BountyConfig") fails, use program.account.bountyConfig.fetchNullable
- [cre-oracle-shadow-buildout--part-01](cre-oracle-shadow-buildout--part-01.md): Chainlink CRE pivot decision + build (2026-09-28), superseding the "add on_report to crank-oracle" approach:
- [cre-oracle-shadow-buildout--part-02](cre-oracle-shadow-buildout--part-02.md): verdict — SHELVED ON COST (kev + jev 0.79):** public estimates ~$200/mo for the cadence + Chainlink Labs answered the access request with a...
- [freeze-lockup-feature-design--part-01](freeze-lockup-feature-design--part-01.md): Freeze = voluntary lockup of vested staked positions for a bonus rewards
- [freeze-lockup-feature-design--part-02](freeze-lockup-feature-design--part-02.md): UI pass 2026-10-03 EVENING (all landed + gate green):**
- [freeze-lockup-feature-design--part-03](freeze-lockup-feature-design--part-03.md): Devnet deployment state (2026-10-02 — DEPLOYED + LAUNCHED GREEN, kev drove it
- [freeze-lockup-feature-design--part-04](freeze-lockup-feature-design--part-04.md): Related: [[squads-devnet-rehearsal-2026-09-30]] (old instance state),
- [pyth-hermes-core-upgrade-2026-08](pyth-hermes-core-upgrade-2026-08.md): Pyth Core upgrade (2026-08-26) broke pre-upgrade Hermes integrations — API key + new host + accumulator-blob/SDK flow; pricing confirmed $500/mo minimum; equities moved...
- [raydium-sdk-v2-program-id-exports](raydium-sdk-v2-program-id-exports.md): raydium-sdk-v2 has NO MAINNET_PROGRAM_ID export — mainnet CPMM program/fee-acc are the top-level CREATE_CPMM_POOL_* constants; devnet lives under DEVNET_PROGRAM_ID
- [state-encoding-restored-0-open](state-encoding-restored-0-open.md): Market-state byte mapping RESTORED 2026-09-26 to original 0=open/1=extended/2=closed/3=halted after the switchboard-removal work had flipped it; day rolls at the 9:30...
- [switchboard-shutdown-oracle-migration](switchboard-shutdown-oracle-migration.md): SB removed; calendar PDA + Rule 7.12 halt layer BUILT and folded into the launch chain (init arms the breaker w/ read-back verify); 3 new mainnet blockers (hermes verify...
