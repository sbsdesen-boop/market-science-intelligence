# Market Data Coverage Probe — 2026-12-06

**Workflow:** WF-2026-001  
**Status:** bounded connector probe; not a coverage certification  
**Timezone:** UTC  
**Objective:** assess whether historical OHLCV can overlap the proposed five-year Google Trends Bitcoin series.

## Executive finding

A narrow BTC feasibility route exists through Binance Spot BTCUSDT daily klines: sample requests returned five daily rows in windows around 2017-08-17, 2021-12-01 and 2026-12-01. The 2016 sample returned no rows. This establishes endpoint reachability and sampled data availability, not continuous history or whole-market coverage.

Massive's documented crypto OHLCV endpoints were reachable for 2026 sample data, but pre-2024 historical custom-bar requests returned plan-entitlement warnings (2016, 2017, 2018, 2020); the 2024 probe was rate-limited. Massive is not currently a verified historical backfill source for the intended rolling five-year window.

Google Trends has not yet been exported. Its exact start/end dates and actual granularity remain unknown. The approximate five-year start as of this report date is 2021-12-06, but only the actual CSV can establish the overlap.

## Probe results

### Binance Spot BTCUSDT
| Requested window | Result | Interpretation |
|---|---|---|
| 2016-01-01 to 2016-01-05, 1d | Empty result | No bars returned; not a historical listing audit |
| 2017-08-17 to 2017-08-21, 1d | 5 rows | Sample data returned |
| 2021-12-01 to 2021-12-05, 1d | 5 rows | Sample data returned near proposed Trends window |
| 2026-12-01 to 2026-12-05, 1d | 5 rows | Sample data returned |

All Binance probes explicitly requested UTC timezone. Raw kline arrays contain open time, OHLC, base volume, close time, quote volume, trade count, taker-buy base volume, taker-buy quote volume and a trailing field. Preserve raw response before transformation.

### Massive Crypto
| Endpoint / request | Result | Interpretation |
|---|---|---|
| Custom BTCUSD 1d, 2016-01-01 to 2016-01-05 | NOT_ENTITLED | Current plan does not include this requested data |
| Custom BTCUSD 1d, 2017-01-01 to 2017-01-05 | NOT_ENTITLED | Same plan limitation |
| Custom BTCUSD 1d, 2018-01-01 to 2018-01-05 | NOT_ENTITLED | Same plan limitation |
| Custom BTCUSD 1d, 2020-01-01 to 2020-01-05 | NOT_ENTITLED | Same plan limitation |
| Custom BTCUSD 1d, 2024-01-01 to 2024-01-05 | RATE_LIMIT | Entitlement unknown; not a coverage result |
| Custom BTCUSD 1d, 2026-12-01 to 2026-12-05 | Returned 5 rows | Recent sample available |
| Grouped crypto daily, 2016-01-01 | NOT_ENTITLED | Current plan does not include this requested data |
| Grouped crypto daily, 2026-12-05 | Returned records | Recent one-day grouped data available |
| Crypto ticker reference, BTCUSD | One record | Metadata lookup available |
| Crypto ticker reference, active=false | Empty | Does not establish absence of delisted history |
| Crypto ticker reference, active=true, date=2016-01-01 | Empty | No records returned for tested historical reference query |

Massive Custom Bars uses aggregate-window start timestamp in t. Massive Grouped Daily uses aggregate-window end timestamp in t. These timestamp semantics must not be treated as identical.

### Google Trends overlap
- Proposed range: rolling Past 5 years, approximately 2021-12-06 onward as of 2026-12-06.
- No CSV export was made.
- Actual interval (daily/weekly/monthly), first observation, last complete observation and missing-value behavior are unknown.
- Next gate: terms review and independent preflight approval, followed by manual BTC export and manifest.

## Recommended decision

1. Use Binance Spot BTCUSDT as primary candidate for BTC-only feasibility.
2. Do not use Massive as historical primary source under the currently tested plan. Retain it as a recent-period cross-provider comparator where access allows.
3. Do not expand to other assets until BTC Trends export, actual frequency and continuous OHLCV overlap are established.
4. If Trends is weekly, aggregate Binance daily bars to fixed UTC weeks; never upsample Trends to daily.
5. Keep all spot and derivatives datasets separate.
6. Do not model until raw integrity, overlap, repeatability, terms and independent review gates pass.

## Evidence boundaries

**Verified:** bounded connector calls returned the sample results listed above.

**Not verified:** continuous five-year OHLCV, complete historical universe, delisted coverage, Trends CSV, actual common interval, full-market completeness, or suitability for predictive modeling.

See markets/HISTORICAL_OHLCV_TRENDS_OVERLAP_PLAN_v0.1.md for the full protocol and next-step sequence.


## Addendum — Binance Vision archive source discovery

The official Binance Public Data repository documents Binance Vision as a public archive with daily/monthly market-data files, Spot/Futures separation, checksum sidecars, and an update archive for corrected files. The Spot kline schema is consistent with the fields returned by the Spot klines API. The README notes Spot archive timestamps from 2025-01-01 onward are microseconds, while the connector API sample returned milliseconds; raw values and source-specific timestamp units must be preserved.

The official Vision Dataset Terms (version 1.0, last updated 2026-08-26) impose a CC BY-NC-SA 4.0 non-commercial framework plus supplemental restrictions. They prohibit commercial use without a separate written enterprise licence, live proprietary trading execution, commercial automated order generation, compensated signal distribution, and integration into commercial trading-bot platforms. Redistribution of derivative work requires attribution and the same licence. Rate limits and download protocols must be followed.

**Decision:** register Binance Vision as a candidate source only. No bulk download or reuse has been approved. The project owner must review the current full terms and confirm the intended research use is compatible. This archive must remain separate from OKX CryptoScalp Pro and any live/commercial trading system.
