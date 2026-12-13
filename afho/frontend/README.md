---
book: afho
chapter: frontend
audience: shop
imported_from: zcode memory store testy-token-292fe30c97ab47b3
imported_on: 2026-12-11
---

# frontend

Performance architecture, state, GUI testing, CSS and layout traps.

Imported on 2026-12-11. Facts are as of the dates stated inside each piece.

## Pieces

- [activity-page-the-tape--part-01](activity-page-the-tape--part-01.md): Activity page "The Tape" (/activity) BUILT 2026-10-12 + GUI-verified, NOT
- [activity-page-the-tape--part-02](activity-page-the-tape--part-02.md): How to apply:**
- [afho-frontend-bundle-optimization](afho-frontend-bundle-optimization.md): 2026-10-02 bundle assessment of app/ — measured baseline (JS 356KB gzip, already well-split), the 4 pending wins awaiting kev's go (.htaccess compression, public-file...
- [afho-frontend-perf-architecture](afho-frontend-perf-architecture.md): AFHO app FX performance rework 2026-11-30, compositor-only keyframes, burst scheduling, harness tools, measured numbers, remaining levers
- [afho-state-image-pipeline](afho-state-image-pipeline.md): Tools + gotchas for the AFHO market-status photo pools — normalize:images (luma clamp / resize / re-encode, originals backup), review:images propose→approve page...
- [design-skills-and-tightness-proposal--part-01](design-skills-and-tightness-proposal--part-01.md): : kev wants the front-end taken to professional tightness. Installed
- [design-skills-and-tightness-proposal--part-02](design-skills-and-tightness-proposal--part-02.md): chart pass (SupplyStakeChart, kev's live rulings on the preview):
- [flex-wrap-phantom-line-bug](flex-wrap-phantom-line-bug.md): 2026-10-12 — this browser engine's flex-WRAP line-breaking acts as if a constant ~200px phantom item rides the row; diagnosed by binary-searching the max fitting flex...
- [frontend-state-mgmt-assessment-2026-11-04](frontend-state-mgmt-assessment-2026-11-04.md): 2026-11-04 app/ state-mgmt modernization — IMPLEMENTED on branch `state` (3 commits); zustand stores + finished Query migration; NOT merged, NOT deployed; educational...
- [frontend-tasks-use-gui-testing--part-01](frontend-tasks-use-gui-testing--part-01.md): For front-end/visual tasks kev explicitly instructed: "make sure to use any front end skills for these tasks" (2026-09-18, during the market-status...
- [frontend-tasks-use-gui-testing--part-02](frontend-tasks-use-gui-testing--part-02.md): How to apply:**
- [frontend-tasks-use-gui-testing--part-03](frontend-tasks-use-gui-testing--part-03.md): Gotchas: only one vite server per port (a `--strictPort` second launch crashes leaving the stale server serving chimeric CSS; the running server may...
- [iab-gui-testing-traps](iab-gui-testing-traps.md): IAB browser automation traps in this repo's GUI passes (screenshot coords, glitch-animation actionability timeouts, wedge recovery)
- [market-status-stale-badge-broken](market-status-stale-badge-broken.md): Market-status tile "Stale" badge is semantically broken (compares wall clock to a bell timestamp) — removal recommended, edit pending kev's go
- [never-css-grid-use-flex](never-css-grid-use-flex.md): kev 2026-10-12, emphatic — "do not use grid. NEVER USE GRID. flex. — CSS grid is banned for app layout; flexbox only, even for responsive tile rows
- [tx-result-modal-system](tx-result-modal-system.md): 2026-10-12 BUILT + GUI-verified — branded TxResultModal replaces every alert() in stake/freeze flows (explorer buttons w/ hand-drawn logos, red failure variant...
