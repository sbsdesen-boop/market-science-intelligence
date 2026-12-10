# Empirical-Readiness Crosswalk v0.1 — Pyle, Babson and Bastiat

Status: PRELIMINARY DESIGN NOTE — NOT MARKET VALIDATION
Project: Momentum Radar
Scope: Cross-source hypothesis mapping and current Kraken pilot readiness
Boundary: OKX CryptoScalp Pro is separate and untouched.

## 1. Executive result

The three source reviews can be connected through a small set of shared measurement domains, but they do not establish a market signal.

- Pyle (1917) contributes historical concepts for repeated response, attention proxies, prior exposure/path dependence, conditional association and heterogeneity.
- Babson (1920) contributes composite indicators, component contribution, trend baselines, turning-point descriptions and aggregate/component divergence.
- Bastiat (1870) contributes effort-versus-result, nominal-versus-real, gross-versus-net, incentive incidence and dependency/concentration questions.

The strongest common empirical bridge is not a claim about psychology or market cycles. It is a design for measuring activity, price response, component contributions, execution friction and heterogeneity with point-in-time provenance.

## 2. Hypothesis overlap map — preliminary

All source hypotheses remain OPEN / NOT TESTED. The map below is conceptual deduplication, not a completed exact-ID deduplication against Q-001–Q-027; the full text of that legacy register was not available in the repository paths inspected during this pass.

| Measurement domain | Pyle | Babson | Bastiat | Proposed shared measurement family |
|---|---|---|---|---|
| Activity / intensity | Attention proxies: trade, quote, volume and information intensity | Multiple component series contributing to a composite state | Effort/input versus achieved result | Activity rates, volume concentration, component contributions, response per unit activity |
| Temporal sequence | Cue → response → repetition; prior exposure | Trend, turning points, lead/lag and area/time descriptions | Causal order and post hoc reasoning critique | Timestamped event sequence, lag distributions, pre/post windows, point-in-time availability |
| Aggregate vs components | Heterogeneous distributions hidden by averages | Composite index may hide divergent components | Gross totals can conceal net outcomes | Decomposition, contribution analysis, distribution/tail inspection, gross/net accounting |
| Friction / execution | Repeated response may be mechanical rather than cognitive | Indicator construction and scale/weight issues | Costs, incentives, incidence and effort/result | Spread, depth, slippage, fees, impact, executable capacity; net rather than gross outcomes |
| Dependence / path | Prior exposure and path dependence | Trend baseline and cyclical context | Dependency concentration and alternatives | Prior-level/event exposure, venue/asset concentration, regime and BTC controls |
| Falsification | Non-cognitive baseline may explain pattern | Composite may be unstable or double-count correlated inputs | Nominal success may disappear after costs or incidence | Compare against simple baselines; test robustness across venues, regimes and net execution costs |

### Likely overlaps to test for exact duplication

1. PYL-H2 ↔ BAB hypotheses on component/activity intensity: shared observability, but Pyle's attention interpretation must remain a proxy-only hypothesis.
2. PYL-H3 ↔ BAB hypotheses on prior exposure, trend and path dependence: related temporal structure, not necessarily the same claim.
3. PYL-H4 ↔ BAS hypotheses on causal ordering and post hoc reasoning: both require timestamp discipline and controls; neither supplies causal identification by itself.
4. PYL-H5 ↔ BAB composite/component divergence: both motivate decomposition and heterogeneity, but one concerns response distributions and the other indicator components.
5. BAS effort/result and nominal/real distinctions ↔ all candidate performance measures: gross price movement must be separated from executable net return after spread, fees, slippage and impact.

No hypotheses are merged or retired here. Stable IDs and wording must be preserved until the complete Q-001–Q-027 register and all three source hypothesis lists are compared line by line.

## 3. Shared measurement dictionary — candidate definitions

