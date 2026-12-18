# Book Methods → Momentum Lifecycle Bridge v0.1

**Date:** 2026-12-16  
**Scope:** Cross-source synthesis of existing targeted reviews: Hyndman & Athanasopoulos (FPP3) Chapters 5 and 9; ARCH/GARCH literature review; William Henry Pyle (1917), targeted review 036.  
**Status:** Literature-derived research design synthesis. No market-data validation, doctrine acceptance, threshold, score or trading rule.

## 1. Purpose

This note connects methods and concepts already reviewed to the Momentum Radar lifecycle ontology. It is not a new book review and does not claim that historical or textbook findings transfer directly to crypto markets.

## 2. Source-grounded distinctions

| Research object | Source/method contribution | What it can support | What it cannot establish alone |
|---|---|---|---|
| Linear serial dependence | FPP3 Ch. 9 ARIMA | A univariate benchmark for a clearly defined, appropriately transformed target | Nonlinear market mechanism, cross-asset causality, event probability by default |
| Trend/seasonal structure | FPP3 Ch. 8 ETS (as summarized in Review 014) | A complementary candidate family to ARIMA | Universal superiority or direct momentum signal |
| Forecast evaluation | FPP3 Ch. 5 | Naive/drift baselines, residual diagnostics, prediction intervals, rolling-origin evaluation | Predictive edge from in-sample fit or residual whiteness |
| Conditional volatility | Engle ARCH; Bollerslev GARCH; asymmetric extensions | Conditional variance dynamics and possible asymmetry in volatility response | Return direction, positive event probability, participant intent or causality |
| High-frequency volatility | Realized-volatility/HAR family | Multi-horizon volatility description/forecast when appropriate intraday data exist | Reconstruction from daily OHLCV or transfer of another study's ranking |
| Habit/attention/memory analogies | Pyle (1917), historically situated educational psychology | Candidate observable questions: repeated response sequences, activity proxies, prior-event path dependence, heterogeneity | Direct measurement of trader cognition, emotion, memory or intent |

## 3. Lifecycle mapping — research questions, not accepted features

- **PRECONDITION:** describe baseline trend, volatility state, liquidity and prior event exposure. Keep price dependence, volatility and activity as separate measurement families.
- **ACTIVATION:** test whether activity/volatility changes precede a defined event beyond simple baselines. Activity is not direct attention; volatility is not direction.
- **REACTION:** distinguish signed return, absolute/squared return, range, realized variance and event labels. Do not substitute one for another.
- **CONTINUATION / PROPAGATION:** evaluate horizon-specific forecasts chronologically; a result at 5m cannot be inherited by 1h, 6h or 24h.
- **DECAY / FAILED_MOVE:** examine weakening, reversals and failed moves with the same measurement rules as successful cases. Residual diagnostics do not replace outcome evaluation.
- **PULLBACK / RE-ENTRY:** model these as distinct lifecycle targets. Prior-level exposure or repeated response is a hypothesis, not proof of memory or a re-entry signal.
- **TERMINAL:** preserve continuation, consolidation, reversal, decay, pullback recovery and unknown as distinct outcomes.

## 4. Minimum methodological contract before any future empirical test

1. Freeze target, event definition, decision timestamp, feature-availability cutoff and forecast horizon.
2. Define the target's measurement units and transformation before choosing a model.
3. Include target-appropriate simple baselines (e.g. zero-return/base-rate, persistence, naïve or drift).
4. Compare candidate models on identical chronological rolling origins and test windows.
5. Prevent overlapping forward labels/outcome windows from leaking across train/test boundaries.
6. Report horizon, asset, venue, quote currency, liquidity stratum and regime separately.
7. Separate residual/model adequacy diagnostics from out-of-sample forecast accuracy.
8. For probabilistic forecasts, measure calibration and interval/quantile coverage.
9. Correct for multiple testing across features, assets, horizons and model variants.
10. Retain failed, near-miss and matched-control cases; record null results.
11. Do not claim economic value without reliable fees, spread, slippage, latency and executable-liquidity evidence.
12. Do not infer human cognition from aggregate OHLCV, trade counts, volume or news intensity.

## 5. Candidate hypothesis families and status

- **FPP5:** baseline superiority, residual diagnostic boundary, interval calibration, rolling-origin robustness and horizon separation — OPEN / NOT TESTED.
- **ARIMA:** target-specific incremental value, transformation/differencing sensitivity, over-differencing risk and interval calibration — OPEN / NOT TESTED.
- **VOL:** conditional variance persistence, asymmetry, heavy-tail distribution choice, realized-volatility/HAR contribution, structural-break alternatives and asset/regime dependence — OPEN / NOT TESTED.
- **PYL:** repeated response sequences, activity/attention proxies, path dependence, conditional co-occurrence, heterogeneity and incremental value beyond mechanical baselines — OPEN / NOT TESTED.

No hypothesis is promoted to doctrine by this synthesis.

## 6. Important conflicts and cautions

- ARIMA residual whiteness, ARCH-LM significance, GARCH persistence and in-sample likelihood answer different questions; none is a substitute for chronological out-of-sample evaluation.
- A volatility model may forecast uncertainty while providing no directional information.
- Behavioral vocabulary must not conceal mechanical explanations such as algorithmic execution, common information, venue structure or coincidence.
- Daily OHLCV cannot reconstruct intraday realized variance, trade/quote arrival intensity or executable depth.
- A textbook or historical market study is methodological context, not evidence of crypto-market predictive performance.

## 7. Evidence boundary

**Source-derived:** the methodological distinctions and historical author concepts summarized above, within the targeted scopes recorded in Reviews 010, 014, 015 and 036.

**Project hypotheses:** all crypto-specific mappings, feature candidates and expected relationships.

**Not done:** no market data acquired or analyzed; no model fitted; no event study, backtest, threshold optimization or strategy test; no new source permission; no OKX CryptoScalp Pro modification.

## 8. Next reading/review sequence

1. Continue the existing book corpus rather than repeat already completed Reviews 035–036.
2. Prioritize the next unfinished source listed in the current book archive/manifest; inspect source identity and exact scope before substantive review.
3. For each new source, retain the manual A/B/C review lenses, orchestrator reconciliation, hypothesis deduplication and GitHub read-back protocol.
4. Compare new concepts against this bridge and the existing doctrine/conflict registers before creating additional candidate variables.
