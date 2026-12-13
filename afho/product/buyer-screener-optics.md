---
name: buyer-screener-optics
description: REVERSED 2026-09-29 and BUILT same day — bundled create+buy from
  ONE buy wallet is the GOOD screener signal; the red flags are multi-wallet
  same-block buys and bot-sniping your own launch from traceable wallets;
  disclosure + staking and the 80%-bond-vault top-10 headwind still stand
metadata:
  node_type: memory
  type: project
  originSessionId: sess_a9b1249c-ca3f-4fed-ad55-b61eb2b40b9e
---

**2026-09-29 — the 2026-09-17 constraint ("never bundle create+buy; separate per-wallet bundles; watcher-bot sync architecture final") is being REVERSED.** kev's further research concluded the opposite of the original assumption, and the assessment agreed (jev_choose: one-wallet bundle 97%): a same-block creator-linked buy bundled with pool creation reads as "Dev bought 3% at launch" — skin in the game, standard on pump.fun/LaunchLab-style opens — while a buy bot firing in the first seconds is what screeners flag. **kev gave the go and it shipped + passed a devnet e2e the same day** (see [[launch-buy-bundle-plan]]). New optics rules:

- **Good:** ONE transparent desk-wallet buy inside the launch bundle, disclosed, staked right after ("dev buy, staked") — coherent with the brand (LP burn at create, staking, buyback).
- **Bad:** first-seconds buys from non-creator wallets = "snipers" label (GMGN/Axiom/Photon) — and since the 5 buyer wallets are permanently funding-traceable to kev, clustering screeners (RugCheck) would have read the old bot design as "creator sniped his own launch" — the worst readable version.
- **Also bad:** same-block MULTI-wallet buys (the old 5-wallet plan, even bundled) = "bundled %" insider-distribution flag; the 5-wallet disguise was worthless anyway given permanent funding linkage.

**Still valid from the old strategy (don't lose these):**
- Funding linkage permanent; concealment futile; obfuscation (mixers, CEX fan-out, fresh-wallet hops) explicitly rejected — a detected attempt is a worse flag than the position itself.
- The play is **disclosure + commitment**: announce wallets/amount, stake the fill. Expect the algorithmic dev/sniper tag on GMGN regardless — disclosure changes the human response, not the tag.
- Keep the USDC market buy over a pre-LP dev allocation (real depth + "dev paid market price").
- **Top-10 headwind (bigger than the dev-buy label):** the bond vault holds ~80% of supply → naive top-holder read ~80–85% incl. dev vs GMGN's ~30% comfort line. Mitigations: PDA custody with no admin withdrawal path, concentration decays as bonds sell, custody/authority explainer page, staking held positions.
- 2026-09-16 caveat (moot if the bot retires): plain-RPC devnet sends cluster into one slot regardless; slot-spread only materialized via per-wallet Jito bundles on mainnet.

**How to apply:** don't rebuild the watcher/bot launch-buy path or re-propose 5-wallet entries; the launch-buy architecture is [[launch-buy-bundle-plan]], holdings side is [[afho-buyin-holdings-management]].
