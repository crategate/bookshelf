---
name: state-encoding-restored-0-open
description: Market-state byte mapping RESTORED 2026-09-26 to original
  0=open/1=extended/2=closed/3=halted after the switchboard-removal work had
  flipped it; day rolls at the 9:30 open; full re-encode landed across
  programs+keepers+frontend+devnet
metadata:
  node_type: memory
  type: project
  originSessionId: sess_817585e7-957a-42d1-8d13-4aac8ca63503
---

The 2026-09-23 calendar-transplant commit (18e7751) silently FLIPPED the market-state byte encoding (0=closed/1=regular/2=extended). kev never absorbed it and reported the symptoms as bugs (tile "mixing up states", state machine "firing wrong things"). On 2026-09-26 he decided: restore the ORIGINAL encoding project-wide.

**Why:** kev's mental model and all his specs are the original encoding; the flip was an unrequested artifact of model-driven work during [[switchboard-shutdown-oracle-migration]].

**How to apply:**
- Mapping: **0=regular(open), 1=extended(after-hours), 2=closed, 3=halted**. Night states = 1|2. Sentiment gates: claims/dex-buyback/distribute/calc = state 0; make_offers/stats = state 1|2; closed-session boost = state 2 branch.
- Day index rolls on **(1|2)→0 = the 9:30 OPEN bell**. Desk day-flow: stats+makeOffers at the 16:00 close (0→1/0→2); calc+distribute+records at the open (→0). Sheets sell 16:00→next-open; M2 guard (score the day-minus-one sheet) is coherent with this.
- Re-encoded + deployed to devnet 2026-09-26: crank-oracle, amm, staking (all three redeployed), calendar rules re-queued via new `anchor run set-trade-hours` (devnet-only; activates at next bell — was forced live same day), keepers, announcer, halt-drill, front-end (MarketStatus tile, useAmmData, useUnstake, offerMath, OfferLists, tokens.css state fx, image folders back to 0-open/1-extended/2-closed), trading-days test, AGENTS.md. 27/27 crank-oracle litesvm tests green.
- **Latent bug fixed en route:** both crank paths declared `market_calendar` READ-ONLY in the wire spec, so queued pendings (set_timezone/set_holidays/test_set_trade_hours) could NEVER activate — "modified data of a read-only account". Both structs now `mut`; crank-oracle redeployed.
- Runtime-verified on devnet with bount-test-watch + set-oracle: →0 fires Day started + calc + distribute + records (day rolls); 0→1 fires Day ended + stats + make_offers. Tile verified in browser at states 1 and 2.
- **Deployment path (kev's explicit question):** code changes ship via in-place `anchor build && anchor deploy` at the SAME program IDs — no new mint, no buyer/launch flow, all PDAs (market_status/calendar/amm_state/offer_list/pool pins/vaults) + deployment.json + the VPS buyer stay valid; no layout migrations were needed. A new mint + launch flow is only for a genuinely fresh token. Still kev's side after code changes: redeploy `app/dist` to afho.io (runtime deployment.json masks a stale JS bundle) and rsync updated keeper/announcer scripts if the VPS runs them.
- **2026-09-27 stragglers:** the announcer's `MARKET_NAMES`/`unstakeFeeLabel` (posted "CLOSED no unlock fees" for set-oracle 0) and the staking program's unstake `match current_state` (`2→after_hours, 0→closed` — wrong penalty charged on-chain: closed bps during OPEN, 0 during EXTENDED, after-hours bps during CLOSED) still had the FLIPPED mapping; both fixed in source. Announcer restart needed to load it (was running live from kev's pts). **Staking redeploy PENDING** — the devnet program still charges the wrong penalties until the next `anchor build && anchor deploy -p staking`. Everything else (mev-keepers, amm, crank-oracle, app penalty chart) verified already-restored.
