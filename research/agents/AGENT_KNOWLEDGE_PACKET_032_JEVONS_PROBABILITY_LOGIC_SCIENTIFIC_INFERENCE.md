# Agent Knowledge Packet 032 — Jevons: Probability, Logic, and Scientific Inference

**Source:** W. Stanley Jevons, *The Principles of Science: A Treatise on Logic and Scientific Method* (1874). Project Gutenberg #74864.
**Archive:** `research/book_archives/pg74864-images.html`
**Blob SHA:** `01626c6f152d59b37e4c9c5e5164efe244abc0a6` (verified main 2026-12-15 via GitHub contents API; git blob SHA-1, not content sha256; binary not re-hashed)
**Review:** `research/book_archives/FULLTEXT_REVIEW_045_JEVONS_PRINCIPLES_OF_SCIENCE_1874.md`

## Provenance

Foundational text in logic, probability theory, and the philosophy of science. Jevons (1835–1882) was a leading English economist and logician. This work provides the earliest systematic formulation of what we now call Bayesian reasoning and decision-tree logic. Targeted review of Chapters IV (Logical Alphabet), XIX (Perfect Induction), XXI (Generalization), XXVII–XXVIII (Probability and Inverse Calculus), XXIX (Induction and Inverse Problem). Not a line-by-line audit. Rights notice recorded; no legal opinion.

## Manual role outputs

- **A — PASS WITH SCOPE LIMIT:** Source identity, historical context, and target chapter scope verified.
- **B — CONCEPTUAL CONTRIBUTION FOUND; MARKET APPLICATION NOT TESTED.**
- **C — MANUAL ADVERSARIAL PASS WITH LIMITATIONS:** 1874 formulations are foundational but not identical to modern Bayesian methods; Logical Piano is a historical curiosity, not a practical tool. Same-session manual pass; NOT independent validation.

## Concepts and candidate mappings

### 1. Logical Alphabet and Logical Machine (Chap. IV, XIX)
- **Concept:** Logical inference can be performed by mechanical combination of logical symbols (A, B, C, ... a, b, c for negations). Jevons built a physical "Logical Piano" that could perform deductions mechanically.
- **Market Mapping:** Decision trees, rule-based systems, and Boolean logic in algorithmic trading. Every "IF RSI > 70 AND Volume > 2x AND OFI > 0 THEN sell" rule is a Jevonian logical combination.
- **Danger:** Assuming decision rules can be decomposed into independent atomic propositions when they may have path dependency or state memory.

### 2. Inverse Probability / Bayesian Updating (Chap. XXVII–XXVIII)
- **Concept:** The core problem of science is the "inverse problem" — given an observed effect, what is the probability of each possible cause? Jevons formulates this using Bayes's theorem: P(Cause|Effect) ∝ P(Effect|Cause) × P(Cause).
- **Market Mapping:** When a price movement is observed (effect), what is the posterior probability of each candidate cause (hypothesis)? For example: if a coin pumps 20%, what is the probability that this was caused by (a) organic demand, (b) coordinated manipulation, (c) news-driven sentiment, (d) short squeeze?
- **Danger:** Assuming market participants update beliefs in a Bayesian-consistent manner; behavioral biases (confirmation bias, overconfidence) may dominate.

### 3. Limits of Generalization and Sample Size (Chap. XXI, XXIX)
- **Concept:** No amount of observed instances can prove a universal law; generalization is always probabilistic. The confidence in a generalization increases with sample size but never reaches certainty. Small samples are especially unreliable.
- **Market Mapping:** A trading pattern that has worked 99 times in backtesting has no guarantee of working the 100th time. The confidence interval depends on sample size, effect size, and variability.
- **Danger:** Treating backtested patterns as universal laws; ignoring small-sample uncertainty.

### 4. The Inverse Calculus of Probabilities (Chap. XXVIII)
- **Concept:** The inverse calculus allows us to determine the most probable state of nature given observed data. This is the foundation of maximum likelihood estimation and Bayesian inference.
- **Market Mapping:** Given observed market data (price, volume, order flow, sentiment), what is the most probable market regime (trending, mean-reverting, volatile, calm)?
- **Danger:** Assuming regime detection methods can outperform naive heuristics without empirical validation.

## JEV-H1 to JEV-H4 — OPEN / NOT TESTED

