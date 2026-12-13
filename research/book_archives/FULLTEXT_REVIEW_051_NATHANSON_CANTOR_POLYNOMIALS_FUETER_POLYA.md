# FULLTEXT REVIEW 051 — Melvyn B. Nathanson, Cantor Polynomials and the Fueter-Polya Theorem (2015)

**Review date:** 2026-12-13
**Status:** Targeted substantive first-pass; sequential manual A/B/C review lenses and orchestrator reconciliation recorded. Not a line-by-line audit; no independent human or autonomous-agent execution. All role passes were performed manually in the same assistant session; reviewer independence is NOT claimed.

## Source Identity and Scope
- **Author:** Melvyn B. Nathanson (b. 1944), American mathematician, number theorist
- **Title:** *Cantor polynomials and the Fueter-Polya theorem*
- **Published:** American Mathematical Monthly 123 (2016), 1001–1012
- **arXiv:** 1512.08261 (December 2015)
- **Archive path:** `research/book_archives/1512.08261.pdf`
- **Git blob SHA:** `cdfd8bb2e0840afddd0d51c1cda88b8f8da9c626`
- **Size:** 148,648 bytes (~11 pages)
- **Reading scope:** FULL READ — complete paper. Short, self-contained, elementary proof.
- **Rights:** arXiv preprint; author retains copyright; fair-use academic review.

## Role A — Knowledge & Provenance

**PASS.**
Source identity, arXiv metadata, and full-text scope verified. This is a pure mathematics paper in number theory / combinatorics. It presents Vsemirnov's elementary proof of the Fueter-Polya theorem: the Cantor polynomials are the only quadratic packing polynomials (bijections from N₀² to N₀). Not a financial or market text. Its value for Momentum Radar is **methodological**: it demonstrates rigorous proof technique, bijection construction, and the classification of polynomial mappings — foundational concepts for understanding data structures, hash functions, and state-space enumeration.

## Role B — Scientific Concepts and Operationalization

**CONCEPTUAL CONTRIBUTION FOUND; MARKET APPLICATION NOT TESTED.**

### 1. Packing Polynomials and Bijection Construction
- **Nathanson's Claim:** A packing polynomial maps N₀² bijectively onto N₀. Cantor constructed two quadratic packing polynomials. Fueter and Polya proved these are the only quadratic ones.
- **Market Proxy (NAT-H1):** State-space enumeration in algorithmic systems (e.g., order book states, position combinations) can be mapped to single indices via polynomial bijections, enabling efficient storage and retrieval.
- **Falsifier:** If polynomial bijections do not provide computational advantages over alternative indexing schemes for market state spaces, the hypothesis is weakened.

### 2. The Fueter-Polya Theorem: Uniqueness of Quadratic Packing Polynomials
- **Nathanson's Claim:** The Cantor polynomials are the unique quadratic packing polynomials. Vsemirnov's proof is elementary and beautiful.
- **Market Proxy (NAT-H2):** When designing hash functions or indexing schemes for multi-dimensional market data (price × volume × time), quadratic bijections have unique optimality properties.
- **Falsifier:** If alternative (non-quadratic) indexing schemes outperform quadratic bijections for market data, the uniqueness claim's practical relevance is limited.

### 3. Proof Technique: Elementary Methods for Deep Results
- **Nathanson's Claim:** Vsemirnov's proof avoids heavy machinery (complex analysis, algebraic geometry) and uses elementary number theory.
- **Market Proxy (NAT-H3):** Complex market phenomena may admit elementary explanations; sophisticated models are not always necessary.
- **Falsifier:** If elementary models consistently fail to capture market dynamics that complex models explain, the hypothesis is weakened.

## Role C — Red-Team

**MANUAL ADVERSARIAL PASS WITH LIMITATIONS (same-session role pass; not independent validation).**

| Issue | Status | Challenge |
|---|---|---|
| Source identity | PASS | arXiv metadata matches. |
| Mathematical rigor | PASS | Published in American Mathematical Monthly; peer-reviewed. |
| Market transfer | FAIL AS DIRECT RULE | Packing polynomials are pure mathematics; direct market application is analogical, not causal. |
| Practical utility | NOT TESTED | No empirical validation of indexing scheme performance in market contexts. |
| Methodological contribution | PASS WITH LIMITATION | Demonstrates rigorous proof technique; applicable to algorithm design thinking. |

## Orchestrator Reconciliation

Retain Nathanson as a **methodological source** for:
1. **Bijection construction** — mapping multi-dimensional state spaces to single indices
2. **Uniqueness proofs** — understanding when solutions are unique
3. **Elementary proof technique** — complex results may have simple explanations

Do **not** treat packing polynomials as producing market laws. They are **candidate mathematical tools** for state-space enumeration.

## Candidate Hypotheses — NAT-H1 to NAT-H3 (OPEN / NOT TESTED)

All hypotheses require operational definitions, nulls, matched controls, out-of-sample tests, and falsifiers before any test. No thresholds, scores, signals, or trading rules are derived.

## Evidence and Action Boundary

No OHLCV, trade, L2/L3, derivatives, news, or social data analysis; no model fit, event study, backtest, score, threshold, strategy, paid API, trade, or OKX modification. No doctrine acceptance. Manual sequential role passes in one assistant session; no persistent agent runtime, no independent human review. Artifacts staged for repository commit by the founder.

---

*Manual same-session A/B/C passes; no independent validation claimed; no GitHub write from this environment — artifacts staged for founder commit and read-back.*
