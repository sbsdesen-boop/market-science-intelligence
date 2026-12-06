# Phase 0.3 — Market Universe & OHLCV Smoke Test
**Date:** 2026-12-06  
**Project:** Market Science Intelligence (MSI)  
**Status:** Exploratory snapshot; Phase 0.3 remains in progress

## Executive finding
The first live venue-universe snapshot and a narrow BTC daily-bar cross-check were obtained from Binance and Massive. This establishes that the connected data paths can return useful metadata and daily OHLCV observations. It does **not** establish historical universe completeness, full-market coverage, or a validated historical event dataset.

## 1. Binance current instrument snapshot
Observed on 2026-12-06 through connected Binance market-data endpoints:

| Market segment | Returned instruments | Status filter / count | Interpretation |
|---|---:|---|---|
| Spot | 1,388 | Request filtered to `TRADING`; 1,388 returned | Current spot symbol snapshot only |
| USDⓈ-M Futures | 961 | 822 with `status=TRADING` | Includes multiple contract types; active perpetual/dated contracts must be separated |

Spot quote assets in the returned active snapshot included: AED, ARS, BNB, BRL, BTC, COP, ETH, EUR, EURI, FDUSD, IDR, JPY, KZT, MXN, RLUSD, SOL, THB, TRY, U, USD, USD1, USDC, USDS, USDT, XRP and ZAR.

Examples confirmed in the metadata:
- Spot: BTCUSDT, ETHUSDT and BTCUSDC were returned with status TRADING.
- USDⓈ-M: BTCUSDT and ETHUSDT were returned as PERPETUAL contracts with status TRADING.

**Scope warning:** These are current exchange metadata snapshots, not a historical listing/delisting archive. The spot count is the endpoint's returned symbol count under the requested status filter; it is not a count of unique underlying crypto assets. Quote-asset pairs, wrapped assets, leveraged products and token aliases require separate classification. USDⓈ-M's 822 active symbols likewise are contracts, not 822 distinct coins.

## 2. BTC daily OHLCV cross-provider smoke test
Four completed UTC daily observations were compared:
- Binance Spot: BTCUSDT, 1d klines, timezone set to UTC.
- Massive: X:BTCUSD, 1-day crypto aggregate bars, UTC.

| UTC date | Binance BTCUSDT close | Massive X:BTCUSD close | Binance vs Massive close difference | Binance close-to-close | Massive close-to-close |
|---|---:|---:|---:|---:|---:|
| 2026-12-02 | 58,934.83 | 58,856.59 | +0.133% | — | — |
| 2026-12-03 | 52,853.16 | 52,752.73 | +0.190% | -10.319% | -10.371% |
| 2026-12-04 | 45,500.00 | 45,429.12 | +0.156% | -13.912% | -13.883% |
| 2026-12-05 | 43,078.71 | 43,021.46 | +0.133% | -5.322% | -5.300% |

The close differences are small in this short sample, and the daily return directions/magnitudes are close. They are **not expected to be identical**: BTCUSDT and X:BTCUSD are different quote/instrument constructions and provider methodologies. This is a preliminary consistency check, not proof that either feed is universally correct.

The latest in-progress daily candle was excluded from the comparison. The sample is only four completed dates and one asset; no general source-quality conclusion can be drawn from it.

## 3. Data-quality and interpretation notes
- Binance spot and USDⓈ-M futures remain separate datasets.
- Do not compare base-asset volume directly with quote-currency notional volume. Preserve raw volume fields and their provider definitions.
- Massive's crypto aggregate bars are UTC; stock aggregates use different session conventions and must not be mixed into this crypto comparison.
- A 24-hour ticker percentage is a rolling window and is not a UTC daily close-to-close return.
- Symbol names alone do not prove asset identity. Maintain base/quote, venue, market type, contract ID, listing/onboard time, status and alias lineage.
- Current exchange metadata cannot reconstruct delisted instruments or the historical tradable universe by itself.

## 4. Phase 0.3 next work
1. Save timestamped raw snapshots separately for Binance Spot, USDⓈ-M and (if enabled/needed) COIN-M; retain the unmodified responses and retrieval timestamps.
2. Build a normalized instrument master with venue, market_type, symbol, base, quote, contract_type, contract_id, status, onboard/listing time and delist/expiry fields where available.
3. Extend the historical instrument lifecycle using archived listings/delistings and symbol/contract migrations; mark unknown intervals rather than infer them.
4. Expand OHLCV cross-checks across a controlled sample of liquid, medium-liquidity and low-liquidity instruments, multiple dates and more than one venue/provider.
5. Test missing bars, duplicate timestamps, UTC boundaries, incomplete candles, zero/abnormal volume, OHLC consistency and provider-specific volume units.
6. Only after coverage and data-quality checks, define the initial survivorship-aware research cohort for Phase 2A.

## 5. Evidence classification
**Verified observations:** The connected Binance endpoints returned the stated current symbol snapshots; Binance Spot BTCUSDT and Massive X:BTCUSD returned the four daily observations shown above.

**Research interpretation:** The four-date BTC comparison is encouraging as a smoke test, but instrument/quote differences remain and broader validation is required.

**Not yet verified / missing:** Historical listing/delisting completeness; full market coverage; Binance COIN-M universe snapshot; cross-venue OHLCV agreement across a representative sample; social-attention historical overlap; and any predictive relationship.

## 6. Project boundaries
Research only. No trading or execution. No changes to OKX CryptoScalp Pro code, parameters, logs or tests. No automatic integration with that project.

---
Raw provider responses were retrieved through connected market-data tools during this run. This report records a limited smoke test and must not be cited as a full market scan or a completed Phase 0.3 milestone.
