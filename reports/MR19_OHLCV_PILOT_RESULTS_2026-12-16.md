# MR-19 — bounded OHLCV pilot results
**Retrieval / analysis time:** 2026-12-16 01:45:53.859 UTC
**Status:** EXPLORATORY DESCRIPTIVE RESULT — NOT VALIDATED / NOT OOS
**Pre-registration:** `research/mr19/MR19_PILOT_PREREGISTRATION_2026-12-16.md`
**Owner authorization:** `research/continuity/2026-12-16_OWNER_AUTHORIZATION_HISTORICAL_OHLCV_BACKTEST.md`

## 1. Data used
Binance Spot, USDT quote, 15m OHLCV:
- BTCUSDT: 1,000 raw bars archived; 999 completed bars analyzed.
- PUMPUSDT: 1,000 raw bars archived; 999 completed bars analyzed.
- TRXUSDT: 1,000 raw bars archived; 999 completed bars analyzed.
- Coverage for each: 2026-12-05 16:00 UTC through the candle closing 2026-12-16 01:44:59.999 UTC.
- The last returned candle was still forming at retrieval and was retained in the raw file but excluded from all calculations.
- No historical derivatives, funding, OI, liquidation or order-book data were included.

Raw CSVs:
- `data/raw/binance_spot/BTCUSDT_15m_1000bars_2026-12-16.csv`
- `data/raw/binance_spot/PUMPUSDT_15m_1000bars_2026-12-16.csv`
- `data/raw/binance_spot/TRXUSDT_15m_1000bars_2026-12-16.csv`

## 2. Integrity and cross-check
Initial checks on the three raw files:
- Duplicate timestamps: 0 each.
- Missing 15m intervals within returned window: 0 each.
- Invalid OHLC relationships: 0 each.
- Zero-volume bars: 0 each.
- Incomplete final candle: 1 per file, excluded from analysis.

Last completed candle close vs nearby 24h ticker:
- BTC: candle 44,499.10; ticker last 44,513.68 (small timestamp/price difference).
- PUMP: candle 0.002329; ticker last 0.002331.
- TRX: candle 0.2801; ticker last 0.2801.
Ticker close times and candle times are not perfectly simultaneous; this is a sanity cross-check, not exact equality.

Window context (first completed close to last completed close):
- BTC: 42,296.50 → 44,499.10 (+5.21%); high 51,100.24; low 42,000.
- PUMP: 0.002076 → 0.002329 (+12.19%); high 0.002577; low 0.002050.
- TRX: 0.2554 → 0.2801 (+9.67%); high 0.2806; low 0.2539.
These are the observed sample-window returns, not a full market-cycle assessment.

## 3. Pre-registered screen
For PUMP and TRX, the following fixed exploratory condition was evaluated at each completed 15m close:
1. 24h return >= +1.0%;
2. current quote-volume / mean prior 20-bar quote-volume >= 1.5;
3. close > EMA20;
4. asset 24h return >= BTC 24h return.
All features use data available through the signal close only. BTC was used as benchmark, not as a candidate screen.
No thresholds were optimized against the outcome sample.

## 4. Forward outcome results
Outcome definitions: from the reference close, measure whether a future 15m high touched +2%, +3%, +5%, and whether a future 15m low touched -1%, -2%, over the next 16 bars (4h) or 48 bars (12h). These are excursion/touch labels, not executable trade returns.

### BTCUSDT — unconditional benchmark
| Horizon | N | +2% touch | +3% touch | +5% touch | -1% touch | -2% touch | Median MFE | Median MAE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4h | 887 | 15.45% | 6.09% | 0.00% | 46.90% | 19.28% | +0.77% | -0.93% |
| 12h | 855 | 30.29% | 17.19% | 7.02% | 73.10% | 48.54% | +1.25% | -1.91% |

### PUMPUSDT
| Horizon | Group | N | +2% | +3% | +5% | -1% | -2% | Median MFE | Median MAE |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4h | All eligible bars | 887 | 28.64% | 15.78% | 5.41% | 57.72% | 25.37% | +1.16% | -1.19% |
| 4h | Screen triggered | 45 | 26.67% | 8.89% | 0.00% | 62.22% | 40.00% | +0.92% | -1.60% |
| 12h | All eligible bars | 855 | 51.81% | 33.68% | 19.77% | 75.20% | 48.19% | +2.10% | -1.93% |
| 12h | Screen triggered | 45 | 48.89% | 28.89% | 13.33% | 86.67% | 62.22% | +1.99% | -2.50% |

