# MSI Daily Research — 2026-12-12

## Scope and retrieval time
- Retrieval time: 2026-12-12T05:46:00Z (approximate session time).
- Event window: completed UTC daily bars for 2026-12-10 and 2026-12-11. The 2026-12-12 bar was excluded because it was incomplete at retrieval.
- Binance samples: BTCUSDT Spot, BTCUSDT USDⓈ-M, BTCUSD_PERP COIN-M; candidate symbol probes PONKEUSDT, 00USDT, ZEXUSDT on Spot and USDⓈ-M.
- Massive: grouped global crypto daily summaries for 2026-12-10 and 2026-12-11. Provider returned 378 and 377 rows respectively; 354 matched USD-quoted ticker rows after excluding USDT/USDC quote tickers. This is provider-returned coverage, not a full-market census.

## Findings

### 1. BTC provider divergence — E2
Close-to-close return from 2026-12-10 to 2026-12-11:
| Feed | 2026-12-10 close | 2026-12-11 close | Return |
|---|---:|---:|---:|
| Binance Spot BTCUSDT | 46,962.88 | 47,522.51 | +1.1916% |
| Binance USDⓈ-M BTCUSDT | 46,940.80 | 47,511.60 | +1.2160% |
| Binance COIN-M BTCUSD_PERP | 46,913.10 | 47,475.10 | +1.1980% |
| Massive X:BTCUSD | 46,884.03 | 46,934.52 | +0.1077% |

Binance's three separate product feeds agree closely on the positive daily return. Massive's X:BTCUSD feed reports a materially smaller return and a different close level. The close-level difference between Binance Spot and Massive on Dec 11 is about 1.24%. Possible causes (venue/source composition, instrument construction, timestamps, quote conversion, or aggregation rules) are not established. Do not average these series or use them interchangeably pending reconciliation.

### 2. Massive cross-section — E2
Among 354 matched USD-quoted rows (USDT and USDC quote tickers excluded):
- 3 tickers had close-to-close returns >= +20%.
- 12 tickers had an intraday high >= +20% versus the previous day's close. This is a separate intraday excursion label, not a close-to-close event.

| Massive ticker | Prior close (Dec 10) | Close (Dec 11) | Close-to-close | Trades (Dec 11) |
|---|---:|---:|---:|---:|
| X:PONKEUSD | 0.01093 | 0.01871 | +71.1802% | 5,885 |
| X:00USD | 0.00141137 | 0.002242 | +58.8527% | 1,867 |
| X:ZEXUSD | 0.00061 | 0.00081 | +32.7869% | 8 |

These are Massive-only candidates, not independently confirmed events. Binance Spot kline requests for PONKEUSDT, 00USDT and ZEXUSDT returned invalid-symbol errors. USDⓈ-M returned no trading volume/trades and a static placeholder-like PONKEUSDT price series; 00USDT and ZEXUSDT returned invalid-symbol errors. Thus no Binance confirmation is claimed. ZEX is additionally low-activity (8 reported transactions in the Massive grouped record). The Binance response does not prove the assets do not trade elsewhere or that the Massive data is erroneous; it only means these requested Binance symbol mappings did not yield corroborating active market data.

## Market-family and volume controls
- Spot, USDⓈ-M and COIN-M remain separate.
- Binance Spot kline tuple includes base-asset volume, quote-asset volume and trade count.
- Binance USDⓈ-M tuple includes contract volume and quote-asset volume; COIN-M uses different base-asset volume semantics. These must not be summed or compared as identical units.
- Massive grouped response provides ticker, OHLC, reported volume, VWAP, millisecond end timestamp and transaction count. Its reported volume is not converted to USD notional here because the endpoint field's units are not sufficiently harmonized with Binance quote-volume fields.
- Binance daily candles requested with UTC timezone; open/close timestamps are milliseconds. Binance public Spot archive documentation notes a microsecond timestamp change for Spot data from 2025-01-01 onward; that archive convention must not be silently applied to these REST responses.
- No spread, order-book depth, slippage, point-in-time listing history or independent venue audit was completed.

## Hypotheses and evidence
- HYP-2026-001 (social attention preceding crypto volatility): remains proposed, E0; no social data or test in this run.
- HYP-2026-002 candidate (provider construction/venue differences can materially alter close-to-close event labels): E0, newly formulated; today's BTC divergence motivates a falsifiable test but does not establish its cause.
- Today's descriptive observations are E2 only. No prediction, causality, or executable strategy claim is made.
- Survivorship, look-ahead, leakage, overfitting, multiple testing, liquidity, spread, slippage and regime robustness remain open controls.

## Sources and access
- Binance Spot REST API / Klines: https://github.com/binance/binance-spot-api-docs/blob/master/rest-api.md — official docs; kline open time, UTC timezone default, base volume, quote asset volume, trade count. Accessed 2026-12-12; page publication date not specified.
- Binance public data: https://github.com/binance/binance-public-data — official archive schema; Spot archive timestamps are microseconds from 2025-01-01, USD-M and COIN-M volume columns differ. Accessed 2026-12-12; page publication date not specified.
- Binance USDⓈ-M market data: https://developers.binance.info/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data — official kline schema and quote volume. Accessed 2026-12-12; page publication date not specified.
- Massive grouped crypto daily summary: https://massive.com/docs/rest/crypto/aggregates/daily-market-summary — endpoint returns daily OHLC, reported volume, VWAP, transaction count and millisecond end timestamp; plan access and history limits vary. Accessed 2026-12-12; page publication date not specified.
- Raw API outputs were analyzed in-session and not copied wholesale into GitHub. Provider terms and data redistribution rights remain subject to the account's applicable plan and provider terms; no raw vendor dataset was republished.

## Project integrity
- README, CHANGELOG, research architecture, metadata conventions, source registry, hypothesis register and experiment plan were inspected.
- No dedicated docs/RESEARCH_ROADMAP.md was present in the inspected docs directory; RESEARCH_ARCHITECTURE.md exists but is not a dated research roadmap.
- CHANGELOG contains Momentum Radar material and reports include cross-project material. No cross-project files were edited, moved, deleted or integrated. This is an archive-governance issue requiring a separate approved curation plan.
- ChatGPT Ads Manager returned no accessible accounts; this is not evidence that the user has no account.
- Gmail was not accessed because no specific MSI-related email was designated.
- No paid access, credentials, permissions, external publication, trade or order was initiated.

## Next priority
1. Reconcile Massive X:BTCUSD versus Binance BTC product feeds across a longer overlapping period and, where available, trade/venue-level evidence.
2. Establish point-in-time symbol identity/listing checks before promoting PONKE, 00 or ZEX from candidate status.
3. Add an explicit MSI-only roadmap and propose an archive separation plan without altering Momentum Radar or OKX artifacts.
