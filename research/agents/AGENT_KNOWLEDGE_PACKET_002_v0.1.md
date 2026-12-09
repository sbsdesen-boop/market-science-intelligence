# Agent Knowledge Packet 002 — Withers + Henderson, Cross-Source and FPP3 Comparison
**Version:** v0.1  
**Date:** 2026-12-10  
**Status:** Curated knowledge packet; task context only. It is not an autonomous agent execution log and does not claim automatic runtime injection.

## 1. Purpose and ingestion rule

This packet adds Withers (1916) and Henderson (1922) only after comparing their reviewed claims with Kahn, Selden, Straker, Gibson and the selected FPP3 reviews. Agents must not memorize a one-sided conclusion. They must identify convergence, disagreement, proxy limits, alternative explanations and falsification conditions.

**Critical scope qualification:** Withers review 005 is a first-pass critical full-text survey, not line-by-line. Henderson review 006 is a structured first-pass survey sampling representative passages across ten chapters, not paragraph-by-paragraph. FPP3 reviews 008–010 are targeted chapter/section reviews, not full-book review. This packet synthesizes those review records; it is not a substitute for complete scholarly source audits.

## 2. Source references

- Withers: `research/book_archives/FULLTEXT_REVIEW_005_WITHERS_1916.md`
- Henderson: `research/book_archives/FULLTEXT_REVIEW_006_HENDERSON_1922.md`
- Kahn: `research/book_archives/FULLTEXT_REVIEW_001_KAHN_1917.md`
- Selden: `research/book_archives/FULLTEXT_REVIEW_002_SELDEN_1912.md`
- Straker: `research/book_archives/FULLTEXT_REVIEW_003_STRAKER_1904.md`
- Gibson: `research/book_archives/FULLTEXT_REVIEW_004_GIBSON_1907.md`
- FPP3 selected chapters: `research/book_archives/FULLTEXT_REVIEW_008_HYNDMAN_ATHANASOPOULOS_2021_CH2-4_CH13.md`, `FULLTEXT_REVIEW_009_HYNDMAN_ATHANASOPOULOS_2021_CH4_DEEPER.md`, `FULLTEXT_REVIEW_010_HYNDMAN_ATHANASOPOULOS_2021_CH5.md`
- Comparative matrix: `research/synthesis/WITHERS_HENDERSON_FPP3_COMPARATIVE_MATRIX_v0.1.md`
- General conflict register: `research/synthesis/CROSS_SOURCE_COMPARISON_AND_CONFLICT_REGISTER_v0.1.md`
- Shared task contract: `research/agents/BOOK_DERIVED_HYPOTHESIS_TASK_QUEUE_v0.1.md`

## 3. Withers — source-derived propositions

Withers describes 1916 British/international finance, banking, bills, securities issuance, underwriting, trade and war-related financial vulnerability. Important claims in the review:
- Finance is machinery that collects savings and allocates capital; financing/refinancing is not automatically productive capacity.
- A bill's liquidity depends on acceptor credit, discountability, counterparties and settlement networks, not merely a quote.
- Underwriters can retain unsold securities when public demand is weak; intermediary incentives and reputation can mask weak final demand.
- A quoted market may be supported by intermediaries even when independent end-investor demand is weak.
- Capital allocation responds to relative returns, political confidence, legal/institutional context and disclosure.
- Interdependence and specialization can increase efficiency while creating common exposure and concentration fragility.
- Asset prices may fall while liabilities remain; intermediary incentives may diverge from investors' welfare.
- The Honduras loan episodes are a selected historical scandal, not a representative sample or base-rate estimate.

**Do not transfer literally:** London bills, gold-standard-era banking, underwriting houses and sovereign debt are not crypto exchanges, stablecoins, AMMs or perpetual futures.

## 4. Henderson — source-derived propositions

