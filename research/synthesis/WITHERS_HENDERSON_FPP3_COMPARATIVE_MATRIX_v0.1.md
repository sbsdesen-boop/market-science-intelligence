# Momentum Radar — Withers + Henderson × Historical Sources × FPP3
**Version:** v0.1  
**Date:** 2026-12-10  
**Status:** Comparative synthesis / hypotheses only; no crypto-market empirical test performed.

## 1. Source scope and review honesty

Primary review records used:
- Withers (1916), *International Finance*: `FULLTEXT_REVIEW_005_WITHERS_1916.md`; first-pass critical full-text survey, all eight chapter structures located and substantial passages sampled; not line-by-line scholarly review.
- Henderson (1922), *Supply and Demand*: `FULLTEXT_REVIEW_006_HENDERSON_1922.md`; full HTML retrieved; title, Keynes introduction, contents, chapter headings and representative passages across ten chapters inspected; structured first-pass survey, not paragraph-by-paragraph reading.
- Kahn (1917), Selden (1912), Straker (1904/1920), Gibson (1907): review records 001–004; historical primary-source reviews, not modern empirical validation.
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*, 3e (2021): review 008 (Ch.2–4,13), 009 (Ch.4.1–4.4 deeper), 010 (Ch.5.1–5.10 targeted). These are selected chapter/section reviews, not a full-book review. Online edition may be continuously updated; 2021 edition and 2026 review/access date are kept distinct.

This matrix compares the **review records**, not every sentence of every original book. A full line-by-line source audit remains open work. Historical claims are source-derived; crypto mappings are research interpretations; no effect size or trading rule is inferred.

## 2. Comparative matrix

