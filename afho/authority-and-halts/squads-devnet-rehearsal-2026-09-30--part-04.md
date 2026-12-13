---
name: squads-devnet-rehearsal-2026-09-30--part-04
description: the VPS watch signs as VPS id.json (AfnKWt4e… — pubkey re-derived from
metadata: node_type: memory type: project originSessionId: sess_ddc5988a-3801-4c96-9a9d-00d554cbe770
part_of: squads-devnet-rehearsal-2026-09-30
part: 4 of 5
---
  the VPS watch signs as VPS id.json (AfnKWt4e… — pubkey re-derived from
  /root/.config/solana/id.json 10-01; the pre-rehearsal soak keeper). All amm
  day-flow ops (make_offers/update_tradeday_stats/dex_buyback/buy_the_dip/
  distribute) gate on `caller == authority || keeper`; authority = the vault
  (can't sign directly), so NOTHING the VPS signs passes until the keeper
  slot moves. set-oracle still works because test_set_state is
  permissionless-with-fee. The watch journal's "simulation failed (already
  built today?)" lines are UnauthorizedCaller in disguise (guessed messages —
  nothing was built, no cleanup needed). Fixes: (a) immediate, no on-chain
  action — run the watch on the PC via `anchor run bount-test-watch` (MUST
  be anchor run so ANCHOR_WALLET=la.json; raw ts-node grabs PC id.json
  DQ6AdHxG… and fails identically), stop the VPS watch first; (b) durable —
  Squads proposal wrapping amm set_keeper. check-authorities ✗s on the four
  authorities are the EXPECTED post-§6 state, not breakage — the
  load-bearing line is "amm keeper".
- **10-01 keeper-rotation command HANDED TO KEV (verified, NOT executed —
  his squad rehearsal):** on the VPS, `cd /root/buyer && yarn squads run
  SQUAD=3YG9dSoDfWZKuJJJFdo37r2oYeKvo6AtRDNpaTQgi29V IX=keeper
  NEW=AfnKWt4eAEt35pNp9MmkjKGmpPZaFHvsqUWpx2qxPvgL`. Pre-flights verified:
  set_keeper disc 665e174e9ddef3d6 = CLI DISC.setKeeper; IDL accounts
  [authority, amm_state] + single new_keeper:pubkey arg match the CLI's
  authorityIx composer (vault signer idx 0); VPS /root/buyer/.env
  BASE_MINT=dj8CpJUH… ✓. `run` = propose → auto-approve with held funded
  member keys (3-of-5 needed; VPS holds buyer-0..3) → execute; pauses with
  the exact follow-up approve command if <3 funded. Read-backs: propose's
  `targets:` line MUST show ammState 4UkFsYJHzLgRQdb1HAsX9zfJXcNHzC6YJcMdU
  ACnQa2b; after execute, check-authorities "amm keeper" flips 8wUKTo4J… →
  AfnKWt4e… and the watch stops throwing 0x1770 (restart
  afho-keeper-watch if stopped). POST-STATE: the VPS wallet becomes the
  ONLY valid day-flow signer — a PC-side watch (la.json) would then fail
  the gate; run ONE watch at a time.
