---
book: kev
chapter: working-rules
audience: shop
imported_from: zcode memory store default-7901ac0070fc067d, zcode memory store jobhunt-bef113cfcf9999ff, zcode memory store malware-evidence-1043ec7d14d39465, zcode memory store plotter-d89f1523e36e9b5c, zcode memory store power-packs-remix-acb1b3add27cbd1a, zcode memory store screener-2cb35ff49dc76c2a, zcode memory store sweaty-shop-adef8a0f601addb5, zcode memory store testy-token-292fe30c97ab47b3
imported_on: 2026-12-11
---

# working rules

How the boss wants agents to work. Load these before doing work for him.

Imported on 2026-12-11. Facts are as of the dates stated inside each piece.

## Pieces

- [minimal-token-housekeeping](minimal-token-housekeeping.md): Kev's 2026-12-08 correction, small mechanical asks like adding links to tracker rows must take one edit and minimal tokens, never open a browser or fiddle in Brave, skip...
- [never-quiz-kev-on-pipeline-state](never-quiz-kev-on-pipeline-state.md): Never ask Kev which applications he submitted or other pipeline state the system should already know, derive it from tracker plus session evidence
- [no-per-application-folders](no-per-application-folders.md): Kev's 2026-12-06 correction, never create a folder or file per application, the tracker row is the whole record, keep scratch out of the repo
- [always-ls-hidden-files](always-ls-hidden-files.md): User requires ls -hal (show dotfiles) for every directory listing; bare ls once hid buyer/.env and caused a missed edit
- [clean-slate-when-kev-says-new-instance](clean-slate-when-kev-says-new-instance.md): kev corrected 2026-10-02 — "new deployment instance entirely" means FULL program-keypair rotation with zero contact with old programs/authorities; never substitute a...
- [dont-finish-kevs-tests-for-him](dont-finish-kevs-tests-for-him.md): kev corrected twice (2026-09-30) — never SEND the state-changing transactions that his own test/rehearsal is meant to exercise, even when he's blocked and identical...
- [env-edits-go-in-real-dotenv](env-edits-go-in-real-dotenv.md): Config changes belong in the real buyer/.env (hidden, rsynced to the VPS), not only in .env.example
- [kev-no-changes-on-main](kev-no-changes-on-main.md): kev 2026-10-15 rule — never commit to the dev repo's main branch; feature branches + plan/objections presented first for big mods; mainnet-version work lives in the...
- [launch-steps-automated-not-manual](launch-steps-automated-not-manual.md): kev wants one-time setup folded into the launch sequence with self-verification — not manual post-steps
- [no-browser-windows-on-active-workspace](no-browser-windows-on-active-workspace.md): kev's rule 2026-11-29, never pop headed browser windows on his active sway workspace, test headless first
- [no-ceremony-flags-unless-irreversible](no-ceremony-flags-unless-irreversible.md): kev rejected devnet dry-run flags — no preview/ceremony steps for reversible actions; flags only guard genuinely irreversible/destructive ops
- [parallel-sessions-shared-repo](parallel-sessions-shared-repo.md): kev runs multiple ZCode sessions concurrently on the same repo — files change under you mid-task, build gates go red from another session's WIP, and instructions can...
- [plotter-hotkey-conventions](plotter-hotkey-conventions.md): Kev's standing hotkey rules for Plotter — Alt+<key> for all chart-marking tools, never shadow browser Ctrl/Cmd shortcuts
- [token-efficient-agent-context](token-efficient-agent-context.md): Kev wants project agent context kept light through a small root AGENTS.md index plus on-demand topic docs, because the AFHO project suffered from context bloat
- [kev-no-polish-loops](kev-no-polish-loops.md): Kev's 2026-12-09 blowup over token spend on iterative screenshot and graphic edits, finish the deliverable first and hand him a list of what to mask by hand
- [confirm-target-before-building](confirm-target-before-building.md): Kev's process correction — restate ambiguous UI/feature requests and confirm the exact target component before implementing
- [visual-fx-standards](visual-fx-standards.md): Kev's overlay/animation visual standards — real transparency via clear blend, hot-swaps must replace the static asset, approved effects are frozen, per-entity variants...
- [no-research-subagents](no-research-subagents.md): Kev banned background research subagents on 2026-11-29 after they burned tokens and died on usage limits
- [kev-approaches-before-execution](kev-approaches-before-execution.md): On open-ended research asks, deliver ideas and paradigms first; Kev gates the heavy execution phase (data fetching, pipelines, backtests) himself
- [kev-idea-stress-testing](kev-idea-stress-testing.md): Kev interrogates pitches for load-bearing mechanics (what does this uniquely solve, why not a database), spots conflated framings, responds to honest hierarchy and...
- [kev-pushes-his-own-git](kev-pushes-his-own-git.md): Kev pushes to git himself over SSH from his terminal, never switch remotes to HTTPS or push on his behalf
- [kev-right-sized-effort](kev-right-sized-effort.md): On simple tasks Kev prices the work himself and demands right-sized effort, no overengineering, no slow delivery, no conversational padding on factual questions
- [kev-rejected-jev-at-sweaty-shop-kickoff](kev-rejected-jev-at-sweaty-shop-kickoff.md): Kev rejected both jev judgment calls during the 2026-12-11 Sweaty Shop planning session