- **H1 (Logical Decomposition):** Algorithmic decision rules can be decomposed into atomic logical propositions whose combinations can be systematically enumerated and tested. Falsifier: decision rules cannot be decomposed into independent atomic propositions due to path dependency or state memory.
- **H2 (Bayesian Updating):** Market events can be analyzed using Bayesian updating: prior beliefs about market state are updated to posterior beliefs after observing new evidence. Falsifier: market participants do not update beliefs in a Bayesian-consistent manner; behavioral biases dominate.
- **H3 (Small-Sample Caution):** Backtested trading strategies must be accompanied by explicit confidence intervals and sample-size disclosures; strategies tested on small samples (< 100 events) should be treated as hypothesis-generating, not validated. Falsifier: small-sample strategies consistently outperform naive baselines out-of-sample after transaction costs.
- **H4 (Inverse Probability for Regime Detection):** Market regime detection can be formulated as an inverse probability problem: P(Regime|Data) ∝ P(Data|Regime) × P(Regime). Falsifier: regime detection methods do not outperform naive heuristics.

All hypotheses require operational definitions, nulls, matched controls, out-of-sample tests, and falsifiers before any test. No thresholds, scores, signals, or trading rules are derived.

## Cross-Source Comparison

- **Complements Mill (Review 038):** Mill's four methods of experimental inquiry (Agreement, Difference, Residues, Concomitant Variations) provide the framework for causal identification; Jevons's inverse probability provides the framework for quantifying the probability of each cause.
- **Complements Poincaré (Review 043):** Poincaré's conventionalism warns that thresholds are arbitrary; Jevons's inverse probability provides a method for updating beliefs about which threshold is most probable given observed data.
- **Contradicts naive backtesting:** Jevons's small-sample caution directly challenges the common practice of backtesting a strategy on 50–100 events and treating it as validated.
- **Complements FPP3 (Reviews 007–010):** Jevons's inverse probability is the philosophical foundation of the forecasting methods described in Hyndman & Athanasopoulos.

## Empirical preparation

- **Observability:** JEV-H1 requires decision rule decomposition; JEV-H2 requires belief updating data (e.g., sentiment surveys, positioning data); JEV-H3 requires backtesting results with sample sizes; JEV-H4 requires regime detection data.
- **Provenance:** venue, symbol, quote currency, contract type, timeframe, UTC, raw source, and rights metadata must stay attached.
- **Windows:** preserve 24h/6h/1h/15m/5m pre-event and 24h/48h/72h/7d post-event conventions.
- **Controls:** BTC/regime, venue, liquidity, market-wide shocks, matched ordinary/failed/near-miss cases.
- **Testing:** define nulls, out-of-sample splits, transaction costs, multiple-testing control, and leakage safeguards before any test.
- **Blockers:** no market dataset loaded or analyzed; belief updating data are rights-gated; regime detection methods not yet construct-validated.

## Manual task handoff

- **BK-001:** deduplicate JEV-H1–H4 against existing hypotheses (MIL, POI, FPP3); route conflicts to the conflict register.
- **BK-002:** verify Jevons's historical claims about the Logical Piano and inverse probability against independent sources.
- **BK-003:** observability matrix for decision rule decomposition, belief updating, backtesting sample sizes, and regime detection data; explicit rights gates.
- **BK-004:** define operational metrics for logical decomposition, Bayesian updating, small-sample confidence intervals, and inverse probability regime detection.
- **BK-005:** design nulls, matched controls, out-of-sample tests, and confounder controls for each hypothesis.
- **BK-006:** point-in-time timestamps for belief updating and regime detection data; UTC provenance.
- **BK-007:** rights/access gate for belief updating data; no acquisition until approved.
- **BK-008:** positive, failed, near-miss, and matched-control cases only after gates.
- **BK-009:** red-team Bayesian consistency, small-sample bias, regime detection validity, ecological inference, nonstationarity, leakage, multiple testing, costs.
- **BK-010:** doctrine remains WAITING_FOR_EVIDENCE; consider Jevons's inverse probability as a method-register candidate for regime detection and hypothesis testing.

## Evidence and Action Boundary

No OHLCV, trade, L2/L3, derivatives, news, or social data analysis performed. No model fit, event study, backtest, score, threshold, strategy, paid API, trade, or OKX modification. No doctrine acceptance.

Manual sequential role passes in one assistant session; no persistent agent runtime; no independent human review. Artifacts staged for repository commit by the founder; no GitHub write performed from this environment.

---

*Manual roles only; no autonomous background execution.*