| Theme | Withers (WIT) | Henderson (HEN) | Earlier historical sources | FPP3 method | Synthesis / tension | Test / falsifier |
|---|---|---|---|---|---|---|
| Finance, liquidity and demand quality | WIT-01/02/03/05: finance is machinery; bill liquidity depends on acceptor credit/discountability; underwriters may warehouse unsold securities; intermediaries can support quoted activity despite weak final demand. | HEN-06/07/11: marginal purchaser matters; averages hide marginal conditions; risk and control can belong to different parties. | Straker: reserve/settlement network and confidence; Selden: marginal capital, passive absorption and price response; Kahn: public participation and market transparency. | FPP3 Ch.4: features are numerical descriptions, not latent mechanisms; define input series and transformations. Ch.5: compare out-of-sample against baselines. | Strong conceptual overlap: visible turnover/price is not the same as independent demand, executable liquidity or ownership. No direct contradiction. The historical institutional mechanism cannot be assumed identical to modern venues. | Compare venue concentration, trade-size distribution, taker imbalance and (if available) L2 depth resilience; test whether they add out-of-sample separation of continuation/weakening versus matched controls. Falsified if no stable incremental effect or proxy unreliable. |
| Marginal vs average measures | WIT-02/05: quoted market and aggregate activity may mask weak final demand or intermediary support. | HEN-06/07: marginal purchaser and marginal cost, not averages, are decisive for price-setting at the margin. | Selden: marginal capital and price impact; Straker: aggregate reserve statements can conceal intra-period stress; Gibson: aggregate averages hide group divergence. | FPP3 Ch.4.1–4.4: summaries, ACF, STL and other features describe series; feature definition and scale must be explicit. | Convergence on a measurement warning. But “marginal” is an economic concept, not automatically measured by a 5m candle or volume ratio. | Test short-window price progress per quote-volume alongside 24h averages, spread and depth. Label candle proxy as price-progress/volume, never literal marginal impact. |
| Regime and broader system | WIT-06/07/08/09: relative returns, political confidence, cross-border dependence and specialization can redirect capital or create fragility. | HEN-02/04/05/08/13/14: interconnected system, monetary regime, trade-cycle conditions, joint supply/demand, institutions and comparative opportunity shape outcomes. | Straker: credit/liquidity network; Gibson: credit cycle, asset-group divergence, news interacting with prior conditions; Selden: market mood shifts. | FPP3 Ch.3/13: decomposition, multiple seasonalities, missingness; Ch.5: horizon-specific rolling-origin evaluation. | Overlap: local asset patterns are conditional on wider regime and system. Potential tension: economic “equilibrium/tendency” language may tempt static assumptions; FPP3 requires time-varying structure to be tested, not assumed. | Stratify by BTC return/volatility regime, cohort breadth, quote currency, asset/venue lifecycle. Falsified if no stable regime interaction or it disappears on later chronological folds. |
| Price shifts vs movements along a curve | WIT-06/07: changing political/investor expectations alter relative preferences/capital allocation. | HEN-03: distinguish demand/supply curve shifts from movements along a curve; “other things equal” conditions matter. | Selden: new information vs already discounted expectations; Gibson: headline can be excuse rather than root cause. | FPP3 Ch.2/3/4: plot first, decompose and measure features; a feature shift does not establish cause. | Complementary, not conflicting. A price rise alone cannot identify a demand-curve shift or its cause. | Timestamp event/news and market state; distinguish contemporaneous correlation from prior information. Falsified if apparent effect is post-event leakage or disappears with controls. |
| Expectations, narratives and information | WIT-04/06/11: reputation and political expectations shape securities; disclosure matters; intermediaries can benefit from weak information. | HEN-01/13: theory must be disciplined by relevant facts; institutions and beliefs mediate behaviour. | Selden: surprise vs expected news, crowd attention and bias; Kahn: information/market transparency; Gibson: event may expose pre-existing fragility. | FPP3 Ch.2: visual exploration; Ch.5: no post-hoc model selection based on test outcomes. | Shared warning against story-first explanations. A public headline, sentiment spike or reputation is not causal proof. | Use publish time, event time, retrieval time, first market response and pre-event condition as separate fields. Falsified as precursor if timestamp is later than feature or cannot be independently verified. |
| Cycles, stages and trend | WIT: finance and trade interdependence, war/stress vulnerabilities; no short-term price-cycle rule. | HEN-05: trade-cycle oscillations around a “normal” mean; normal is not necessarily a typical instant. | Selden: speculative stages but warns against mechanical analogy; Gibson: long/intermediate cycles and rejects reliable periodicity. | FPP3 Ch.3: trend-cycle/seasonality/remainder decomposition; Ch.4: features descriptive; Ch.5: out-of-sample evaluation. | Historical cycle language and modern time-series decomposition are not equivalent. FPP3 gives a measurement framework, not proof of cycle repeatability. | Define lifecycle states causally/one-sided; test state transitions and durations across assets/regimes. Reject fixed calendar periodicity absent stable incremental OOS value. |
| Cross-asset / venue dependence | WIT-08/09/10: international links, specialization, venue/regulatory migration and concentration risks. | HEN-02/08/14: joint outputs/complementary demand, shared system constraints and comparative opportunity costs. | Straker: network fragility; Gibson: sector dispersion and broad average limitations; Kahn: interconnected market institutions. | FPP3 Ch.13: forecast combinations and correlated errors; Ch.4: feature relationships/PCA are exploratory. | Shared-system effects plausible; correlations and common factors can masquerade as predictive lead-lag. PCA or combined features are not mechanism proof. | Measure breadth, relative strength, synchronized returns, lead-lag and venue concentration; use point-in-time universe and training-only normalization. Falsified if effect is only common BTC factor or fails holdout. |
| Risk, leverage and balance-sheet fragility | WIT-13/14: asset prices can fall while liabilities remain; intermediary incentives can diverge from investor welfare. | HEN-10/11/12: profit components, risk-taking vs control, capital/time/waiting. | Straker: credit and collateral concentration; Gibson: fixed charges, funding and liquidity stress; Selden: forced selling. | FPP3 Ch.13/5: outliers and missingness need classification; uncertainty and horizon-specific evaluation. | Mechanism-level complementarity. But spot OHLCV cannot identify leverage, funding exposure, control or beneficial ownership. | Separate spot from derivatives; require OI/funding/liquidations/collateral data with source permissions. If unavailable, mark UNKNOWN, do not proxy with volume. |
| Extreme observations and missingness | Withers/Henderson historical case evidence may be selected; not statistically representative. | HEN-01 requires theory to follow relevant facts in sequence. | Gibson's historical charts and selected crises also have sampling/selection limitations. | FPP3 Ch.13 explicitly warns outliers may be meaningful events; missingness can be informative and its cause matters. | FPP3 adds the strongest explicit data-treatment rule: do not delete/smooth outliers or silently impute missing data. Historical books supply examples, not a missing-data protocol. | Classify data errors vs genuine jumps; diagnose exchange halt, listing/delisting, no-trade intervals and feed failures; preserve raw values and missingness flags. |
| Model selection and claims of proof | Historical books offer mechanisms and observations, not validated forecast models. | HEN-01: theory is method disciplined by facts, not doctrine. | Kahn's institutional interests; Selden/Gibson anecdotal claims; Straker/Withers institutional specificity. | FPP3 Ch.4: feature ≠ signal; Ch.5: residual diagnostics ≠ forecast superiority; rolling-origin OOS, benchmarks, intervals/calibration. | FPP3 is the higher-weight methodological authority for forecast evaluation; historical authors are hypothesis generators. No disagreement: their evidentiary roles differ. | Compare against base rates and simple baselines, chronological rolling-origin, purge overlapping labels, horizon-specific metrics, calibration and multiple-testing correction. |

