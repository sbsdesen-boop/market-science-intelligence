# MSI crypto daily cross-section and data-quality audit — 2026-12-10

## Retrieval and event-time scope

- Retrieval/access time: 2026-12-10 approximately 05:35 UTC (tool execution window; provider-side request timestamps not separately exposed).
- Completed event dates: 2026-12-08 and 2026-12-09 UTC.
- 2026-12-10 daily candle was incomplete at retrieval and excluded.
- This is a bounded provider-returned sample, not a full market census.

## Binance BTC daily close-to-close check

Four most recent daily rows were requested independently:
- Spot BTCUSDT, interval 1d, timeZone=0.
- USDⓈ-M BTCUSDT, interval 1d.
- COIN-M BTCUSD_PERP, interval 1d.

For 2026-12-08 → 2026-12-09:
- Binance Spot BTCUSDT: close 47,328.08 → 50,433.05 USDT; +6.5605%.
- Binance USDⓈ-M BTCUSDT: close 47,306.50 → 50,403.80; +6.5473%.
- Binance COIN-M BTCUSD_PERP: close 47,260.50 → 50,407.60; +6.6590%.

Massive X:BTCUSD grouped daily close:
- 2026-12-08 close: 47,422.00 USD.
- 2026-12-09 close: 50,438.99 USD.
- Close-to-close return: +6.3620%.

All four representations show the same positive daily direction and remain far below +20%. Return magnitudes differ by roughly 0.19–0.30 percentage points across Binance market families and Massive. USD and USDT are not treated as identical; this is a descriptive cross-provider comparison, not price equivalence.

**Evidence:** E2 descriptive, bounded BTC comparison. No predictive or causal test.

## Massive grouped cross-section

Endpoint: GET /v2/aggs/grouped/locale/global/market/crypto/{date}; adjusted=false.
- 2026-12-08: 380 provider rows.
- 2026-12-09: 376 provider rows.
- Matched ticker keys across the two dates: 376.
- Close-to-close >=20% rows: 2.
- Of those two, one had <=10 trades and one had reported volume below 1,000 units (provider volume units).

These counts are only for Massive's returned USD-pair grouped dataset and matched ticker keys. Missing rows are not interpreted as zero returns, delistings, or inactive instruments.

### Candidate audit

| Massive ticker | 8 Dec close | 9 Dec close | Return | 9 Dec trades | Assessment |
|---|---:|---:|---:|---:|---|
| X:LITUSD | 0.0601 | 1.9743 | +3,185.02% | 1,484 | Unresolved symbol/price discontinuity; not verified |
| X:WECANUSD | 0.00106 | 0.00131 | +23.58% | 1 | Extremely weak activity evidence; not verified |

Binance Spot lookup:
- LITUSDT metadata returned status BREAK. Its most recent returned daily candles were dated February 2025, not the event dates in this scan. This does not corroborate the December 2026 Massive movement.
- WECANUSDT returned Invalid symbol (-1121) for both metadata and kline requests. This is not evidence that no other venue or instrument exists; it means this Binance symbol could not be resolved.

Neither Massive candidate is upgraded to a confirmed +20% case. LIT's extreme discontinuity requires ticker identity, contract/asset continuity and venue-level investigation. WECAN's one-trade daily observation is inadequate for a reliable market-movement label.

## Volume, timestamp and source semantics

- Binance Spot klines include base volume, quote-asset volume, trade count and taker-buy volumes. The Spot BTCUSDT quote volume is USDT-denominated.
- USDⓈ-M kline quote volume is derivatives-market notional; do not pool it with Spot volume.
- COIN-M uses coin-margined contract accounting; preserve contract and base-asset semantics separately.
- Massive grouped daily rows provide OHLC, volume, VWAP, transaction count and Unix-millisecond aggregate end timestamp.
- The Massive grouped endpoint is a provider-returned global crypto-pair set; it is not an exchange-by-exchange completeness certificate.

## Methodological controls and limitations

- Rolling 24-hour ticker changes were not used for daily event labels.
- Only completed UTC daily close-to-close bars were considered.
- Low trade count/volume flags are descriptive quality screens, not proof of manipulation.
- Symbol reuse, token migration, redenomination, venue coverage, quote-currency basis and aggregation rules remain possible explanations for discontinuities; none is asserted as the cause.
- No spread, order-book depth, slippage, survivorship-adjusted historical universe or independent third-venue test was performed.
- No hypothesis was tested. HYP-2026-001 (social attention and future volatility) remains planned and untested; no social attention dataset was collected.
- No market-wide coverage, causal result, predictive edge or trading conclusion is claimed.

## Primary documentation and access review

- Binance Spot REST API and kline schema: https://developers.binance.com/en/docs/products/spot/rest-api
- Binance public historical data and timestamp convention: https://github.com/binance/binance-public-data
- Massive Crypto Daily Market Summary: https://massive.com/docs/rest/crypto/aggregates/daily-market-summary
- Massive Crypto REST overview and endpoint catalog: https://massive.com/docs/rest/crypto/overview

Documentation access/review: 2026-12-10 approximately 05:35 UTC. Live documentation pages did not expose a stable publication date in the reviewed view; publication date is therefore recorded as not exposed, separate from retrieval time. Massive's public page describes plan-dependent history/recency; API reachability does not imply permission to redistribute raw data. No raw provider payloads were committed.

## Archive decision

Record the two Massive rows as unresolved candidates only. Preserve the negative cross-checks (LIT status BREAK/old returned bars; WECAN invalid Binance symbol; one Massive trade). Keep Binance Spot, USDⓈ-M, COIN-M and Massive separate. Next priority: ticker identity and venue mapping for discontinuous/low-activity candidates, then a longer BTC common-window reconciliation.
