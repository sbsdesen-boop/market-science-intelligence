# Cross-Sectional Historical Market Scan — 2025-03-02

**Date recorded:** 2026-12-07  
**Source:** Massive Crypto Grouped Daily Aggregates  
**Endpoint:** /v2/aggs/grouped/locale/global/market/crypto/{date}  
**Dates:** 2025-03-01 and 2025-03-02  
**Timezone:** UTC daily aggregate window; returned end timestamps were 23:59:59.999 UTC  
**Status:** Broad cross-sectional screening; provider-specific universe, not entire crypto market

## Coverage and matching
- 488 rows returned for 2025-03-02 across symbols and quote currencies.
- 464 rows were X:*USD tickers in the date snapshot.
- 481 rows returned for 2025-03-01.
- 456 X:*USD tickers matched across both dates and were used for close-to-close calculations.
- Counts below apply only to those 456 matched USD-quoted tickers, not the entire crypto market.

## Close-to-close screen
Return = (2025-03-02 close / 2025-03-01 close - 1) × 100.
- 24 of 456 closed at least +20% close-to-close.
- 176 closed at least +10%.
- 347 closed at least +5%.
- 65 had an intraday high at least +20% above the prior day's close.
- 261 had an intraday high at least +10% above the prior day's close.
Intraday-high candidates remain separate from daily-close cases.

## Largest close-to-close observations
| Ticker | Close-to-close | Intraday high vs prior close | Trades |
|---|---:|---:|---:|
| SRMUSD | +74.55% | +141.82% | 3,858 |
| ADAUSD | +72.37% | +80.63% | 850,509 |
| SPECUSD | +37.73% | +40.62% | 242 |
| XRPUSD | +34.17% | +37.37% | 1,010,202 |
| YGGUSD | +32.43% | +45.95% | 728 |
| DEGENUSD | +30.38% | +34.93% | 10,188 |
| TRUMPUSD | +28.95% | +34.88% | 113,228 |
| MNDEUSD | +28.28% | +45.19% | 16,938 |
| IOTUSD | +26.59% | +49.89% | 4,965 |
| FWOGUSD | +26.40% | +41.62% | 9,916 |
| WIFUSD | +24.55% | +28.98% | 26,055 |
| MSOLUSD | +24.49% | +28.01% | 6,098 |
| SOLUSD | +24.47% | +26.38% | 701,730 |
| SPXUSD | +24.01% | +27.26% | 2,427 |
| RAYUSD | +23.76% | +32.09% | 1,521 |
| PRIMEUSD | +23.28% | +24.15% | 14,848 |
| CHEXUSD | +23.02% | +23.02% | 202 |
| JUSTICEUSD | +22.94% | +40.63% | 30 |
| WENUSD | +22.86% | +28.37% | 69 |
| ZEUSUSD | +22.61% | +33.57% | 2,374 |
| MANEKIUSD | +22.10% | +22.22% | 115 |
| FIDAUSD | +21.09% | +36.56% | 3,875 |
| LOCKINUSD | +20.74% | +31.17% | 665 |
| COTIUSD | +20.35% | +23.67% | 6,264 |

## Intraday-only / weakening candidates
- ABTUSD: close-to-close +17.15%, intraday high +55.01% vs prior close.
- AIRUSD: close-to-close +12.80%, intraday high +60.00%.
- AURORAUSD: close-to-close +11.18%, intraday high +47.89%.
- ALGOUSD: close-to-close +14.84%, intraday high +21.35%.
- BTCUSD: close-to-close +9.59%, intraday high +10.81%; broad-market comparator.
Daily bars cannot show the timing/order of excursion and retracement; intraday bars are needed for lifecycle classification.

## Cross-source comparison
Binance Spot results for 2025-03-02: ADA +72.15%, SOL +24.40%, XRP +34.13%.
Massive grouped USD aggregate: ADA +72.37%, SOL +24.47%, XRP +34.17%.
Direction and approximate magnitudes agree, but values differ. Venue aggregation, eligible trade sets, quote markets and methodology may explain differences. Sources are not interchangeable.

## Evidence classification
**Observed:** 456 matched USD tickers; 24 close-to-close >=20%; 65 intraday highs >=20% above prior close; large intraday excursion examples include ABT, AIR and AURORA.
**Hypotheses:** Broad cross-sectional snapshots can discover neglected cases; large intraday highs with modest closes may help study weakening and failed continuation.
**Not established:** Full-market coverage, independent replication for all rows, intraday paths for new candidates, causal catalysts, predictive edge or trading rules.

## Next steps
1. Retrieve intraday bars for diversified close-to-close cases and high-excursion/non-close cases (ABT, AIR, AURORA, ALGO).
2. Add low-return and negative-return controls from the same cross-section.
3. Compare venues only for exact matching pairs/timestamps; never merge quote currencies or volume semantics.
4. Deduplicate multi-day episodes before statistics.
5. Sample bull, bear, sideways and shock regimes from the historical archive.

## Data governance
Provider-derived aggregate summary for internal research. Preserve endpoint/date/source provenance. It does not replace the local Kraken/Binance archives. No raw Binance Vision data or derivatives committed. No OKX CryptoScalp Pro changes or integration.