# Measurement Specification and False-Signal Control Protocol
## Six-source operational research framework — 2026-12-15

**Status:** Methodology specification only; not empirical evidence, a trading system, or a validated signal.
**Source lineage:** James (review 061), Gao (059), Vidmer (060), Yura (058), Venn (062), Mill (063), and synthesis 058–063.
**Data boundary:** Written without accessing live or historical crypto-market data, OHLCV, order books, social feeds, exchange APIs, or bot logs. No backtest or market replay.
**Operational boundary:** No OKX CryptoScalp Pro code, parameters, logs, runtime, or integration is in scope.

---

## 1. Purpose and governing principle

Translate cross-disciplinary concepts into measurable research objects while preventing conceptual resemblance from being mistaken for evidence. Every proposed feature must have: (1) a construct definition; (2) an observable operational definition; (3) unit, clock, population, denominator, and availability timestamp; (4) missingness and measurement-error policy; (5) null/baseline comparison; (6) falsifiable failure condition; and (7) evidence status.

**Measurable is not predictive. Predictive is not causal. Statistical significance is not utility. In-sample success is not stability.** No feature receives a threshold, weight, or production role merely because it appears plausible in a paper or retrospective chart.

## 2. Claim ladder and evidence labels

- **L0 — Raw observation:** source emitted a record or value.
- **L1 — Validated measurement:** record passed schema, timestamp, identity, unit, deduplication, and quality checks.
- **L2 — Descriptive regularity:** pattern observed with stated denominator and uncertainty.
- **L3 — Predictive association:** feature improves a preregistered future-target forecast against baselines on leakage-safe unseen data.
- **L4 — Causal evidence:** defensible identification design supports a causal interpretation. Correlation, temporal order, Granger-style precedence, or model attribution alone is insufficient.
- **L5 — Operational utility:** prospective, cost- and latency-aware evaluation shows repeatable value under explicit constraints.

A claim may not skip levels. L3 is not causality; L2 is not a signal. A paper's use of “causality” must be interpreted by its mathematical definition, not its label.

Tag each result **Confirmed**, **Hypothesis**, or **Unverified / unavailable**. “Confirmed” applies only at the level actually supported.

## 3. Six-source translation into observable constructs

### 3.1 James — attention is not exposure

Construct chain: information availability → exposure → selective attention → interpretation → observable response → resource commitment.

Candidate measurements, only if permitted source data eventually exist:
- **Exposure count:** eligible delivered/visible items in a declared window. Measures opportunity, not attention.
- **Unique exposed entities:** distinct eligible recipients with a verified exposure record.
- **Active response count:** distinct actors performing a predeclared observable response (click, reply, repost); document bot filtering and identity resolution.
- **Response rate:** active response count / unique exposed entities, only when numerator and denominator refer to the same cohort and window and denominator is nonzero.
- **Attention persistence proxy:** fraction of cohort members with repeated observable engagement across predeclared separated intervals. This remains behavior, not a mental-state measure.
- **Commitment proxy:** separately observed consequential action; never infer it from a view, like, repost, or message.

Caveats: impressions may be estimated; delivered does not mean seen; a click does not prove comprehension; engagement may be automated/incentivized; identity may be unstable. Never claim to measure private attention, belief, conviction, or intent from counters alone.

**Null/baseline:** compare the attention proxy with exposure volume, unique reach, platform activity, and time-of-week baselines. Reject incremental value if it adds no stable out-of-sample information or fails construct validity.

### 3.2 Gao — directed propagation is not message meaning

Represent communication as a timestamped directed multigraph. Preserve edge semantics and provenance.

For a declared cohort/window:
- **Active nodes:** distinct eligible active entities.
- **Directed edge count/rate:** eligible directed interactions after declared deduplication, divided by window duration; optionally normalize per active node.
- **In/out strength:** eligible outgoing/incoming edge weight per node.
- **Reciprocity:** state exact formula and whether edge-, weight-, or dyad-based.
- **Cascade depth:** longest observed time-respecting directed path from a defined seed.
- **Cascade breadth:** distinct nodes reached from a defined seed.
- **Propagation lag:** time from seed availability to recipient's first eligible interaction, with censoring policy.
- **Concentration:** declared share of actions attributable to top actors; report denominator and sensitivity to bot/duplicate filtering.

