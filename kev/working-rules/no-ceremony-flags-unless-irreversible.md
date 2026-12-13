---
name: no-ceremony-flags-unless-irreversible
description: kev rejected devnet dry-run flags — no preview/ceremony steps for
  reversible actions; flags only guard genuinely irreversible/destructive ops
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_24865490-be39-48ac-864d-cf460e03adbd
---

2026-09-20, reacting to DRY_RUN steps in the authority-rehearsal flow: "why do i need dry runs on devnet? Remove the dry run flags unless there's a real reason for them."

**Why:** he read the DRY_RUN on `rotate-authorities` as caution theater — a devnet rotation is reversible (rotate back), and even on mainnet the preview never guarded the only real mistake (a typo'd `NEW_AUTHORITY`). Running everything twice costs more than it protects.

**How to apply:** don't add preview/dry-run/confirm steps for reversible actions. Where a one-way door exists, prefer a loud zero-friction echo (e.g. print the destination pubkey before sending; `⚠ FREEZE — irreversible` for the 111…1 burn address) + a post-hoc verifier (`check-authorities`), not a two-pass flow. Flags that stay, each with a real reason: `burn-lp` DRY_RUN (irreversibly destroys the launch LP — the one-way door of the whole launch), `twitter-announcer` DRY_RUN (guards posting to the REAL X/TG channels), `reset-devnet`/`rebalance-sol-pool` (inverted EXECUTE=1 defaults for destructive moves — default-noop, never accidental). Related: [[launch-steps-automated-not-manual]] (same instinct applied to launch steps).
