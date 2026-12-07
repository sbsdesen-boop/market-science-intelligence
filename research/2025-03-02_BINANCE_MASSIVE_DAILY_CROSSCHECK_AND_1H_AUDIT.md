# 2025-03-02 ADA / SOL / XRP / BTC — Binance Spot and Massive Daily Cross-Source Audit

**Research date:** 2026-12-07 UTC  
**Event date:** 2025-03-02 UTC  
**Status:** Initial verified daily-return cross-source check plus bounded Binance 1h inspection. Not a full-market scan and not a complete early-warning replay.

## 1. Question

Did the 2025-03-02 move in ADA, SOL and XRP satisfy the project's historical daily UTC close-to-close >=20% event label, how did BTC compare, and do two different market-data sources reproduce the daily return magnitudes?

## 2. Data and provenance

### Binance Spot

- Connector: Binance Spot Kline/Candlestick data.
- Market: Spot; quote asset USDT.
- Daily interval: `1d`, timezone `0` (UTC).
- Hourly interval: `1h`, timezone `0` (UTC).
- Symbols: BTCUSDT, ADAUSDT, SOLUSDT, XRPUSDT.
- Daily rows retrieved: 4 per symbol, covering 2025-03-01 through 2025-03-04.
- Hourly rows retrieved: 25 per symbol, with 24 event-day candles plus the 2025-03-03 00:00 UTC boundary candle because the end-time boundary was inclusive.
- Binance Kline field 5 was used as base-asset volume; field 7 is quote-asset volume and was not substituted for it.
- Raw exchange fields were returned by the connector; calculations below are derived from the displayed OHLCV values.

### Massive Crypto Aggregates

- Connector: Massive Custom Bars (OHLC), crypto.
- Tickers: X:BTCUSD, X:ADAUSD, X:SOLUSD, X:XRPUSD.
- Endpoint family: `/v2/aggs/ticker/{cryptoTicker}/range/1/day/2025-03-01/2025-03-04`.
- Interval: 1 day; returned four daily bars per ticker.
- Massive's USD crypto aggregates are a different data product from Binance Spot USDT candles. They are a cross-source check, not a same-venue or same-quote comparison.
- Massive volume values are not mixed with Binance base-asset volume.

## 3. UTC daily close-to-close results

Return formula: `(UTC close on 2025-03-02 / UTC close on 2025-03-01 - 1) × 100`.

| Asset | Binance 1 Mar close | Binance 2 Mar close | Binance daily return | Massive 1 Mar close | Massive 2 Mar close | Massive daily return | Difference |
|---|---:|---:|---:|---:|---:|---:|---:|
| ADA | 0.6593 | 1.1350 | +72.1523% | 0.6588 | 1.1356 | +72.3740% | +0.2217 pp |
| SOL | 143.66 | 178.71 | +24.3979% | 143.59 | 178.72 | +24.4655% | +0.0676 pp |
| XRP | 2.1916 | 2.9396 | +34.1303% | 2.1911 | 2.9398 | +34.1701% | +0.0397 pp |
| BTC | 86,064.53 | 94,270.00 | +9.5341% | 86,018.76 | 94,265.48 | +9.5871% | +0.0530 pp |

**Verified within this bounded sample:** ADA, SOL and XRP each meet the project's >=20% UTC daily close-to-close label on 2025-03-02. BTC does not. The two data products reproduce the daily return magnitudes closely in this sample, with maximum absolute return difference 0.2217 percentage points (ADA).

This is not a claim that Binance and Massive have identical source construction, quote currency, volume semantics, or market coverage.

## 4. Binance 1h impulse window

The sharpest shared hourly expansion in this sample is visible in the 15:00 UTC candle, following the 14:00 UTC candle.

| Asset | 14:00 candle close | 15:00 candle close | 15:00 close-to-close change | 14:00 base volume | 15:00 base volume | 15:00 / 14:00 volume |
|---|---:|---:|---:|---:|---:|---:|
| ADA | 0.6476 | 0.8659 | +33.7091% | 5,132,259.5 ADA | 323,928,133.5 ADA | 63.12x |
| SOL | 140.76 | 157.46 | +11.8642% | 164,896.887 SOL | 3,104,844.918 SOL | 18.83x |
| XRP | 2.2263 | 2.5984 | +16.7138% | 9,012,887 XRP | 197,134,385 XRP | 21.87x |
| BTC | 85,107.45 | 87,427.99 | +2.7266% | 1,406.02942 BTC | 7,619.50810 BTC | 5.42x |

The following 16:00 UTC candle continued the move:

| Asset | 15:00 close | 16:00 close | 16:00 close-to-close change |
|---|---:|---:|---:|
| ADA | 0.8659 | 1.0371 | +19.7713% |
| SOL | 157.46 | 172.13 | +9.3167% |
| XRP | 2.5984 | 2.8483 | +9.6175% |
| BTC | 87,427.99 | 91,200.00 | +4.3144% |

