---
name: frontend-tasks-use-gui-testing--part-01
description: For front-end/visual tasks kev explicitly instructed: "make sure to use any front end skills for these tasks"...
metadata: node_type: memory type: feedback originSessionId: sess_f6bf2875-1320-41ec-88c2-a175531479e8
part_of: frontend-tasks-use-gui-testing
part: 1 of 3
---
For front-end/visual tasks kev explicitly instructed: "make sure to use any front end skills for these tasks" (2026-09-18, during the market-status tile work; repeated 2026-09-19).

**Why:** computed-style checks alone passed a broken tile twice (square-corner vignette leak; stale-HMR CSS chimera) that screenshots/pixels would have caught — kev reviews the UI live in the in-app browser and finds what DOM assertions miss.
