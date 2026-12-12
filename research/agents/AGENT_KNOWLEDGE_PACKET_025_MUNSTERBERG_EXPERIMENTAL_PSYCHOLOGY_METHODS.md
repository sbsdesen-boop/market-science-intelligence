# Agent Knowledge Packet 025 — Münsterberg: Experimental Psychology Methods, Attention, and Signal Interaction

**Source:** Hugo Münsterberg (ed.), *Harvard Psychological Studies, Volume II* (1906), Project Gutenberg #67222.  
**Archive:** `research/book_archives/pg67222-images.html`  
**Blob SHA:** `1e67220f2e5c68260d0d1fd7cdff2c380749c536`  
**Review:** `research/book_archives/FULLTEXT_REVIEW_041_MUNSTERBERG_HARVARD_PSYCHOLOGICAL_STUDIES.md (staged; review not yet committed)`

## Provenance

Early 20th-century experimental psychology from Harvard Psychological Laboratory. Münsterberg succeeded William James as director (1892). Studies use introspection, controlled experimentation, small samples. Historical significance: transition from philosophical to experimental psychology. Not modern consensus; many methods now considered outdated. Rights notice recorded; no legal opinion.

## Manual Role Outputs

- **A — PASS WITH SCOPE LIMIT:** Source identity, historical context, and laboratory methodology recorded. Not all individual studies reviewed in depth.
- **B — CONCEPTUAL CONTRIBUTION FOUND; MARKET APPLICATION NOT TESTED.** Methodological principles and psychological concepts may generate market hypotheses, but no empirical validation.
- **C — MANUAL ADVERSARIAL PASS WITH LIMITATIONS:** Ecological inference risk, historical context limitations, transfer to crypto markets untested. Same-session role pass; not independent validation.

## Concepts and Candidate Market Research Mappings

### 1. Laboratory Training Methodology (Münsterberg)
**Principle:** Students work on multiple experiments (as subject and experimenter) to avoid one-sidedness and gain diverse observational experience.

**Market Analogy:** Test hypotheses across multiple market conditions, timeframes, and assets rather than overfitting to one scenario.

**Status:** Methodological principle, not market hypothesis.

### 2. Attention and Certainty (Rousmaniere)
**Finding:** Attention increases subjective certainty about perceptual judgments, but this does not necessarily correlate with objective accuracy.

**Candidate Market Hypothesis (MUN-H1):** High market attention (social media buzz, news coverage) may increase traders' subjective certainty about price direction without improving predictive accuracy. Extreme attention + extreme certainty may precede reversals.

**Operationalization:**
- Attention proxies: social volume, search trends, news mentions
- Certainty proxies: sentiment polarization, positioning concentration
- Test: correlation between attention and subsequent price accuracy

**Falsifier:** No correlation between attention and certainty; or attention improves predictive accuracy.

**Status:** OPEN / NOT TESTED

### 3. Inhibition and Reinforcement (Turley)
**Finding:** Multiple stimuli can either inhibit or reinforce each other's effects, depending on timing, intensity, and similarity.

**Candidate Market Hypothesis (MUN-H2):** Multiple market signals (volume + social + news) may reinforce each other (stronger momentum) or inhibit each other (conflicting signals). Correlated signals produce stronger moves than uncorrelated signals.

**Operationalization:**
- Measure correlation between signal types
- Test price moves following correlated vs. uncorrelated signals
- Test timing effects (sequential vs. simultaneous)

**Falsifier:** No difference between correlated and uncorrelated signals; or conflicting signals produce stronger moves.

**Status:** OPEN / NOT TESTED

### 4. Time Estimation (Yerkes & Urban)
**Finding:** Time perception varies with physiological rhythms, attention, emotional state, and individual differences.

**Candidate Market Hypothesis (MUN-H3):** Market participants' time perception varies with volatility. High volatility compresses subjective time (shorter holding periods, more frequent trades); low volatility expands it.

**Operationalization:**
- Measure trading frequency across volatility regimes
- Test holding period duration vs. volatility
- Test decision-making speed vs. market conditions

**Falsifier:** No correlation between volatility and trading behavior; or high volatility leads to longer holding periods.

**Status:** OPEN / NOT TESTED

### 5. Number Estimation (Burnett)
**Finding:** Humans are poor at estimating large numbers without counting. Accuracy decreases with magnitude and is influenced by spatial arrangement and grouping.

**Candidate Market Hypothesis (MUN-H4):** Round-number price levels serve as cognitive "grouping patterns" and show anomalous volume or liquidity due to estimation difficulties at other levels.

**Operationalization:**
- Test volume and liquidity at round numbers vs. non-round numbers
- Test whether large-volume days are misestimated by subsequent price action
- Test market cap category boundaries

**Falsifier:** No round-number anomalies beyond mechanical factors; or anomalies explained by options expiration, index rebalancing, etc.

**Status:** OPEN / NOT TESTED

## Cross-Source Comparison

**Complements Pyle (Packet 020):** Both discuss attention and individual differences. Münsterberg provides experimental detail; Pyle provides accessible framework.

**Differs from Le Bon (Review 016):** Münsterberg = individual experimental psychology; Le Bon = crowd psychology. Different levels of analysis.

**Complements FPP3 (Reviews 007-010):** Scientific method principles align with emphasis on rigorous testing.

## Empirical Preparation

- **Observability:** Attention requires social/news data (rights-gated). Time perception requires transaction-level data. Number estimation requires volume/liquidity data.
- **Provenance:** All data must preserve UTC timestamps, venue/symbol identity, and rights metadata.
- **Controls:** BTC/regime, venue, liquidity, market-wide shocks, matched controls required.
- **Testing:** Null hypotheses, out-of-sample splits, transaction costs, multiple-testing control, leakage safeguards required before any test.

**Blockers:** No market dataset analyzed. Social/news data rights-gated. All hypotheses OPEN / NOT TESTED.

## Manual Task Handoff

- **BK-001:** Deduplicate MUN-H1–H4 against existing hypotheses (PYL, LB, KEY, etc.).
- **BK-002:** Verify Münsterberg's historical claims about Harvard laboratory against independent sources.
- **BK-003:** Observability matrix for attention proxies, time perception, number estimation; rights gates for social/news data.
- **BK-004:** Operational definitions for attention-certainty correlation, signal reinforcement, volatility-time perception, round-number anomalies.
- **BK-005:** Design nulls, matched controls, out-of-sample tests for each hypothesis.
- **BK-006:** UTC/provenance requirements for social, news, and transaction data.
- **BK-007:** Rights/access gates; no acquisition until approved.
- **BK-008:** Positive, failed, near-miss, and matched-control cases only after gates.
- **BK-009:** Red-team ecological inference, historical context limitations, alternative explanations, nonstationarity.
- **BK-010:** Doctrine remains WAITING_FOR_EVIDENCE.

## Evidence and Action Boundary

No OHLCV, trades, quotes, order-book, derivatives, news, or social data analysis performed. No model fit, event study, backtest, score, threshold, strategy, paid API, trade, or OKX modification. No doctrine acceptance.

Manual sequential role passes in one assistant session; no persistent agent runtime; no independent human review. Artifacts staged for repository commit by founder; no GitHub write performed from this environment.

---

**Manual roles only; no autonomous background execution.**
