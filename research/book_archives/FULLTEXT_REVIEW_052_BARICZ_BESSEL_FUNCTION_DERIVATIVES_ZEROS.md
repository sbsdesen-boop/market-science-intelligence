# FULLTEXT REVIEW 052 — Baricz, Kokologiannaki & Pogány, Zeros of Bessel Function Derivatives (2016)

**Review date:** 2026-12-13
**Status:** Targeted substantive first-pass; sequential manual A/B/C review lenses and orchestrator reconciliation recorded. Not a line-by-line audit; no independent human or autonomous-agent execution. All role passes were performed manually in the same assistant session; reviewer independence is NOT claimed.

## Source Identity and Scope
- **Authors:** Árpád Baricz (Babeș-Bolyai University), Chrysi G. Kokologiannaki (NTUA), Tibor K. Pogány (University of Pécs)
- **Title:** *Zeros of Bessel function derivatives*
- **Published:** Proceedings of the American Mathematical Society 146(1) (2018) 209–222
- **arXiv:** 1602.04295v2 (December 2016)
- **Archive path:** `research/book_archives/1602.04295.pdf`
- **Git blob SHA:** `da3897a3fe48b85b4483010b9e78afee3d062b41`
- **Size:** 209,991 bytes (~10 pages)
- **Reading scope:** FULL READ — complete paper. Self-contained, rigorous proofs using Weierstrassian representation, Laguerre-Pólya class, Laguerre inequalities.
- **Rights:** arXiv preprint; authors retain copyright; fair-use academic review.

## Role A — Knowledge & Provenance

**PASS.**
Source identity, arXiv metadata, and full-text scope verified. This is a pure mathematics paper in special functions / analysis. It proves that for ν>n-1, all zeros of the n-th derivative of the Bessel function J_ν are real and simple, and that the positive zeros of the n-th and (n+1)-th derivatives are interlacing when ν≥n. Similar results for Struve function derivatives. Not a financial or market text. Its value for Momentum Radar is **methodological**: it demonstrates rigorous analysis of function zero structures, interlacing properties, and stability criteria — foundational concepts for understanding stochastic processes, diffusion models, and oscillatory behavior in dynamical systems.

## Role B — Scientific Concepts and Operationalization

**CONCEPTUAL CONTRIBUTION FOUND; MARKET APPLICATION NOT TESTED.**

### 1. Zero Distribution of Special Functions
- **Baricz et al.'s Claim:** For ν>n-1, all zeros of J_ν^(n) are real and simple. The positive zeros of J_ν^(n) and J_ν^(n+1) are interlacing when ν≥n.
- **Market Proxy (BAR-H1):** The zero structure of characteristic functions in stochastic processes (e.g., Bessel processes in Heston/CIR models) determines stability and oscillation properties. Real, simple zeros → stable, non-oscillatory behavior.
- **Falsifier:** If complex zeros in characteristic functions do not correspond to unstable or oscillatory market dynamics, the hypothesis is weakened.

### 2. Interlacing Property and Stability
- **Baricz et al.'s Claim:** The positive zeros of J_ν^(n) and J_ν^(n+1) are interlacing. This is a classical stability criterion in control theory and differential equations.
- **Market Proxy (BAR-H2):** In mean-reverting processes (e.g., interest rates, volatility), interlacing of eigenvalues or characteristic roots indicates stable, non-explosive behavior. Violation of interlacing → potential instability or regime shift.
- **Falsifier:** If interlacing violations in empirical characteristic functions do not precede market instability events, the hypothesis fails.

### 3. Laguerre-Pólya Class and Entire Functions
- **Baricz et al.'s Claim:** The proofs rely on properties of the Laguerre-Pólya class of entire functions (functions that are limits of polynomials with only real zeros).
- **Market Proxy (BAR-H3):** Time series whose characteristic functions belong to the Laguerre-Pólya class exhibit stable, predictable behavior. Deviation from this class → increased unpredictability.
- **Falsifier:** If empirical market time series frequently deviate from Laguerre-Pólya class without corresponding increases in unpredictability, the hypothesis is weakened.

### 4. Weierstrassian Representation and Factorization
- **Baricz et al.'s Claim:** The n-th derivative of J_ν admits a Weierstrassian product representation, enabling analysis of zero distribution.
- **Market Proxy (BAR-H4):** Factorization of characteristic functions or transfer functions in market models enables decomposition into independent components, each with distinct dynamical properties.
- **Falsifier:** If factorization does not improve predictive accuracy or interpretability of market models, the hypothesis fails.

### 5. Mathematical Thinking Discipline
- **Methodological Contribution:** The paper demonstrates how to prove deep results about special functions using classical tools (Weierstrass factorization, Laguerre inequalities, interlacing arguments). This is mathematical thinking discipline: rigorous proof, careful hypothesis formulation, systematic exploration of parameter spaces.
- **Market Application:** This discipline applies to any quantitative analysis: formulate precise hypotheses, prove or disprove rigorously, explore parameter spaces systematically, avoid hand-waving arguments.

## Role C — Red-Team

**MANUAL ADVERSARIAL PASS WITH LIMITATIONS (same-session role pass; not independent validation).**

| Issue | Status | Challenge |
|---|---|---|
| Source identity | PASS | arXiv metadata matches. Published in Proceedings of the AMS. |
| Mathematical rigor | PASS | Peer-reviewed, rigorous proofs using classical techniques. |
| Market transfer | FAIL AS DIRECT RULE | Bessel function zeros are pure mathematics; direct market application is analogical, not causal. |
| Practical utility | NOT TESTED | No empirical validation of stability criteria in market contexts. |
| Methodological contribution | PASS WITH LIMITATION | Demonstrates rigorous proof technique; applicable to quantitative analysis thinking. |

## Orchestrator Reconciliation

Retain Baricz et al. as a **methodological source** for:
1. **Zero structure analysis** — understanding stability via characteristic function zeros
2. **Interlacing properties** — stability criteria for dynamical systems
3. **Laguerre-Pólya class** — classification of stable vs. unstable processes
4. **Mathematical thinking discipline** — rigorous proof, systematic parameter exploration

Do **not** treat Bessel function zeros as producing market laws. They are **candidate mathematical tools** for stability analysis.

## Candidate Hypotheses — BAR-H1 to BAR-H4 (OPEN / NOT TESTED)

All hypotheses require operational definitions, nulls, matched controls, out-of-sample tests, and falsifiers before any test. No thresholds, scores, signals, or trading rules are derived.

## Evidence and Action Boundary

No OHLCV, trade, L2/L3, derivatives, news, or social data analysis; no model fit, event study, backtest, score, threshold, strategy, paid API, trade, or OKX modification. No doctrine acceptance. Manual sequential role passes in one assistant session; no persistent agent runtime, no independent human review. Artifacts staged for repository commit by the founder.

---

*Manual same-session A/B/C passes; no independent validation claimed; no GitHub write from this environment — artifacts staged for founder commit and read-back.*
