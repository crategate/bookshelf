---
name: freeze-lockup-feature-design--part-03
description: Devnet deployment state (2026-10-02 — DEPLOYED + LAUNCHED GREEN, kev drove it
metadata: type: project
part_of: freeze-lockup-feature-design
part: 3 of 4
---
**Devnet deployment state (2026-10-02 — DEPLOYED + LAUNCHED GREEN, kev drove it
himself as deliberate launch practice):** kev re-did the key rotation with his
own fresh keypairs (superseding the agent's mid-rotation set). FINAL new
instance: crank D97EMFzMLrszt5FGz2b1NpQ6SQUuQrWpxthAereV4j82, amm
6Bx8dfQJzouVLDMLvzj6AKxe91ggbyTtyFFgLeHWBxKn, staking
4nR94hVM6gLs7K68RF85GA8Qx7kbGXiWgZqt8gKJwMgE, mint wUn444fU… (from his AM
prep; buy wallet EuFDjbhX…). Full 8-step `anchor run launch` GREEN: pool
6gnSDpoc… seeded 200M:1000 USDC, buy 180 USDC → 30.44M (443,813 dust), 6×5M
stakes @ 21-day lock, LP Hc2TeoXH… burned, SOL/USDC F2em47m9… pinned, ALL
authorities = la.json (no multisig anywhere), breaker pins 111…1 (devnet
inert). On-chain verified: metrics = new 400-byte layout (momentum+frozen ring
LIVE), stake_pool = new 345-byte freeze layout LIVE. Old programs + old mints
orphaned; rent recoverable later via archived keypairs
(../archived-keypairs-2026-10/ + kev's set) — la.json holds those upgrade
authorities.

**stakingProgram drift bug RECURRED (Fzqz-class, 2nd time — FIXED at both
sites):** deployment.json stakingProgram stayed AR1Wyj3C (old) after the
launch-chain relaunch — only the STANDALONE pool-init.ts ever wrote it; amm-init
(the folded launch path) never did. Effects: create-claim-alt derived 16 wrong
ALT keys under the old program + the app would derive staking PDAs wrong.
Fixes: amm-init.ts now writes stakingProgram on every relaunch; field repaired;
create-claim-alt re-run (claim ALT FzpR9tbF… = 162 keys, correct staking keys
in; dead keys inert, table cap 256 ≈ ~5 more relaunch extensions). RULE: after
ANY id rotation, re-check deployment.json fields whose writers live outside the
launch chain. Also fixed: fund-launch's stale "Next: anchor run create-pool"
hint (→ launch-bundle).

**Freeze frontend typecheck drift (fixed 2026-10-02, later session):** kev's
`npm run build` in app/ (tsc -b && vite build — vite dev/HMR NEVER
typechecks) failed 3×: decodeStakePosition already decoded
frozenUntilDay/freezeBonusBps but the `Position` interface + fetch mapping in
usePositions.ts never carried them through (would have shown EVERY position
unfrozen at runtime, not just a type error); freezeQuote carried an unused
frozenShareBps param (popularity scales the BONUS, never the slider RANGE) —
removed + caller updated. Build-gate rule now in BOTH AGENTS.md files
(workspace + repo `app/` section): app changes END with green npm run build.
Launch chain grew a LAST step: `anchor run web-dist`
(scripts/launch/web-dist.sh + Anchor.toml entry + launch.ts STEPS) = that
build + fresh dep.zip of dist CONTENTS for upload (app/dist/dep.zip, the old
manual `cd app/dist && zip -r dep.zip .`); runs last because the build bakes
app/public/deployment.json in, and a web failure there touches nothing
on-chain; rm-first zip + verifies deployment.json/index.html landed in the
archive; verified green (124 files, 5.6MB). Shell traps hit while writing it:
[[zip-grep-pipefail-gotchas]].

**Post-launch owed:** VPS keeper/announcer still point at the OLD deployment —
SETTLED 2026-10-05: announcer restarted 13:55 EDT, verified watching the freeze instance (read-only ssh check). STRUCTURAL NOTE: svps (~/.zshrc) syncs + npm-installs but NEVER restarts the systemd units — a new-deployment cutover is always svps + manual `systemctl restart afho-announcer` (proposed appending the restart to the svps ssh tail; kev's call). Also observed 10-05: afho-keeper-watch unit inactive (may be a normally-inactive watchdog — unverified). momentum_score = 0 until the first
update_tradeday_stats completes on a real trading day → freeze rate card reads
FULL-BEAR (120d max, +50% cap) initially — expected, not a bug. Checklist
race-window section REMOVED 2026-10-02 per kev (calls it a non-issue).
Rotation procedure/diagnosis now scripted: see [[program-key-rotation-devnet]].

**Anchor.toml is kev's ops notebook (2026-10-02):** he strips comments during
rotation edits, then explicitly asked for the notes RE-ADDED "with
corrections/additions considering the new features/launch" — keep the curated
blocks current when features/IDs change: key-rotation header (script + why +
never-auto-syncs const), per-script comments (corrected — no Switchboard-era
claims; create-pool marked recovery-only; amm-init notes freeze params +
stakingProgram write), VPS/systemd block (+ announcer-restart-after-
deployment.json-rewrite rule + app zip cmd), devnet-only section (with the
no-cluster-guard warning), tests block (ANCHOR_PROVIDER_URL localhost rule),
freeze-feature block (3 rules + momentum-0 full-bear note). 42 script entries
unchanged, comment-only churn.
