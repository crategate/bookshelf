---
name: powerpacks-interview-project--part-07
description: VERIFICATION GOTCHA (2026-11-10): the IAB pane can report
metadata: node_type: memory type: project originSessionId: sess_2784ab5f-2558-4a14-87bc-ab39fc2e2a1b
part_of: powerpacks-interview-project
part: 7 of 8
---
VERIFICATION GOTCHA (2026-11-10): the IAB pane can report
document.visibilityState 'visible' while compositing ZERO rAF frames
(zero-frames-in-2.5s probe = definitive) — animations frozen, clicks time
out, screenshots fail ("capture failed for guest"), even on a fresh
tabs.new(). Happens when the host isn't drawing the pane (Kev's desktop
state). Don't mistake it for an app regression: probe rAF FIRST before
diagnosing "animation stopped working". When the pane truly renders
(Kev's own tab live), everything verifies normally. Also: backgrounded
tabs throttle page timers to ~1.1s and pause rAF — sample via
node-side polling with evaluate reads, not page-side setInterval.

Interview intel from bundle forensics (details in repo
docs/PRODUCT-RECON.md): their web app is Next.js App Router + Tailwind with
hand-rolled components (NOT react-native-web), and their rip animations are
Rive-authored — `.riv` assets are the web↔mobile crossover for the 2-dev
team, now mirrored in our stack. Their real app's design language (from App
Store screenshot vision analysis): near-black bg, GameStop red accent, bold
condensed caps headers, white outline icons label-under, floating
chromeless bottom bar, wallet pill, typewriter/mono numerals. Their App
Store reviews' top requests — collection value total, value-over-time chart,
sort by price — map to our Market tab (good interview point). Optional
remaining recon: their Android APK for the exact mobile stack.

Device workflow shift (details in repo docs/DEVICE-DEMO-SETUP.md): Rive's
native module means Expo Go no longer loads the app — phone testing uses an
EAS development build; browser loop unaffected. Demo screenshare = browser
tab + scrcpy phone mirror + terminal on sway; wf-recorder fallback capture.

Three-pane demo-loop target (set 2026-11-07): web build in a browser +
iOS via EAS Simulator (cloud iPhone streamed to a browser window — the
no-Mac answer, supersedes DECISIONS.md §7 "no iOS without macOS") +
Android phone running an EAS dev build mirrored by scrcpy. One Metro
(`EXPO_UNSTABLE_TUNNEL_V2=1 npx expo start --tunnel`) feeds all three
(Mode C in the eas-simulator skill). EAS project created on expo.dev
2026-11-07, id f980f52d-e7fa-4429-86f0-078ed7fdffd8; as of that date
eas-cli is NOT logged in on this box, repo not yet `eas init`-linked
(no projectId in app.json), no bundle ids set, eas.json lacks an
ios.simulator dev profile, scrcpy not installed, no device attached.
Full runbook delivered in-session 2026-11-07.

PUBLIC WEB DEMO HOSTING (researched 2026-11-15, decision pending Kev's
pick): goal = public URL with a custom cheap TLD, phone-frame-only display
on desktop with explainer side panels. Route confirmed = plain static web
(`npx expo export -p web` → dist/; `web.output: "single"` already correct
SPA mode; canvaskit.wasm note above applies to the export too). EAS
Hosting is OUT for this (custom domain requires paid Starter+ plan, per
docs.expo.dev/eas/hosting/custom-domain.md + expo.dev/pricing). Shortlist
= Cloudflare Pages (free, unlimited bandwidth, free custom domain,
at-cost registrar, Git-connected CI/CD, needs public/_redirects SPA
fallback) vs Vercel Hobby (free custom domains, Expo-documented
vercel.json, PR previews). Jev choose scored 0.49 = genuine coin flip;
my lean = CF Pages for one-account domain+DNS+hosting. Domain deals
Nov 2026: Porkbun .xyz $1.29 first year (renews ~$14), Cloudflare
Registrar at-cost .dev ~$12/yr. Phone frame = web-only wrapper in root
layout (clamp app column to ~390–430px centered above ~500px viewport,
bezel styling, side panels ≥~1100px), no routing changes. Not yet
built — Kev is quota-conscious, confirm host + scope first.

Demo framing rules stand: curiosity-led, invite critique, mock data labeled,
offline-first (never depend on venue Wi-Fi). UPDATED 2026-11-06 per Kev's
direction: the app now wears the real GameStop/PowerPacks brand — the "no
GameStop trademarks" rule is superseded for app identity (still label mock
data, still don't pass it off as official).
