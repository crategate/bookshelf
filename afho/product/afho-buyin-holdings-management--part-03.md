---
name: afho-buyin-holdings-management--part-03
description: — size split under active discussion (leaning 3%+2%):** kev flagged that 5% of total = **25% of the floating...
metadata: node_type: memory type: project originSessionId: sess_a9b1249c-ca3f-4fed-ad55-b61eb2b40b9e
part_of: afho-buyin-holdings-management
part: 3 of 3
---
**2026-09-18 — size split under active discussion (leaning 3%+2%):** kev flagged that 5% of total = **25% of the floating supply** at launch (only 20% goes to the pool) and suspects it's "far too much to lead with"; he's drawn to buying part through his own bond desk after the first ~5 trade days. Recommendation given: **3% at launch (~1500 USDC snipe, ~15% of float, under the 5%-of-total screener caution line) + ~2% via his own bond desk over the first 1–2 weeks** — desk buys are program txs landing directly in vesting STAKED positions (not loose wallets), price at a listed discount to live (the cost is the vesting lock, not price), and the USDC paid funds the 80/10/10 buyback/dip/rewards (his own money pumps his own bag). The implemented `BUYER_SUPPLY_PCT` default of 3 in sync-buyer-config embodies this, but kev has not explicitly ratified the number. Desk cold-start corrected this pass: momentum needs **5 NONZERO close→close samples** (the first close only seeds the baseline) → first real sheet lands ~end of **trade day 6**, not day 1–2. Honest cost of splitting: the un-sniped ~2% isn't reserved — if it runs day one, desk fills happen at worse prices. Anti-takeover argument for 5% is weak either way (a whale out-buys 2.5% or 5%). Disclosure of the position is already posted on X (pin it); stake-what-you-hold confirmed as the standing optics play; kev decided NOT to delay the launch-block buys.

**Why:** the 5% position's optics and safekeeping are as launch-sensitive as the buy itself; wrong moves here (treasury consolidation, fresh-wallet shuffling) can't be undone on-chain.

**How to apply:** if kev asks to move/stake/sell the buy-in, check against these rules first (see also [[buyer-screener-optics]] for the launch-mechanics side); build the two offered commands if he confirms.
