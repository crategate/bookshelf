---
name: afho-swap-widget-decision
description: 2026-10-05 homepage swap-widget verdict — deep links at launch,
  Jupiter embed (half-day) as fast-follow ONLY after 1000-JUP vrfd verification;
  never hand-roll; jev 1.3/10 incremental conversion for the wallet-native
  audience
metadata:
  node_type: memory
  type: project
  originSessionId: sess_f72b27c0-cb61-4f0b-8156-43486de8921c
---

2026-10-05 assessment (kev asked: swap into AFHO directly on the homepage?):

- **jev scored incremental conversion ~1.3/10** for THIS audience (degens buy in Phantom in-wallet swap / Jupiter / Axiom / off DexScreener) — a widget is polish/signal, not buyer flow.
- **Tiers:** deep links (Jupiter/Raydium/chart) ~30min → SHIP AT LAUNCH; Jupiter Terminal script/iframe or the current Jupiter Plugin embed, preset USDC→AFHO, dark-themed, lazy-loaded (~half day) → fast-follow; custom UI on Jupiter order/execute API (2–3 days) → SKIP; raw Raydium CPMM swap UI → SKIP (launch-bundle's buy tx is a working reference but a full UI is MORE work than Jupiter with zero aggregation benefit).
- **GATING FACT:** an unverified Token-2022 renders "unverified token" warnings inside Jupiter surfaces — do the 1000-JUP express verification (jupiter-vrfd skill, eligibility-check endpoint first) BEFORE embedding any widget. Verification + rugcheck listing + DexScreener Enhance (when volume justifies) now live in MAINNET_CHECKLIST §3 step 6.
- Token-2022: fine for Jupiter swaps; NOT supported on their recurring/DCA API. Jupiter REST now requires an x-api-key (developers.jup.ag); free tier 50 req/10s scales with execute volume.
- **The AFHO-native version, if built at all:** not a generic swap box — a Buy CTA that lands the user in the stake/freeze pane; buy→stake→freeze without leaving the site is the funnel no other token has.

Related: [[afho-launch-marketing-stack]], [[freeze-lockup-feature-design]], [[buyer-screener-optics]].
