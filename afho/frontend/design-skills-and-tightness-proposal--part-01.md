---
name: design-skills-and-tightness-proposal--part-01
description: : kev wants the front-end taken to professional tightness. Installed
metadata: node_type: memory type: project originSessionId: sess_3c673106-f843-4e9d-90e4-e5c7ba625ce0
part_of: design-skills-and-tightness-proposal
part: 1 of 2
---
2026-10-30: kev wants the front-end taken to professional tightness. Installed
design skills at `~/.agents/skills/`: **design-taste-frontend** (leonxlnx,
layout.md/type.md are the gold), **impeccable** (pbakaus, polish/typeset
critique workflows), **emil-design-eng** (animation + component polish tables).
Research verdict: 4/8pt spacing grid + ~1.25 type ratio for product UI, golden
ratio ONLY for display moments and big splits (hero 61.8/38.2), NOT system-wide.

Audit findings (measured live, day-34 instance, buyer wallet EuFDjb…vECS has 8
positions/7 freezeable — good GUI tape): 25 font sizes in one render (15 in a
9.3–15.2px mush), rewards total at 9.6px, claims header vs cards 9px left-edge
offset, 176px desktop nav, 34.5px freeze button (44px floor), no
spacing/type tokens in tokens.css, desk speaks px while home speaks rem.

2026-10-30 rev 2 RULINGS from kev (standing taste law):
- NO font-weight above 400 anywhere (300 wordmark ok); bold = "fisher price UI"
- hero golden cut with MARKET STATUS as the bigger share (61.8%), no price in
  the market tile
- positions: ONE card per row at every width (never 2-col), tax line
  (posrTaxRaw, the claim-time withholding) removed entirely, structure approved
- freeze drawer approved, preset day buttons 32px
- offer desk: ONLY remove "floor held" copy + add USDC price w/ SOL equiv per
  tile; everything else stays as built
- nav: keep the real architecture (logo+ticker, Features dropdown, Buy AFHO,
  X/TG, Menu on mobile), do not redesign IA
- METHOD (after rev1 mockup failures: vw units in lanes overflowed, gradient
  boxes for logos read as broken images, static sheet can't collapse): static
  HTML mockups RETIRED. Research + kev direction = coded prototypes. New
  pipeline: preview branch, redesign gated behind ?rev=next (default render
  untouched), DEV-only ?gui=<pubkey> auto-connect extension of the existing
  tree-shaken harness, captures via design-proposals/capture.sh (playwright CLI
  --channel=chrome, --wait-for-selector, --full-page; PROVEN on real app
  2026-10-30, renders/proof/). IAB screenshots wedge after ~1-2/tab (see
  [[iab-gui-testing-traps]]); headless chrome + dedicated --user-data-dir is the
  reliable capture path.

Deliverables in `testy-token/design-proposals/`: PROPOSAL.md (audit + tokens +
view proposals + 5-step sequencing), capture.sh, renders/proof/ (3 real-app
captures), mockups/index.html (rev 2, retired, rulings applied), before/ (9
live shots), after/rev2/ (6 lane captures). NO app code touched yet. Awaiting
kev's go on the preview-branch technique.

Related: [[freeze-lockup-feature-design]], [[frontend-tasks-use-gui-testing]].


2026-10-31 PREVIEW PIPELINE LIVE (this supersedes the static-mockup method):
worktree `consolidated-testy-token-preview` (branch design-preview, from main
ffafb0b + the parallel session's WIP overlay: Positions.tsx/components.css/
records.json/useUnstakeAll.ts + app/.env + target/ + tsconfig.app.json types
["vite/client","node"] + --no-save @types/bn.js). Serve:
`npm run dev -- --port 5201 --strictPort` from its app/. URLs: `/` = current
(byte-identical default verified), `?rev=next` = candidate, `&gui=<pubkey>` =
harness auto-connect (RevExtras.tsx: select() triggers provider autoConnect
with NO ARGS → PublicKey.default, so the pk swap must NOT be gated on
connected — call adapter.connect(pk) on a bare timer), `&autofreeze=N&previewfreeze=1`
opens drawer N regardless of market state (UI gate only, tx path intact).
capture.sh (playwright --channel=chrome, translate WxH→W, H) →
design-proposals/renders/pairs-*.png; gallery at design-proposals/gallery/.
Freeze drawer = PositionsNext.tsx; rulings live in rev-next.css. Build green.
The dev loop now is: edit in worktree → HMR → capture.sh → done. Cheap.
