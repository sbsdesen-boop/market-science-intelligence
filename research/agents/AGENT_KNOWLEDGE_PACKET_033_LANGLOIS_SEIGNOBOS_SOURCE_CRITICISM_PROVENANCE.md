# Agent Knowledge Packet 033 — Langlois & Seignobos: Source Criticism, Provenance, Evidence Evaluation

**Source:** Charles Victor Langlois & Charles Seignobos, *Introduction to the Study of History* (1898, English translation 1904). Project Gutenberg #29637.
**Archive:** `research/book_archives/pg29637-images.html`
**Blob SHA:** `5c73078f970f6f7bff33a712ea35aac98be04d8a` (verified main 2026-12-15 via GitHub contents API; git blob SHA-1, not content sha256; binary not re-hashed)
**Review:** `research/book_archives/FULLTEXT_REVIEW_047_LANGLOIS_SEIGNOBOS_INTRODUCTION_STUDY_HISTORY.md`

## Provenance

Foundational methodology text in historical science. Langlois (1863–1929) and Seignobos (1854–1942) were Sorbonne historians; this work systematized source criticism and historical method for French academia. Targeted review of Book I (Heuristics & Auxiliary Sciences), Book II Section I (External Criticism), Book II Section II Chapter VII (Internal Criticism: Good Faith & Accuracy). Not a line-by-line audit. Rights notice recorded; no legal opinion.

## Manual role outputs

- **A — PASS WITH SCOPE LIMIT:** Source identity, historical context, and target chapter scope verified.
- **B — CONCEPTUAL CONTRIBUTION FOUND; MARKET APPLICATION NOT TESTED.**
- **C — MANUAL ADVERSARIAL PASS WITH LIMITATIONS:** 1898 historiography framework; direct transfer to 2026 crypto markets invalid. Same-session manual pass; NOT independent validation.

## Concepts and candidate mappings

### 1. External Criticism: Document Origin & Authenticity (Book II, Section I)
- **Concept:** Before analyzing content, verify the document's origin: author, date, place, purpose, circumstances of composition.
- **Market Mapping:** Before analyzing any market data (OHLCV, order flow, social sentiment), verify its provenance: source, timestamp, venue, collection method, potential biases.
- **Danger:** Analyzing unverified data; treating all data sources as equally reliable.

### 2. Internal Criticism: Author Good Faith & Accuracy (Book II, Section II, Chapter VII)
- **Concept:** Even authentic documents may contain false or erroneous statements. Evaluate (a) author's good faith (interest, sympathy, vanity) and (b) accuracy (observer quality, position).
- **Market Mapping:** Even verified market data may be misleading. Evaluate (a) source incentives (exchange promoting volume, influencer promoting token) and (b) data quality (latency, completeness, survivorship bias).
- **Danger:** Treating all verified data as equally truthful; ignoring source incentives.

### 3. The Slip System: Critical Classification of Sources (Book II, Chapter IV)
- **Concept:** One fact per slip, classified by time, place, species, and form. Enables systematic comparison, prevents memory errors.
- **Market Mapping:** Market hypotheses organized by fact-type (liquidity events, sentiment shifts, regulatory changes) with provenance metadata, not by narrative.
- **Danger:** Narrative-based organization; losing track of source provenance.

### 4. Independent Observations & Agreement (Book II, Chapter VIII)
- **Concept:** A fact is only scientifically established when corroborated by multiple **independent** observations. Dependent observations (copies) are inconclusive.
- **Market Mapping:** Market pattern validated only when observed across independent venues, timeframes, or asset classes. Correlation between dependent data sources ≠ validation.
- **Danger:** Treating multiple exchanges using the same feed as independent validation.

### 5. Heuristics: The Art of Discovering Documents (Book I, Chapter I)
- **Concept:** Finding relevant documents requires systematic bibliographic knowledge, catalog use, awareness of repositories.
- **Market Mapping:** Finding relevant market data requires systematic knowledge of data sources, APIs, academic repositories, regulatory filings.
- **Danger:** Ad hoc data discovery; missing critical data sources.

