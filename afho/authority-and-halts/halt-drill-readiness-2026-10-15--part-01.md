---
name: halt-drill-readiness-2026-10-15--part-01
description: audit → root cause found → fix applied + rebuilt same session. Drill NOT yet run by kev.
metadata: node_type: memory type: project originSessionId: sess_1aa24272-38a4-4374-b3f8-2dec8a7154cc
part_of: halt-drill-readiness-2026-10-15
part: 1 of 4
---
2026-10-15 audit → root cause found → fix applied + rebuilt same session. Drill NOT yet run by kev.

**READY on-chain** (Helius devnet = .env RPC_URL): all 3 programs live (crank D97EMFzM / amm 6Bx8dfQJ / staking 4nR94hVM); bounty_config.authority AND market_calendar.calendarAuthority both = la.json 8wUKTo4J… (28.26 SOL — drill needs ~2–3 incl. its automatic 0.2 SOL vault top-up); halt_state all zeros (breaker disarmed, pools = 111…1 — fine: the drill creates + pins its OWN two drill pools, arms itself); 5 devnet CLMM amm-configs at dataSize 117 (pool-scan precondition); IDL declares all 17 ixs incl. the 5 the drill calls and decodes all 4 live account types. Old instance 2qsD9Hx4 still live but inert (its bounty authority = vault 3iLqKFND).

**ROOT CAUSE of the stale IDL address** (NOT just a sibling-session artifact): the crank is native (no declare_id! in deployed code); the anchor CLI generates its IDL from the never-deployed shim `programs/crank-oracle/src/idl_spec.rs` (`--features idl-build`), and that shim's `declare_id!` still said 2qsD9Hx4 — the ONE pin the 10-02 rotation never synced (script seds constants.rs only). So EVERY anchor build since 10-02 re-emitted the old address (git log -S proved the line was never D97EMFzM). Went unnoticed because launch-chain/keeper scripts resolve program IDs via anchor.workspace/Anchor.toml pins (correct); only scripts that build a client straight from the IDL JSON — the halt-drill class, `new anchor.Program(idl, provider)` — read `idl.address`, derive old-instance PDAs, and abort cleanly at the authority check. A misfire is not possible.

**FIX APPLIED (UNCOMMITTED working tree on main — 6 files as of 10-16: idl_spec.rs, tools/rotate-program-keys.sh, halt-drill.ts, scripts/lib/clmm.ts, halt.rs, tests/mod.rs — one "make the halt drill actually work" change set awaiting kev's commit decision)**: idl_spec.rs `declare_id!` → D97EMFzM (zero runtime effect — shim never deployed; its idl_discriminators_match drift test passed) + rotate-program-keys.sh now seds BOTH crank pins (see [[program-key-rotation-devnet]]). anchor build run green; verified IDL now D97EMFzM, 17 ixs intact, amm/staking IDLs unchanged. Blast radius of the pre-fix mismatch was zero: on-chain programs + frontend unaffected (app uses app/public/deployment.json + hand-mirrored types, never target/idl); standing caution was svps (syncs target/idl to the VPS keeper) — safe again post-fix.
