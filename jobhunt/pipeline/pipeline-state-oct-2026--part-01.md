---
name: pipeline-state-oct-2026--part-01
description: On 2026-12-02 Kev wiped all leads and application records from previous campaigns. On 2026-12-03 he applied...
metadata: node_type: memory type: project originSessionId: sess_987494be-c55b-4735-8afc-defddec174f8
part_of: pipeline-state-oct-2026
part: 1 of 3
---
On 2026-12-02 Kev wiped all leads and application records from previous campaigns. On 2026-12-03 he applied to 5 more targets (7 total), asked to keep all no-door/no-email leads in a separate spreadsheet, and requested a Rekt-tuned scan (Solana stack, small team, low visibility/competition, email or pitch-form door).

Current live pipeline in applications/tracker.csv (7 rows):
- Rekt (Asymmetra Labs) — Pitch your own role (rekt.money/jobs/pitch), applied 2026-12-02, follow-up 2026-12-09.
- DeepVue — General outreach (deepvue.com, email), applied 2026-12-02, follow-up 2026-12-09.
- Perena — Senior Software Engineer Frontend (jobs.dover.com/perena), applied 2026-12-03, follow-up 2026-12-10.
- Raiku — Open Application Engineering (jobs.ashbyhq.com/raiku), applied 2026-12-03, follow-up 2026-12-10.
- Scanz — Full-Stack Developer Remote (scanz.com/hiring/, emailed team@scanz.com; Tom tom@scanz.com is the direct posting contact for follow-up), applied 2026-12-03, follow-up 2026-12-10.
- Blockrotate — Senior Systems / Rust Engineer (blockrotate.com, emailed jobs@blockrotate.com), applied 2026-12-03, follow-up 2026-12-10.
- Kadoa — Senior Software Engineer Remote (kadoa.com/careers, emailed careers@kadoa.com), applied 2026-12-03, follow-up 2026-12-10.

Active lead files and breakthrough discovery mechanics:
- leads/2026-12-03.md — DeepVue & Rekt open-door scan (remaining active Tier 1 targets Kev may hit next: KSC Trading, Voluntas, DoubleZero, Common Prefix, Massive, PredictBase, SpotGamma, Trade Ideas, Bookmap).
- leads/2026-12-03-solana-rekt.md — Rekt-tuned pure-Solana low-competition scan. Top Tier 1: OrbitFlare (5-person Solana team, Remote US, Rust Engineer + open pitch at careers@orbitflare.com), GLAM Protocol (build@glam.systems, Colosseum Renaissance Winner pushing code 12-03), Kash (7-person Solana prediction markets, Remote Full-Stack TS/Next.js, hello@kash.bot), Arch Network (Frontend Engineer Trading + Rust Protocol with "Why Arch?" form), Ambient (jobs@ambient.xyz), Range (careers@range.org), Kyros, Whetstone Research, Chronicle Labs, Cantina. Tier 2: 14 alive-in-2026 Colosseum hackathon winners with verified builder emails recovered via GitHub API (Trepa contact@trepa.io, Arete arete.a4@gmail.com, Flux RPC andy@alphabatem.com, Sudont sudo@sudont.xyz, RevTec contact@h2o-nodes.com, Umbra dev@umbraprivacy.com, Carrot code@deficarrot.com, RateX sean@rate-x.io, Vertigo deals@vertigo.sh, Paystream, Triad, SolForge, Blinkord, Attest).
- leads/no-door-backlog.csv — separate spreadsheet of relevant teams with no open job, pitch form, or email.
- Colosseum Arena API breakthrough: `https://api.colosseum.com/api/projects?hackathonIds[]=6&hackathonIds[]=5&hackathonIds[]=4&hackathonIds[]=3&hackathonIds[]=2&hackathonIds[]=7&sort=NAME&limit=50&showWinnersOnly=true` returns all 337 winners across all 6 hackathons; enriching their `repoLink` via authenticated `gh` CLI filters to 136 actively-shipping 2026 teams and recovers real websites + direct GitHub org/founder emails.
- tools/scan/opendoors.py — multi-threaded prober for pitch pages, forms, ATS boards, and direct hiring/founder emails.

**Why:** Kev wants low-competition, founder-read email and pitch-form doors where his writing and AFHO artifact carry the pitch, with pure-Solana small teams separated from DeepVue-style trading-tech teams.

**How to apply:** Track new applications in applications/tracker.csv. Follow-ups at 5 business days (apps) / 3 days (DMs). Kev writes all outbound prose himself ([[kev-writing-voice]]). Always live-verify via WebFetch and decode Cloudflare email-protection hashes before presenting emails.

**Update 2026-12-05.** Tracker now holds 11 rows. Kev applied to four on 12-05, Redapt (Senior Software Engineer, Las Vegas office seat, Greenhouse), Noovo (Senior Engineer Full Stack, remote, Las Vegas camper van maker, Next.js React TypeScript Supabase, RecruitCRM), Affirm (Staff Software Engineer Frontend, remote US, crowded door), MoFlo (Full-Stack Development, emailed candy@moflo.ai). Follow-ups due 2026-12-11. He also applied by email on 12-04 from Gmail, at least "Experienced Full Stack Dev, LV Local" (one send bounced) and "Full Stack Developer & Active Trader", recipients were not recoverable from disk and are unlogged until he signs in to Gmail in the in-app browser. He is running LinkedIn local searches himself (Redapt, Noovo, Affirm came from there). New lanes and tools are banked in sources.md, X post verification via the syndication endpoint, Alliance DAO portfolio sweep, YC job feed JSON, Colosseum full participant list. Top new leads in leads/2026-12-05.md are Flint (flint.trade, Solana perps, remote full stack, founder-read form) and o1.exchange (founder X DM). The no-door backlog (199 rows) proved accurate.
