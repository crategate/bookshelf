---
name: afho-project-vocabulary
description: AFHO facts and vocabulary; devnet not mainnet, Switchboard removed from
  the project, bond desk is the project's word, AMM allowed where reader-relevant
metadata:
  node_type: memory
  type: user
  originSessionId: sess_987494be-c55b-4735-8afc-defddec174f8
---

FACTS (corrected 2026-10-25 by Kev, these override every older note):
- AFHO is fully functional on DEVNET. Not mainnet. Never claim mainnet in any letter, resume, DM, email, or note.
- Switchboard was deprecated and removed. It is not part of the project anymore. Never mention it in outbound. (Kev, "why is it even mentioned?") Nuance added 2026-10-31, Kev's own DEX Labs letter mentions Switchboard shutting down as ECOSYSTEM context, his scramble for alternative permissionless data feeds and PDA writing after the shutdown. His call and his phrasing, the agent ban on Switchboard in agent-drafted text stands, and never describe AFHO as built on Switchboard or claim any oracle mechanism.
- Because of the Switchboard removal, do not claim any oracle mechanism. "A token tuned to Wall St" and the securities design direction are safe. An oracle-integration bullet existed in resumes for months and is now deleted everywhere.

VOCABULARY:
- AFHO is a **bond desk** plus a staking program (Anchor), SPL Token-2022. Site tagline "A token tuned to Wall St". Kev's framing for letters, "an experiment in securities design".
- AMM is acceptable as a term where AMM is the reader's vocabulary or genuinely describes the mechanics (Orca, Drift), per Kev 2026-10-25, "Re-add AMM as term where relevant. there it makes more sense to use than bond desk imo."
- Kev's own mechanics phrasing (typed himself in the 2026-10-25 Orca form), use verbatim where the bond detail fits. "with vesting & pricing weighted from custom moving metrics" replaces "bond pricing on weighted multi-day metrics", and "a TS frontend" replaces "a React/TypeScript dApp on top" in letters and form text. His words outrank older phrasings.
- Kev's Jito edit hours later, for AMM and trading-venue readers, "The bond desk AMM determines vesting & pricing weights with custom moving metrics, a staking program's rewards & penalties dovetail with the AMM features." Two new things in it. "Bond desk AMM" is his own coin for that audience, safe where the reader's domain is AMMs or trading venues. And a new architectural fact, the staking program has rewards AND penalties that interlock with the bond desk mechanics. He also dropped SPL Token-2022 from that letter, keep Token-2022 only where the reader cares about token standards.
- Never coin new descriptive phrases ("AMM offer-pricing engine" stays banned). (memory [[kev-writing-voice]])

Swept clean 2026-10-25 across resume-generator.js (both variants), tailor-batch.js, resume-kamino.js, all regenerated docx/pdf including the old-named master files, AGENTS.md candidate facts, templates/outreach.md, Kamino letter and notes.

**Why:** Describing the project wrong to protocol engineers who can check afho.io is worse than bland prose; Kev treats wrong terminology and wrong facts as fabrication. The Switchboard and mainnet claims originated in AGENTS.md candidate facts and propagated everywhere from there.

**How to apply:** "The Anchor programs run staking and a bond desk", "fully functional on devnet", no oracle claims, no mainnet claims. If AGENTS.md and anything else ever disagree, AGENTS.md now carries the corrected facts (fixed 2026-10-25).