| Candidate variable | Operational definition to pre-register | Minimum data | Important limitation |
|---|---|---|---|
| Price return | UTC close-to-close and intraday log/simple returns, with venue and quote currency fixed | Raw OHLCV | Daily event criterion (>=20%) is a separate event-study filter, not the only movement-detection threshold |
| Activity intensity | Trades per unit time; quote updates per unit time; volume per unit time; concentration relative to a point-in-time baseline | Trades, quotes; OHLCV for coarse volume proxy | Activity is not direct attention, emotion or intent |
| Relative volume | Current interval volume divided by a defined historical baseline for same asset/venue/time-of-day or interval | OHLCV, consistent interval history | Must define baseline, zero/missing handling and survivorship universe |
| Component contribution | Each component's normalized contribution to a pre-defined composite; publish component series and weights | Component-level time series | No composite score until normalization, weights, missingness and revisions are specified |
| Response sequence | Event/cue timestamp followed by a pre-defined price/activity response within a fixed horizon | Trades/quotes/OHLCV with synchronized timestamps | Avoid post-event selection and look-ahead |
| Response latency | Elapsed time between an independently timestamped event and first pre-defined response | Event timestamps + trades/quotes | Timestamp quality and event availability time are critical |
| Path dependence | Conditional response after prior exposure to a price/event level, compared with matched controls | Point-in-time price/event history | Does not prove individual memory |
| Heterogeneity | Distribution, quantiles, tail mass and mixture diagnostics across assets/events/venues; trader-level claims require trader-level data | Asset/event panels; participant-level data only if lawful and available | Exchange aggregates cannot identify individual participants |
| Gross/net outcome | Gross price movement versus executable result after fees, spread, slippage and market impact | OHLCV plus quotes/L2/trades and fee schedule | OHLCV alone cannot establish executable return |
| Dependency concentration | Share of activity/liquidity/volume attributable to top venues/assets/market participants where observable | Venue-level data; participant-level only if lawful | Do not infer hidden counterparty identities from aggregate data |

Definitions above are candidate research specifications, not approved thresholds or validated features.

## 4. Current Kraken pilot: capability mapping

Known from the existing pilot record:
- A Kraken OHLCVT archive was assembled from five parts and the manifest matched.
- A prior daily-series inspection reported 4,731 rows, first timestamp 2013-10-06 UTC and last timestamp 2026-09-30 UTC.
- That inspection reported zero duplicate timestamps and 11 non-24-hour interval anomalies requiring investigation.
- The pilot includes cross-venue BTC daily-return comparison against Binance; small return differences were observed and must remain venue-specific.
- Kraken is the active source for the pilot, with user-supplied support correspondence recorded as the research storage/analysis permission basis. This is not a blanket license for every Kraken endpoint, redistribution, commercial use or other provider data.

This pass did not reload the raw archive or independently recompute those figures. Treat them as previously recorded pilot findings pending the next raw-file audit.

| Research need | OHLCVT / daily OHLCV suitability | Additional source required | Current status |
|---|---|---|---|
| Daily close-to-close events | Suitable if raw candles, UTC boundaries, quote currency and venue are verified | Cross-source raw candles for validation | PARTIALLY AVAILABLE; anomalies remain |
| Intraday 24h/6h/1h/15m/5m windows | Only if those granularities exist in the local archive | Lower-timeframe OHLCV if absent | INVENTORY REQUIRED; do not assume archive coverage |
| RVOL / volume concentration | Coarse volume proxy possible with consistent candles | Trades for event-level intensity | PARTIAL |
| Trade arrival / trade count / aggressor flow | Not supported by candles alone | Raw trades with timestamps and side/aggressor definition | MISSING / NOT VERIFIED |
| Quote arrival / spread | Not supported by candles alone | L1 quotes or ticker/book snapshots | MISSING / NOT VERIFIED |
| Depth / imbalance / executable capacity | Not supported by candles alone | L2 order-book snapshots or updates, sequence IDs and checksums | MISSING / NOT VERIFIED |
| Slippage / market impact | Candles insufficient for robust executable estimates | Trades, quotes, L2, fee schedule and order-size assumptions | MISSING / NOT VERIFIED |
| News/social catalyst timing | Not supported by OHLCVT | Timestamped news/social sources with original publication and first-seen times | MISSING / NOT VERIFIED |
| Participant-level behavior | Not supported by aggregate OHLCVT | Lawful, privacy-compliant participant-level data; likely unavailable | OUT OF SCOPE unless lawful basis established |

