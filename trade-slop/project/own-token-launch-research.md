---
name: own-token-launch-research
description: Nov 2026 own-token launch verdict, features do not carry 10x or
  volume, novelty and distribution do, feature cohorts are higher-beta same
  power law
metadata:
  node_type: memory
  type: project
  originSessionId: sess_d51c6aa2-ead4-4132-abb2-69e92f8162a6
---

Research completed 2026-11-01 (two passes same day) for the [[trade-slop-project-purpose]] build. Full report with sources at /home/kev/dev/trade-slop/research/2026-11-01-own-token-launch-research.md. Companion to [[scanner-research-conclusions]].

Census answer. Roughly 75-85 percent of all launches Nov 2023 to Nov 2026 were plain no-code launchpad tokens, ~0.5-1 percent shipped with app or agent features (Virtuals, clanker, custom pairs), the rest is an unattributed Sept 2026 non-launchpad bot wave (263K SPL tokens/day record, only 15 percent via launchpads).

Launch-side verdict. Features at launch do not measurably improve graduation, volume, or 10x odds anywhere in the literature. Virtuals is the natural experiment, features constant, outcomes went from +54 percent median launch ROI at the Genesis peak (mean 646 percent, commissioned Fundstrat study, the oft-quoted 310 percent is median oversubscription not ROI) to zero daily launches as the meta died. Volume verdict from the second pass, median volume is near zero in every cohort (clanker >95 percent dead under 48h, pump.fun 68.67 percent dead day one, median launch 9 traders), feature cohorts are higher-beta versions of the same power law (jev 0.84), hot-window naive mean volumes ran 4-10x the meme baseline, survival after the meta is equal or worse, and the median stock-pair buyer lost 11.46 dollars while the cohort printed 5.97B dollars of volume in 31 days (Bitquery). Verified levers that move outcomes, originality (9.20 vs 0.86 percent graduation), hot-community distribution (~14 percent graduation in top-0.1 percent active communities, a community effect not a serial-launch effect), manipulation (wash trading up to 10x, bundling = the 579M cohort, both do-not-build).

Withdrawal correction, both repo reports edited Nov 1. arXiv 2607.02823 v4 withdrew v1's graduation rate and predictor claims (Telegram metadata gate 8.94x/17.4x, self-buy 3.2x), collector graduation labels unreliable, validation AUROC 0.46. Standing graduation anchors, 0.63 percent (Marino on-chain parse Sept-Oct 2025), 1.02 percent (CCS'26 full population), 1.5-3 percent (H2 2026 trackers, method-dependent). Metadata and self-buy levers stay as plausible-unproven, never quote the withdrawn magnitudes.

Dev-buy math. 10x on a launch-day buy lands two-thirds up the curve, just under the 85 SOL graduation point (85 SOL is reserves, the ~69K quote is completion valuation), so P(10x) tracks P(near-graduation), honest best practice somewhere 1 to 8 percent, jev 0.56 so genuinely uncertain, report the interval. Creation free, curve fees 1.25 percent/side, creator fee 0.30 percent on curve jumping to 0.95 percent post-graduation in the 420-1470 SOL band. Average creator profit +104 dollars/launch (Ding et al), creators win the tail by selling into their own pump (19.2 percent of winners vs 0.8 percent of losers), sell-before-graduation asymmetry applies to the dev too.

Also carried. The "wallets with 100+ prior launches make 49 percent" figure is not in CCS'26, do not cite.

**Why:** avoids re-researching the launch-side question and stops any feature-heavy token project from being built on an axis the data says does not exist.
**How to apply:** any own-token project starts from the report's Section 5 lever list (boring standard token, full metadata, original narrative in a live meta, self-buy, exit ladder) and gets measured by the same reprice-window rig (5m/1h/6h/24h) as the scanner. Never bundling or wash trading. Census tooling, install duneanalytics/skills@dune and coingecko/skills@coingecko at project level when the build starts.
