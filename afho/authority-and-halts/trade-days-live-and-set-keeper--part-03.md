---
name: trade-days-live-and-set-keeper--part-03
description: No .so / no anchor build on the VPS** (kev asked 2026-09-27, assumed the svps
metadata: node_type: memory type: project originSessionId: sess_ddc5988a-3801-4c96-9a9d-00d554cbe770
part_of: trade-days-live-and-set-keeper
part: 3 of 4
---
- **No .so / no anchor build on the VPS** (kev asked 2026-09-27, assumed the svps
  rsync would need the built .so files): programs live on-chain — the keeper and
  announcer are RPC clients; the ONLY build coupling is `target/idl/` +
  `target/types/` → re-run `svps` after any `anchor build` that changes an IDL,
  or any scripts/ edit (incremental rsync + idempotent npm install, seconds).
  anchor CLI happens to be installed on the VPS but is never used.
- **GHOST-DEPLOYMENT GOTCHA (found 2026-10-01): after ANY relaunch/reset that
  rewrites app/public/deployment.json (new mint/programs), RESTART
  afho-announcer (and any watcher) — they load deployment.json ONCE at startup
  and pin their PDAs from it; `svps` file sync does NOT re-point a running
  process.** Symptom that cost an hour: announcer healthy (state file saved
  every 60s = heartbeat; zero journal errors) but posting nothing — the Sep-30
  20:05Z rehearsal relaunch orphaned the old market_status (BZtu1BwX…, frozen
  at 0) while set-oracle wrote the new one (AUa2AKd4…). Diagnosis path that
  nailed it: `systemctl status` ActiveEnterTimestamp (restart "that happened"
  showed Sep-28 — it never fired), startup banner's `marketStatus:` line vs
  PDA freshly derived from current deployment.json. Post-restart the queued
  0→1 fired immediately; one bogus "-100% floor decay" post also fired (stale
  floorAnnouncedRaw latch from the old deployment — self-corrects, benign).
  Also: svps does NOT exclude `.announcer-state.json` (repo-root latch file,
  gitignored, cwd-relative — NOT an anchor artifact); rsync -u only protects
  it while the VPS announcer is alive and saving. And the healthy announcer is
  journal-SILENT between events — empty journal ≠ dead; the state-file mtime
  is the liveness probe.
- **svps STRUCTURAL FACT + 10-05 VPS verification:** the svps zsh function
  (~/.zshrc:244) is exactly two rsyncs + remote npm install — it NEVER
  restarts the systemd units. A new-deployment cutover is always TWO steps:
  svps + manual `systemctl restart afho-announcer` (announcer pins PDAs at
  process startup). kev challenged this as an "owe" 2026-10-05 — read-only
  ssh check settled it: he DOES do the restart as habit (unit restarted
  10-05 13:55 EDT, latch heartbeat fresh, watching the current freeze
  instance 4nR94hVM/6Bx8dfQJ/D97EMFzM). Proposed (not applied, his call):
  append `systemctl restart afho-announcer` to the svps ssh tail — announcer
  restart is always safe (latch persists, -u protects receiver-newer);
  deliberately do NOT auto-restart keeper units (bouncing a healthy poll
  loop on no-op syncs buys nothing). Also observed: `afho-keeper-watch`
  reports inactive (possibly a normally-idle watchdog — unverified, flagged
  to kev). Working directory note: a ZCode window exit resets the shell cwd
  — use absolute paths or re-cd after session interruptions.
- Wallet-balances gotcha: web3 getParsedAccountInfo returns data.parsed directly
  (NOT a ["json", …] tuple) — a tuple check silently reads 0.