**Important interpretation:** the volume ratios above compare one hourly candle with the immediately preceding hourly candle. They are not RVOL, not normalized for time-of-day, and not a validated detection threshold. The 1h view identifies the expansion window but does not yet show whether a usable candidate could have been detected 24h, 6h, 1h, 15m or 5m before the move.

## 5. Post-event reversal

Close-to-close returns measured from the 2025-03-02 event-day close:

| Asset | Binance 3 Mar close | Binance +24h | Massive 3 Mar close | Massive +24h | Binance 4 Mar close | Binance +48h | Massive 4 Mar close | Massive +48h |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ADA | 0.8578 | -24.4229% | 0.8571 | -24.5245% | 0.9409 | -17.1013% | 0.9408 | -17.1539% |
| SOL | 142.16 | -20.4521% | 142.05 | -20.5181% | 144.79 | -18.9805% | 144.78 | -18.9906% |
| XRP | 2.3873 | -18.7883% | 2.3858 | -18.8448% | 2.4543 | -16.5090% | 2.4537 | -16.5351% |
| BTC | 86,220.61 | -8.5387% | 86,161.10 | -8.5974% | 87,281.98 | -7.4128% | 87,250.00 | -7.4423% |

The three altcoins show a sharp next-day retracement in both data products. This makes the event a useful positive case for large-move detection and a negative/control case for exit-risk timing. It does not prove that a specific exit rule would have avoided the retracement; that requires chronological intraday replay with a predeclared rule and cost assumptions.

## 6. News / event context

Contemporaneous reporting on 2025-03-02 records President Trump's posts about a proposed U.S. Crypto Strategic Reserve naming XRP, SOL and ADA, with BTC and ETH mentioned in a follow-up. The reporting describes a broad market rally and notes the named tokens' strong response. See:
- Washington Post, 2025-03-02: https://www.washingtonpost.com/business/2025/03/02/trump-crypto-reserve-announcement/
- Axios, 2025-03-02: https://www.axios.com/2025/03/02/trump-crypto-reserve-xrp-ada-sol
- The Block, 2025-03-02: https://www.theblock.co/news/markets/2025-03-02-ada-xrp-and-trump-score-largest-daily-gains-as-strategic-reserve-announcement-boosts-crypto-market
- CoinDesk, 2025-03-04, reporting on the subsequent reversal: https://www.coindesk.com/markets/2025/03/04/ada-xrp-sol-dive-21-to-reverse-all-gains-from-trump-s-strategic-reserve-plans

The timing and asset selection make the announcement a plausible catalyst candidate. This note does not establish causality or identify the exact first public-information timestamp relative to the 15:00 UTC Binance candle. A later event study must timestamp the primary posts and compare with exchange trades/candles before drawing stronger conclusions.

## 7. Research conclusions

### Confirmed in this bounded data pull
1. Binance Spot UTC daily close-to-close returns for ADA, SOL and XRP on 2025-03-02 exceed +20%; BTC is +9.5341%.
2. Massive USD aggregate daily returns closely reproduce those four return magnitudes; largest difference is 0.2217 pp for ADA.
3. Binance 1h candles show a common expansion beginning in the 15:00 UTC candle, with large single-hour base-volume expansion relative to the preceding hour.
4. ADA, SOL and XRP retraced materially over the next 24h in both sources.

### Hypotheses to test, not conclusions
1. A common early movement signature may be visible in relative volume, range expansion and BTC-relative strength before the 15:00 UTC impulse.
2. The post-impulse structure may have offered measurable weakening/exit-risk cues before the 3 March daily close.
3. Asset-specific thresholds or volatility normalization may be needed; ADA's impulse was much larger than BTC's.

### Unknown / missing
1. No 5m or 15m candles have been pulled for this event in this audit.
2. No time-of-day adjusted RVOL baseline has been calculated.
3. No order-book spread, depth, queue position, fees or latency replay has been performed.
4. No pre-event 24h/6h/1h/15m/5m feature matrix or chronological candidate-vs-control replay exists yet.
5. Massive aggregates and Binance Spot candles have different quote currency and source construction; volume comparisons across them are intentionally omitted.
6. News is not proven to be the sole or causal driver.

## 8. Next research operation

Use Binance Spot 5m/15m candles from 2025-03-01 00:00 UTC through 2025-03-04 00:00 UTC for BTCUSDT, ADAUSDT, SOLUSDT and XRPUSDT. Build:
- rolling, time-of-day-adjusted base-volume and quote-volume baselines;
- realized volatility and range expansion;
- BTC-relative returns and market breadth;
- first-detection delay under a preregistered candidate framework;
- exit-risk and re-entry replay, including false positives and cost sensitivity.

Keep the historical >=20% event label separate from the continuous movement-candidate detector.