## 3. Main agreements (what survives comparison)

### A. A price/volume observation is not a full explanation
Withers' intermediation and underwriting examples, Henderson's marginal purchaser and average-vs-margin distinction, Selden's price/expectation analysis, and Straker's liquidity-network perspective converge on one caution: an observed quote or aggregate volume is only a partial view of the process. FPP3 adds the rule that numerical features must be defined and tested; it does not let a descriptive statistic stand in for a mechanism.

**Disposition:** Retain as a research measurement principle. Do not call it a predictive signal.

### B. Context and conditions must be explicit
Henderson's “other things equal”, Withers' political/institutional setting, Gibson's prior-market fragility, Straker's credit network and Selden's expectations all say that an apparent relation may change with context.

**Disposition:** Require regime, venue, quote asset, instrument type and lifecycle state as candidate strata; only retain strata that are observable and point-in-time valid.

### C. Averages and broad aggregates can hide the active margin
Henderson's marginal purchaser/cost, Selden's marginal capital, Withers' intermediary inventory, and Gibson/Straker's cautions about aggregate statements all challenge naive use of 24h averages.

**Disposition:** Compare short-window and aggregate measures, but do not label a candle-derived ratio as literal marginal demand or market impact.

### D. Historical narratives must be converted into falsifiable operational definitions
The old books describe institutions and episodes; FPP3 insists on feature definitions, baseline comparisons and genuine future evaluation.

**Disposition:** Each historical proposition must have a proxy-validity check, alternative explanation, negative controls and falsification condition before it enters the test queue.

## 4. Genuine tensions and unresolved disagreements

1. **Equilibrium/tendency versus rapidly changing market state.** Henderson's tendency/equilibrium framework can be misread as a stable anchor. His own caveats about cycles and “other things equal” mitigate that reading. FPP3 decomposition and rolling-origin evaluation require time variation to be tested. This is not a direct contradiction; it is a risk of overgeneralizing economic theory.
2. **Intermediary liquidity versus independent participation.** Withers highlights market activity supported by intermediaries; Selden and Kahn discuss broad public participation and market transparency. These mechanisms can coexist; the unresolved empirical question is how to distinguish independent demand from inventory support in crypto.
3. **Long-cycle narratives versus statistical periodicity.** Gibson and Selden describe stages/cycles but warn against mechanical periodicity; FPP3 offers decomposition but no guarantee of repeatable cycles. Any deterministic cycle rule is rejected absent evidence.
4. **Economic concepts versus measurable proxies.** “Marginal buyer”, “organic demand”, “control”, “confidence”, “risk-bearing” are not directly observed in ordinary OHLCV. Using trade count, volume or relative strength as substitutes requires a proxy-validity study.
5. **Disclosure and transparency versus false confidence.** Withers supports candid disclosure but warns regulation/approval can create false safety. Kahn's exchange-trust arguments and Selden's attention dynamics complicate the idea that more information automatically improves price discovery. Treat as a two-sided hypothesis, not settled law.

## 5. Falsification-first hypothesis register

