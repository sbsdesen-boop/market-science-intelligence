# Agent Knowledge Packet 037 — Nathanson: Cantor Polynomials, Fueter-Polya Theorem, Bijection Construction

**Source:** Melvyn B. Nathanson, *Cantor polynomials and the Fueter-Polya theorem* (2015, American Mathematical Monthly 123, 1001–1012). arXiv:1512.08261.
**Archive:** `research/book_archives/1512.08261.pdf`
**Blob SHA:** `cdfd8bb2e0840afddd0d51c1cda88b8f8da9c626`
**Review:** `research/book_archives/FULLTEXT_REVIEW_051_NATHANSON_CANTOR_POLYNOMIALS_FUETER_POLYA.md`

## Provenance

Pure mathematics paper in number theory / combinatorics. Nathanson (b. 1944) is an American mathematician and number theorist. This paper presents Vsemirnov's elementary proof of the Fueter-Polya theorem: the Cantor polynomials are the only quadratic packing polynomials (bijections from N₀² to N₀). Full read (~11 pages). Rights: arXiv preprint; fair-use academic review.

## Manual role outputs

- **A — PASS:** Source identity, mathematical rigor, and full-text scope verified.
- **B — CONCEPTUAL CONTRIBUTION FOUND; MARKET APPLICATION NOT TESTED.**
- **C — MANUAL ADVERSARIAL PASS WITH LIMITATIONS:** Pure mathematics; direct market transfer is analogical. Same-session manual pass; NOT independent validation.

## Concepts and candidate mappings

### 1. Packing Polynomials and Bijection Construction
- **Concept:** A packing polynomial maps N₀² bijectively onto N₀. Cantor constructed two quadratic packing polynomials.
- **Market Mapping:** State-space enumeration in algorithmic systems (order book states, position combinations) can be mapped to single indices via polynomial bijections.
- **Danger:** Assuming polynomial bijections are optimal for all state-space indexing problems.

### 2. The Fueter-Polya Theorem: Uniqueness
- **Concept:** The Cantor polynomials are the unique quadratic packing polynomials.
- **Market Mapping:** When designing hash functions or indexing schemes for multi-dimensional market data, quadratic bijections have unique optimality properties.
- **Danger:** Over-relying on quadratic structures when market data may require non-polynomial mappings.

### 3. Proof Technique: Elementary Methods
- **Concept:** Vsemirnov's proof avoids heavy machinery and uses elementary number theory.
- **Market Mapping:** Complex market phenomena may admit elementary explanations; sophisticated models are not always necessary.
- **Danger:** Oversimplifying market dynamics; elementary models may miss critical nonlinearities.

## NAT-H1 to NAT-H3 — OPEN / NOT TESTED

- **H1 (Bijection Construction):** State-space enumeration via polynomial bijections enables efficient storage/retrieval. Falsifier: polynomial bijections do not provide computational advantages over alternative indexing.
- **H2 (Uniqueness of Quadratic Bijections):** Quadratic bijections have unique optimality for multi-dimensional market data indexing. Falsifier: non-quadratic schemes outperform quadratic bijections.
- **H3 (Elementary Explanations):** Complex market phenomena may admit elementary explanations. Falsifier: elementary models consistently fail to capture dynamics that complex models explain.

All hypotheses require operational definitions, nulls, matched controls, out-of-sample tests, and falsifiers before any test. No thresholds, scores, signals, or trading rules are derived.

## Cross-Source Comparison

- **Foundation for:** Data structure design, hash function construction, state-space enumeration.
- **Complements:** Future computer science / algorithm theory readings.
- **Tension with:** Complex market models that assume non-elementary dynamics.

## Empirical preparation

- **Observability:** NAT-H1 requires state-space indexing benchmarks; NAT-H2 requires hash function performance comparison; NAT-H3 requires model complexity vs. explanatory power analysis.
- **Provenance:** venue, symbol, quote currency, contract type, timeframe, UTC, raw source, and rights metadata must stay attached.
- **Windows:** preserve 24h/6h/1h/15m/5m pre-event and 24h/48h/72h/7d post-event conventions.
- **Controls:** BTC/regime, venue, liquidity, market-wide shocks, matched ordinary/failed/near-miss cases.
- **Testing:** define nulls, out-of-sample splits, transaction costs, multiple-testing control, and leakage safeguards before any test.
- **Blockers:** no market dataset loaded or analyzed; state-space indexing benchmarks not yet defined.

## Manual task handoff

- **BK-001:** deduplicate NAT-H1–H3 against existing hypotheses; route conflicts to the conflict register.
- **BK-002:** verify Nathanson's mathematical claims against independent number theory sources.
- **BK-003:** observability matrix for state-space indexing, hash function performance, model complexity; explicit rights gates.
- **BK-004:** define operational metrics for bijection efficiency, hash collision rates, model parsimony.
- **BK-005:** design nulls, matched controls, out-of-sample tests, and confounder controls for each hypothesis.
- **BK-006:** point-in-time timestamps for all measurements; UTC provenance.
- **BK-007:** rights/access gate for benchmark data; no acquisition until approved.
- **BK-008:** positive, failed, near-miss, and matched-control cases only after gates.
- **BK-009:** red-team mathematical rigor, market transfer validity, elementary vs. complex model tradeoffs.
- **BK-010:** doctrine remains WAITING_FOR_EVIDENCE; consider packing polynomials as candidate mathematical tools for state-space enumeration.

## Evidence and Action Boundary

No OHLCV, trade, L2/L3, derivatives, news, or social data analysis performed. No model fit, event study, backtest, score, threshold, strategy, paid API, trade, or OKX modification. No doctrine acceptance.

Manual sequential role passes in one assistant session; no persistent agent runtime; no independent human review. Artifacts staged for repository commit by the founder; no GitHub write performed from this environment.

---

*Manual roles only; no autonomous background execution.*