Gao's G0/G1/G2 and C10/C11/C12 are paper-specific cohort/flow definitions, not universal labels. Metadata does not reveal content, intent, persuasion, or truth.

**Null/baseline:** compare against volume-preserving and degree-preserving baselines, valid time-shuffles, and cohort-size/activity controls. Graph structure is descriptive until it predicts a separate preregistered target on unseen data.

### 3.3 Vidmer — future-edge prediction is not price prediction

Before computing link scores, define node types, identity, directedness, weight semantics, edge meaning, eligibility, point-in-time snapshot, reporting delay, and treatment of removed/dormant/relabelled nodes.

- **New edge:** absent at snapshot t and first observed in future horizon, under fixed edge definition.
- **Candidate universe:** all eligible absent pairs at t; report its size and construction.
- **Link score:** computed only from information available at t.
- **Precision@k:** fraction of top-k candidates becoming eligible new edges within horizon.
- **Recall@k:** fraction of all eligible new edges captured in top-k, with denominator and horizon explicit.
- **Coverage@k:** fraction of eligible entities/candidates for which a score exists.

Baselines: popularity/degree, persistence, recency, simple common-neighbor/equivalent heuristic, and random ranking over the same candidate universe. Control reporting delay, survivorship, universe expansion, and future leakage.

**Strict target separation:** edge formation, price return, volatility, and event classification are different labels and experiments. Better edge ranking does not imply better price forecasting.

### 3.4 Yura — order history is richer than aggregate imbalance

Yura's EBS USD/JPY setting and sample-specific layer boundary are not universal constants. Any adaptation requires fresh instrument/venue-specific definitions and lawful access.

Candidate event-level measurements:
- **Mid-price:** (best bid + best ask) / 2, only with valid synchronized quotes.
- **Spread:** best ask − best bid; keep absolute and tick-normalized units distinct.
- **Depth imbalance at k:** (bid depth − ask depth) / (bid depth + ask depth), with declared bands/levels, units, and zero-denominator handling.
- **Signed order flow:** signed executed volume or signed order-event flow. State whether it includes executions only or adds/cancels; these are not interchangeable.
- **Cancellation ratio:** canceled eligible resting quantity divided by a clearly defined eligible quantity denominator. Do not mix cancellation with execution or expiry.
- **Order lifetime:** time from activation to terminal event; keep execution, cancel, expiry, and replace separate or model as competing risks.
- **Survival:** probability an order remains active beyond t, with censoring and right-truncation handled.
- **Replenishment:** newly posted eligible depth following depletion, with price band, event window, and identity matching specified.
- **Depth transition:** change between predeclared depth bands; do not choose boundaries after inspecting outcomes.
- **Flow/price association:** named lagged statistic with sampling clock, uncertainty, and multiple-lag correction. Association is not impact or causation.

Data requirements: stable order IDs, event sequence numbers, add/modify/cancel/execute/replace semantics, exchange and receive timestamps, sequence-gap detection, venue/instrument identity, tick/lot sizes, and synchronized quote/trade rules. If order IDs or event semantics are absent, mark lifetime/flow constructs unavailable rather than fabricate them from candles.

**Null/baseline:** aggregate imbalance, spread, depth, volatility, and simple signed-volume baselines. Incremental value must survive out-of-sample tests and venue/regime splits. Never import Yura's inner/outer cutoff or fitted constants as universal thresholds.

### 3.5 Venn — probability depends on the reference class

Every probability statement must specify target event/label, unit of analysis, eligible population/exclusions, sampling frame/window, dependence structure, numerator/denominator, missing-data treatment, interval method, and sensitivity to alternative reference classes.

Report raw event count, eligible denominator, and rate; never show a percentage alone. For rare events, show uncertainty and base rate. Repeated observations from one event/entity are not independent trials by default.

Use binomial intervals only when assumptions are defensible. For clustered/dependent observations use cluster-aware inference or event-level resampling. State when effective sample size is unknown. More precise arithmetic cannot repair an unrepresentative sample.

### 3.6 Mill — audit every inferential jump

