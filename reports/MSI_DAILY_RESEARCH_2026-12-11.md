# MSI daily research — 2026-12-11

## Run metadata

- Access/retrieval time: 2026-12-11 approximately 05:08 UTC.
- Event window: completed UTC daily bars for 2026-12-09 → 2026-12-10. The 2026-12-11 Binance candle was still open at retrieval and was excluded.
- Scope: Binance BTCUSDT Spot, USDⓈ-M BTCUSDT and COIN-M BTCUSD_PERP; Binance Spot and USDⓈ-M candidate pairs WOOUSDT, UMAUSDT, SYNUSDT; Massive grouped crypto USD-pair rows for 2026-12-09 and 2026-12-10.
- This is a bounded provider-returned sample, not a complete exchange or market census.

## 1. Cross-provider large-move candidates

Massive grouped endpoint:
GET https://api.massive.com/v2/aggs/grouped/locale/global/market/crypto/{date}
Retrieved dates 2026-12-09 and 2026-12-10 with adjusted=false.

- 2026-12-09: 376 rows.
- 2026-12-10: 378 rows.
- Matched ticker keys: 375.
- Close-to-close returns >=20% among matched Massive ticker keys: 3.
- No matched ticker showed a close-to-close return <=-20%.

| Asset / pair | Massive close 9 Dec → 10 Dec | Massive return | Massive 10 Dec trades | Binance Spot close 9 Dec → 10 Dec | Spot return | Binance USDⓈ-M return |
|---|---:|---:|---:|---:|---:|---:|
| WOO / X:WOOUSD, WOOUSDT | 0.009666 → 0.013085 USD | +35.3714% | 1,033 | 0.00969 → 0.01317 USDT | +35.9133% | +36.0248% |
| UMA / X:UMAUSD, UMAUSDT | 0.19418 → 0.25060 USD | +29.0555% | 12,068 | 0.19400 → 0.24800 USDT | +27.8351% | +26.6324% |
| SYN / X:SYNUSD, SYNUSDT | 0.06500 → 0.07910 USD | +21.6923% | 3,658 | 0.06500 → 0.07884 USDT | +21.2923% | +21.3054% |

### Interpretation

All three candidates pass a second-provider close-to-close threshold check in Binance Spot and also have matching USDⓈ-M daily close movements above +20%. These are **cross-provider and cross-market-family supported large-move observations**, not yet E3 controlled findings or a full historical case certification. USD and USDT prices are not treated as identical. Spot, USDⓈ-M and Massive volume/trade counts are kept separate.

Binance Spot daily quote-asset volumes and trade counts for 10 Dec:
- WOOUSDT: 3,424,306.518506 USDT; 37,896 trades.
- UMAUSDT: 9,935,258.132100 USDT; 127,498 trades.
- SYNUSDT: 8,522,603.492792 USDT; 134,082 trades.

Binance USDⓈ-M quote-volume and trade counts for 10 Dec:
- WOOUSDT: 55,643,751.58807 USDT; 467,626 trades.
- UMAUSDT: 315,135,775.19820 USDT; 3,112,872 trades.
- SYNUSDT: 46,905,637.36925 USDT; 881,161 trades.

These are exchange-reported quote-volume/notional fields and are not pooled across Spot and derivatives. The constructed WOOUSD_PERP COIN-M symbol probe returned an invalid-symbol error. No COIN-M mapping was validated for WOO, UMA or SYN; no broader COIN-M absence claim is made.

**Evidence level: E2.** Multiple provider/matching-market observations support the descriptive daily move label. No independent third venue, full event lineage, cost-adjusted executable replay, spread/depth or slippage analysis was completed. The sample does not establish prediction, causation or profitability.

## 2. BTC cross-provider control

Completed 2026-12-09 → 2026-12-10 UTC close-to-close returns:

| Feed | 9 Dec close | 10 Dec close | Return |
|---|---:|---:|---:|
| Binance Spot BTCUSDT | 50,433.05 USDT | 46,920.25 USDT | -6.9653% |
| Binance USDⓈ-M BTCUSDT | 50,403.80 USDT | 46,903.50 USDT | -6.9445% |
| Binance COIN-M BTCUSD_PERP | 50,407.60 USD | 46,857.80 USD | -7.0422% |
| Massive X:BTCUSD | 50,438.99 USD | 46,884.03 USD | -7.0480% |

All four feeds agree on the negative direction. This is a narrow BTC consistency check, not a market-wide inference.

## 3. Method and data semantics

