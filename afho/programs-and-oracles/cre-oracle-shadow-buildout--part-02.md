---
name: cre-oracle-shadow-buildout--part-02
description: verdict — SHELVED ON COST (kev + jev 0.79):** public estimates ~$200/mo for the cadence + Chainlink Labs...
metadata: node_type: memory type: project originSessionId: sess_10d4d403-deef-4c24-a9b8-32cb4281ba08
part_of: cre-oracle-shadow-buildout
part: 2 of 2
---
**2026-09-29 verdict — SHELVED ON COST (kev + jev 0.79):** public estimates ~$200/mo for the cadence + Chainlink Labs answered the access request with a "commercial conditions" VIDEO CHAT invite (enterprise sales motion, no published metered price). Against a $6k pool / $1.1k buy-in that's a hard no. LAUNCH ORACLE = the existing calendar+SPYx system (kept running; nothing paused, nothing to unwind). CRE assets stay dormant at zero cost: cre-oracle program live-but-inert on devnet, workflow project complete + dry-sim-proven, revival = secrets→deploy→activate (~an afternoon) IF Chainlink ever publishes self-serve pricing in single-digit $/mo. kev may send one email asking for a published per-execution rate (<$30/mo or out); do NOT take a sales call for this. Do NOT run cre workflow deploy.

**2026-09-29 bring-up state:** kev logged in (account created; dedicated AFHO account). DRY SIMULATION GREEN E2E: real massive fetch + clamp math verified live (raw=massive:open, ET dow=2 minute=814 off=-14400, RTH passthrough correct) + real RPC read + write decision. Program DEPLOYED devnet (2H8GEt…), cre-init run (authority=la.json 8wUKTo4J…, devnet-prod pins, market_status at 99 sentinel). **PENDING: Chainlink deployment-access approval (cre account access request submitted 09-29 — manual review, they contact by email)** — gates secrets/deploy/activate/broadcast. CLI gotchas (all fixed, in README): project.yaml rpcs = LIST of {chain-name,url}; .env at PROJECT ROOT; zod .url() broken in QuickJS (regex instead); sim log timestamps mislabeled Z (runtime.now is correct); anchor TS needs PublicKey objects for pubkey args. kev's Backpack devnet key in CRE_SOLANA_PRIVATE_KEY ✓, fresh EVM key generated ✓ (both in project-root .env).

Related: [[switchboard-shutdown-oracle-migration]], [[state-encoding-restored-0-open]], [[launch-steps-automated-not-manual]], [[afho-launch-plan]]
