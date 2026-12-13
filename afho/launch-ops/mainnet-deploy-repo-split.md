---
name: mainnet-deploy-repo-split
description: 2026-10-15 mainnet-afho = SEPARATE repo at /testy-token/ (root 1f719e7, private GitHub crategate/mainnet-afho): 9 devnet ixs stripped, gates green; launch-wizard branch = one-command deploy with fresh wallets (c23f32e); deploy-day = vanity mint + anchor run deploy
metadata:
  node_type: memory
  type: project
  originSessionId: sess_ffd2112d-b811-4b4b-8b76-fecf854921f1
---

The mainnet deployment repo lives at `/home/kev/dev/sol/testy-token/mainnet-afho/`
(renamed from consolidated-mainnet; fresh root commit `1f719e7`, 336 files, private
remote https://github.com/cragate/mainnet-afho → cragate/mainnet-afho, HTTPS via gh
token — SSH keys denied). Created 2026-10-15 from consolidated-testy-token main (freeze
merge `5a5d7e4`) + the Phase-0 shared fixes. kev OVERRODE the earlier "orphan mainnet
branch" idea: separate directory next to the big repo, and NEVER land work on the dev
repo's main (branches + plan approval first; see [[kev-no-changes-on-main]]).

`launch-wizard` branch (commit c23f32e) ships `anchor run deploy` =
scripts/launch/deploy-wizard.ts: repo gate (.deploy-repo marker; dev tree refuses
mainnet), typed MAINNET gate with money box, preflights (tools/RPC+genesis/NYSE
window/USDC_TO_LP/metadata uri), fresh launch/buyer/keeper wallets via solana-keygen
subprocess (phrase + confirm-a-word, gitignored keys/), Anchor.toml provider.wallet +
.env BUYER_WALLET_KEY auto-written, live funding bars (SOL+USDC per wallet; SOL legs
auto-sendable from launch wallet; devnet airdrop assist; USDC needs shown on BOTH
clusters — the bundle preflight enforces them everywhere), rotate-program-keys +
anchor deploy (throwaway mint on devnet, vanity-mint typed gate on mainnet), the
launch chain step-by-step (shared scripts/lib/launch-steps.ts; --from resume),
set-keeper + VPS handoff sheet + no-secrets manifest in keys/. Crash-resume via
.wizard-state.json. Dry: `anchor run deploy -- --dry`. Rehearse:
`DEPLOY_CLUSTER=devnet anchor run deploy` (dirties Anchor.toml cluster — restore with
git checkout -- Anchor.toml). Ported to the dev repo too (launch-wizard @ 0fe4e09,
refuses mainnet there; pushed via one-shot HTTPS URL — SSH is denied in the zcode env).
2026-10-15 PM kev chose CALLING-WALLET funding (mainnet-afho 3e410e4): the solana-CLI
config wallet funds all three fresh wallets (USDC ATA + transfer + padded SOL, one tx
per recipient, confirm prompt over the caller's live balances) — one honest funding
graph, disclosed dev buy, caller holds NO protocol power; CEX-scatter funding rejected
as obfuscation-flavored. Screener self-check links (rugcheck/dexscreener) on finish.

Stripped there (dev repo keeps ALL of it for devnet): crank-oracle 4 ungated test ixs
(+ discs/dispatch/idl_spec/RulesSpec/queue_rules + CLMM_PROGRAM_ID_DEVNET allowance), amm
load_test_data/load_offers/reset_devnet_state/migrate_offer_list (+ CPMM_PROGRAM_DEVNET
arms), staking update_amm_program (kev confirmed: contracts immutable from launch, no
AMM-replacement path — recorded in its MAINNET_CHECKLIST), scripts/devnet/, devnet keeper,
ts-mocha suites, sim/, tools scratch (kept rotate-program-keys.sh/which-idl/verify×2),
GUI harness + screenshots, /demo + /logo-demo, DEVNET announcer watermark, .claude/.agents.
Gates green: cargo test 55/55 (litesvm disc-match now 13 ixs), anchor build, app tsc+vite,
web-dist dep.zip. Anchor.toml = cluster mainnet + [programs.mainnet] placeholder pins (the
devnet-instance IDs; deploy day = tools/rotate-program-keys.sh fresh keypairs → rebuild →
prep → launch). target/deploy keypairs were copied locally (gitignored) so builds don't
regenerate IDs.

2026-10-21 note: mainnet-afho HEAD = 3e410e4, target/deploy artifacts present from
the Oct-15 gates build — amm 702,456 B / crank_oracle 160,912 / staking 431,264
(≈37KB under dev builds, the stripped ixs). Sizes predate the Q64.64 halt.rs port,
will drift when it lands ([[halt-drill-readiness-2026-10-15]]). Deploy-cost math at
current SIMD-0437 rent: [[alpenglow-simd0437-rent-deploy-fees]].

Gotchas: pending-calendar bell test reworked to a tz-variant (on the activating crank the
recorded bell ts is re-derived under the NEW calendar — assert et(15:0) not et(16:0));
mev-keeper-mainnet.ts is the ONLY keeper there; app RPC fallback now follows
deployment.json cluster (main.tsx fetch at startup, VITE_RPC_URL overrides).

Branches: `launch-wizard` exists in BOTH repos (big repo = ref only, another kev session
was editing rotate-program-keys.sh + crank idl_spec.rs on main at split time — rebase the
wizard work on whatever lands). `frontend-residue-fixes` on the dev repo holds the Phase-0
commit (fdd2bf8) pulled off main for kev to PR: LLM-comment scrub of staking/lib.rs +
posrVault tile removal + cluster-aware RPC fallback + MarketStatus copy.

2026-10-28: the GitHub remote is PUBLIC (flipped ~10-24; last push 10-24 = the "two
ideas / two features" README; kev made it a jobhunting portfolio piece). A
clone-what-the-public-sees scan came back CLEAN: no .env or keypair JSONs in tree or
full history, no IPs/VPS strings (only SVG-path false positives), .env.example
placeholders-only. Verdict KEEP PUBLIC (jev 0.69): design already public via site +
litepaper + devnet on-chain IDLs, git history (10-15+) = prior-art evidence, README
gets stronger post-launch linking canonical CA + LP-burn tx + renounce receipts.
Middle path offered (private for launch week only, republish after) costs nothing;
what to actually protect = launch TIMING + brand plumbing, not the code. Copycat-clone
risk assessed low (jev 1.2/5) — see [[launch-attack-defense-2026-10-28]].
