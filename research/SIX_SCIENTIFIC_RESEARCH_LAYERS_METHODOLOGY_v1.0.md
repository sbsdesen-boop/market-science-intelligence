# Momentum Radar — Six Scientific Research Layers
**Methodology extension:** 2026-11-20 source note; operationalized for MSI on 2026-12-08  
**Status:** Research methodology only. Not a trading strategy, bot change, or authorization to execute trades.

## Purpose
Extend multi-timeframe momentum research with six complementary scientific layers: probability theory, statistics, combinatorics, financial/risk mathematics, game theory/participant behavior, and data science/AI with news and social intelligence. These layers enrich the evidence pipeline; they do not replace raw-data provenance or independent validation.

## 1. Probability theory
- Estimate continuation, reversal and breakout-success probabilities conditional on historically comparable, timestamped conditions and explicit horizons.
- Record the conditioning features, event definition, sample size, base rate, uncertainty interval and market-regime scope.
- Compare forecasts with realized outcomes and assess calibration (including reliability by probability bucket).
- Avoid presenting an unconditional historical frequency as a forward-looking probability.

## 2. Statistics
- Report mean, median, standard deviation, distributions, confidence intervals, sample size and comparative tests.
- Measure candidate success, false positives, missed events and differences across assets, liquidity strata and market regimes.
- Use out-of-sample and walk-forward evaluation; disclose small samples, dependence, missingness and selection effects.
- Preserve inconclusive and negative findings.

## 3. Combinatorics and feature search
- Systematically test individual and combined contributions of RVOL, volume acceleration, EMA, RSI, MACD, volatility, price structure and BTC-relative strength.
- Predefine candidate feature families and evaluation plans; log every tested combination and its result.
- Control overfitting and multiple-testing risk (for example, through a held-out final set, correction or false-discovery controls, and stability checks).
- Do not select a threshold or combination solely because it performed best in the same sample used to discover it.

## 4. Financial and risk mathematics
- Evaluate expected value, win/loss magnitudes, fees, spread, slippage, stop distance, drawdown, losing streaks and risk of ruin.
- Report cost-adjusted net expectancy and risk-adjusted performance, not win rate alone.
- Make simulation assumptions explicit: signal time, executable entry/exit proxy, fees, spread, slippage, position sizing, latency and unavailable liquidity.
- Distinguish a research simulation from a deployable trading rule. No automatic strategy or bot integration follows from a positive backtest.

## 5. Game theory and participant behavior
- Research interactions among early buyers, breakout followers, late entrants, profit takers, stop users, leveraged/liquidation participants and liquidity providers.
- Treat breakout continuation/failure, liquidity zones, crowding and squeeze explanations as falsifiable hypotheses.
- Use order book, spread, depth/liquidity, open interest and funding only when access, timestamp alignment and data quality are documented.
- Never present inferred participant intent as observed fact.

## 6. Data science, AI, news and social intelligence
- Potential AI tasks: market-regime classification, momentum-pattern grouping, news novelty/importance, social acceleration/sentiment/diffusion and similar-case outcome classification.
- News event schema, where available: publication time UTC, first-detection time UTC, retrieval time UTC, source, asset, category, sentiment, reliability/claim status, new-versus-repeat status and subsequent price/volume response.
- Social schema, where authorized and available: platform, collection method, conversation volume, engagement acceleration, diffusion, sentiment and suspected bot/spam/coordinated activity; document coverage and sampling bias.
- Preserve event ordering (news → social → volume → price; volume → price → social; social → price → news; price → later social attention). Temporal order alone does not establish causality.
- AI outputs require calibration, out-of-sample evaluation, leakage checks, drift monitoring and overfitting controls. Do not deploy a model before sufficient clean, labeled data exist.

## Integrated research flow
1. Collect raw OHLCV across available 5m–7d intervals, BTC context, and order-book/liquidity/news/social data only where authorized and available.
2. Extract versioned features: RVOL, volume acceleration, EMA, RSI, MACD, volatility, price structure, sentiment and news-event measures.
3. Apply probability/statistics, controlled feature-combination analysis, risk/EV calculations and participant-behavior scenarios.
4. Evaluate candidate quality, uncertainty, costs and risk.
5. Measure outcomes including MFE/MAE, cost-adjusted capturable movement, false positives, missed events, drawdown and probability calibration.

## News/social event timeline fields
For each event, preserve UTC publication time, UTC first-detection time, UTC retrieval time, source and canonical reference, asset, event category, positive/negative/neutral classification, reliability/claim status, new/repeat status, pre-event price context and post-event 5m/15m/1h/4h price-volume response where available. Social records additionally preserve conversation volume, engagement acceleration, diffusion and suspected manipulation/spam indicators. Missing fields remain explicitly missing.

## Methodology boundaries
- Label every result as verified finding, research hypothesis, or unresolved/data missing.
- No causal attribution from timing alone.
- No universal signal threshold, trading strategy, or automatic bot integration is created by this document.
- OKX CryptoScalp Pro code, parameters, thresholds and logs remain outside this research scope.
- Preserve the distinction between historical UTC daily close-to-close >=20% event classification and smaller early-movement/lifecycle observations.

## Implementation order
1. Strengthen OHLCV and case-database provenance, coverage and quality.
2. Establish simple probability/statistical baselines and outcome measurements.
3. Add controlled feature-combination search and overfitting/multiple-testing controls.
4. Add risk and transaction-cost simulation.
5. Add order-book and participant-behavior research according to actual data coverage.
6. Add timestamped news/social evidence and align event response windows.
7. Evaluate AI models only after sufficient clean, labeled data and a leakage-safe evaluation design.

## Role ownership and handoffs
- **Research Orchestrator:** dependency graph, acceptance criteria, scope and approval gates; ensure the six layers are not collapsed into one opaque score.
- **Knowledge & Data Provenance:** source rights, canonical IDs, retrieval/publication/first-detection UTC times, hashes, coverage and data lineage.
- **Market Universe & OHLCV:** instrument universe, raw candles, interval coverage, quality checks, BTC context, and eligible order-book/funding/OI data.
- **Technical & Lifecycle Science:** versioned features, lifecycle states, conditional probability and statistical baselines; no unsupported thresholds.
- **News & Catalyst Intelligence:** event chronology, novelty, source reliability and post-event response; no causal claim from coincidence.
- **Social & Attention Intelligence:** authorized aggregate attention, engagement, diffusion, sentiment and manipulation caveats.
- **Behavioral & Cross-Disciplinary Science:** falsifiable participant-interaction hypotheses and alternative explanations.
- **Case Autopsy & Archive Curator:** complete positive/negative case records, pre/post windows, MFE/MAE, false positives and missed events.
- **Independent Validation:** reproduce calculations; challenge leakage, survivorship, multiple testing, regime dependence and cost assumptions; remain independent of hypothesis authors.
- **Research Advisor:** synthesize traceable evidence, uncertainty and limitations; do not issue trade execution instructions.

## Acceptance checklist
A research claim using these layers is not accepted unless it identifies:
- data universe, instrument, venue, market type, quote and timeframe;
- UTC event and retrieval boundaries plus source lineage;
- feature definitions/version and missing-data treatment;
- sample size, base rate and uncertainty;
- discovery versus held-out evaluation split and multiple-testing treatment;
- fees/spread/slippage assumptions when discussing capturable returns;
- positive, negative, false-positive and missed-event evidence;
- whether the conclusion is verified, hypothesis or unresolved.
