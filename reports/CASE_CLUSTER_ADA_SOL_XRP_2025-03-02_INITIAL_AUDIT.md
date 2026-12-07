# Momentum Radar — 2025-03-02 ADA / SOL / XRP event cluster (initial audit)

**Research date:** 2026-12-07  
**Primary source used:** Binance Spot REST klines  
**Market:** Spot USDT  
**All timestamps:** UTC  
**Daily rule:** close(t) / close(t-1) - 1 >= 20%

## Executive finding

ADAUSDT, SOLUSDT and XRPUSDT each independently meet the UTC daily close-to-close +20% rule on 2025-03-02. This is one synchronized cross-asset market episode containing three qualifying symbol-day records, not three unrelated market-wide events. Adjacent qualifying days are not present for these three symbols in this sample, so each symbol's qualifying day is a one-day event under the current provisional clustering rule.

## Daily close verification (Binance Spot)

| Symbol | 2025-03-01 close | 2025-03-02 close | Close-to-close return | 2025-03-03 close | 2025-03-03 return |
|---|---:|---:|---:|---:|---:|
| ADAUSDT | 0.6593 | 1.1350 | +72.1523% | 0.8578 | -24.416% |
| SOLUSDT | 143.66 | 178.71 | +24.3979% | 142.16 | -20.457% |
| XRPUSDT | 2.1916 | 2.9396 | +34.1303% | 2.3873 | -18.786% |

The 2025-03-02 open-to-close daily returns are consistent with the close-to-close calculations because the 2025-03-02 UTC open matches the previous UTC daily close to the displayed precision.

## 1h volume and intraday range

| Symbol | 2025-03-02 high | 2025-03-02 low | Base volume | 1h rows |
|---|---:|---:|---:|---:|
| ADAUSDT | 1.1488 | 0.6450 | 1,462,027,409.9 ADA | 24 |
| SOLUSDT | 179.85 | 140.04 | 13,474,639.846 SOL | 24 |
| XRPUSDT | 2.9990 | 2.1735 | 806,955,619 XRP | 24 |

All three 15m requests returned 96 bars for the event day. Their highest recorded 15m high occurred at 2025-03-02 16:30 UTC:
- ADAUSDT: 1.1488
- SOLUSDT: 179.85
- XRPUSDT: 2.9990

This synchronized peak time is an observed feature, not proof of a common cause. The 15m and 1h data are from the same venue and API family as the daily data, so they are temporal-resolution checks, not independent source corroboration.

## Immediate post-event reversal

All three assets had a negative UTC close-to-close return on 2025-03-03:
- ADA: -24.416%
- SOL: -20.457%
- XRP: -18.786%

This is an important post-event giveback observation. It does not establish whether the episode was a failed breakout, news repricing, liquidation cascade or other mechanism.

## Provisional episode grouping

- **Symbol-level event records:** 3 (ADA, SOL, XRP on 2025-03-02).
- **Cross-asset episode:** 1 synchronized episode, provisional window 2025-03-02 UTC.
- **Adjacent qualifying-day extension:** none for these three in the sampled daily series.
- **Confidence:** Binance-source confirmed mechanically; not yet cross-venue independently corroborated.

## Evidence classification

**Confirmed from Binance API responses in this run**
- Daily close-to-close returns meet the >=20% threshold for all three symbols.
- 24 hourly and 96 quarter-hour bars were returned for each event day.
- All three assets show a negative following UTC daily return.
- Event-day 15m high timestamps align at 16:30 UTC.

**Hypotheses to test**
- A common market-wide catalyst or correlated positioning may explain synchronization.
- Volume expansion and order-flow imbalance may have preceded the move.
- The sharp next-day retracement may indicate a transient repricing or crowded momentum episode.

**Not established / data gaps**
- Kraken cross-venue replication has not yet been run on the corresponding local archive files in this execution environment.
- No news/social catalyst has been established.
- No pre-event 24h/6h/1h/15m/5m indicator panel, order-book state or liquidation data has been measured.
- No independent reviewer has signed off this event.
- The API responses were analyzed in-session; immutable raw response files and SHA-256 manifests have not yet been committed.

## Data-use and storage boundaries

Kraken Support ticket #23755644 (6 Dec 2026) supplied by the project owner states that personal-use programmatic collection, storage, analysis and AI/ML use are allowed, with no licence or written approval required, provided underlying data is not sold, redistributed, sublicensed, published as a data service or otherwise made available to third parties. Respect Kraken API limits and applicable terms.

Binance Vision Dataset Terms v1.0 (26 Aug 2026) permit individual personal non-production historical research/backtesting under non-commercial conditions and CC BY-NC-SA 4.0. They prohibit commercial use and hosting/redistributing raw datasets or derivative historical data feeds. Therefore Vision can be acquired and used in the private local research workspace; do not upload raw Vision archives or restricted derivative feeds to this public GitHub repository. Attribute Binance Vision in internal manifests and preserve the applicable licence notices. The project must remain private personal non-production research for this source.