Henderson's 1922 *Supply and Demand*, with Keynes introduction, is reviewed as a structured first-pass survey. Important claims in the review:
- Economic theory is a method disciplined by relevant facts, sequence and perspective.
- Economic mechanisms are interconnected; institutions and joint supply/demand can constrain local outcomes.
- General supply-demand laws are tendencies conditioned by “other things equal”; shifts in curves differ from movements along curves.
- Monetary regime and purchasing-power changes can make nominal price comparisons misleading.
- Trade-cycle conditions and expectations can temporarily alter buying/selling behaviour; “normal” is a mean/tendency, not necessarily a typical instant.
- Marginal purchaser and marginal cost matter; broad averages can conceal price-setting conditions.
- Observed monetary willingness-to-pay is not a direct comparable measure of human utility.
- Risk-taking and control can belong to different parties; capital is tied to time/waiting; institutions mediate economic response.
- Opportunity cost is comparative.

**Do not transfer literally:** commodity, land, labour and capital frameworks are not token valuation equations or validated short-term crypto indicators.

## 5. Earlier sources — comparison anchors

- **Kahn:** exchange/public trust, transparency, short selling and institutional defence. Treat as a historically situated institutional argument with potential conflict of interest, not neutral modern market evidence.
- **Selden:** expectations, surprise vs anticipated news, marginal capital, market psychology, liquidity and analyst bias. Stage narratives are hypotheses, not mechanical laws.
- **Straker:** money-market plumbing, settlement, reserves, credit, confidence, information timing and network fragility. Historical institutional detail is not modern venue equivalence.
- **Gibson:** credit/funding regimes, broad/intermediate swings, group divergence, prior fragility and event headlines as possible excuses rather than sole causes. Fixed periodicity is not supported as a trading rule.

## 6. FPP3 — method authority and boundaries

FPP3 reviews support:
- Plot/inspect series before model selection; decomposition can separate trend-cycle, seasonality and remainder; test multiple seasonalities empirically.
- Features are numerical summaries. ACF, STL strengths, Hurst, spectral entropy, shift and ARCH statistics are descriptive feature families, not signals.
- Outliers may be meaningful events; classify error vs real event. Missingness may be informative; diagnose before imputation/exclusion.
- Compare models with simple benchmarks and base rates.
- Residual diagnostics are not proof of forecast superiority.
- Use genuine chronological out-of-sample and rolling-origin evaluation, horizon-specific outcomes, uncertainty/calibration and multiple-testing controls.

FPP3 provides the higher-weight methodology for time-series evaluation; it does not establish that any Withers/Henderson-derived crypto proxy predicts price movement.

## 7. Convergences

1. **Quotes/averages are partial views:** Withers' intermediary support, Henderson's marginal-vs-average distinction, Selden's marginal capital and Straker's network liquidity all caution against treating price or 24h volume as the full demand process.
2. **Context matters:** Henderson's “other things equal”, Withers' institutional/political context, Gibson's prior fragility and Selden's expectations imply conditional rather than universal relationships.
3. **Aggregate measures hide heterogeneity:** Henderson's margin, Gibson's group divergence, Straker's aggregate reserve caveat and Withers' underwriting inventory all support disaggregation.
4. **Claims need falsifiable measurement:** FPP3 turns the historical mechanisms into a requirement for explicit features, baselines, holdouts and uncertainty.

These are conceptual convergences, not crypto empirical proof.

## 8. Tensions / unresolved questions

- **Equilibrium tendency vs dynamic regimes:** Henderson's tendency language must not be interpreted as stable equilibrium at every moment. His cycle caveats and FPP3 rolling-origin methods demand regime-aware tests.
- **Intermediary liquidity vs independent participation:** Withers' intermediaries and Kahn/Selden's public participation can coexist. How to measure organic vs intermediated flow remains unresolved.
- **Transparency vs false confidence/crowd synchronization:** disclosure may improve information while also creating false safety or synchronized attention. No universal one-way effect established.
- **Cycle narratives vs statistical periodicity:** Selden/Gibson historical stages are not validated cycle rules; FPP3 decomposition does not imply repeatable predictive cycles.
- **Economic constructs vs OHLCV proxies:** marginal buyer, control, confidence, organic demand and risk-bearing are not directly observed in OHLCV. Proxy validity must be tested separately.

