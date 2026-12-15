# FULLTEXT REVIEW 057 — Martin et al., Exploring Limits to Prediction in Complex Social Systems (2016)

**Review date:** 2026-12-15
**Status:** Full text read (12 pages). Manual sequential A/B/C lenses in ONE assistant session; reviewer independence is NOT claimed.

## Source Identity and Scope
- **Authors:** Travis Martin, Jake M. Hofman, Amit Sharma, Ashton Anderson, Duncan J. Watts
- **Venue:** WWW 2016 (ACM), pp. 1-12
- **arXiv:** 1602.01013v1 [cs.SI], 2 February 2016
- **Archive path:** `research/book_archives/1602.01013.pdf`
- **Git blob SHA-1:** `456255fd332d83b15c5cb93645a194ac8d7d5dec` (610,858 bytes)
- **Peer review:** Published, peer-reviewed ACM conference.

## Role A — Knowledge & Provenance
**PASS.** Source identity, venue, and peer-review status verified. Computational social science paper on prediction limits.

## Role B — Scientific Concepts
- **Prediction Error Decomposition:** Errors stem from (a) insufficient data/models, or (b) inherent unpredictability of the system.
- **Skill-Luck Tradeoff:** Formalized using R². Pure skill: R² → 1. Pure luck: R² → 0.
- **Empirical Result:** Best models explain <50% of variance in Twitter cascade sizes, even with unprecedented data.
- **Theoretical Result:** SIR simulations show R² is bounded well below 1.0 even with perfect ex-ante knowledge, due to stochastic contagion and product heterogeneity.

## Role C — Red-Team & Orchestrator Reconciliation
- **Market transfer:** **FAIL AS DIRECT RULE** for empirical bounds. Twitter cascades ≠ crypto markets. 
- **Methodological transfer:** **PASS WITH LIMITATION.** R² decomposition, skill-luck framework, and prediction bounds are general methodology.
- **Adopt:** Use R² to decompose prediction error into model insufficiency vs. inherent unpredictability. Acknowledge that heterogeneous systems have lower predictability.

## Candidate Hypotheses (OPEN / NOT TESTED)
- **MAR-H1:** Crypto prediction error can be decomposed into model insufficiency vs. inherent unpredictability using R².
- **MAR-H2:** Best crypto prediction models will have R² < 0.5, suggesting inherent unpredictability dominates.
- **MAR-H3:** Even with perfect knowledge of market state, outcomes have irreducible stochastic components.
- **MAR-H4:** Heterogeneous crypto markets have lower R² than homogeneous markets.
- **MAR-H5:** Noisy estimates of latent market variables degrade R² well below theoretical limits.

## Evidence and Action Boundary
No market data analysis. No model fit or backtest. Manual sequential role passes in one session.
