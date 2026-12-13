---
name: harmonic-patterns-research-project--part-01
description: Started 11/25/26: Kev read Bulkowski's harmonic-pattern pages on thepatternsite.com, found the approach...
metadata: node_type: memory type: project originSessionId: sess_82b74128-16b8-4109-81eb-0086ad63b362
part_of: harmonic-patterns-research-project
part: 1 of 2
---
Started 11/25/26: Kev read Bulkowski's harmonic-pattern pages on thepatternsite.com, found the approach "extremely limited," and wants to run his own simulation & statistics studies and publish the results. He deliberately withheld his own opinions and asked for independent ideas first.

**Field review (11/25/26):**
- Bulkowski is the only pattern-level sample count in existence: ~1,900 Gartleys, ~700 butterflies, 259 bats — US equities, bull markets only, stats updated 8/28/20. Ratios sourced from "Internet sources" (he never read Gartley's book); 3-pt tolerance window admitted chosen "to keep the sample count high." Covers Gartley/butterfly/bat/crab/shark-32/AB=CD — no cypher (the pattern Kev trades on FSLR), no 5-0, no three drives.
- Two structural flaws invalidate the headline numbers: (a) "price reverses at D 90-91%" is circular — D is defined as the turn and failures below X are discarded before the stat is computed; (b) zero noise calibration — tolerances loose enough that random-walk paths qualify constantly, and the noise base rate was never measured. All guru win rates (85% Gartley, 95% deep crab) are uncontrolled marketing, not backtests.
- Academic tier thin and off-target: Shaker 2018 Pakistan Stock Exchange Fibonacci study, Macalester 2011 self-fulfilling-prophecy undergrad thesis, Gurrib 2022 energy-stock retracements — retracement levels only, never full XABCD geometry. Nobody has tested whether the patterns predict anything.

**Ten ranked study ideas (tradeability × novelty, solo-Python on free data):**
1. Failed-PRZ continuation / failure-as-signal — Carney's unverified "PRZ failure → acceleration" claim; asymmetric entry against clustered harmonic stops; fits Kev's FSLR failed-breakdown style; clean test of the whole framework.
2. Non-repainting detection protocol — k-bar pivot confirmation, real-time conditional reversal rates; corrects the hindsight flaw in every published stat including Bulkowski's 90%.
3. Noise calibration — identical scanner on block-bootstrap/GARCH synthetic paths matched to each real series (Lo-Mamaysky-Wang template); the gate for interpreting anything.
4. Dose-response — ratios as continuous variables, sweep tolerance 0.1-10%, placebo ratios (74%, 82%) as controls; smooth curve = numerology decoration, spike at magic levels = self-fulfilling mechanism live.
5. IV-RV options overlay at D — CD extension leg spikes RV into D while IV lags; nobody has connected harmonics to implied vol; Kev's FSLR IV-62/RV-40 is the live opposite-regime example.
6. Matched-control pattern vs generic mean reversion — same D depth/duration/vol regime, no geometry; answers his signature "what does this uniquely solve" test.
7. Time symmetry — AB=CD in duration, X→D duration as predictor; abandoned since the Gilmore/Pesavento era, every modern scanner is price-only.
8. Self-fulfilling cross-market gradient — one scanner across FX majors/crypto/indices/single names; gradient aligned with retail pattern-follower density = mechanism evidence even if geometry is numerology.
9. Motif-discovery inversion — matrix profile (stumpy) / k-shape on pivot-normalized segments to mine shapes that actually precede reversals, then check whether clusters land near the sacred ratios.
10. Stop-width EV curves — EV of stop beyond D vs beyond X; Bulkowski admitted his stop was arbitrary.
Covariates across all studies: confluence components, volume (suspiciously absent from the entire literature), regime (200DMA side, vol percentile, earnings proximity).

**Run order:** 2 → 3 → 4 → 1 (2 and 3 are the gate; the rest reuse their machinery). Publish the non-repainting protocol as a preprint FIRST (SSRN / arXiv q-fin / CMT Journal of Technical Analysis) as pre-registration — publishable even if every pattern comes back null, because demonstrating the literature's numbers were circular and uncalibrated is itself a contribution.

**My stated priors (Kev asked for them, hold me accountable):** real-time protocol roughly halves headline reversal rates; dose-response comes back smooth, not spiky; geometry mostly collapses into mean reversion + vol exhaustion; durable money lives in the failure side (1) and the vol lens (5).

**Reading list delivered:** hypothesis tier — Carney *Harmonic Trading* Vol 1/2, Pesavento *Fibonacci Ratios with Pattern Recognition*, Pesavento & Jouflas *Trade What You See*, Gilmore *Geometry of Markets*, Miner *High Probability Trading Strategies*, Gartley 1935 p.222 (history only, expensive); methodology tier — Aronson *Evidence-Based Technical Analysis*, Lo/Mamaysky/Wang JF 2000 (the template paper), Park & Irwin 2007 survey, Menkhoff & Taylor 2007 FX self-fulfilling, Yeh et al. Matrix Profile ICDM 2016 + stumpy library.
