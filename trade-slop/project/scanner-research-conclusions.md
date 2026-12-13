---
name: scanner-research-conclusions
description: Nov 2026 memecoin scanner research verdict, build block-0-latency
  sniping is lost, forensic scanner with +30s to +5min entry is the play
metadata:
  node_type: memory
  type: project
  originSessionId: sess_689ad939-37a8-4af9-9374-f9985197ea1c
---

Research completed 2026-11-01 for the [[trade-slop-project-purpose]] build. Full report with sources at /home/kev/dev/trade-slop/research/2026-11-01-memecoin-scanner-research.md.

Verdict. Execution sniping is negative expectation for a solo newcomer (Bitquery Oct 2026, 25,882 sniper wallets netted ~$15.2M aggregate over 8 months vs $579M for dev bundles, top 10 wallets took 21%). The build is a forensic scanner entering at +30s to +5min, not a latency sniper.

Evidence-backed edge stack, ranked. (1) Launch metadata gate, DOWNGRADED Nov 1 to plausible-unproven, arXiv 2607.02823 v4 withdrew its v1 effect sizes (Telegram 8.94x/17.4x, self-buy 3.2x, collector graduation labels unreliable, validation AUROC 0.46), keep as a free filter, never quote the magnitudes, re-derive against on-chain graduation events. (2) Bundle forensics, funding-signature clustering from rugburn.io is the most novel uncrowded mechanism, plus position-in-block (bundles sit at tx 1-4) and first-20-buyer concentration. (3) Creator-cluster reputation registry, top 1% of clusters make 58.6% of coins, CCS'26 paper, highest moat. (4) Copycat filter, originals graduate 10x copycats. Proven negative, do not build. Copy-trading as trigger (imitation penalty proven, arXiv 2601.08641), LLM price prediction (arXiv 2609.05663, median vault 0.492x), streaming sentiment.

Key reference code. chainstacklabs/pumpfun-bonkfun-bot (best quality, Apache-2.0). Most other sniper repos are scamware. Local skills helius + integrating-jupiter + raydium + surfpool cover the build.

**Why:** avoids re-researching and re-litigating the sniper-vs-scanner decision every session.
**How to apply:** any trade-slop scanner build starts from the research file's architecture section. Deterministic gates only per the design law. Reprice windows 5m/1h/6h/24h remain the trust mechanism.