- Daily labels use completed UTC daily OHLCV close-to-close bars, not rolling 24-hour ticker change.
- Binance Spot kline fields include base volume, quote-asset volume and trade count.
- USDⓈ-M quote volume is derivatives-market notional; it is not pooled with Spot.
- COIN-M volume fields use coin-margined contract accounting; the BTCUSD_PERP stream remains separate.
- Massive grouped rows provide OHLC, volume, VWAP, trade count and Unix-millisecond end timestamp. Its grouped global USD-pair result set is provider-returned coverage, not a completeness certificate for every venue or instrument.
- Binance API timestamps are milliseconds by default; Binance public archive documentation describes Spot, USDⓈ-M and COIN-M kline schemas separately. Check timestamp unit when combining REST and archive datasets.
- Candidate selection is based on observed outcomes for this descriptive audit only. It is not a pre-registered predictive test; no thresholds are being tuned or promoted as trading signals.

## 4. Primary sources, dates and access conditions

1. Binance Spot REST documentation: https://developers.binance.com/en/docs/products/spot/rest-api
   - Accessed 2026-12-11 approximately 05:08 UTC.
   - Documentation page publication/last-modified date not exposed in the retrieved view.
   - Public market-data endpoints are documented separately from signed account/trading endpoints. No account credentials were used.
2. Binance USDⓈ-M market-data documentation: https://developers.binance.info/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data
   - Accessed 2026-12-11 approximately 05:08 UTC.
   - Kline schema includes open/close times, quote asset volume and trade count.
3. Binance COIN-M market-data documentation: https://developers.binance.me/en/docs/catalog/core-trading-derivatives-trading-coin-m-futures/api/rest-api/market-data
   - Accessed 2026-12-11 approximately 05:08 UTC.
4. Binance public data schema: https://github.com/binance/binance-public-data
   - Accessed 2026-12-11 approximately 05:08 UTC.
   - Documents USD-M quote asset volume and COIN-M base asset volume as different columns.
5. Massive Crypto Daily Market Summary: https://massive.com/docs/rest/crypto/aggregates/daily-market-summary
   - Accessed 2026-12-11 approximately 05:08 UTC.
   - Documentation says included in Currencies Basic and Starter; Basic is end-of-day with 2 years of history and Starter offers real-time/all history. API connectivity alone does not grant redistribution rights. No raw payload was committed.

Publication dates are not inferred from access dates. Event dates refer to UTC daily bars, separate from retrieval timestamps.

## 5. Repository boundary audit — important governance finding

README states MSI is independent of Momentum Radar and OKX CryptoScalp Pro. However, the current MSI repository's root CHANGELOG begins with multiple Momentum Radar entries dated 2026-12-09, and the reports directory contains Momentum Radar-specific artifacts (including files named MOMENTUM_RADAR_*). The directory also contains a 2026-12-10 daily consolidation artifact with non-MSI project material.

This is a repository-content separation issue, not an authorization to inspect or modify the separate Momentum Radar project. No Momentum Radar or OKX source files, code, logs, parameters or archives were changed in this run. The mixed CHANGELOG and non-MSI reports were left untouched. A dedicated repository curation/migration plan is needed before moving or removing any existing material; no files were silently relocated or deleted.

The expected `docs/RESEARCH_ROADMAP.md` path returned NOT_FOUND. `docs/RESEARCH_ARCHITECTURE.md` and `docs/INITIAL_SOURCE_ACQUISITION_PLAN.md` exist; the former is an architecture document, not a dated, versioned research roadmap. The repository's roadmap/continuity location therefore needs explicit identification.

## 6. Hypotheses and limitations

- HYP-2026-001 (public social attention and subsequent crypto volatility) remains proposed, E0; no attention data were acquired or tested.
- Large-move observations above are descriptive E2 only.
- No look-ahead-safe predictive test, multiple-testing correction, survivorship-aware full universe, regime robustness, liquidity capacity, spread/depth or slippage analysis was performed.
- Cross-provider price differences remain measurable and may reflect venue coverage, quote basis and aggregation differences; no single cause is asserted.
- ChatGPT Ads Manager returned `no_accessible_accounts`; this means no account data were accessible through the connection, not that the user has no account.
- Gmail was not accessed because no MSI-specific email was designated for this run.

## 7. Next priority

1. Preserve the three cross-provider +20% observations as E2 event candidates with their separate market-family records.
2. Inspect whether the three instruments have stable asset identity and no redenomination/migration across the observation window.
3. Add order-book spread/depth and execution-cost diagnostics before discussing tradability.
4. Resolve the MSI-only roadmap path and prepare a human-reviewed repository separation plan; do not mutate the mixed historical files without explicit approval.

## Archive decision

This report records three cross-provider +20% observations (WOO, UMA, SYN) and the BTC negative-direction control. No hypothesis status was changed, no raw provider response was uploaded, and no Momentum Radar or OKX CryptoScalp Pro artifact was modified.