| ID | Hypothesis | Minimum operationalization | Strong alternative | Falsification / rejection condition |
|---|---|---|---|---|
| WH-F1 | Venue concentration and weak executable depth can distinguish fragile price/volume impulses. | Volume share concentration + spread/depth resilience (where available) before/at signal. | Listing age, liquidity tier, BTC regime or data quality explains it. | No stable incremental effect vs matched controls and chronological holdout; or data proxy is invalid. |
| WH-F2 | Short-window price progress per quote-volume adds information beyond 24h volume. | 5m/15m/1h return and quote-volume, explicitly labelled proxy; compare with rolling 24h baselines. | Volatility scaling, time-of-day seasonality, price level or venue mix. | Effect vanishes after normalization/controls or is unstable across folds. |
| WH-F3 | Regime and cohort breadth condition early-move outcomes. | BTC return/volatility, breadth and relative strength at decision cutoff. | Shared market beta alone. | No interaction or incremental value after common-factor controls. |
| WH-F4 | Pre-event fragility changes the response to news/shocks. | Pre-event spread, depth, volatility, funding/OI (if permitted), timestamped event class. | News severity or event-selection bias. | No differential response in matched event controls, or timestamps cannot establish ordering. |
| WH-F5 | Price/volume can be maintained by concentrated intermediary-like activity while independent participation weakens. | Venue concentration, trade-size distribution, aggressor imbalance, depth replenishment; no actor identity inference. | Ordinary market making, arbitrage or exchange-specific reporting. | Proxies fail validation or relationship does not persist out of sample. |
| WH-F6 | Historical lifecycle stages can be represented as conditional state transitions, not fixed sequence. | Pre-registered one-sided labels for activation, continuation, decay, failure, reactivation. | Labels merely encode price thresholds or hindsight. | Poor inter-rater/replay reliability; transitions not stable across time/regimes. |

All six remain NOT TESTED. No thresholds, weights or composite score are approved.

## 6. FPP3 method gates for every WH hypothesis

1. **Exploration:** plot aligned UTC inputs and inspect missingness, jumps, regime changes (FPP3 Ch.2).
2. **Decomposition:** test multiple seasonalities empirically; do not import equity calendar patterns by assumption (Ch.3).
3. **Feature definitions:** name input series, units, transformations, window, cutoff and minimum history; avoid feature mining without multiplicity control (Ch.4).
4. **Outliers/missingness:** classify data error vs real event; missingness mechanism must be recorded; never silently smooth/interpolate (Ch.13).
5. **Baselines:** compare against base rates and simple methods; residual diagnostics are not model selection (Ch.5).
6. **Evaluation:** chronological rolling-origin, horizon-specific outcomes, purge overlapping forward windows, training-only normalization and multiple-testing correction (Ch.5).
7. **Uncertainty:** report effect sizes, confidence intervals, calibration/coverage where probabilistic (Ch.5).
8. **Economics:** no profitability claim without fees, spread, slippage, latency, market impact and executable liquidity.

## 7. Agent task mapping for Packet 002

- **BK-005 Behavioral & Cross-Disciplinary:** WH-F1, WH-F4, WH-F5; distinguish historical institution from crypto proxy; assess proxy validity and competing explanations.
- **BK-004 Technical & Lifecycle:** WH-F2, WH-F3, WH-F6; define one-sided features, regime variables, labels and cutoffs.
- **BK-002 Provenance:** map each required field to source, permissions, venue, interval, retention and lineage; explicitly mark unavailable identity/depth/derivatives fields.
- **BK-003 Universe & OHLCV:** verify only whether permitted OHLCV fields can support descriptive subsets; do not acquire data or assume L2/funding availability.
- **BK-008 Case Autopsy:** specify positive, failed and matched-control windows; prevent event overlap and survivorship.
- **BK-009 Independent Validation:** check leakage, alternative explanations, base rates, multiplicity, reviewer independence. Cannot claim PASS without an actually separate reviewer.
- **BK-010 Research Advisor:** synthesize only after evidence; no trade instructions.

## 8. Evidence grading

- **SOURCE-CONFIRMED:** The reviewed books discuss the stated historical mechanisms; FPP3 reviews cover the specified methods/sections.
- **CROSS-SOURCE CONVERGENCE:** Several sources independently support the same methodological caution (e.g., averages/quotes are partial, context matters). This is conceptual convergence, not empirical proof of a crypto effect.
- **HYPOTHESIS:** WH-F1–WH-F6 and all crypto translations.
- **NOT TESTED / INSUFFICIENT DATA:** Crypto predictive value, effect sizes, causal claims, actor identity, beneficial ownership, organic-vs-intermediated flow and any trade threshold.
- **REJECTED AS UNSUPPORTED:** Fixed cycle timing; interpreting OHLCV alone as proof of independent demand or actor identity; treating historical books as validation of crypto signals.

## 9. Next actions

1. Use this matrix as the intellectual QA layer for Agent Knowledge Packet 002.
2. Keep the full original-source line-by-line audit open; current Withers/Henderson reviews are partial first-pass reviews.
3. Do not update doctrine to ACCEPTED based on conceptual convergence alone.
4. Before any empirical run, close source-rights, cohort manifest and raw OHLCV quality gates.
5. Keep OKX CryptoScalp Pro separate and untouched.
