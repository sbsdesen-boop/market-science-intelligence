# Bounded BTC Daily Bar Cross-Provider Check — 2026-12-07

**Retrieved:** 2026-12-07 05:14 UTC (connector run; local run time 08:14 Europe/Istanbul)
**Event-time convention:** UTC daily bars, open at 00:00 UTC; completed dates only
**Scope:** BTC only; Binance Spot BTCUSDT, Binance USDⓈ-M BTCUSDT perpetual, Binance COIN-M BTCUSD_PERP, and Massive X:BTCUSD custom daily aggregates. This is a bounded parser/consistency probe, not a market scan.

## Result

Binance returned four daily rows (2026-12-04 through 2026-12-07) for each requested market family. Massive returned three daily rows (2026-12-04 through 2026-12-06). The 2026-12-07 Binance bar was still in progress at retrieval and is excluded from completed-day return calculations.

### Completed UTC daily closes

| UTC date | Binance Spot BTCUSDT close (USDT) | Binance USDⓈ-M BTCUSDT close (USDT) | Binance COIN-M BTCUSD_PERP close (USD) | Massive X:BTCUSD close (USD) |
|---|---:|---:|---:|---:|
| 2026-12-04 | 45,500.00 | 45,474.30 | 45,370.50 | 45,429.12 |
| 2026-12-05 | 43,078.71 | 43,061.40 | 43,007.80 | 43,021.46 |
| 2026-12-06 | 46,428.74 | 46,403.60 | 46,358.40 | 46,390.51 |

### Close-to-close returns

| Interval | Binance Spot | Binance USDⓈ-M | Binance COIN-M | Massive X:BTCUSD |
|---|---:|---:|---:|---:|
| Dec 4 close → Dec 5 close | -5.32% | -5.31% | -5.20% | -5.30% |
| Dec 5 close → Dec 6 close | +7.78% | +7.75% | +7.79% | +7.83% |

No BTC +20% UTC close-to-close event occurred in these two observed intervals. This applies only to BTC and these two completed dates, not to a broader universe.

### Provider agreement

Binance Spot BTCUSDT versus Massive X:BTCUSD close differences were approximately 0.156%, 0.133%, and 0.082% on Dec 4, 5, and 6 (relative to Massive close). This is a small-sample price consistency observation, not proof of identical venues, trade populations, or executable prices.

## Data semantics and limitations

- Binance Spot `1d` was requested with `timeZone="0"`; the connector returned millisecond open/close timestamps. Spot rows include base-asset and quote-asset volume. Official REST documentation says timestamps default to milliseconds unless the microsecond header is requested; Binance Vision Spot archive timestamps from 2025-01-01 use microseconds. Do not apply the archive unit rule to this API response.
- Binance USDⓈ-M and COIN-M were queried separately. Contract volumes and settlement semantics are not interchangeable with Spot base/quote volume. COIN-M close is a contract USD price, not pooled with Spot or USDⓈ-M.
- Massive custom bars document UTC aggregation. Its X:BTCUSD ticker and aggregation/trade-eligibility rules are provider-specific. Massive volume was not compared with Binance volume; raw volume units/coverage must not be assumed equivalent.
- The current-day Dec 7 bar is incomplete and excluded. No intraday price or rolling-24-hour change was substituted for a completed UTC close.
- Binance Vision archive acquisition remains behind its separate rights HOLD; this API smoke test does not clear Vision terms or the broader OHLCV pilot rights gate.
- Massive historical entitlement was not exhaustively re-tested. This successful 3-day BTC sample does not establish historical plan coverage for other dates, tickers or endpoints.
- No ZIPs, checksum files, raw social posts, or personal data were downloaded. No scientific hypothesis test was run.

## Evidence classification

- **Verified operational observation — bounded sample:** connector returned the OHLC rows and close values above; cross-provider BTC daily closes were close in this three-date sample.
- **Not established:** full-market coverage, historical delisted-asset coverage, volume equivalence, file integrity, independent replication, predictive edge, or causal mechanism.
- **Evidence level:** E2 for this narrow descriptive consistency check only; not E3 because the sample is tiny, not preregistered as a broad provider validation, and lacks independent review.

## Sources and provenance

- Binance Spot REST API: https://developers.binance.com/en/docs/products/spot/rest-api
- Binance Public Data README: https://github.com/binance/binance-public-data/blob/master/README.md
- Binance Spot kline stream documentation: https://github.com/binance/binance-spot-api-docs/blob/master/web-socket-streams.md
- Massive Crypto REST overview: https://massive.com/docs/rest/crypto/overview

**Access time:** 2026-12-07 05:14 UTC for connector responses; documentation checked during this run. Candle event timestamps are the UTC bar-open/close timestamps, not retrieval time.
**Rights:** Binance API and Vision are separate source/terms decisions. Vision remains HOLD. Massive retention/reuse conditions remain subject to account plan and applicable terms; this probe is not a license determination.