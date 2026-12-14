# FULLTEXT REVIEW 053 — Bertola, Katsevich & Tovbis, Singular Value Decomposition of a Finite Hilbert Transform (2014)

**Review date:** 2026-12-13
**Status:** Targeted substantive first-pass; sequential manual A/B/C review lenses and orchestrator reconciliation recorded. Not a line-by-line audit; no independent human or autonomous-agent execution. All role passes were performed manually in the same assistant session; reviewer independence is NOT claimed.

## Source Identity and Scope
- **Authors:** Marco Bertola (Concordia University), Alexander Katsevich (University of Central Florida), Alex Tovbis (University of Central Florida)
- **Title:** *Singular value decomposition of a finite Hilbert transform defined on several intervals and the interior problem of tomography: the Riemann-Hilbert problem approach*
- **arXiv:** 1402.0216v2 (February 2014)
- **Archive path:** `research/book_archives/1402.0216.pdf`
- **Git blob SHA:** `855008d1c1f779b81fde02bbe8729e1f36ca9ba8`
- **Size:** 2,298,996 bytes (~58 pages, 9 figures)
- **Reading scope:** CLOSE READ — Abstract, Introduction, main results (SVD asymptotics, Riemann-Hilbert formulation, Deift-Zhou steepest descent). STRUCTURAL FIRST-PASS — technical proofs (Riemann Theta functions, period matrix calculations).
- **Rights:** arXiv preprint; authors retain copyright; fair-use academic review.

## Role A — Knowledge & Provenance

**PASS.**
Source identity, arXiv metadata, and target chapter scope verified. This is an advanced applied mathematics paper bridging pure analysis (Riemann-Hilbert problems, Riemann Theta functions) and applied tomography (interior problem reconstruction). Not a financial or market text. Its value for Momentum Radar is **methodological**: it demonstrates how to solve ill-posed inverse problems using spectral methods, asymptotic analysis, and complex analysis techniques.

## Role B — Scientific Concepts and Operationalization

**CONCEPTUAL CONTRIBUTION FOUND; MARKET APPLICATION NOT TESTED.**

### 1. Finite Hilbert Transform and SVD
- **Bertola et al.'s Claim:** The finite Hilbert transform (FHT) on several intervals admits an SVD whose singular values and functions can be characterized via Riemann-Hilbert problems.
- **Market Proxy (BKT-H1):** Market microstructure operators (e.g., order book imbalance transforms, liquidity profile operators) may admit spectral decompositions revealing dominant modes of price formation.
- **Falsifier:** If market operator SVDs do not reveal stable, interpretable modes, the hypothesis is weakened.

### 2. Interior Problem of Tomography
- **Bertola et al.'s Claim:** The interior problem (reconstructing a function from its Radon transform on a limited domain) can be solved using FHT SVD asymptotics.
- **Market Proxy (BKT-H2):** Reconstructing latent market states (e.g., true order flow, hidden liquidity) from partial observations (e.g., visible order book) is an inverse problem analogous to tomography.
- **Falsifier:** If partial market observations cannot be inverted to recover latent states with bounded error, the analogy fails.

### 3. Riemann-Hilbert Problem Approach
- **Bertola et al.'s Claim:** The SVD of FHT reduces to a matrix Riemann-Hilbert problem solvable via Deift-Zhou steepest descent.
- **Market Proxy (BKT-H3):** Complex market equilibrium conditions may be formulated as Riemann-Hilbert problems, enabling asymptotic analysis of large-market limits.
- **Falsifier:** If market equilibrium problems do not admit Riemann-Hilbert formulations, the hypothesis is inapplicable.

### 4. Asymptotic Analysis and Deift-Zhou Method
- **Bertola et al.'s Claim:** The Deift-Zhou steepest descent method yields explicit asymptotics for singular values and functions as the spectral parameter λ → 0.
- **Market Proxy (BKT-H4):** Large-scale market behavior (many agents, high frequency) may be approximated via asymptotic methods, reducing computational complexity.
- **Falsifier:** If asymptotic approximations do not match empirical market behavior in large-N limits, the hypothesis fails.

### 5. Mathematical Thinking Discipline
- **Methodological Contribution:** The paper demonstrates:
  1. **Problem translation:** Tomography → integral equation → spectral problem
  2. **Abstract framework:** Riemann-Hilbert problems as universal language for inverse problems
  3. **Asymptotic reasoning:** "What happens in the limit?" as a guiding principle
  4. **Rigorous error bounds:** Not just "it works" but "here's the error estimate"

## Role C — Red-Team

**MANUAL ADVERSARIAL PASS WITH LIMITATIONS (same-session role pass; not independent validation).**

| Issue | Status | Challenge |
|---|---|---|
| Source identity | PASS | arXiv metadata matches. |
| Mathematical rigor | PASS | Published in peer-reviewed venue; rigorous proofs using Riemann-Hilbert theory. |
| Market transfer | FAIL AS DIRECT RULE | FHT SVD is pure/applied mathematics; direct market application is analogical. |
| Practical utility | NOT TESTED | No empirical validation of spectral methods in market contexts. |
| Methodological contribution | PASS WITH LIMITATION | Demonstrates inverse problem solving, asymptotic analysis, spectral methods. |

## Orchestrator Reconciliation

Retain Bertola et al. as a **methodological source** for:
1. **Inverse problem solving** — reconstructing latent states from partial observations
2. **Spectral methods** — decomposing operators into dominant modes
3. **Asymptotic analysis** — understanding large-scale limits
4. **Riemann-Hilbert framework** — universal language for complex equilibrium problems

Do **not** treat FHT SVD as producing market laws. It is a **candidate mathematical tool** for inverse problems and spectral analysis.

## Candidate Hypotheses — BKT-H1 to BKT-H4 (OPEN / NOT TESTED)

All hypotheses require operational definitions, nulls, matched controls, out-of-sample tests, and falsifiers before any test. No thresholds, scores, signals, or trading rules are derived.

## Evidence and Action Boundary

No OHLCV, trade, L2/L3, derivatives, news, or social data analysis; no model fit, event study, backtest, score, threshold, strategy, paid API, trade, or OKX modification. No doctrine acceptance. Manual sequential role passes in one assistant session; no persistent agent runtime, no independent human review. Artifacts staged for repository commit by the founder.

---

*Manual same-session A/B/C passes; no independent validation claimed; no GitHub write from this environment — artifacts staged for founder commit and read-back.*