## 5. Data-rights and acquisition gate

No new data acquisition is authorized by this note.

Before any new endpoint, feed, vendor or archive is used, record:
1. provider and exact product/endpoint;
2. account/plan and applicable terms/version/date;
3. permitted research storage, retention, transformation and derived-data use;
4. redistribution/publication restrictions;
5. rate limits, attribution and deletion requirements;
6. whether historical backfill and commercial use are permitted;
7. evidence of permission and the exact scope it covers.

The Kraken support response recorded for the existing pilot must not be generalized beyond its documented scope. Binance comparison data, order-book feeds, trade archives and news/social datasets require their own rights and access review. Until then, use only already-authorized local data.

## 6. Manual agent pass

### Agent A — provenance and rights
- Confirmed project context: Kraken is the active pilot source; archive assembly/manifest match and the historical inspection summary are recorded in prior project notes.
- Limitation: this pass did not reopen the raw archive or the original support correspondence. Exact terms and scope must be re-read before any new Kraken endpoint or other data product is acquired.
- Result: PASS WITH SCOPE LIMIT; no new data rights inferred.

### Agent B — operationalization
- Mapped Pyle/Babson/Bastiat concepts to activity, sequence, decomposition, friction, path dependence and heterogeneity.
- Separated OHLCV-supported variables from trades/quotes/L2/news requirements.
- Result: CONCEPTUAL CONTRIBUTION; empirical market application NOT TESTED.

### Agent C — red team
- Psychological labels risk ecological inference and anthropomorphism.
- Composite indices risk correlated-input double counting, arbitrary normalization/weights, revisions and mixed lead/lag.
- Gross price movement can be misleading without spread, fees, slippage and impact.
- News publication time may differ from first availability to the market; revised or retrospective timestamps create leakage.
- Multiple testing, survivorship, regime shifts, venue differences and selection bias remain major threats.
- Result: MANUAL ADVERSARIAL PASS WITH LIMITATIONS.

## 7. Verification status and next tasks

### Verified from repository in this pass
- Review 036 and Packet 020 exist and were fetched in full.
- The project-wide manual-agent/market-readiness protocol exists and was fetched.
- Root README states agents are not yet a production multi-agent system; no persistent workers or continuous monitoring should be claimed.

### Not verified in this pass
- Exact overlap against legacy Q-001–Q-027: the complete register content was not located in the paths inspected.
- Full Kraken archive contents and interval availability beyond the previously recorded daily inspection.
- Original Kraken support correspondence and precise scope of permission.
- Trades, quote, L2, news and social feed availability/rights.

### Task handoff
- MR-XW-001: locate and fetch the canonical Q-001–Q-027 register and all BAB/BAS/PYL hypothesis records; perform exact ID-level deduplication without silently merging claims.
- MR-XW-002: inventory local Kraken archive files by venue, asset, quote, timeframe, start/end UTC, row count, gaps, duplicates and anomalies.
- MR-XW-003: re-open the Kraken permission evidence and map exact permitted endpoints/uses; do not extend permission by inference.
- MR-XW-004: define trade/quote/L2/news timestamp schemas and minimum synchronization/provenance fields; acquisition remains blocked pending rights review.
- MR-XW-005: pre-register candidate metric definitions, baselines, matched controls, nulls, out-of-sample splits, costs and falsifiers before loading event outcomes.
- MR-XW-006: build positive, failed, near-miss and matched-control case requirements; keep >=20% UTC daily close events separate from lower-threshold exploratory movement detection.
- MR-XW-007: preserve OKX CryptoScalp Pro separation; no code, parameter, threshold, log or integration changes.

## 8. Conclusion

The three source reviews now share an empirical design vocabulary, not a confirmed market signal. The most actionable next step is to inspect and reconcile existing authorized Kraken files and the canonical hypothesis register before seeking any new data. No new data was acquired, no market signal was validated, no strategy was proposed, and OKX was not touched.
