# Connector Smoke Test — 2026-12-06

## Purpose
Record connectivity and data-shape checks only. This is not a validated market scan, signal, or research finding.

## Binance connector
- Spot 24-hour ticker endpoint returned 3,766 symbol rows in the connector response.
- USDⓈ-M futures 24-hour ticker endpoint returned 822 symbol rows.
- The returned 24-hour percentage changes are rolling-window statistics, not UTC daily close-to-close returns.
- Spot and USDⓈ-M futures are separate instrument universes and must not be merged.
- The spot response included rows with differing/stale open and close timestamps, so row count must not be interpreted as active-market coverage.
- Examples of high rolling-window moves in the futures response included AVAAIUSDT (+75.972%) and STRKUSDT (+62.415%). These are candidate observations only; they do not satisfy the MSI daily event definition without UTC 1d candle verification.
- A spot exchange-information lookup confirmed STRKUSDT status as TRADING. A subsequent spot kline request through the connector returned an invalid-symbol error, so no daily candle verification is claimed from that attempt.

## Massive connector
- Endpoint discovery succeeded for Crypto custom OHLC bars and Stocks custom OHLC bars.
- A small X:BTCUSD daily aggregate request for 2026-12-04 through 2026-12-06 returned two daily bars.
- The returned crypto aggregate timestamps are Unix milliseconds; Massive documents crypto aggregates in UTC.
- This was a connector smoke test, not an independent cross-provider validation. The retrieved rows were kept in a short-lived Massive workspace and are not a permanent raw-data archive.

## Ads Manager connector
- Account discovery returned `no_accessible_accounts` and an empty account list.
- No Ads Manager account data was available for analysis. Do not infer that the user has no advertising account; only that no account is currently accessible through this connection.

## Research decisions
1. Do not promote any rolling 24-hour mover to a confirmed UTC daily +20% event.
2. For crypto daily event detection, use UTC 1d OHLCV bars and calculate close-to-close returns from consecutive completed daily closes.
3. Keep venue, symbol, quote currency, spot/futures classification, volume units, and timestamp conventions attached to every observation.
4. Cross-check candidate bars against a second provider or raw trades where practical.
5. Record connector failures and access gaps rather than silently substituting data.

## Evidence classification
- **Verified operational observation:** connector calls returned the row counts and endpoint outputs described above.
- **Not verified:** any claim that a named asset completed a UTC daily close-to-close gain of at least 20%.
- **Not available:** Ads Manager account performance data.
