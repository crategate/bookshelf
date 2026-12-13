---
book: afho
chapter: authority-and-halts
audience: shop
imported_from: zcode memory store testy-token-292fe30c97ab47b3
imported_on: 2026-12-11
---

# authority and halts

Key rotation, authority decisions, halt drills, trade hours.

Imported on 2026-12-11. Facts are as of the dates stated inside each piece.

## Pieces

- [bounty-authority-wallet-mismatch](bounty-authority-wallet-mismatch.md): RESOLVED 2026-09-17: devnet bounty authority rotated id.json→la.json; launch chain hardened (check-authorities step). Root cause was initialize.ts hardcoding id.json +...
- [halt-drill-247-lockout-2026-10-24](halt-drill-247-lockout-2026-10-24.md): 2026-10-24 incident — app showed "market open" all weekend; halt-drill's last 10-20 run armed 24/7 calendar then died at first drive swap; cleanup never ran; restore...
- [halt-drill-readiness-2026-10-15--part-01](halt-drill-readiness-2026-10-15--part-01.md): audit → root cause found → fix applied + rebuilt same session. Drill NOT yet run by kev.
- [halt-drill-readiness-2026-10-15--part-02](halt-drill-readiness-2026-10-15--part-02.md): RAYDIUM SDK BUGS in halt-drill.ts (fixed same day, 3rd uncommitted file)** — kev's first run crashed at createPool (`e.toBuffer is not a function`),...
- [halt-drill-readiness-2026-10-15--part-03](halt-drill-readiness-2026-10-15--part-03.md): RUN**: `anchor run halt-drill` (~3 min: two drill pools at price 100 with ±15% liquidity → pin/ARM → 24/7 calendar via test ixs → synthesize ref →...
- [halt-drill-readiness-2026-10-15--part-04](halt-drill-readiness-2026-10-15--part-04.md): ) COMPUTE BUDGET (10-20): open_position_v2 with fresh tick arrays + metadata CPI runs ~180–200k CU and tipped past the 200k default on a bad day...
- [program-key-rotation-devnet](program-key-rotation-devnet.md): Solana/Anchor program-keypair rotation — why mint rotation can't clear crank-global PDAs, how to diagnose "already in use"/0x1773 from raw logs, the never-auto-syncs...
- [squads-devnet-rehearsal-2026-09-30--part-01](squads-devnet-rehearsal-2026-09-30--part-01.md): The §6 authority-transfer rehearsal, as it actually stands (2026-09-30):
- [squads-devnet-rehearsal-2026-09-30--part-02](squads-devnet-rehearsal-2026-09-30--part-02.md): The squad:** `3YG9dSoDfWZKuJJJFdo37r2oYeKvo6AtRDNpaTQgi29V`, threshold
- [squads-devnet-rehearsal-2026-09-30--part-03](squads-devnet-rehearsal-2026-09-30--part-03.md): rotate-authorities; (3) gate: EXPECTED_AUTHORITY + EXPECTED_CALENDAR =
- [squads-devnet-rehearsal-2026-09-30--part-04](squads-devnet-rehearsal-2026-09-30--part-04.md): the VPS watch signs as VPS id.json (AfnKWt4e… — pubkey re-derived from
- [squads-devnet-rehearsal-2026-09-30--part-05](squads-devnet-rehearsal-2026-09-30--part-05.md): Related: [[trade-days-live-and-set-keeper]], [[afho-buyin-holdings-management]],
- [trade-days-live-and-set-keeper--part-01](trade-days-live-and-set-keeper--part-01.md): Built + verified 2026-09-26 (consolidated-testy-token, branch market-status):
- [trade-days-live-and-set-keeper--part-02](trade-days-live-and-set-keeper--part-02.md): anchor run trade-days`** (`scripts/devnet/trading-days-live.ts`) — live twin of
- [trade-days-live-and-set-keeper--part-03](trade-days-live-and-set-keeper--part-03.md): No .so / no anchor build on the VPS** (kev asked 2026-09-27, assumed the svps
- [trade-days-live-and-set-keeper--part-04](trade-days-live-and-set-keeper--part-04.md): Squads CLI in buyer/ (2026-09-27):** `yarn squads …` (buyer/src/squads.ts,
- [trade-hours-23x5-leave-as-is](trade-hours-23x5-leave-as-is.md): 2026-10-20 verdict — Dec-6-2026 23x5 exchange-hours launch changes nothing for AFHO's traditional NYSE calendar; leave the protocol as-is
- [upgrade-authority-renounce-decision](upgrade-authority-renounce-decision.md): 2026-10-06 upgrade-authority assessment — renounce all 3 at launch is RIGHT for AFHO conditional on external audit + code freeze; token side already revoked in-bundle...
