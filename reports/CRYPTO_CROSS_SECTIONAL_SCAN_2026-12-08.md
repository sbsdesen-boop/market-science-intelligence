# Daily cross-sectional crypto scan — 2026-12-08

## Scope and retrieval

Access/retrieval time: 2026-12-08 05:51 UTC (Binance Spot serverTime observed during the run: 1796709109386 ms).
Event dates: completed UTC daily bars for 2026-12-05 and 2026-12-06. No incomplete 2026-12-08 candle was used.

This is a bounded provider-response sample, not a complete market census.

## Binance current exchange metadata snapshot

| Market family | Symbols returned | Status currently TRADING |
|---|---:|---:|
| Spot | 3,763 | 1,387 |
| USDⓈ-M | 965 | 822 |
| COIN-M | 30 | 30 |

These are current exchange metadata counts, not historical-universe counts and not a claim that every symbol has continuous history. Quote, margin, contract and volume semantics remain separate. Spot has many quote assets; USDⓈ-M has multiple quote/margin assets; COIN-M contracts are coin-margined and their contract-size/volume fields are not directly comparable with Spot or USDⓈ-M.

The current Binance 24-hour ticker endpoints returned 3,766 Spot rows, 822 USDⓈ-M rows and 30 COIN-M rows in this retrieval. Ticker rows are rolling-window statistics, not UTC daily close-to-close returns; they are not used for the event labels below.

## Binance BTC completed UTC daily candles

BTCUSDT Spot, BTCUSDT USDⓈ-M perpetual and BTCUSD_PERP COIN-M perpetual were queried independently with 1d klines, UTC alignment, five rows each. Completed close-to-close returns:

| UTC date transition | Spot BTCUSDT | USDⓈ-M BTCUSDT | COIN-M BTCUSD_PERP |
|---|---:|---:|---:|
| 2026-12-04 → 2026-12-05 | -5.322% | -5.306% | -5.208% |
| 2026-12-05 → 2026-12-06 | +7.777% | +7.761% | +7.791% |
| 2026-12-06 → 2026-12-07 | +2.152% | +2.135% | +2.179% |

No BTC interval in this bounded sample reached the +20% close-to-close threshold.

## Massive grouped daily cross-section

Massive Crypto Daily Market Summary endpoint:
https://massive.com/docs/rest/crypto/aggregates/daily-market-summary

Provider returned 363 USD-quoted crypto ticker rows for 2026-12-05 and 383 for 2026-12-06; 356 tickers matched across both days. Among these matched provider rows:

- 6 had close-to-close returns >=20%.
- 43 had intraday high >=20% above the prior day's close.
- These are Massive-provider candidates only, not cross-provider verified cases.
- Example close-to-close candidates: WELLUSD +105.15%, ATLASUSD +35.14%, WOOUSD +30.81%, PLUUSD +20.99%, CPOOLUSD +20.77%, XMRUSD +20.74%.

Massive's grouped response is a provider-returned global USD-pair set. It is not a complete exchange-by-exchange census. A missing row may indicate no qualifying aggregate, unavailable coverage, or symbol mapping differences; it must not be interpreted as zero trading or a delisting without separate evidence.

## Cross-provider check: WOO

Massive X:WOOUSD close-to-close return for 2025? No — event date is 2026-12-06: prior close 0.006673 USD, close 0.008729 USD, +30.81%.

Binance Spot WOOUSDT:
- 2026-12-05 close: 0.00667 USDT
- 2026-12-06 close: 0.00840 USDT
- close-to-close: +25.94%
- 2026-12-06 quote volume: 3,580,677.717812 USDT

Both sources independently exceed +20% for the mapped WOO pair/day, but the return magnitudes differ by about 4.87 percentage points. USD and USDT are not interchangeable without FX/basis treatment; venues and qualifying trades differ. Therefore WOO is upgraded only to a **cross-provider corroborated candidate with material magnitude discrepancy**, not a fully reconciled canonical event. E2 descriptive evidence only; no independent third-venue validation or execution-cost analysis.

XMR illustrates the mapping trap: Binance Spot metadata returned XMRUSDT with status BREAK, and the historical kline lookup did not return the current event-day window. Massive XMRUSD's +20.74% is not cross-verified by that Binance market.

## Data-quality and methodological controls

- Binance kline arrays provide open time, OHLC, base volume, close time, quote volume, trade count and taker-buy volumes. For Spot/USDT pairs, quote volume is denominated in USDT.
- USDⓈ-M quote volume is contract-market quote notional; COIN-M response volume/base-volume fields and contract sizing differ. Do not pool them as one notional series.
- Massive grouped aggregates use Unix millisecond timestamps and return OHLC, volume, VWAP and trade count. Massive crypto timestamps are UTC; its global pair universe is not identical to Binance.
- Rolling 24h ticker changes are kept separate from completed UTC daily close-to-close labels.
- No claim of causality, predictive edge, complete universe coverage or live-agent deployment is made.
- Survivorship/delisting bias, cross-venue mapping, low liquidity, spread, slippage, multiple testing and regime coverage remain unresolved.

## Evidence level

- Binance metadata and BTC OHLCV observations: E2 descriptive snapshot.
- Massive cross-sectional candidate counts: E2 descriptive provider sample.
- WOO +20% label: cross-provider corroborated candidate with unresolved price/quote/venue discrepancy; not E3.
- No hypothesis test was run. HYP-2026-001 remains proposed/untested (E0 for MSI empirical evidence).

## Primary documentation and access notes

- Binance Spot REST API: https://github.com/binance/binance-spot-api-docs/blob/master/rest-api.md
- Binance public market-data-only endpoints: https://github.com/binance/binance-spot-api-docs/blob/master/faqs/market_data_only.md
- Binance public data schemas and timestamp/volume fields: https://github.com/binance/binance-public-data
- Massive daily grouped crypto aggregates and plan access: https://massive.com/docs/rest/crypto/aggregates/daily-market-summary
- Massive crypto timestamps are UTC: https://massive.com/knowledge-base/article/what-timezone-are-massives-timestamps-in

Documentation access time: 2026-12-08 05:51 UTC. API response timestamps are event/bar times; retrieval time is recorded separately above. Public documentation does not itself establish permission to bulk redistribute raw data. No raw provider payloads were committed.