Screen lift versus unconditional PUMP base rate:
- 4h: +2% -1.97 percentage points; +3% -6.89 pp; +5% -5.41 pp.
- 12h: +2% -2.92 pp; +3% -4.80 pp; +5% -6.43 pp.
- The screen group also had higher observed downside-touch rates and worse median MAE in this sample.

### TRXUSDT
| Horizon | Group | N | +2% | +3% | +5% | -1% | -2% | Median MFE | Median MAE |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4h | All eligible bars | 887 | 0.00% | 0.00% | 0.00% | 0.34% | 0.00% | +0.26% | -0.18% |
| 4h | Screen triggered | 18 | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | +0.36% | -0.11% |
| 12h | All eligible bars | 855 | 0.00% | 0.00% | 0.00% | 2.69% | 0.00% | +0.60% | -0.25% |
| 12h | Screen triggered | 18 | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | +0.62% | -0.11% |

No +2% touch occurred in the TRX forward windows in this sample. This is a bounded sample observation, not a universal statement about TRX volatility.

## 5. Interpretation — what this pilot says
- **The first simple screen did not demonstrate an edge.** For PUMP, the triggered group underperformed the unconditional baseline at +2%, +3%, and +5% in both horizons, and had worse downside excursion statistics.
- **TRX screen sample is too small (18 events) and had no +2% outcomes.** It cannot support a predictive claim.
- BTC's unconditional base rates show that +2% and downside excursions vary materially by horizon; a forecast must always be compared with the asset/horizon base rate.
- This is useful negative evidence: the first intuitive momentum/relative-strength/RVOL conjunction should not be promoted to a signal or composite score.
- No numerical probability or confidence calibration is claimed.

## 6. Important statistical limitations
- This is only ~10.4 days of selected-asset data.
- Each observation uses a rolling forward window; adjacent observations overlap heavily and are not independent. The displayed N is the number of eligible timestamps, not the effective independent sample size.
- Results are descriptive and in-sample. No chronological train/test split, walk-forward test, or untouched OOS set has been run.
- No confidence intervals or significance tests are reported because overlap/dependence and sample design require a more careful block-based method.
- The screen has only 45 PUMP and 18 TRX triggered observations.
- The sample is selected-symbol, Binance Spot, USDT only. It is not a full-universe, survivorship-safe study.
- OHLCV high/low touches do not prove an executable fill. Fees, spread, slippage, latency and market impact are not included.
- 15m bars cannot reveal intrabar sequence. The current check found no candle in the sample horizon simultaneously crossing the +2% and -1% barriers from the same reference close, but this does not resolve all execution-order ambiguity or finer intrabar paths.
- No catalyst, social, order-flow, OI, funding, liquidation, or cross-venue evidence is included.

## 7. Required next research steps
1. Expand raw coverage over a longer predeclared window and a broader, historically survivorship-aware universe; record delisted/missing symbols.
2. Retrieve and store 1h/4h/1d spot bars as separate intervals; add futures only in a separately labelled dataset after spot data-contract validation.
3. Run independent integrity checks and cross-venue spot checks where available.
4. Build event labels for early +2/+3/+5 movement and official UTC daily close-to-close >=20% events as distinct classes.
5. Use non-overlapping or block-resampled inference and chronological walk-forward/OOS evaluation.
6. Compare multiple simple baselines before feature combinations; retain this failed screen as a permanent negative result.
7. Only after robust predictive evidence, add transaction-cost-aware simulation and risk mathematics.

## 8. Role review record
- Role A / provenance pass: raw source, market type, UTC coverage, current candle exclusion, file persistence and integrity checks reviewed.
- Role B / science pass: pre-registered screen compared against unconditional per-asset/per-horizon base rates.
- Role C / adversarial pass: challenged overlapping samples, short window, selected universe, OHLCV execution assumptions, small signal counts and absence of OOS validation.
These are documented analytical perspectives performed in this assistant session, NOT independently deployed GitHub agents or independent external validation.

## 9. Research status
**MR-19 data feasibility:** INITIAL PASS for the three bounded Binance Spot files.
**MR-19 predictive edge:** NOT DEMONSTRATED.
**First candidate screen:** RETAIN AS NEGATIVE / FAILED EXPLORATORY HYPOTHESIS; do not deploy or score.
**Trading / bot changes:** NONE. No orders, no OKX CryptoScalp Pro code/config/log changes, no paid services.
