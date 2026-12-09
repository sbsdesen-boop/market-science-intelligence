# BTC daily cross-provider divergence check — 2026-12-09

## Retrieval and event-time scope

Retrieval time: 2026-12-09 05:44 UTC (automation execution context; exact provider-side request timestamps were not separately returned).
Event/bar dates: completed UTC daily bars for 2026-12-06, 2026-12-07 and 2026-12-08. The 2026-12-09 candle was still open at retrieval and excluded.

Sources queried independently:
- Binance Spot REST klines: BTCUSDT, interval 1d, timeZone=0.
- Binance USDⓈ-M Futures klines: BTCUSDT, interval 1d.
- Binance COIN-M Futures klines: BTCUSD_PERP, interval 1d.
- Massive Crypto custom daily aggregates: X:BTCUSD, 2026-12-06 through 2026-12-09.

This is one BTC pair family across four feed/market representations, not a market-wide scan.

## Completed UTC close-to-close returns

| Transition | Binance Spot BTCUSDT | Binance USDⓈ-M BTCUSDT | Binance COIN-M BTCUSD_PERP | Massive X:BTCUSD |
|---|---:|---:|---:|---:|
| 2026-12-06 → 2026-12-07 | +2.1524% | +2.1354% | +2.1789% | +2.1741% |
| 2026-12-07 → 2026-12-08 | -0.2108% | -0.1857% | -0.2280% | +0.0484% |

No observed BTC interval reached the +20% close-to-close threshold.

## New observation: small but meaningful cross-provider divergence

For the 2026-12-07 → 2026-12-08 transition, Binance Spot recorded a -0.2108% return while Massive X:BTCUSD recorded +0.0484%, a difference of about 0.259 percentage points. The 2026-12-08 closes were 47,328.08 USDT on Binance Spot and 47,422.00 USD on Massive, an approximate 0.198% level difference after treating USD and USDT as near-parity for descriptive comparison only.

For the prior transition, the two sources were much closer in return terms (+2.1524% vs +2.1741%). This shows why cross-provider price-level agreement on one day must not be assumed to guarantee identical event labels on another day, particularly near thresholds.

No causal explanation is assigned. Potential contributors include venue/trade coverage, qualifying-trade rules, symbol construction, aggregation details, quote currency and feed-specific close selection. These remain untested explanations.

## Volume and timestamp semantics

Binance Spot kline fields include base volume and quote-asset volume. USDⓈ-M kline quote-asset volume is contract-market quote notional. COIN-M exposes a different volume/base-asset-volume structure; contract size and coin-margined accounting must be retained. Do not pool these as a single USD turnover series.

Massive custom crypto aggregates return OHLC, volume, VWAP and trade count. Massive states timestamps are UTC; its documentation warns that REST timestamp units vary by endpoint/feed. The daily aggregate timestamp here was returned in milliseconds.

No cross-provider volume comparison was attempted because the volume definitions, venues and eligible trade populations have not been reconciled.

## Evidence and limitations

- BTC daily OHLCV snapshots: E2 descriptive evidence.
- Cross-provider divergence: E2 observation requiring replication.
- No +20% BTC case in these two completed transitions: bounded negative finding only.
- No predictive hypothesis was tested; HYP-2026-001 remains proposed and untested (MSI empirical status E0).
- No complete market coverage, causal inference, trading edge, cost-adjusted result or independent third-party validation is claimed.
- Further checks needed: longer overlap window, same-day venue-level mapping, source-specific aggregation rules, quote-currency basis, and volume semantics.

## Primary documentation

- Binance USDⓈ-M market-data REST documentation: https://developers.binance.info/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data
- Binance COIN-M market-data REST documentation: https://developers.binance.me/en/docs/catalog/core-trading-derivatives-trading-coin-m-futures/api/rest-api/market-data
- Binance public data schemas and timestamp caveats: https://github.com/binance/binance-public-data
- Massive custom crypto aggregates: https://massive.com/docs/rest/crypto/aggregates/custom-bars
- Massive timestamp conventions: https://massive.com/knowledge-base/article/what-timezone-are-massives-timestamps-in

Documentation checked: 2026-12-09 05:44 UTC. Publication dates for live API reference pages are not consistently exposed; retrieval time is recorded separately. Public documentation does not itself grant bulk redistribution rights. No raw provider payloads were committed.
