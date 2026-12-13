---
name: powerpacks-interview-project--part-08
description: Branding kit (2026-11-06): full kit in `assets/branding/` + BRAND.md
metadata: node_type: memory type: project originSessionId: sess_2784ab5f-2558-4a14-87bc-ab39fc2e2a1b
part_of: powerpacks-interview-project
part: 8 of 8
---
Branding kit (2026-11-06): full kit in `assets/branding/` + BRAND.md
(provenance, palette, fonts, preview.png). Key facts: the live site is
behind a Cloudflare managed challenge — fetch assets via Wayback
(`web.archive.org/web/<ts>id_/…`; good homepage snapshot 20260713100127,
fonts 20251202). All PowerPacks marks (3-cards icon, GameStop-script +
POWER ⧸⧸ PACKS wordmark, pixel spaceship, pixel GameStop lockup, pixel
user icon) are inline SVGs in the homepage HTML; favicon-192.png = 3-cards
app icon (grayscale+alpha). Palette from their compiled Tailwind CSS:
gray-950 #0F0F0F canvas, gray-900 #1D1D1D surfaces, GameStop red #E81E24
(--surface-brand: 232 30 36); their site's interactive accent is blue
#0657F5, red reserved for brand moments. Fonts: Area (display, Commercial
Type license — reference only), Barlow Semi Condensed, Chivo Mono.
`PpCardsIcon` (src/components/brand/pp-cards-icon.tsx) is the Packs tab
icon, one <Path> per card so Reanimated can stagger them. Rive answer:
no SVG→riv converter exists (.riv is editor-authored; static SVG import
into the editor is fine) — icon motion via react-native-svg+Reanimated,
Rive for the rip flow.
