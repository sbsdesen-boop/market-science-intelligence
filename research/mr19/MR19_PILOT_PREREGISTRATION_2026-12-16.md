# MR-19 pilot — pre-registration and data contract
**Date:** 2026-12-16
**Status:** PRE-REGISTERED EXPLORATORY PILOT; NOT A VALIDATED STRATEGY
**Controlling authorization:** `research/continuity/2026-12-16_OWNER_AUTHORIZATION_HISTORICAL_OHLCV_BACKTEST.md`
**Methodology:** `research/SIX_SCIENTIFIC_RESEARCH_LAYERS_METHODOLOGY_v1.0.md`

## 1. Research question
Can a simple, fully timestamped market-state screen identify a higher-than-unconditional frequency of +2%, +3%, or +5% upward movement over 4h and 12h horizons before the move occurs? This pilot tests data feasibility and baseline measurement only. It does not establish early capture, profitability, or generalization.

## 2. Initial bounded sample
- Venue/source: Binance public market data via connected Binance connector.
- Market: Spot only in this first pilot; no derivatives observations mixed into spot.
- Quote: USDT.
- Instruments: BTCUSDT benchmark, PUMPUSDT and TRXUSDT candidate examples.
- Interval: 15m.
- Window: most recent 1,000 returned bars per symbol, approximately 10.4 days; exact coverage is per-symbol in the raw file and integrity report.
- Raw source records: archived as immutable CSV files in `data/raw/binance_spot/`.
- A 15m candle is eligible only after its close time is <= retrieval timestamp. The currently forming candle remains archived but is excluded from feature/outcome calculations.
- This is a selected-symbol sample, not a full-universe or survivorship-safe sample.

## 3. Pre-registered exploratory screen
At each completed 15m close t, calculate using data available no later than t:
- 24h return: close[t] / close[t-96] - 1.
- RVOL20: quote-volume[t] / mean(quote-volume[t-20 ... t-1]); current bar excluded from denominator.
- EMA20: exponential moving average of close through t.
- BTC-relative 24h return: asset 24h return minus BTC 24h return, aligned by UTC bar close.

Exploratory candidate condition (fixed before outcome evaluation):
- 24h return >= +1.0%;
- RVOL20 >= 1.5;
- close > EMA20;
- BTC-relative 24h return >= 0.0%.
All four conditions must be true. Missing/invalid inputs mean no signal, not a pass. This threshold set is an initial hypothesis, not an optimized threshold. No parameter search in this pilot.

## 4. Forward outcomes
From the forecast reference close at t, use only bars strictly after t:
- Horizons: 4h (next 16 completed 15m bars) and 12h (next 48 completed 15m bars).
- MFE proxy: maximum future high / reference close - 1.
- MAE proxy: minimum future low / reference close - 1.
- Upside hit labels: future high reaches +2%, +3%, +5%.
- Downside labels: future low reaches -1%, -2%.
- If high and low barriers are both crossed within the same 15m candle, intrabar ordering is unknown; mark barrier ordering ambiguous. Do not assume favorable ordering.
- Exclude rows without a complete forward horizon.
- These are price-path excursion labels, not executable returns. Fees, spread, slippage, latency and market impact are not included.

## 5. Comparators and reporting
Report separately for each asset and horizon:
- unconditional eligible-bar base rate;
- screen-triggered sample count and hit rates;
- lift versus base rate (absolute percentage-point difference and ratio only where denominator permits);
- MFE/MAE median and distribution summaries;
- downside barrier frequencies;
- missingness, sample size and uncertainty caveats.
No pooled result may conceal per-asset differences. No probability calibration claim from this pilot.

## 6. Leakage and validation controls
- Feature rows are timestamped at completed candle close.
- All rolling features are backward-looking only.
- Outcome windows begin after the reference close.
- The pilot is descriptive/in-sample and exploratory. It is NOT a train/test validation or independent OOS result.
- No feature/threshold optimization, repeated parameter sweeps, or threshold selection based on these outcomes.
- A future expanded study must use chronological train/validation/test or walk-forward splits, a final untouched OOS period, a predeclared universe, and multiple-testing controls.

## 7. Data integrity gates
Check duplicates, timestamp ordering, expected 15m spacing, OHLC relationships, nonpositive prices, zero volume, missing bars, current/incomplete candle exclusion, and UTC alignment. Preserve provider response and retrieval time. Any anomalies are quarantined, not silently repaired.

## 8. Prohibited interpretations
This pilot cannot establish quiet accumulation, causal catalysts, pre-breakout prediction, venue-independent behavior, live execution quality, or profitability. It cannot authorize live orders, bot integration, or OKX CryptoScalp Pro changes.
