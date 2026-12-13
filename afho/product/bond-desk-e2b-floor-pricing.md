---
name: bond-desk-e2b-floor-pricing
description: Checklist §4 desk-mechanics items explained 2026-10-05 then RESOLVED same
  day — E2b accepted (proceeds-optimal); 50bps minimum-REAL-discount guard BUILT at
  claim time in quote_claim (not listing) + app mirrors; offer-card pill now shows
  EFFECTIVE % off (up-to ceiling on its own line); none of it deployed yet
metadata:
  node_type: memory
  type: project
  originSessionId: sess_f72b27c0-cb61-4f0b-8156-43486de8921c
---

Two MAINNET_CHECKLIST §4 items kev didn't understand; mechanics established from sim + program code 2026-10-05, both CLOSED same day (kev struck the items himself — see parallel-curation note below).

**E2b (sim/run.py `e2_rocket`, combiner_v3):** DEX buybacks never read momentum themselves — momentum shapes the night SHEET totals (bump-taper curve: ramp through ignition, 5%-of-vault plateau at momentum 6750–7500, taper to ~2% ≥8500 "euphoria compression"), sheet proceeds fund the next day's buyback at the fixed 80% share → the buyback inherits the desk's momentum response. v3's worst rocket-day buyback = 0.31× v1 against the ≥0.80 every-day bar; E2a (proceeds/token v3 > v1) passes. **DECIDED: ACCEPT** proceeds-optimal (thin protocol buyback invisible on max-organic-flow days; v1's alternative = protocol chasing the top with its own proceeds). Re-tune knob if ever wanted: the combiner_v3 totals rung at momentum 8500 (2% → 3–4%).

**Floor-held state-2 sells → 50bps guard BUILT (2026-10-05):** the sheet LISTS a nominal target discount (300bps flat → 1350bps peak @ momentum 5750, listing gate checks NOMINAL ≥200bps) but claim EXECUTES at max(discounted, ratchet floor = highest_buyback_basis; state 2 relaxes it by the 0.5% late-nite boost). Buyback-heavy session ratchets the floor under the close → overnight spot sags onto the floor → real discount collapses to 0–0.5% while the sheet advertises 5–13%. kev approved the ~50bps minimum-real-discount guard; **implemented at CLAIM time, not listing time** (deliberate: the real floor-clamped price exists only at claim; the guarantee then holds no matter how spot drifts between sheet posting and buy):
- `MIN_REAL_DISCOUNT_BPS: u64 = 50` in offer_claim.rs; gate in the ONE shared `quote_claim` fn → covers USDC + SOL legs with no bypass; ALT desk (state 3) exempt by construction (fixed 3–5% below live). Require: `effective < live && live − effective ≥ live×50/10000` (strict arm kept for degenerate sub-200-floor-unit prices where the bps rounding is 0); old strict above-spot gate subsumed. Vesting compensator (−3d/100bps compression) still applies in the 0.5%→listed band.
- error.rs message updated ("within 0.5% of spot… no real discount available"); variant NAME + declaration order untouched — amm error-table rule: declaration order IS the on-chain wire contract (append new variants at END only; message-only edits are safe).
- App mirrors: `MIN_REAL_DISCOUNT_BPS = 50n` + `meetsMinRealDiscount()` in offerMath.ts, wired into singleOffer.tsx floorHeld, HomePageIndicator floorPaused, OfferLists atOrAboveSpot/floorBlocksAll (fallback semantics preserved: `tierPrice ?? 0n` → meets(live,0n)=true → unknown prices stay unflagged, same as the old comparisons). New copy: "Floor held: less than 0.5% under spot" / "Offer desk paused: real discount under 0.5%" / "Selected offers under 0.5% off" / "Desk closed: floor at spot" (em dashes removed from touched copy per [[site-copy-style-rules]]).
- Litepaper Bond Desk line added: "A tier priced within 0.5% of live also refuses to sell: no real discount, no sale."
- Verified: cargo check + cargo test green, `npm run build` green. **NOT deployed** — the 10-02 devnet instance still runs the old strict gate; lands with the next amm anchor build/deploy (mainnet-branch work covers it, no extra checklist step). Known residual: the sheet/announcer still advertise NOMINAL discounts (listing side untouched); claim-time UI shows real prices.

**kev curates MAINNET_CHECKLIST in parallel:** he struck ALL §4 economics items himself mid-session (E2b, floor guard, 1% LP leg deferred post-launch, bounty_top_up caps accepted, dev-buyin disclosure) and trimmed §5 — files changed under me mid-edit ("modified since read"). Always re-read his curated files (checklist, litepaper, Anchor.toml) before editing; §4 now = alt-sheet drill + holidays horizon only.

**Why:** the mechanics took sim + program reading to establish; the guard's claim-time (vs listing-time) placement and the not-yet-deployed state are load-bearing for any future desk debugging.

**How to apply:** desk claims reverting with FloorHeldAtSpot on the deployed devnet before the next amm deploy are the OLD gate; after deploy, any <0.5%-real-discount revert is the guard working. If kev wants the announcer sheet copy to stop advertising nominal discounts, that's a listing-side/POST_COPY change still unbuilt — see [[afho-launch-marketing-stack]]; checklist state in [[mainnet-readiness-audit-2026-10-01]].
