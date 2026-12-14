# Agent Knowledge Packet 044 — Martin et al., Prediction Limits and Skill-Luck Decomposition

**Source:** Travis Martin, Jake M. Hofman, Amit Sharma, Ashton Anderson, Duncan J. Watts, *Exploring limits to prediction in complex social systems*, WWW 2016 (ACM), 12 pages.
**Archive:** `research/book_archives/1602.01013.pdf`
**Git blob SHA-1:** `456255fd332d83b15c5cb93645a194ac8d7d5dec` (verified main 2026-12-15; git blob SHA-1, not content sha256; binary not re-hashed)
**Review:** `research/book_archives/FULLTEXT_REVIEW_057_MARTIN_HOFMAN_SHARMA_ANDERSON_WATTS_PREDICTION_LIMITS.md`

## Provenance
University of Michigan + Microsoft Research. Computational social science, peer-reviewed ACM WWW 2016. **Full text read** (12 pages). Focus: prediction limits in complex social systems, Twitter cascade prediction, SIR contagion simulation.

## Manual Role Outputs
- **A — PASS:** Source identity, venue, peer-review status verified
- **B — CONCEPTUAL CONTRIBUTION FOUND; MARKET TRANSFER LIMITED TO METHODOLOGY**
- **C — MANUAL ADVERSARIAL PASS WITH LIMITATIONS:** Twitter cascades ≠ crypto markets; only methodological transfer is justified. Same-session pass; NOT independent.

## Concepts and Candidate Mappings

### 1. Prediction Error Decomposition (Section 3)
- **Source:** Prediction error = model insufficiency + inherent unpredictability. Use R² to measure.
- **Market Mapping:** Decompose crypto prediction error into fixable (better features/models) vs unfixable (market stochasticity).
- **Danger:** Assuming R² is always the right metric; some prediction tasks may need different metrics (e.g., directional accuracy, profit).

### 2. Skill-Luck Tradeoff (Figure 1, Section 3)
- **Source:** Formalization: R² = 1 − Var(S|Q)/Var(S), where S = success, Q = skill. Pure skill world: R² → 1. Pure luck world: R² → 0.
- **Market Mapping:** Trading strategies exist on skill-luck continuum. High R² = skill-dominated. Low R² = luck-dominated.
- **Danger:** Over-interpreting R² in financial contexts where profit, not variance explained, is the goal.

### 3. Empirical R² Bounds (Section 4)
- **Source:** Twitter cascade prediction: best R² ≈ 0.48 with extensive features. Single feature (past user success) nearly as good as full model.
- **Market Mapping:** Crypto prediction models may face similar bounds. If R² < 0.5, remaining variance may be inherent unpredictability.
- **Danger:** Twitter bounds may not transfer; crypto markets have different dynamics (adversarial, financial incentives, microstructure).

### 4. Theoretical R² Bounds from SIR Simulation (Section 5)
- **Source:** Even with perfect knowledge (seed, R₀, network), SIR contagion yields R² < 1.0. For R₀ ∈ [0.2, 0.3], max R² ≈ 0.93 (identical products), dropping to 0.60–0.80 as quality varies.
- **Market Mapping:** Even with perfect market state knowledge, outcomes may have irreducible stochastic components.
- **Danger:** SIR contagion ≠ market microstructure; theoretical bounds may not apply.

### 5. Heterogeneity Reduces Predictability (Figure 5)
- **Source:** When product quality (R₀) varies across items, R² drops sharply. Homogeneous systems more predictable.
- **Market Mapping:** Multi-asset crypto portfolios may be less predictable than single-asset strategies.
- **Danger:** Heterogeneity effects may differ in financial vs social systems.

### 6. Noisy Estimates Degrade Performance (Figure 6)
- **Source:** Small errors in estimating R₀ cause R² to drop well below theoretical maximum.
- **Market Mapping:** Noisy estimates of latent variables (liquidity, sentiment, volatility) degrade crypto prediction R².
- **Danger:** Crypto markets may have different sensitivity to estimation error.

## MAR-H1 to MAR-H5 — OPEN / NOT TESTED
(See Review 057 for full hypothesis statements and falsifiers)

## Cross-Source Position

- **Bayramyan-Hakopian (Packet 040):** Both papers about fundamental limits. Bayramyan-Hakopian: interpolation uniqueness limits. Martin et al.: prediction accuracy limits. Both use formal mathematical frameworks.
- **Fenley (Packet 041):** Fenley about topological constraints on dynamical systems. Martin et al. about stochastic limits on prediction. Different mechanisms, similar theme: systems have inherent constraints.
- **Biondo et al. (Packet 042):** Biondo et al. about order book dynamics + herding. Martin et al. about contagion + prediction limits. Both study complex systems, but Biondo et al. is mechanistic, Martin et al. is statistical.

## Empirical Preparation

- **Observability:** MAR-H1 requires R² decomposition of prediction models; MAR-H2 requires extensive feature sets and model comparison; MAR-H3 requires theoretical analysis of market stochasticity; MAR-H4 requires comparison of homogeneous vs heterogeneous portfolios; MAR-H5 requires analysis of latent variable estimation quality.
- **Provenance:** venue, symbol, quote currency, contract type, timeframe, UTC, raw source, and rights metadata must stay attached.
- **Windows:** preserve 24h/6h/1h/15m/5m pre-event and 24h/48h/72h/7d post-event conventions.
- **Controls:** BTC/regime, venue, liquidity, market-wide shocks, matched ordinary/failed/near-miss cases.
- **Testing:** define nulls, out-of-sample splits, transaction costs, multiple-testing control, and leakage safeguards before any test.
- **Blockers:** no market dataset loaded or analyzed; R² decomposition framework not yet implemented; heterogeneous vs homogeneous portfolio comparison not yet designed.

## Manual Task Handoff

- **BK-001:** deduplicate MAR-H1–H5 against existing hypotheses; route conflicts to the conflict register.
- **BK-002:** verify Martin et al.'s empirical claims against independent Twitter cascade literature.
- **BK-003:** observability matrix for R² decomposition, skill-luck framework, heterogeneity effects, noisy estimate sensitivity; explicit rights gates.
- **BK-004:** define operational metrics for R² interpretation, skill-luck continuum, heterogeneity quantification, estimation error measurement.
- **BK-005:** design nulls, matched controls, out-of-sample tests, and confounder controls for each hypothesis.
- **BK-006:** point-in-time timestamps for all measurements; UTC provenance.
- **BK-007:** rights/access gate for market data; no acquisition until approved.
- **BK-008:** positive, failed, near-miss, and matched-control cases only after gates.
- **BK-009:** red-team Twitter-crypto transfer validity, R² appropriateness for financial prediction, SIR-market mechanism mismatch, heterogeneity hypothesis, noisy estimate effects.
- **BK-010:** doctrine remains WAITING_FOR_EVIDENCE; Martin et al. methodology (R² decomposition, skill-luck framework) retained; empirical bounds and theoretical limits not directly transferred.

## Evidence and Action Boundary

No OHLCV, trades, order book, derivatives, news, or social data analysis performed. No model fit, event study, backtest, score, threshold, strategy, paid API, trade, or OKX modification. No doctrine acceptance.

Manual sequential role passes in one assistant session; no persistent agent runtime; no independent human review. Artifacts staged for repository commit by the founder; no GitHub write performed from this environment.

---

*Manual roles only; no autonomous background execution.*
