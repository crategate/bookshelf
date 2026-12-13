---
name: trade-days-live-and-set-keeper--part-02
description: anchor run trade-days`** (`scripts/devnet/trading-days-live.ts`) — live twin of
metadata: node_type: memory type: project originSessionId: sess_ddc5988a-3801-4c96-9a9d-00d554cbe770
part_of: trade-days-live-and-set-keeper
part: 2 of 4
---
- **`anchor run trade-days`** (`scripts/devnet/trading-days-live.ts`) — live twin of
  tests/trading-days.test.ts: drives the 12-day state cycle via test_set_state and
  REAL swaps through the pinned CPMM pool, sized from live vault reserves via
  integer constant-product math (buy +2% → realized 2.00%). DAY rolls verified by
  read-back; cleanup snaps market_status back to calendar truth (evalState +
  fromAnchorAccount from lib/calendar). `DAYS=n` truncates, `STATE_GAP_MS` spaces
  the bells. Pairing: start `bount-test-watch` first — the KEEPER fires the
  day-flow; the script is permissionless (any wallet; needs USDC for buy legs —
  pre-flight simulates the whole schedule offline and aborts with the exact
  shortfall). Smoke DAYS=1 passed 2026-09-26; full run needs ~330 USDC gross
  (id.json had 146, la.json 2958).
- **`KEEPER=<pubkey> anchor run set-keeper`** (`scripts/launch/set-keeper.ts`) —
  amm set_keeper rotation, authority-gated, burn-address refused, read-back
  verified; .env RPC_URL wins (works via bare ts-node). Live-verified by rotating
  devnet keeper la.json→id.json→back. Launch flow: set_keeper → VPS wallet
  BEFORE the ops-bundle multisig rotation; keeper needs only SOL (day-flow moves
  program vaults).
- **Offer-sheet warm-up (why no yellow bar until day 9 on devnet):** make_offers
  posts an EMPTY sheet while `calculate_momentum_score` < 5 close samples
  (cold start → momentum 0 → bear gate `totals=0` → zero listed lots). Samples
  only accumulate when the keeper OBSERVES the 0→1 close bell and lands
  update_tradeday_stats — so pace trade-days with STATE_GAP_MS=8000+ or the
  keeper's poll skips closes (also caused the state-tile day lag). First
  non-empty sheet = close after the 5th observed close.
- **Pool-pin ownership validation (2026-09-27, devnet-deployed):** set_cpmm_pool
  / set_sol_usdc_pool take the pool ACCOUNT in — must be owned by a known cp-swap
  program (amm 6024) + emit PoolPinned; set_halt_pools takes both venue accounts
  (5-account wire now) — CLMM-owned or 6017/6020; disable path skips checks.
  Identity-only (no Raydium layout parsing) so renounced-authority permanence
  can't self-DoS a genuine rotation. TS callers pass poolAAcc/poolBAcc/
  poolStateAcc. crank-oracle deploy needed `solana program extend <pid> 10240`
  (program outgrew its allocation by 552B). Phase-2 authority plan SIMPLIFIED
  per kev 2026-09-27: ONE 2-of-3 ops squad for all four authorities (was:
  calendar held back for Dec-2026 NYSE change — now runs as the squad's first
  proposal if it exists by then). Litesvm 28/28 incl. new pin-rejection test.
- **Devnet authority state:** AmmState.authority = la.json (8wUKTo4J…);
  keeper ROTATED to the VPS wallet 2026-09-27 (AfnKWt4eAEt35pNp9MmkjKGmpPZaFHvsqUWpx2qxPvgL
  = /root/.config/solana/id.json on root@77.223.214.200, 1.77 SOL) for the multi-day
  VPS keeper+announcer soak — rotate back with `KEEPER=<la-pubkey> anchor run
  set-keeper` (la.json stays authority; day-flow gate is authority||keeper so PC
  la.json still passes for bount-test-watch/set-oracle while rotated).
  solana CLI default wallet = la.json; ts-node scripts default to id.json
  (DQ6AdHxG… on PC) unless ANCHOR_WALLET set. NOTE: PC id.json ≠ VPS id.json —
  different keypairs, same filename.
- **VPS keeper/announcer setup (2026-09-27, REVISED same day per kev):** systemd
  units afho-keeper / afho-keeper-watch (Conflicts= both ways) / afho-announcer
  are installed ON THE VPS in /etc/systemd/system — driven from inside the VPS
  shell (kev's chosen flow: `svps` → `vps` → systemctl/journalctl there); the
repo vps/ folder + deploy.sh were REMOVED at kev's request. The token-repo
sync lives in the svps zsh FUNCTION in ~/dotfiles/zsh/.zshrc (symlinked
~/.zshrc): token-repo rsync (target/idl + target/types + app/public + .env +
scripts; -u protects receiver-newer files) + remote npm install.
**2026-09-30 evening: svps syncs buyer/ AGAIN** (kev restored it after it was
removed by mistake; the squads CLI is a live artifact): src + package.json +
lockfile + .env only, `keys/` HARD-EXCLUDED (the 09-27 incident rule), remote
`pnpm install || npm install`. Earlier hand-copy era:
`rsync -avzu -e "ssh -i ~/.ssh/kepkep" buyer/src/squads.ts
root@77.223.214.200:/root/buyer/src/` (did exactly that 09-30 after the VPS
was caught running the pre-hardening file; prior copy saved as
squads.ts.bak-20260930 on the VPS). VPS facts: Debian 13, systemd 257, journald persistent,
  node v24 NVM-only (units hardcode /root/.nvm/versions/node/v24.10.0/bin —
  bump on node upgrade), solana CLI in /root/.cargo/bin (NOT on non-interactive
  ssh PATH — probe failed that way), repo at /root/consolidated-testy-token,
  both scripts smoke-verified on the box. Flip-over rule: STOP the PC announcer
  before starting the VPS one (duplicate X/TG posts otherwise).
