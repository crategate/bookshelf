---
name: afho-buyin-holdings-management--part-02
description: — STAKE_LOCK_DAYS = 21, deliberate + progressive-unlock plan (kev):** a dominant
metadata: node_type: memory type: project originSessionId: sess_a9b1249c-ca3f-4fed-ad55-b61eb2b40b9e
part_of: afho-buyin-holdings-management
part: 2 of 3
---
**2026-10-01 — STAKE_LOCK_DAYS = 21, deliberate + progressive-unlock plan (kev):** a dominant
dev staking position "ruins the fun" (early 10% staker legs accrue ~fully to the dev while
he's the majority of weighted stake — the lock defers claiming, not accrual). Plan: once the
21-trading-day (~1 calendar month) vest passes, unstake 5M lots ONE AT A TIME as community
stake grows; each unlock during CLOSED sessions (state 2, 6% exit penalty) routes 95% of the
penalty to then-current stakers pro-rata by weight = "makeshift airdrop for early stakers"
(favors tenure via the multiplier ramp). All six lots are created in ONE launch tx → they all vest the SAME trading day (~day 22); pacing is purely which 5M unstake txs get sent after that. The Freeze feature must never apply to these lots (freezing would block the drip, see [[freeze-lockup-feature-design]]). Mechanics verified in code: unstake has NO
market-state gate (only claim is open-only); positions close whole (no partials — the 6 lots
are the granularity); unstaked principal + accrued rewards settle to the buy wallet (liquid,
launch-traceable → disclosure must state the schedule UP FRONT or each unlock reads as
dumping). Prefer state-2 (nightly/weekend, boring drip) over halt-day unlocks (18% but reads
as panic-selling into a crash). Disclosure item + rationale now in MAINNET_CHECKLIST §4.

- **(HISTORY) Hold the AFHO in the 5 buyer wallets.** They are already permanently linked on-chain (funder transfers + same-slot buys), and static holdings add zero new edges. Consolidating into one treasury = worst option (single flagged top-holder + new transfer edges). Fanning out to fresh wallets = classic distribution pattern, trivially re-linked by amount+timing, worse than doing nothing.
- **Staking into his own staking program is the only move that adds positive signal** ("dev can't dump" / skin in the game). Strength depends on its lockup mechanics — verify before relying on it. Middle path offered: stake a majority, keep a slice liquid (kev likes middle grounds, see [[user-kev-sol-launcher]]). Per the 2026-09-17 flag-risk discussion this became the primary optics play, paired with **public disclosure** of the buy-in wallets/amount — "announce + stake" converts the screener flag's meaning from hidden insider cluster to known aligned dev position at zero supply cost.
- **Tidy with `npm run reclaim`** after the fill: it sweeps leftover USDC + SOL to the funder but only closes the AFHO ATA when its balance is 0, so the AFHO stays put.
- **Keys:** `keys/buyer-*.json` are JSON byte arrays on the VPS; Backpack/Phantom import needs a base58 conversion — do it on the home machine, never on the VPS shell. After a real launch, pull the keys off the VPS entirely (buyer doesn't need them post-fill) and keep two encrypted backups; these files ARE the launch position now.
- Offered but not yet built: `npm run export-keys` (base58 per wallet, with warnings) and `npm run balances` (read-only AFHO/USDC/SOL per wallet). [Built by 2026-09-27, see incident below.]

**2026-09-27 — DEVNET BUY-IN KEYS LOST (incident):** the funded buyer keypairs
(keys generated on the VPS at fund time — PC never held them) no longer exist on
any machine: VPS copies shredded (`npm run purge-keys -- --confirm` is in
/root/.bash_history; README §"Purge the VPS" documents the flow — export →
verify → BACKUP OFFLINE ENCRYPTED → shred), PC's buyer/keys are a separate
never-funded local set (empty addrs EYr96…/EoVkL…/4YpJv…/2MhPR…/3Ra3C…) that an
svps run then copied over the VPS keys dir. Recovery paths: kev's offline
age/LUKS backup if he made one per the flow; VPS terminal scrollback of
`export-keys` output; otherwise keys unrecoverable (shred). Stranded holdings
(verified on-chain, mint-filtered): old wallets 6NRmovM4 3.35M + BEfHMtNV 1.81M
+ CSRVD2sv 5.25M + Ev2e5SGN 9.38M AFHO ≈ 19.8M (~2% supply; these 4 are the
DEAD first squad's members), 79TER9F9 likely the 5th (16.56M+1.5M), + 0.08 SOL
dust each. NOT lost: USDC (spent into the pool by the successful Sep-26 re-run
buys — pool holds 2612 USDC), la.json (17.1M AFHO + 2448 USDC + 33 SOL),
protocol vault 781M + pool 150.8M AFHO. All devnet — zero real value; worst
case cosmetic (buyer-holdings rehearsal broken). FIX: svps now excludes keys/
(see [[trade-days-live-and-set-keeper]]). Mainnet flow unchanged: backup-first,
purge-after-verify per README.
**2026-09-30 update:** the never-funded PC set (EYr96…/EoVkL…/4YpJv…/2MhPR…)
became the NEW rehearsal squad's members and was funded 0.5 SOL each from
la.json — squad SIGNERS only, still never used for buys. See
[[squads-devnet-rehearsal-2026-09-30]].
