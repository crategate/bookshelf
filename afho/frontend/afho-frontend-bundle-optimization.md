---
name: afho-frontend-bundle-optimization
description: 2026-10-02 bundle assessment of app/ — measured baseline (JS 356KB
  gzip, already well-split), the 4 pending wins awaiting kev's go (.htaccess
  compression, public-file caching, WebP@1280w pool conversion, zip junk), and
  the don't-bother list
metadata:
  node_type: memory
  type: project
  originSessionId: sess_a91121d5-590f-43bc-8e34-6b250f38a51f
---

Full bundle/perf assessment of consolidated-testy-token/app delivered
2026-10-02 (asked "any obvious/easy ways to make it lighter"). Verdict: JS
is ALREADY well-optimized — the wins are transfer config + images, not code.
Fixes 1/2/4 + the WebP conversion are OFFERED, kev's go PENDING — nothing
implemented yet.

**Skill routing:** `vercel-react-best-practices` is the bundle-perf skill (its
CRITICAL tier = bundle rules); NO dedicated vite skill installed;
frontend-design / web-design-guidelines are aesthetics/UX — wrong tool.

**Measured baseline (devnet build):** JS 1171KB raw → 356KB gzipped; CSS
134KB → 28KB gzipped; dist 13MB total (dep.zip 5.5MB); public/state-images
4.8MB. App is rolldown-vite (`build.rolldownOptions.codeSplitting.groups`
vendor split) with a documented buffer-polyfill evaluation-order landmine in
vite.config.ts — don't casually restructure the chunks; routes already
React.lazy per page; landing page genuinely needs web3 (status tile reads
chain) so full web3 deferral is NOT possible.

**Pending wins (priority order, awaiting kev):**
1. `.htaccess` (Apache/cPanel host) has NO compression block — only SPA
   rewrite + cache headers. If host doesn't globally compress js/css, cold
   visit = 1.3MB raw vs ~390KB. Fix = IfModule mod_deflate + mod_brotli
   (~10 lines, no-op if absent).
2. Cache headers only cover `assets/` (immutable ✓, index.html no-cache ✓).
   state-images/img/Logo are UNHASHED filenames (replaceable) → moderate
   cache (1d + must-revalidate, not 1yr); deployment.json/records.json
   should be explicit no-cache (they change per deploy/day).
3. Convert JPEG state-image pool to WebP @1280w q78 — dry-run measured:
   21 JPEGs 4.0MB → 1.9MB (dep.zip 5.5→~3.4MB). Tile renders max-width
   640px → 1280w = exact 2× retina (1600w oversized). Vite manifest plugin
   already accepts .webp; CATCH: focal.json is keyed by filename so entries
   must follow the rename; originals backed up in originals-state-images/.
   Touches kev's curated pool → needs his go (see
   [[afho-state-image-pipeline]]).
4. Junk ships in dist/zip: one .jpg.rejected + .gitkeeps +
   state-images/README.md — exclude in web-dist.sh zip step or move the
   rejected file out of public/.
Optional/medium: lazy wallet adapters (~40KB gzip; v-wallet 132KB incl
qrcode; only matters on Connect click) — ranked below 1–3 given the
import-order constraints; RPC preconnect hint (env-dependent — devnet now,
Helius at launch).

**Don't-bother list (measured):** recompressing images to q80 saves ~300KB
(pool already q82/≤1600w — pointless); CSS is 28KB gzip; route splitting
already lazy; v-misc is eager-graph leaf deps.

**kev AGENTS.md-efficiency question resolved:** short (2–4 line) rules in
AGENTS.md = correct and cheap (loaded every session); avoid prose that
duplicates what the repo shows; teeth belong in automation (the web-dist
launch gate). Build-gate rule landed in both AGENTS.md files that session —
see [[freeze-lockup-feature-design]].
