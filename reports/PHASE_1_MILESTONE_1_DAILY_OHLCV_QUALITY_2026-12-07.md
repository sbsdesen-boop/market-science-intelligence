# Momentum Radar — Phase 1 Milestone 1: Daily OHLCV coverage and quality matrix

**Acquired:** 2026-12-07 UTC  
**Provider/venue:** Binance Spot REST API  
**Endpoint family:** `/api/v3/klines`  
**Interval:** `1d`; `timeZone=0` (UTC)  
**Quote universe:** USDT  
**Candidate cohort:** BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT, PARTIUSDT.

## Result

All ten candidate symbols were found in the current Spot exchange metadata snapshot with status `TRADING`, matching base/quote assets and Spot trading enabled.

Daily kline requests returned 1,000 rows for the first nine symbols and 623 rows for PARTIUSDT. The latest open candle (2026-12-07 UTC) was excluded from completed-candle calculations. Closed observations therefore end at 2026-12-06 UTC.

- Nine symbols: 999 closed daily candles, 2024-03-13 through 2026-12-06.
- PARTIUSDT: 622 closed daily candles, 2025-03-25 through 2026-12-06.
- All ten series: timestamps strictly increasing, no duplicate open times, no daily date gaps within the returned windows, and zero rows failing basic OHLC/volume invariants.
- Total closed daily observations: 9,613.
- The requested 1,000-row limit means this is a rolling recent-history sample, not a 2016–2026 history panel.

## UTC close-to-close >=20% candidates in this bounded sample

These counts are mechanical event candidates from consecutive daily close prices. They have not yet been independently reproduced or case-audited.

| Symbol | Candidate days | Maximum daily return | Date |
|---|---:|---:|---|
| BTCUSDT | 0 | 12.193% | 2026-02-06 |
| ETHUSDT | 1 | 21.881% | 2025-05-08 |
| ADAUSDT | 3 | 72.152% | 2025-03-02 |
| SOLUSDT | 1 | 24.398% | 2025-03-02 |
| XRPUSDT | 3 | 34.130% | 2025-03-02 |
| DOGEUSDT | 3 | 26.898% | 2024-11-10 |
| SHIBUSDT | 2 | 27.171% | 2024-11-10 |
| AAVEUSDT | 4 | 27.888% | 2024-11-06 |
| PEPEUSDT | 10 | 47.275% | 2024-11-13 |
| PARTIUSDT | 11 | 58.769% | 2025-11-24 |

**Total:** 38 candidate symbol-days. This is not a market-wide count and not yet a validated case archive. Consecutive qualifying days are counted as separate symbol-days pending event clustering rules.

## Data semantics and quality boundaries

Binance kline fields used: open time, OHLC, base-asset volume, close time, quote-asset volume, trade count, taker-buy base volume, taker-buy quote volume. Volume must remain venue- and field-specific; base and quote volume are not interchangeable.

The current 2026-12-07 candle is incomplete at acquisition time and was excluded. The API response was not archived as raw files in this run, and no SHA-256 hashes were captured. Thus provenance is endpoint/parameter/time documented, but immutable raw-payload lineage is incomplete.

No 15m/1h pre-event windows, news/social catalysts, post-event outcomes, false-positive labels or predictive-feature tests were performed in this milestone. Kraken archive reuse and Binance Vision bulk rights remain pending and were not used.

## Next tasks

1. Persist the raw kline payloads and per-symbol SHA-256 hashes.
2. Independently reproduce the daily return calculation from persisted raw data.
3. Cluster adjacent qualifying days into event episodes under an explicit rule, retaining raw day-level flags.
4. Prioritize the 38 candidates for source cross-check and event autopsy; then acquire permitted finer intervals for pre-event windows.
5. Extend history only through routes whose terms permit the intended research use.

## Evidence label

**Supported by live Binance API responses in this run:** current Spot status, returned row counts, coverage endpoints, continuity and basic OHLCV checks, and mechanical close-to-close candidate counts.

**Not established:** 2016–2026 completeness, archive rights, independent validation, market-wide coverage, causal catalysts or predictive edge.
