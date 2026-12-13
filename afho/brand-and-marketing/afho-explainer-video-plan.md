---
name: afho-explainer-video-plan
description: 2026-10-24 plan for kev's 3-min employer-facing AFHO demo video —
  causal-spine framing (jev 0.81), beat sheet, shoot runbook (stop VPS keeper,
  NO live halt-drill), OBS stack, director's cut; shoot pending
metadata:
  node_type: memory
  type: project
  originSessionId: sess_7fcbed3d-b474-4791-a50d-165ed394c61b
---

2026-10-24: kev wants a simple 3-min screen-capture + voice explainer of AFHO, mostly to send to EMPLOYERS (job-hunt context, tentative "probably/I don't know"). His draft framing was "2 themes (market status, self-aware ticker) + 2 features (staking lock, offer-desk)" toured in parallel, with a crank-oracle state cycle threaded through.

Recommended reframe delivered (plan accepted as advice, shoot NOT done): ONE causal spine — the protocol is market-aware; flip the state once live and watch everything downstream react (status tile → freeze rate card → desk). jev_decide 0.81 that this dominates the parallel tour. "Self-aware ticker" is kev's own phrase and the hook; say it in the first 15 seconds.

Beat sheet: 0:00–0:20 hook; 0:20–0:50 theme 1 (calendar PDA, Rule 7.12 breaker reading SPYx pools on-chain, no trusted server); 0:50–2:10 the live set-oracle ripple — freeze FULL-BEAR +50% rate card is the single best 15s ("a function of the last 120 trading days of SPY"); 2:10–2:40 engineering-proof cuts (tests, halt-drill artifacts, Squads authority rotation, atomic Jito launch bundle); 0:40 close + repo end card.

Shoot runbook: mechanics live in [[bount-test-watch-demo-mechanics]] (STOP VPS afho-keeper first; set-oracle ≥15s apart; day idx +1 per →0 cycle). NEVER run halt-drill live on camera (10-24 first-drive-swap CLMM SwapV2 panic — [[halt-drill-247-lockout-2026-10-24]]); halted beat = narrate over artifacts unless rehearsal proves set-oracle can display it. Restore states + restart keeper after the shoot. Pre-stage zero dead air: funded dev wallet connected, vested position ready to freeze, offer ready to claim, pages pre-loaded; rehearse the cycle twice; one live take with a deliberate 5s pause per state for trimming.

Recording stack (Linux): OBS, app-window-only 1080p, mic on separate track; trim in LosslessCut/Kdenlive; ~420-word narration read twice then delivered off bullets, never verbatim. Craft rules given: narrate why-not-what; flash a Solscan tx (prove-it's-real beats polish); one 15s war story (Q64.64 decode or the 24/7 lockout); lower-third captions (muted viewing); clean browser profile; SKIP the marketing surface (/activity, ecosystem logos, wallet buttons). Ship: unlisted YouTube + README link + 3-sentence written summary; keep raw footage for an 8–10 min director's cut for technical reviewers.

Pending kev: rehearsal to verify which states set-oracle can cleanly drive on camera, then the shoot.
