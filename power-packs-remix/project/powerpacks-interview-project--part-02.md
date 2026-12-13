---
name: powerpacks-interview-project--part-02
description: Demo polish pass 2026-11-07 (uncommitted on `demo-loop`, verified on a
metadata: node_type: memory type: project originSessionId: sess_2784ab5f-2558-4a14-87bc-ab39fc2e2a1b
part_of: powerpacks-interview-project
part: 2 of 8
---
Demo polish pass 2026-11-07 (uncommitted on `demo-loop`, verified on a
second dev-server instance :8082 so Kev's :8081 stayed up; lint+tsc
clean): (1) Kev hit a hydration-mismatch LogBox popup on web — root
cause: `web.output` was "server" (SSR) and zustand persist's
localStorage rehydrate RACES React's hydration render (server always
renders the $500 default wallet); machine-dependent flake, didn't
reproduce on identical state in my browser. Fixed: `web.output` →
"single" (SPA — no SEO/API routes, data is client-fetched) + store
`skipHydration: true` with rehydrate in a root-layout mount effect, so
the race is structurally impossible. app.json changes only apply after
an `expo start` restart. (2) Bottom nav was pinned LEFT of the centered
phone column on wide windows — RNW/CSS gotcha: a child with
`alignSelf: 'stretch'` clamped by `maxWidth` falls back to flex-start;
use `width: '100%'` + maxWidth under the container's
`alignItems: 'center'`. Nav is plain absolute Views in the tabs layout
— no portal anywhere in src. (3) Feed entrances re-timed per Kev
("much too snappy, occurs too quickly into view") — that ad-hoc
enterDelayMs/baseMs-per-call re-timing was SUPERSEDED hours later by the
REVEAL_TUNING queue design (see the lazy-lists note above); pacing now
lives only in that table.

Bottom nav hide-on-scroll (2026-11-07, verified): standard pattern —
scroll down eases the bar below screen (250ms easeOutCubic), any
up-scroll eases it back, tab switch resets to shown. Direction = offset
deltas with a 4px epsilon so wobble never flips; lives in bottom-nav.tsx
alongside Kev's glass backdropFilter bar restyle. Structural:
ScrollViewportProvider MOVED from PacksScreen up to AppTabs so screens
and the nav share the scroll-viewport context; future screens attach
their ScrollView via useScrollViewport(). React Compiler lint rejects
writing a shared value in a second effect — the tab-reset write had to
merge into the nav's registration effect (re-registers per pathname).

Level selector reworked 2026-11-07 per Kev's direction (uncommitted,
lint+tsc clean): the horizontal snap carousel of tier pills is GONE —
`level-carousel.tsx` → `level-grid.tsx` (`LevelGrid`), static rows of
exactly 3 pills (flex: 1 equal thirds), and any remainder tier on the
high end is DROPPED rather than shown in a partial row ("rows of 3
only" — 9 tiers = clean 3×3 today, rule only bites if count stops being
a multiple of 3). Pill visuals/tier dot colors/a11y labels unchanged;
only the Packs `index.tsx` import touched. Kev wants simple static
grids over scroll carousels for the tier ladder.

Measurement gotchas from that pass: Chromium reload scroll-restoration
+ sticky exposure means a reload doesn't re-arm lazy entrances, and
globals/intervals set before a reload are wiped — to capture an
entrance animation in the IAB, install an in-page sampler via evaluate
right after domcontentloaded and read the samples array in a later
evaluate. Metro's dev `require` is unreachable from page context
(couldn't read LogBoxData logs). The IAB browser's localStorage
persists ACROSS ZCode sessions (a "fresh" load showed Kev's $400
wallet) — expect non-default demo state when browser-verifying.

Verified Reanimated 4.7 / SDK 58 gotchas from this work (cost real
investigation): **`entering` Keyframes on WEB leave elements pinned
`position:absolute` with a fixed box after the cleanup timeout (~5x
duration later) via scheduleAnimationCleanup → setElementPosition —
collapses any in-flow list; use shared values + withTiming/withSequence
transforms instead (works native + web)**; custom entry FUNCTIONS do not
animate on the web runtime at all (it only animates presets and Keyframes
— `presetName` lookup); built-in SlideInLeft/Right slides a full window
width; RN 0.88 ScrollView refs need the `ScrollViewInstance` type; expo
lint's React Compiler rules fail on setState-called-inside-effect; in the
IAB browser, programmatic el.scrollTo() on the RNW ScrollView div silently
no-ops — drive scroll with cua.scroll real input when testing.