Maintain an inference ledger:
1. What was directly observed?
2. How was it measured and classified?
3. What descriptive regularity was found?
4. What alternative explanations could produce it?
5. What is analogy versus direct evidence?
6. What target is predicted, over what horizon?
7. What would falsify the claim?
8. What causal identification, if any, supports a causal statement?

Counter-explanations must include common causes, reverse direction, selection, survivorship, reporting delay, population composition changes, platform/exchange mechanics, broad market conditions, and measurement artifacts. An explanation that fits observed cases but cannot be contradicted is not a useful scientific hypothesis.

## 4. Common data contract and time discipline

Every raw/derived record should carry, where applicable:
- source ID/version/record ID; entity ID/type;
- event_time_utc (when event occurred);
- published_time_utc (when source published);
- received_time_utc (when collector received);
- available_time_utc (earliest time process could know it);
- window_start_utc and window_end_utc using half-open interval [start,end);
- value, unit, numerator, denominator;
- quality status, missing reason, deduplication key;
- method/feature/parameter version;
- lineage to raw records and transformations.

Never replace missing with zero unless zero was observed. Distinguish unavailable, not applicable, censored, late, and true zero. Preserve source-native timezone and quote-currency metadata before normalization. Record clock skew, sequence gaps, and late arrivals. Derived features must be reproducible from immutable raw inputs and versioned transformations.

## 5. Target and label protocol

Write the target before feature selection:
- target type: return, volatility, event, information propagation, or edge formation;
- eligible universe and exclusions;
- horizon and observation clock;
- event/threshold definition and rationale;
- episode overlap/deduplication policy;
- censoring and missing-outcome policy;
- minimum lead time required for an “early” claim.

Do not make one universal label serve every research question. If multiple magnitudes/horizons matter, preregister separate target tiers and report all; do not choose the flattering threshold after seeing results. A signal timestamp must precede the target's first observable onset, not merely precede a final close or follow an event already underway.

## 6. False-signal taxonomy and mandatory checks

| Failure mode | How it creates a false signal | Mandatory control |
|---|---|---|
| Look-ahead leakage | future/late data enters features | availability-time joins; point-in-time replay audit |
| Label leakage | feature encodes target construction | independent feature/label review |
| Multiple testing | one of many features/lags/windows wins by chance | preregistration; full search ledger; multiplicity correction |
| Selection/survivorship | only winners/survivors included | preserve eligible universe and failures |
| Base-rate neglect | high accuracy on rare events | precision, recall, calibration, false alarms per exposure |
| Dependent samples | one event counted many times | event clustering, deduplication, cluster-aware uncertainty |
| Regime confounding | broad regime drives feature and outcome | regime controls and stratified stability |
| Common cause/reverse causality | feature reacts to event, not precedes it | strict lead-time analysis; alternative causal diagrams |
| Timestamp/reporting delay | sources disagree on when known | event/published/received/available clocks; delay sensitivity |
| Identity/bot artifacts | duplicates/automation distort activity | entity-resolution audit; bot sensitivity |
| Venue/source mismatch | incompatible instruments/quotes/volume pooled | source partitions; no silent pooling |
| Data gaps/sequence loss | missing records mimic low activity or jumps | gap flags; exclusion/sensitivity analysis |
| Threshold mining | threshold selected after outcome inspection | preregister; training-only nested selection |
| Event overlap | adjacent labels contaminate splits | episode grouping; purge/embargo as justified |
| Model drift | relation changes over time | rolling stability and drift monitoring |
| Narrative hindsight | post-event news declared the cause | timestamped source archive; alternatives; no unsupported causal claim |

False-positive review must include feature firings without target, target events without feature, and periods where quality gaps made a valid decision impossible.

## 7. Validation sequence — no shortcuts