## LS-H1 to LS-H5 — OPEN / NOT TESTED

- **H1 (External Criticism / Provenance First):** Before analyzing any market data, verify its provenance. Falsifier: unverified data sources produce equivalent or better out-of-sample results.
- **H2 (Internal Criticism / Incentive & Quality Awareness):** Evaluate source incentives and data quality. Falsifier: incentive-blind models match incentive-aware models.
- **H3 (Slip System / Fact-Type Organization):** Organize hypotheses by fact-type with metadata. Falsifier: narrative-based organization produces equivalent hypothesis generation.
- **H4 (Independent Observations / Multi-Source Validation):** Validate patterns across independent sources. Falsifier: single-source patterns consistently replicate.
- **H5 (Heuristics / Systematic Data Discovery):** Systematic knowledge of data sources required. Falsifier: ad hoc discovery produces equivalent quality.

All hypotheses require operational definitions, nulls, matched controls, out-of-sample tests, and falsifiers before any test. No thresholds, scores, signals, or trading rules are derived.

## Cross-Source Comparison

- **Complements Mill (Review 038):** Mill's four methods identify causal relationships; Langlois & Seignobos provide the framework for evaluating the evidence before causal analysis.
- **Complements Poincaré (Review 043):** Poincaré warns about conventionalism and induction limits; Langlois & Seignobos provide the systematic method for evidence evaluation.
- **Foundation for BK-002:** This packet directly strengthens BK-002 (Provenance) by providing classical source criticism methodology.
- **Precedes all other reviews:** All subsequent book reviews should apply external/internal criticism to their sources.

## Empirical preparation

- **Observability:** LS-H1 requires provenance metadata for all data sources; LS-H2 requires incentive and quality metrics; LS-H3 requires hypothesis database with fact-type classification; LS-H4 requires multi-venue data; LS-H5 requires data source catalog.
- **Provenance:** venue, symbol, quote currency, contract type, timeframe, UTC, raw source, and rights metadata must stay attached.
- **Windows:** preserve 24h/6h/1h/15m/5m pre-event and 24h/48h/72h/7d post-event conventions.
- **Controls:** BTC/regime, venue, liquidity, market-wide shocks, matched ordinary/failed/near-miss cases.
- **Testing:** define nulls, out-of-sample splits, transaction costs, multiple-testing control, and leakage safeguards before any test.
- **Blockers:** no market dataset loaded or analyzed; provenance metadata standards not yet defined; multi-venue data access rights-gated.

## Manual task handoff

- **BK-001:** deduplicate LS-H1–H5 against existing hypotheses; route conflicts to the conflict register.
- **BK-002:** verify Langlois & Seignobos historical claims against independent historiography sources.
- **BK-003:** observability matrix for provenance metadata, incentive metrics, quality metrics, hypothesis database, multi-venue data; explicit rights gates.
- **BK-004:** define operational metrics for provenance verification, incentive evaluation, quality assessment, fact-type classification, independence testing.
- **BK-005:** design nulls, matched controls, out-of-sample tests, and confounder controls for each hypothesis.
- **BK-006:** point-in-time timestamps for all data sources; UTC provenance.
- **BK-007:** rights/access gate for multi-venue data; no acquisition until approved.
- **BK-008:** positive, failed, near-miss, and matched-control cases only after gates.
- **BK-009:** red-team period transfer, external/internal dichotomy, independence requirement, ecological inference, nonstationarity, leakage, multiple testing, costs.
- **BK-010:** doctrine remains WAITING_FOR_EVIDENCE; consider Langlois & Seignobos framework as method-register candidate for BK-002.

## Evidence and Action Boundary

No OHLCV, trade, L2/L3, derivatives, news, or social data analysis performed. No model fit, event study, backtest, score, threshold, strategy, paid API, trade, or OKX modification. No doctrine acceptance.

Manual sequential role passes in one assistant session; no persistent agent runtime; no independent human review. Artifacts staged for repository commit by the founder; no GitHub write performed from this environment.

---

*Manual roles only; no autonomous background execution.*
