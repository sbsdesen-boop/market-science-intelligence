# MSI Daily Research — 2026-12-14
## BTC UTC daily close check and current exchange metadata snapshot

- Retrieved at: 2026-12-14 05:16 UTC (Binance exchange server timestamp); Massive requests completed during this run.
- Event window: completed UTC daily bars through 2026-12-13. The 2026-12-14 candle was excluded because it was still open.
- Evidence level: E2, narrow descriptive check. No predictive or causal claim.

## 1. BTC close-to-close check: 2026-12-12 to 2026-12-13

| Feed | 2026-12-12 close | 2026-12-13 close | Return |
|---|---:|---:|---:|
| Binance Spot BTCUSDT | 47,625.38 | 47,601.21 | -0.05075% |
| Binance USDⓈ-M BTCUSDT perpetual | 47,602.80 | 47,575.10 | -0.05819% |
| Binance COIN-M BTCUSD_PERP | 47,583.30 | 47,556.00 | -0.05737% |
| Massive X:BTCUSD | 47,602.10 | 47,568.40 | -0.07080% |

All four feeds show a small negative daily return. Binance Spot versus Massive close-level difference on 2026-12-13 is USD 32.81, approximately 0.0690% of the Massive close. This is a close match for this one instrument/date, not proof of general provider equivalence. USD and USDT are not assumed identical.

The earlier 2026-12-13 reconciliation report remains the reference for the previous dates; today's data extends the aligned comparison by one completed UTC day.

No +20% BTC close-to-close event was observed.

## 2. Binance current exchange metadata snapshot

The connector returned the following current metadata at retrieval. These are live metadata records, not a historical universe or proof of all assets ever listed.

| Family | Symbols returned | TRADING | Other statuses |
|---|---:|---:|---|
| Spot | 3,768 | 1,393 | BREAK 2,375 |
| USDⓈ-M | 965 | 826 | SETTLING 138; PENDING_TRADING 1 |
| COIN-M | 30 | 30 | none in returned set |

USDⓈ-M currently returned PERPETUAL, TRADIFI_PERPETUAL, CURRENT_QUARTER and NEXT_QUARTER contract types. COIN-M returned PERPETUAL, CURRENT_QUARTER and NEXT_QUARTER. Spot quote assets are heterogeneous (including BTC, ETH, USDT, BNB, USDC, fiat quotes and others); this snapshot must not be reduced to a USDT-only universe without an explicit filter. COIN-M quote asset is USD in the returned metadata, while margin asset and contract denomination remain contract-specific.

## 3. Massive grouped daily endpoint

- Endpoint: `GET /v2/aggs/grouped/locale/global/market/crypto/{date}`
- 2026-12-12 response: 378 rows.
- 2026-12-13 response: 376 rows.
- Fields returned include ticker, OHLC, volume, VWAP, end timestamp (Unix milliseconds) and transaction count.
- A SQL follow-up over the temporary stored table could not be completed because the workspace handle expired/was not recognized. Therefore no cross-sectional +20% candidate count is reported today.
- The returned grouped rows are provider-defined coverage, not an all-venue exhaustive universe.

## 4. Method and data semantics

- Binance Spot klines use UTC by default when `timeZone=0`; response fields distinguish base volume, quote-asset volume and trade count.
- USDⓈ-M and COIN-M contract volume conventions are distinct. They were not pooled with Spot volume.
- Binance public Spot archive files use microsecond timestamps from 2025-01-01 onward; this note uses REST kline responses in milliseconds. Do not mix units without explicit normalization.
- Massive grouped crypto summary provides OHLC, volume, VWAP and transaction count. The endpoint's plan access and rights to redistribute or republish raw data must be checked separately; connector access is not a blanket redistribution license.

## 5. Hypothesis and limitations

- HYP-2026-001 (public social attention → subsequent crypto volatility): remains proposed, E0. No social observations were collected.
- Cross-provider BTC daily-close consistency: E2 descriptive observation; only one new day was added.
- No order-book depth, bid/ask spread, slippage, point-in-time delisted universe, independent third venue, or regime robustness test was performed.
- Look-ahead, survivorship, leakage, overfitting and multiple-testing controls remain prerequisites for any E3 study.
- ChatGPT Ads Manager returned `no_accessible_accounts`; this only means no account data was accessible through the connection and does not establish whether the user has an account.
- Gmail was not accessed; no MSI-designated email scope was available.

## 6. Primary documentation checked

- Binance Spot REST API: https://github.com/binance/binance-spot-api-docs/blob/master/rest-api.md (kline interval, UTC/timeZone behavior, OHLCV tuple, quote asset volume and trade count; accessed 2026-12-14).
- Binance USDⓈ-M market data: https://developers.binance.info/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data (kline response fields and request-weight limits; accessed 2026-12-14).
- Binance COIN-M market data: https://developers.binance.me/en/docs/catalog/core-trading-derivatives-trading-coin-m-futures/api/rest-api/market-data (contract kline fields and limits; accessed 2026-12-14).
- Binance public data: https://github.com/binance/binance-public-data (Spot archive timestamp-unit note; accessed 2026-12-14).
- Massive daily crypto grouped summary: https://massive.com/docs/rest/crypto/aggregates/daily-market-summary (endpoint, fields and plan-access description; accessed 2026-12-14).
- Massive crypto trades: https://massive.com/docs/rest/crypto/trades (tick-level trade data fields and timestamps; accessed 2026-12-14).

Publication dates were not asserted where the documentation pages did not provide a stable publication date. Event dates and retrieval timestamps are recorded separately.

## 7. Next priority

1. Establish a reliable, persistent Massive query workspace or fetch only the required ticker bars directly; avoid reporting cross-sectional counts until the query is reproducible.
2. Extend the aligned BTC daily series and quantify close/return differences over a materially longer sample.
3. Build point-in-time Spot, USDⓈ-M and COIN-M symbol snapshots separately, retaining listing/delisting and status history.
4. Resume historical +20% event verification only after symbol identity, quote currency, completed UTC candle and cross-provider matching are all resolved.
5. Keep the mixed historical CHANGELOG/reports archive untouched until a non-destructive MSI archive separation plan is reviewed.

No Momentum Radar or OKX CryptoScalp Pro files, code, parameters, logs or archives were changed. No trades, orders, paid access or permission changes were made.