1. **Specification freeze:** freeze construct, formula, universe, target, horizon, lead time, missingness, and primary metric before outcomes are inspected.
2. **Data-quality gate:** schema, identity, clocks, duplicates, gaps, source coverage, and lineage pass.
3. **Descriptive stage:** distributions, missingness, seasonality, dependence, and reference-class sensitivity.
4. **Baseline stage:** target base rate and domain-appropriate naive baselines.
5. **Training-only selection:** feature engineering/parameter selection only within training folds.
6. **Chronological validation:** rolling/walk-forward splits; group related episodes/entities where leakage is possible; purge overlapping labels and apply embargo when justified.
7. **Untouched final holdout:** use once after design is frozen; do not repeatedly tune against it.
8. **Robustness:** source/venue, entity, period, regime, liquidity/activity, and missingness strata where sample permits.
9. **Calibration/operational metrics:** for rare events report precision-recall, precision@k, recall, calibration (Brier/log loss where appropriate), false alarms per asset-day or other exposure unit, coverage, and lead-time distribution. ROC-AUC alone is insufficient.
10. **Prospective shadow observation:** only after separate authorization and rights approval; no trading.
11. **Operational utility:** any execution/cost-aware claim requires separately approved study of fees, spread, slippage, latency, capacity, and risk. Outside this specification.

No universal pass threshold is set here. Minimum sample size, confidence level, precision floor, false-alarm tolerance, and stability requirements must be specified before an authorized experiment based on use case/base rate—not selected to make results pass.

## 8. Composite scores are prohibited until justified

Do not combine attention, network, order-flow, and probability features into one “momentum score” now. Their units, measurement error, clocks, and target meanings differ.

A composite may be considered only after each component has construct validity, independent incremental out-of-sample value beyond relevant baselines, documented redundancy/missingness, training-only frozen weights, untouched-holdout calibration/stability, ablation, and full failure/abstention reporting. Until then, maintain separate feature families.

## 9. Agent role assignments and handoff contract

- **Behavioral/Attention:** James construct chain; distinguish exposure from observable proxies; report bot/identity caveats.
- **Social/Information Flow:** Gao graph semantics; preserve direction, cohorts, edge meaning, timestamp availability; never infer content from metadata.
- **Network Science:** Vidmer-style edge prediction only; freeze candidate universe and compare degree/popularity/persistence baselines; no price-prediction claims.
- **Market Microstructure:** Yura-inspired order-event specification; preserve order IDs and terminal event types; no candle-derived substitute for unavailable order histories.
- **Probability/Statistical Validation:** Venn reference classes, denominators, uncertainty, dependence, base rates.
- **Causal/Methodological Audit:** Mill claim ladder, alternatives, counterevidence, analogy controls.
- **Research Orchestrator:** preregistration, feature registry, split integrity, evidence labels, versioned decisions, cross-agent contradiction log.
- **Independent Reviewer:** challenge definitions/leakage, not merely repeat the same model's conclusion. Same-session review is not independent replication.

Every feature handoff must include: feature ID, construct, formula, unit, population, event/availability clocks, source/rights, missingness, quality checks, baseline, target/horizon, preregistration ID, validation split, result, uncertainty, failure cases, evidence level, reviewer, and version. Missing fields are blockers or explicitly unavailable, never invented.

## 10. Current authorization boundary and permissible next work

The project restriction against historical market-data use remains in force. Therefore:
- Do not query Binance, Massive, Kraken, Ads Manager, Gmail, or another connector for market observations or historical market content under this protocol.
- Do not collect live/historical OHLCV, order books, trades, news/social events, derivatives, wallet/network market activity.
- Do not run replay, backtest, paper trading, or bot tests.
- Do not modify or connect to OKX CryptoScalp Pro.

Connector availability is not authorization. The connectors named in the user's message do not change these boundaries. This is a methodology artifact only.

Permissible work without market data: (1) review existing repository schemas against this specification; (2) add schema validators using synthetic fixtures only and clearly mark them synthetic; (3) create preregistration and feature-registry templates; (4) conduct a literature/methodology review without querying market data. Any reversal of the data restriction must be explicit and scoped before acquisition/testing.

## 11. Source-grounded limits

- **James:** historical psychology, not direct evidence for modern platform attention metrics.
- **Gao:** emergency communication metadata in one country/carrier, not crypto social behavior or market causality.
- **Vidmer:** yearly country–product export-link prediction, not asset-return forecasting.
- **Yura:** EBS USD/JPY order-book study; sample-specific findings, not universal crypto thresholds or a proven profitable method.
- **Venn:** probability/reference-class discipline, not a ready-made estimator for dependent market events.
- **Mill:** logical/methodological framework; analogy and induction do not substitute for empirical validation.

This protocol operationalizes questions inspired by the sources; it does not claim the authors proposed these exact formulas or endorsed crypto-market applications.
