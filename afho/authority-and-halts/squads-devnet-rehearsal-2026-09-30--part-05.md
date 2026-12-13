---
name: squads-devnet-rehearsal-2026-09-30--part-05
description: Related: [[trade-days-live-and-set-keeper]], [[afho-buyin-holdings-management]],
metadata: node_type: memory type: project originSessionId: sess_ddc5988a-3801-4c96-9a9d-00d554cbe770
part_of: squads-devnet-rehearsal-2026-09-30
part: 5 of 5
---
Related: [[trade-days-live-and-set-keeper]], [[afho-buyin-holdings-management]],
[[switchboard-shutdown-oracle-migration]]

10-01 EVENING: squads keeper-rotate LANDED (amm keeper = AfnKWt4e VPS; all 4 authorities = vault 3iLqKFND); deployment.json + squads.ts STAKING const fixed Fzqz → AR1Wyj3C (owe: re-run create-claim-alt + svps sync). See [[mainnet-readiness-audit-2026-10-01]].

**2026-10-02 — THAT WHOLE INSTANCE IS BEING REPLACED:** for the Freeze-feature
build kev chose a NEW devnet instance entirely — all three program keypairs
rotated (old amm AU19M8EL / crank 2qsD9Hx4 / staking AR1Wyj3C + old mints
orphaned on-chain, keypairs archived ../archived-keypairs-2026-10/), fresh
mint wUn444fU…, and la.json pays every init so it holds ALL keys on the new
instance — no multisig anywhere in the flow. The vault-held authorities,
keeper rotation, holidays/pool-pin exercises documented above remain true ONLY
for the ORPHANED old programs (moot going forward; recover their rent later
with archived keypairs). Squads CLI itself stays the ops tool for mainnet.
Rotation state + remaining steps live in [[freeze-lockup-feature-design]].
