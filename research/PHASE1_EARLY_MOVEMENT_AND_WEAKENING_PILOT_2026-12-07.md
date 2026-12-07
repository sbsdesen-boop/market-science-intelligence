# Phase 1 — Early Movement and Post-Peak Weakening Pilot

**Date:** 2026-12-07  
**Source:** Binance Spot REST klines  
**Instrument class:** Spot USDT pairs  
**Time standard:** UTC  
**Status:** Exploratory descriptive evidence; no trading rule validated

## Finding

The first small positive movement can appear hours before the largest volume expansion. The same nominal +1% move does not have a stable meaning across assets or episodes: its associated volume context varied substantially. After the intraday high, the three altcoins in the 2025-03-02 cluster showed materially larger retracements than BTC. A separate 2024-11-10 DOGE/SHIB episode showed early movement accompanied by stronger relative volume, followed by large post-peak givebacks.

This supports separating at least three research states: early watch candidate, confirmed/accelerating movement candidate, and weakening/exit-risk observation. It does not establish entry or exit thresholds.

## 1. 2025-03-02 ADA / SOL / XRP / BTC

The first +1% observation is measured from the UTC day's opening price, using 15-minute candle closes. Volume ratio is the quote volume of that candle divided by the median quote volume of the preceding 96 completed 15-minute candles (24 hours). This is a simple baseline, not a time-of-day-adjusted RVOL model.

| Symbol | First +1% close (UTC) | Return at observation | Quote-volume ratio vs prior 24h median | First +3% close (UTC) |
|---|---:|---:|---:|---:|
| ADAUSDT | 02:00 | +1.33% | 1.84x | 15:15 |
| SOLUSDT | 01:00 | +1.37% | 1.16x | 15:15 |
| XRPUSDT | 01:45 | +1.07% | 1.61x | 02:45 |
| BTCUSDT | 15:30 | +2.34% | 26.32x | 16:15 |

At the later +3% observations:
- ADA at 15:15: quote volume was 105.82x the preceding 24-hour 15-minute median.
- SOL at 15:15: 36.53x.
- XRP at 02:45: 2.73x.

The main high-volume impulse began around 15:15 UTC for the three altcoins, while BTC's first +1% daily-open observation arrived at 15:30. This is a descriptive timing relationship only; it does not establish leadership or causality.

## 2. 5-minute post-peak weakening observations

The following uses 5-minute Binance Spot candles from 12:00 to 22:00 UTC on 2025-03-02. The first 5%/10% drawdown timestamps are the first candle closes at or below the stated level relative to the highest intraday wick. The low-after-high is the lowest subsequent wick within the sampled window.

| Symbol | Intraday high | First close >=5% below high | First close >=10% below high | Lowest later wick vs high |
|---|---:|---:|---:|---:|
| ADAUSDT | 1.1488 at 16:35 | 16:40, -6.50% | 17:00, -11.49% | 0.9817 at 18:35, -14.55% |
| SOLUSDT | 179.85 at 16:35 | 17:00, -6.06% | Not observed in window | 165.32 at 18:35, -8.08% |
| XRPUSDT | 2.9990 at 16:35 | 16:45, -5.30% | Not observed in window | 2.7454 at 18:40, -8.46% |
| BTCUSDT | 95,000 at 17:45 | Not observed in window | Not observed in window | 92,364.39 at 18:40, -2.77% |

These are retrospective path measurements, not proposed stop-loss rules. A 5% drawdown from a wick high is only knowable after the relevant price action; a real-time exit model must be tested on information available at each decision timestamp and account for spread, slippage, fees and latency.

## 3. 2024-11-10 DOGE / SHIB and BTC comparator

The first +1%/+3%/+5% observations below are measured from the UTC daily open on 15-minute closes. Quote-volume ratios use the median of the preceding 24 hours of 15-minute quote volume.

| Symbol | First +1% | Volume ratio | First +3% | Volume ratio | First +5% |
|---|---:|---:|---:|---:|---:|
| DOGEUSDT | 00:30 (+1.75%) | 2.52x | 00:45 (+3.48%) | 5.40x | 04:45 |
| SHIBUSDT | 00:45 (+1.95%) | 10.98x | 01:00 (+6.10%) | 37.35x | 01:00 |
| BTCUSDT | 04:30 (+1.55%) | 11.59x | 04:45 (+3.19%) | 27.50x | 18:00 |

Post-peak observations within the same UTC day:
- DOGE high 0.29784 at 18:45; subsequent low 0.24772 at 21:00, -16.83% from the high.
- SHIB high 0.00002806 at 18:30; subsequent low 0.00002301 at 21:00, -18.00%.
- BTC high 81,500 at 22:15; subsequent low 79,945.23 at 23:30, -1.91%.

Daily close-to-close results already in the project archive: DOGE +26.90%, SHIB +27.17%; BTC did not qualify as a +20% daily event and closed +4.82% from the UTC open in this intraday comparison. This BTC observation is a comparator, not a labeled false-positive signal.

## 4. What is supported now

**Observed in these Binance Spot samples**
- Small +1% daily-open movements appeared hours before the main high-volume expansion for ADA and SOL on 2025-03-02.
- The volume context at first +1% differed materially across assets and dates.
- The 2025-03-02 altcoins experienced larger post-peak retracements than BTC during the measured window.
- DOGE and SHIB on 2024-11-10 also had substantial post-peak givebacks despite qualifying as large daily moves.

**Research hypotheses**
- Early movement candidates may be more useful when combined with asset/timeframe-specific volatility and relative-volume context.
- A separate weakening/exit-risk model may reduce post-peak giveback, but its timeliness and whipsaw cost remain untested.
- Re-entry after an exit should be treated as a new event with fresh evidence, not as an automatic response to a pullback.

**Not established**
- No universal +1%, RVOL, drawdown or exit threshold.
- No independent cross-venue reproduction for these intraday samples.
- No time-of-day-adjusted volume baseline, spread/order-book model, liquidation data or verified news catalyst.
- No fee/slippage/latency-adjusted replay, out-of-sample test or predictive edge.
- These examples are selected episodes, not a representative sample of all market conditions.

## 5. Next research step

1. Build the same measurements for ordinary non-event days and failed/short-lived movement candidates in the existing ten-symbol cohort.
2. Normalize movement by rolling ATR/realized volatility and use time-of-day-matched volume baselines.
3. Replay candidate detection and weakening/exit observations chronologically, recording what was knowable at each bar close.
4. Measure false alarms, missed moves, detection delay, post-signal adverse excursion, post-exit continuation and re-entry churn.
5. Have a distinct reviewer reproduce the calculation from preserved raw inputs before any signal claim.

## Data handling

This report contains aggregate derived observations only. Do not upload raw Binance Vision archives or restricted derivative historical feeds. Preserve raw data, hashes and detailed per-bar calculations in the private local research workspace. No OKX CryptoScalp Pro changes or integrations were made.