## Next work

1. Retrieve the corresponding Kraken ADA/USD, SOL/USD and XRP/USD 1440-minute and intraday files from the already downloaded local archive, preserving USD quote identity; verify file availability and gaps.
2. Compare the 2025-03-01 to 2025-03-03 Kraken UTC closes and intraday ranges with Binance USDT observations without mixing quote instruments.
3. For Binance Vision, download only the matching Spot klines for ADAUSDT, SOLUSDT and XRPUSDT into the private local workspace, retain archive checksum and terms version, then compare archive rows against REST.
4. Acquire 15m/1h pre-event baselines and compute RVOL, EMA, RSI, MACD and ATR using strictly pre-event data.
5. Add catalyst research only after establishing exact UTC event windows; treat temporal overlap as hypothesis, not causality.
6. Assign a distinct validation reviewer after raw files, hashes and calculation script are available.

## Source links
- Binance Vision Dataset Terms: https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md
- Binance Public Data README: https://github.com/binance/binance-public-data/blob/master/README.md
- Binance Vision clarification issue #502: https://github.com/binance/binance-public-data/issues/502


## Independent-source daily cross-check (Binance Spot REST vs Massive Crypto aggregates)

**Cross-check run:** 2026-12-07  
**Event date:** 2025-03-02 UTC  
**Binance instrument identity:** Spot USDT pairs, UTC daily klines (`timeZone=0`)  
**Massive instrument identity:** aggregated crypto USD tickers (`X:ADAUSD`, `X:SOLUSD`, `X:XRPUSD`, `X:BTCUSD`), Custom Bars endpoint `/v2/aggs/ticker/{ticker}/range/1/day/2025-03-01/2025-03-04`, `adjusted=false`, ascending timestamp.

| Asset | Binance 2025-03-01 close | Binance 2025-03-02 close | Binance return | Massive 2025-03-01 close | Massive 2025-03-02 close | Massive return | Return difference (Binance − Massive) |
|---|---:|---:|---:|---:|---:|---:|---:|
| ADA | 0.6593 USDT | 1.1350 USDT | +72.1523% | 0.6588 USD | 1.1356 USD | +72.3740% | -0.2217 pp |
| SOL | 143.66 USDT | 178.71 USDT | +24.3979% | 143.59 USD | 178.72 USD | +24.4655% | -0.0676 pp |
| XRP | 2.1916 USDT | 2.9396 USDT | +34.1303% | 2.1911 USD | 2.9398 USD | +34.1701% | -0.0397 pp |
| BTC (market control) | 86,064.53 USDT | 94,270.00 USDT | +9.5341% | 86,018.76 USD | 94,265.48 USD | +9.5871% | -0.0530 pp |

| Asset | Binance 2025-03-03 close | Binance next-day return | Massive 2025-03-03 close | Massive next-day return |
|---|---:|---:|---:|---:|
| ADA | 0.8578 USDT | -24.4229% | 0.8571 USD | -24.5245% |
| SOL | 142.16 USDT | -20.4521% | 142.05 USD | -20.5181% |
| XRP | 2.3873 USDT | -18.7883% | 2.3858 USD | -18.8448% |
| BTC | 86,220.61 USDT | -8.5387% | 86,161.10 USD | -8.5974% |

**Interpretation**
- The three altcoin event-day classifications replicate across the two independently queried data sources and distinct quote instruments. All three remain above the +20% UTC close-to-close criterion in both sources.
- The next UTC day is negative in both sources for all three assets; the large giveback is also replicated.
- Return differences are small in this sample (0.0397–0.2217 percentage points for the three altcoins). This is cross-source corroboration of the daily event label, not proof that the venues have identical prices or coverage.
- BTC rose about 9.5% on the same day in both sources. This supports a broad-market risk-on context in this small cluster, but does not establish that BTC caused the altcoin moves.
- Binance's returned daily `quote volume` is denominated in USDT; Massive's aggregate `v` field is base-asset volume for these crypto bars. Do **not** compare those volume figures as if they shared units or venue coverage. Binance's OHLCV is Binance Spot; Massive's aggregated crypto bars are a separate aggregated-source product.
- The Massive response supplied one daily bar per UTC timestamp for each requested ticker. The first timestamp (2025-03-01 00:00 UTC) is the prior-day baseline; the second (2025-03-02 00:00 UTC) is the event day; the third is the immediate post-event day. The fourth returned row is 2025-03-04 and was not used in the table above.

**Evidence status:** Daily close-to-close event labels now have two-source replication (Binance Spot USDT and Massive aggregated USD). Intraday timing, volume semantics, 15m/1h pre-event signal behavior, and catalyst attribution remain separate work items. No claim is made that this is a full-market scan.

