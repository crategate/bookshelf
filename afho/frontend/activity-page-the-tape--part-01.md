---
name: activity-page-the-tape--part-01
description: Activity page "The Tape" (/activity) BUILT 2026-10-12 + GUI-verified, NOT
metadata: node_type: memory type: project originSessionId: sess_8385a988-d6bc-4394-b147-a9e3a0a8a3a3
part_of: activity-page-the-tape
part: 1 of 2
---
Activity page "The Tape" (/activity) BUILT 2026-10-12 + GUI-verified, NOT
deployed. THREE entry points (kev's ask): Features dropdown in SiteNav
FEATURE_ITEMS (last item), homepage wallet-bar "Recent Activity" pill
(title "Your protocol activity", coming-soon label gone), and an
"Activity" row INSIDE the connected wallet dropdown via
components/AfhoWalletButton.tsx (WalletMultiButton replica w/ same
classes — the stock UI package has no slot to inject items; used in
WalletDashboard header + Activity header, prompts keep the stock button).
Files: app/src/pages/Activity.tsx/.css, hooks/useWalletActivity.ts,
lib/activityDecode.ts (pure classifier, node-runnable),
tools/validate-activity.ts (live-devnet decode validator, `node
tools/validate-activity.ts [pk]` — node 24 runs the TS natively).

**Why:** kev's spec: every confirmed protocol event for the connected
wallet, newest on top, plain rows, Solscan link with logo revealed on
hover, manual AFHO transfers behind a reveal toggle, floating column
labels; Records page header floats at viewport top when scrolled.
