# FULLTEXT REVIEW 038 — John Stuart Mill, A System of Logic (1843/1872)

**Review date:** 2026-12-11  
**Status:** Targeted substantive first-pass; sequential manual A/B/C review lenses and orchestrator reconciliation recorded. Not a line-by-line audit; no independent human or autonomous-agent execution.

## 1. Source Identity and Scope

- **Author:** John Stuart Mill
- **Title:** A System of Logic, Ratiocinative and Inductive, Vol. II
- **Original publication:** 1843 (1st ed.); 1872 (8th ed., final)
- **Project Gutenberg:** #35421
- **Archive path:** `research/book_archives/pg35421-images.html`
- **Git blob SHA:** `f4378df0cd0b0c5f532cf791b397906849412d35`
- **Size:** 1,360,538 bytes
- **Reading scope:** CLOSE READ — Book III (Of Induction), Chapters VIII–X (The Four Methods of Experimental Inquiry: Method of Agreement, Method of Difference, Method of Residues, Method of Concomitant Variations) and Chapter XXI (Of the Evidence of the Law of Universal Causation). STRUCTURAL FIRST-PASS — Book I–II foundations, Book IV–VI overview.
- **Rights:** Project Gutenberg USA public-domain notice recorded; local-law caveat retained.

## 2. Three-Function Assessment

### A. Direct Domain Evidence (Knowledge & Provenance)
**PASS WITH SCOPE LIMIT.** Source identity, SHA, Gutenberg metadata and inspected chapter scope recorded. Mill's text is a foundational work in the philosophy of science and inductive logic, not a financial-market or economic text. No direct crypto-market claims exist in the source. The value for Momentum Radar is **methodological**, not empirical.

### B. Scientific Method and Conceptual Framework (Technical Science)
**CONCEPTUAL CONTRIBUTION FOUND; MARKET APPLICATION NOT TESTED.**

Mill's "Four Methods of Experimental Inquiry" provide the classical foundation for causal identification and falsification. Each method maps to a candidate Momentum Radar research discipline:

| Mill's Method | Core Logic | Momentum Radar Candidate Application |
|---|---|---|
| **Method of Agreement** | If multiple instances of a phenomenon share only one circumstance, that circumstance is the cause (or effect). | Across multiple %20+ pump events, identify the single common pre-condition (e.g., low permutation entropy + RVOL spike). If no single common factor exists, reject universal early-signal hypothesis. |
| **Method of Difference** | If an instance where the phenomenon occurs and one where it does not occur share every circumstance except one, that one circumstance is the cause. | Matched-control design: two similar coins, one pumps and one does not. The differing pre-condition (e.g., order-book depth change, social attention delta) is the candidate cause. |
| **Method of Residues** | Subtract known causes from a phenomenon; the remainder is the effect of the remaining antecedents. | After accounting for BTC regime, market-wide volatility and known catalysts, the residual price movement is attributed to idiosyncratic factors (attention, positioning, microstructure). |
| **Method of Concomitant Variations** | If a phenomenon varies in proportion to another, they are causally connected. | Test whether aggressive buy flow (OFI) scales proportionally with price progress. If volume rises but price progress does not (divergence), this flags absorption or spoofing — not genuine demand. |

**Falsification Principle (Chapter XXI):** Mill argues that the Law of Universal Causation is itself an inductive generalization, not an a priori truth. For Momentum Radar: **no pattern is a universal law; every candidate signal must be treated as an inductive hypothesis subject to counter-example.**

### C. Exploratory Ideas and Analogies (Red-Team)
**MANUAL ADVERSARIAL PASS WITH LIMITATIONS.**

| Issue | Status | Challenge |
|---|---|---|
| Source identity/hash | PASS | SHA and Gutenberg #35421 match. |
| Closed-system assumption | FAIL AS DIRECT RULE | Mill's methods assume isolable variables in controlled settings. Crypto markets are open, non-stationary, multi-cause systems with confounding variables that cannot be held constant. |
| Single-cause fallacy | FAIL AS DIRECT RULE | Mill's methods are designed to identify *a* cause, but financial events typically have multiple interacting causes. Applying Method of Agreement naively may produce false universals. |
| Hindsight bias risk | NOT TESTED | Retrospective application of Mill's methods to known pump events is trivial; prospective application requires pre-registered hypotheses and out-of-sample tests. |
| Ecological inference | NOT TESTED | Aggregate market data cannot identify individual participant causation. Mill's methods operate at the level of observed instances, not latent mechanisms. |
| Crypto transfer | NOT TESTED | No crypto market data analyzed in this review. All mappings are analogical hypotheses requiring independent empirical validation. |
| Methodological contribution | PASS WITH LIMITATION | Mill's framework is admissible as a hypothesis-generation and falsification-design discipline, not as a predictive model. |

## 3. Orchestrator Reconciliation

Retain Mill as a **methodological source** for:
1. **Matched-control design** (Method of Difference) — the backbone of false-positive testing.
2. **Residual attribution** (Method of Residues) — separating market-wide shocks from idiosyncratic signals.
3. **Proportionality testing** (Method of Concomitant Variations) — validating whether volume/flow actually translates to price progress.
4. **Falsification discipline** — every candidate signal must have a pre-stated condition under which it would be rejected.

Do **not** treat Mill's methods as producing universal causal laws in crypto markets. They produce **candidate causal hypotheses** that must survive out-of-sample, regime-conditional, and cost-adjusted testing.

## 4. Candidate Hypotheses — MIL-H1 to MIL-H3 (OPEN / NOT TESTED)

**MIL-H1 (Method of Difference — Matched Control):**
For every candidate early-signal feature (e.g., low permutation entropy preceding breakout), construct a matched control set of non-event instances with similar pre-condition features. If the feature does not discriminate between event and non-event at a rate significantly above baseline after multiple-testing correction, reject the feature as a universal signal.
- **Falsifier:** Feature fails to discriminate in out-of-sample, regime-stratified test.

**MIL-H2 (Method of Concomitant Variations — Effort vs. Result):**
Price progress (Y) should vary proportionally with signed aggressive flow (X), conditional on executable depth. If X increases while Y plateaus or declines (divergence), this indicates absorption, spoofing, or liquidity withdrawal — not genuine demand accumulation.
- **Falsifier:** Divergence episodes do not predict subsequent reversal or exhaustion better than a naive baseline.

**MIL-H3 (Method of Residues — Idiosyncratic Attribution):**
After regressing out BTC return, market-wide volatility, and known catalyst dummies from a coin's return series, the residual should capture idiosyncratic factors. If residual variance does not concentrate pre-event, the "early signal" is likely a market-wide phenomenon, not coin-specific.
- **Falsifier:** Residual pre-event variance is not statistically distinct from noise.

## 5. Integrity and Next Step

- No OHLCV, trade, L2/L3, derivatives, news, or social analysis performed.
- No data acquisition, model fit, event study, backtest, score, threshold, strategy, paid API, or trade executed.
- No OKX CryptoScalp Pro change.
- Candidate hypotheses MIL-H1–H3 remain **OPEN / NOT TESTED**.
- Next: Stage Packet 022 and BK-001–BK-010 assignments; update inventory and manifest (pg35421 → metadata_checked / partial_reviewed / first_pass_coded); continue frozen-corpus triage.

---

*Manual same-session A/B/C passes; no independent validation claimed; no GitHub write from this environment — artifacts staged for founder commit and read-back.*
