---
name: freeze-lockup-feature-design--part-02
description: UI pass 2026-10-03 EVENING (all landed + gate green):**
metadata: type: project
part_of: freeze-lockup-feature-design
part: 2 of 4
---
**UI pass 2026-10-03 EVENING (all landed + gate green):**
- Positions list: 3-tier sort (2026-10-20, supersedes the 10-12
  freezeable-first: tier 0 Freeze-button predicate / tier 1 other unfrozen /
  tier 2 bonds+frozen, entryTradingDay DESC within tiers — see
  [[tx-result-modal-system]]); .pos-contain
  got the on-theme frame (neon-violet border rgba(211,0,249,.28), rounded
  14px, inner/outer glow) + minimal 6px scrollbar (webkit thumb + Firefox
  thin/scrollbar-color).
- **SupplyStakeChart reworked → "Liquid Supply"**: header value = liquid;
  available line recolored neon PINK #ff2a6d (dot+glow too), locked stays
  green, NEW frozen line in neon blue (series = staking.frozenAmount from
  records.json, drawn only from the first non-null sample — no invented flat
  zero; reads 0 until the first real freeze + keeper row). Liquid = available
  − locked = LP pool AFHO + unstaked wallet float (buybacks EXCLUDED — they
  land back in the bond-desk vault; math confirmed for kev). Pink-shaded band
  between the pink/green lines labeled "LIQUID" in-chart where ≥22px tall;
  4-key legend (liquid swatch = pink→green gradient); tooltip gained Frozen +
  Liquid rows. Trace animation per line: overlay path with pathLength={100},
  stroke-dasharray 5/95, dashoffset 100→0 linear infinite, 12/15/18s with
  negative delays (desynced), NO opacity keyframes anywhere (subtle, no
  blinking), hidden under reduced-motion.
- Build-gate re-instance (10-03): the agent itself ran bare `npx vite build`
  (passes silently, never typechecks) and shipped a 3-arg freezeQuote call
  against the 2-arg on-disk signature (range = regime-only; popularity scales
  the BONUS, never the range) — the `npm run build` (tsc -b) gate caught it.
  RULE applies to agents too: the gate is `npm run build`, never bare vite
  build. Also: PoolStats used item.label as React key (broke when the label
  became JSX → index key); modal defaults days to min(30, max) once the rate
  card loads (was 0 → dead confirm button).
- **Snowflake animation — FINAL form (shared app/src/components/Snowflake.tsx,
6 spots incl. PoolStats/Records):** per-flake IntersectionObserver
(threshold 0.35, restart via class-remove + reflow, re-triggers per entry),
perp-simple reveal: NESTED spans (outer scales 3× → 1× over 1.5s, inner
rotates 720° over 2s — separate transforms so durations/easings are
independent), both on the same decel ease-out
cubic-bezier(0.33,1,0.68,1) "slow to a stop". ARC: kev first got a 1.5s
in-place spin ("not dramatic enough"), then a heavy direction-aware FALLING
version (scroll-direction detection, per-trigger travel math to guarantee
off-screen 3× start, 2.4s fall+settle keyframes) — he rejected it the same
day as "too demanding a CSS task" and specified this final simple version;
the falling CSS was completely removed. Kept from the arc:
`.snowflake{ text-shadow:none }` (inherited pill text-shadows rotate with
the glyph — kev's shadow bug), opacity-0-until-triggered,
prefers-reduced-motion = static glyph, PoolStats `key={item.label}` → index
key when label became JSX. record-day.ts
writes staking.frozenAmount. Frozen-history is now a SERIES in the Liquid
Supply chart (no separate graph) — reads 0 until the first freeze + keeper
rows. Layout change ⇒ FRESH deployment required
(borsh/zero-copy accounts don't grow in place). **/freeze FEATURE PAGE
shipped 10-03 PM** (route + Features dropdown between Locking Rewards and
Oracle Feed; two formula-computed SVG charts from freezeCurve — RateCardChart:
bonus vs days at deep-bear/mid/bull (pink/amber/cyan, each line ends at its
own max_days) + TapeSetsTermChart: best-bonus (pink) & longest-term (green)
vs momentum; FREEZE_DEFAULTS now exported from freezeCurve.ts as the single
client default; copy written em-dash-free per [[site-copy-style-rules]]).
Docs landed: AGENTS.md Freeze
section + launch-posture line, litepaper lockup-classes section, checklist
runtime-verify item. Deferred: frozen-HISTORY homepage graph (needs records
rows post-relaunch). Alt-sheet test suite still pins ancient crank DVqxnBUD —
stale, unfixed.
