# Agent Knowledge Packet 027 — Poincaré: Hypothesis, Probability, and Conventionalism

**Source:** Henri Poincaré, *The Foundations of Science* (1913 translation of 1902-1908 works). Project Gutenberg #39713.
**Archive:** `research/book_archives/pg39713-images.html`
**Blob SHA:** `41e5f0d009c7d91616ca09da6b89897f529fcc09`
**Review:** `research/book_archives/FULLTEXT_REVIEW_043_POINCARE_FOUNDATIONS_OF_SCIENCE.md`

## Provenance
Foundational philosophy of science and mathematics. Focuses on epistemology, the limits of induction, conventionalism, and the mathematics of chance. Not a financial text. Serves as the methodological guardrail against overfitting, curve-fitting, and false certainty in quantitative modeling.

## Manual Role Outputs
- **A — PASS WITH SCOPE LIMIT:** Source identity and epistemological scope verified.
- **B — CONCEPTUAL CONTRIBUTION FOUND; MARKET APPLICATION NOT TESTED.**
- **C — MANUAL ADVERSARIAL PASS WITH LIMITATIONS:** Physics/math models do not account for human reflexivity and adversarial market participants. Same-session role pass.

## Concepts and Candidate Market Research Mappings

### 1. Conventionalism (Indicators as Conventions, Not Laws)
- **Concept:** Axioms are chosen for convenience, not because they are absolute truths.
- **Market Mapping:** Technical indicators (RSI, MACD) and thresholds (e.g., "Volume > 2x average") are arbitrary conventions. They work only as long as the market regime sustains them.
- **Danger:** Treating a backtested threshold as a "law of nature" leads to catastrophic failure when the regime shifts.

### 2. Deterministic Chaos (Small Causes, Large Effects)
- **Concept:** In sensitive systems, unobserved microscopic variations cause massive macroscopic outcomes. We label this "chance" due to our ignorance.
- **Market Mapping:** Flash crashes and sudden breakouts are often not "random noise" or "news-driven"; they are the deterministic result of micro-structural fragility (e.g., a thin order book encountering a single aggressive market order).
- **Danger:** Assuming high volatility equals "randomness" rather than "hidden structural weakness."

### 3. The Limits of Induction (The Problem of the Turkey)
- **Concept:** Mathematical induction works in closed logic; empirical induction in the real world is always probabilistic and subject to falsification.
- **Market Mapping:** A pattern (e.g., "price bounces off the 200 SMA") that has worked 99 times will eventually fail on the 100th time without warning. 
- **Danger:** Survivorship bias and overfitting. Past performance is a sample, not a guarantee.

## POI-H1 to POI-H3 — OPEN / NOT TESTED
- **H1 (Regime-Dependent Conventions):** Indicator efficacy is not static; it decays as market conventions shift. Requires rolling-window out-of-sample testing.
- **H2 (Micro-Structural Determinism):** High-volatility "chance" events can be predicted by measuring order-book sparsity (liquidity gaps) prior to the event.
- **H3 (Entropy as Ignorance):** High price entropy correlates with information asymmetry (insider activity) rather than true stochastic randomness.

## Empirical Preparation
- **Observability:** Requires L2/L3 order book data to test micro-structural fragility (H2). OHLCV is insufficient to distinguish "chance" from "hidden structure."
- **Controls:** Must separate regime shifts (macro) from micro-structural anomalies.
- **Testing:** Strict out-of-sample, walk-forward validation to prevent inductive overfitting.

## Manual Task Handoff
- **BK-001:** Deduplicate POI-H1–H3 against existing hypotheses.
- **BK-004:** Define mathematical proxies for "order book sparsity" and "liquidity gaps."
- **BK-009:** Red-team all models for "curve-fitting" and "conventionalism decay."
- **BK-010:** Embed Poincaré's Conventionalism as a core doctrine rule: *No threshold is sacred; all are subject to regime decay.*

Manual roles only; no autonomous background execution.
