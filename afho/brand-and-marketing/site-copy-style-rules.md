---
name: site-copy-style-rules
description: AFHO site copy rules from kev (2026-10-03) — no em dashes in
  user-facing copy, no LLM-tell phrases; dry ironic wall-street voice; '—' null
  placeholders and code comments exempt
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_8c6be39c-0d42-489d-a049-84c51d1407bc
---

kev, 2026-10-03, explicit: "Remove all em dash and corny obvious LLM copy from
the feature's page copy and everywhere else on the site." Applied same day:
~50 user-facing em dashes rewritten across 12 files (every feature page,
Records, Disclaimer, Litepaper meta, Demo, nav tooltip, offer-desk indicator,
stake form, position cards) — each a real restructure (period, colon,
semicolon, or parens), never a blind comma swap.

**Why:** em-dash clause-joining is the canonical reads-as-LLM tell, and the
site's voice is dry ironic wall-street ("Impatience is a fee." / "The worse
the tape, the better the term."). kev is optics-conscious about everything
public-facing.

**How to apply:** write all NEW app copy em-dash-free by construction (the
/freeze feature page set the pattern). Before shipping any copy change, sweep
`grep — app/src/pages app/src/components` and filter to rendered strings.
Exempt: `'—'` as a null-value placeholder in data displays (data convention,
not prose) and code comments (not user-facing; comment style managed
separately). Also sweep the LLM-tell phrases (seamless, effortless, unlock,
dive into, welcome to, "not just a", journey, revolutionize, game-chang) —
the site came back clean 2026-10-03, keep it that way. Don't introduce middot
'·' joins in prose (data joins like "Day #3 · date" are fine). Related:
[[afho-launch-marketing-stack]] (brand tone), [[freeze-lockup-feature-design]].

2026-10-31 relapse caught by kev, furious: an em dash shipped on the HOMEPAGE
(SupplyStakeChart subtitle, built 10-02 — after the 10-03 sweep) — "How many
times have i done an emdash sweep and there's one on the HOMEPAGE??" Fixed to
"=" plus "&" per his explicit substitution. Lesson: the sweep is not a
one-time event — every NEW feature's copy needs the same em-dash-free pass at
authoring time, and any sweep must cover components added since the last one,
not just the originally-cleaned files.