## 9. Candidate hypotheses — NOT TESTED

- **WH-F1 Venue concentration/depth fragility:** concentration and executable depth resilience may distinguish fragile impulses from durable ones.
- **WH-F2 Marginal-vs-average activity proxy:** short-window price progress per quote-volume may add information beyond 24h volume; it is not literal market impact.
- **WH-F3 Regime/breadth conditioning:** BTC regime and cohort breadth may condition early-move outcomes.
- **WH-F4 Pre-event fragility × news:** pre-event spread/depth/volatility/funding conditions may change shock response.
- **WH-F5 Intermediary-like activity:** venue concentration, trade-size distribution, aggressor imbalance and depth replenishment may proxy concentration, but cannot identify beneficial owners or motives.
- **WH-F6 Lifecycle transitions:** one-sided activation/continuation/decay/failure/reactivation states may be testable as conditional transitions, not fixed sequence.

All are hypotheses only. No score, threshold, weight or entry/exit instruction is authorized.

## 10. Agent assignments and required outputs

- **BK-005 Behavioral & Cross-Disciplinary:** examine WH-F1/F4/F5; distinguish historical mechanism from crypto proxy; list alternative explanations and proxy-validity tests.
- **BK-004 Technical & Lifecycle:** define WH-F2/F3/F6 using one-sided features, strict feature cutoff and separate target horizons.
- **BK-002 Provenance:** map each field to source, rights, venue, interval, retention and lineage; mark L2, beneficial ownership, funding and OI unavailable unless verified.
- **BK-003 Universe & OHLCV:** assess whether permitted OHLCV can support descriptive tests; do not acquire data or infer unavailable fields.
- **BK-008 Case Autopsy:** require positive, failed and matched-control cases; prevent overlap and survivorship.
- **BK-009 Independent Validation:** audit leakage, alternative explanations, base rates, multiplicity and reviewer independence. No PASS without an actually separate reviewer.
- **BK-010 Research Advisor:** synthesize only evidence-graded outputs; no strategy or trade instructions.

Each task must follow the shared task-record contract and include operational definition, data rights, cutoff, target, controls, falsification, alternative explanations, evidence grade, execution status and independent reviewer.

## 11. Mandatory FPP3 gates

1. Visualize aligned UTC series and inspect data quality first.
2. Classify outliers and missingness; preserve raw observations.
3. Freeze feature input, units, transformations, windows, cutoff and minimum history.
4. Define outcomes separately at 5m, 15m, 1h, 6h and 24h where data supports.
5. Compare base rates and simple baselines.
6. Use chronological rolling-origin evaluation, purge/embargo overlapping outcomes, training-only normalization and multiple-testing correction.
7. Report effect sizes, uncertainty, calibration and regime/asset strata.
8. No profitability claims without realistic fees, spread, slippage, latency, impact and executable liquidity.

## 12. Project boundaries and current status

- Phase 0.3 remains CLOSED; closure does not grant data rights or prove full-market coverage.
- No new raw OHLCV empirical test was run while preparing this packet.
- Data rights, cohort manifest and raw-data quality gates remain prerequisites.
- Historical daily close-to-close >=20% events remain a distinct event class; they are not a minimum early-detection threshold.
- OKX CryptoScalp Pro remains separate and untouched: no code, parameters, logs, thresholds or automatic integration.

**Packet conclusion:** Withers and Henderson strengthen the conceptual case for separating visible price/volume from marginal demand, intermediary support, liquidity quality and system context. FPP3 supplies the evaluation discipline. None of these sources validates a crypto signal; the six WH hypotheses remain NOT TESTED.
