# Momentum Radar — Daily crypto market research

**Observation:** 2026-12-08 09:51 UTC  
**Reference:** OKX official market rankings and accessible project archive (as stated in owner-supplied report)  
**Coverage:** Partial market scan  
**Activity:** Research only; no trading  
**Phase 0.3:** OPEN  
**Evidence status:** Snapshot observations reported by owner; raw market payloads/OHLCV and independent reproduction were not attached.

## 1. Archive continuity and scope

The owner reports reviewing the accessible roadmap, methodology, continuation record v0.8, and latest available daily candidate report. The latest accessible daily OKX report was dated 2026-12-02; no 2026-12-08 predecessor report was found. Therefore no scan is assumed for 2026-12-03 through 2026-12-07.

The stable methodology remains:
- UTC daily close-to-close return >= +20% is the primary historical event label.
- Rolling 24h and intraday movements are separate event classes.
- Spot, swaps and delivery futures are separate instrument universes.
- Data reliability precedes feature analysis and hypothesis testing.

The report's source references are document names/dates supplied by the owner. Their underlying files were not independently reopened as part of this record; do not treat this entry as a fresh audit of those documents.

## 2. Market-regime snapshot (reported)

| Metric | Reported value | Source qualification |
|---|---:|---|
| BTC price | $47.6K | OKX Spot snapshot |
| BTC dominance | 55.3% | External market indicator |
| Total market capitalization | $1.72T | External provider |
| Market 24h change | -0.84% | External provider |

Dominance was reported to vary approximately 52.6–55.3% across providers. These values are not consolidated into one definitive figure. The report suggests a weak broad market alongside selected positive movers, but BTC-relative strength was not calculated.

## 3. OKX Spot ranking snapshot

Owner-reported OKX Spot USDT Top Gainers snapshot:

| Asset | Price | Rolling 24h change | Turnover |
|---|---:|---:|---:|
| ZETA | $0.075 | +107.33% | $18.45M |
| ACE | $0.056 | +85.14% | $501.31K |
| APE | $0.044 | +22.34% | $1.77M |
| ZK | $0.0073 | +22.21% | $981.47K |
| GRVT | $0.12 | +21.39% | $1.18M |
| CP | $0.0045 | +16.82% | $1.22M |
| PONS | $0.11 | +15.46% | $5.78M |

Additional reported observations:
- ZETA and ACE show particularly strong rolling-24h moves.
- APE, ZK and GRVT are also above +20% on the rolling-24h ranking metric.
- CP and PONS are below +20%.
- NES appeared among losers at -10.25%; this is a continuation/update candidate for its existing record, not a new case.

These are ranking snapshots, not UTC daily close-to-close event validations. No raw OHLCV or timestamped Radar first-detection record was attached.

## 4. OKX USDT-margined derivatives snapshot

Owner-reported ranking:

| Contract | Rolling 24h change | Turnover | Reported class |
|---|---:|---:|---|
| ZETAUSDT | +66.17% | $72.43M | Strong move |
| EDENUSDT | +43.65% | $8.98M | Strong move |
| AZTECUSDT | +31.63% | $71.27M | Strong move |
| ZKUSDT | +25.40% | $9.98M | Strong move |
| HUSDT | +23.54% | $5.16M | Strong move |
| GRVTUSDT | +23.12% | $5.13M | Strong move |
| PIEVERSEUSDT | +17.87% | $250.86M | Developing |

Separate regional rankings reportedly showed:
- PONSUSD UM: approximately +15.39–18.37%.
- PIEVERSEUSD UM: approximately +16.72–16.90%.
- GRVTUSD UM: approximately +17.76–19.26%.
- XDPUSD UM: approximately +19.38–19.55%.

These regional/quote-specific observations are not pooled or averaged with the USDT ranking. The report identifies these as UM rankings, but does not independently classify every active SWAP and delivery FUTURES instrument. No complete SWAP/FUTURES scan is claimed.

## 5. Event classification and early-capture status

| Research class | Reported status |
|---|---|
| Confirmed early momentum | No verified candidate |
| Developing momentum | CP, PONS, PIEVERSE |
| Strong rolling-24h move | ZETA, ACE, APE, ZK, GRVT |
| UTC daily close-to-close >= +20% | No new verified case |
| Intraday >= +20% | No new raw-candle-verified case |
| Confirmed failed spike | No new verified case |

Rolling 24h, UTC daily close-to-close and intraday movement are not interchangeable.

**Early-capture verdict:** not demonstrated / cannot be verified. For ZETA and ACE, the report has no Radar first-detection timestamp, first-detection price, subsequent return from detection, or verified pre-breakout compression/RVOL evidence. Their current strength is not an early-capture success.

## 6. Existing case continuity

| Case | Reported observation | Handling |
|---|---|---|
| NES | Spot -10.25%; derivatives -15.20% | Update existing record after raw history check; do not create duplicate |
| ACE | Spot +85.14% | Match to prior ACE record; identity not resolved in this report |
| PONS | Spot +15.46%; derivatives approximately +14–18% | Update existing record |
| PIEVERSE | Derivatives +17.87% | Check prior record |
| INIT | No comparable new snapshot | No status change |
| SSV | No comparable new snapshot | No status change |
| MMT MR-001 | No new raw validation | Validation pending |
| IRYS MR-002 | No new raw validation | Validation pending |
| SENT | No new verification | False-positive/watch |
| YB | No new verification | Data mismatch/watch |
| WIN | No new verification | Watch |

ACE's previous case ID was not resolved in the supplied report; do not create an independent new case until matching is completed.

Failure/spike labels for MMT, BIGTIME, MOVE and BLUR are preserved. Without new time-series evidence, no success/failure performance metrics are changed.

## 7. Feature, catalyst and social evidence

The following were not measured or verified in this observation:
- Price compression, RVOL, volume acceleration, repeated resistance tests, sweep/reclaim, structure shift.
- 4h/1h/15m alignment and BTC-relative strength.
- Momentum decay, Volume Profile/POC, CVD/Delta.
- Order-book absorption.
- Time-series OI/funding (some ranking snapshots reportedly expose funding, but not a historical series).

No timestamp-matched primary catalyst was verified for ZETA, ACE, APE, ZK or GRVT. X, Reddit, Telegram and Discord raw streams were unavailable/not collected in this report. No social acceleration score is assigned. News-price temporal proximity alone would not establish causality.

No new accessible video/transcript material beyond existing MR-01–MR-18 modules was identified in this run, according to the supplied report; existing ideas are not relabeled as new discoveries.

## 8. Exit protection and post-event analysis

The snapshot does not support EMA slope, RSI, MACD, ATR or volume-based dynamic exit comparisons. MFE, MAE, giveback, momentum-decay lead time, fees and slippage-adjusted outcomes remain unmeasured. These require timestamped first-detection prices and raw candle series. No hypothetical net profit is calculated without fee/slippage assumptions.

## 9. Early-capture infrastructure status

No infrastructure progress is claimed relative to the 2026-12-02 report:
- Pre-breakout feature detection remains a hypothesis.
- Timestamped Radar detections remain missing.
- Raw data collection remains partial.
- Historical backtest has not started.
- False-positive/precision metrics are unmeasured.
- MFE/MAE framework is not yet operationalized.
- OOS/walk-forward validation has not started.

Two distinct workstreams remain:
- Phase 0.1: read-only integrity audit of the user's local SQLite collector database is pending; the local database was not accessible in this run.
- Phase 0.3: historical coverage and source validation continue. Kraken XBT/USD daily OHLCVT pilot checksum/manifest gate remains a pending task from the referenced v0.8 continuation record.

## 10. Next research queue

1. **NES first:** obtain OKX official history-candles for 5m, 15m, 1h and 4h; determine the actual historical price/volume window behind the prior rolling-24h candidate.
2. **ACE and ZETA next:** reconstruct movement start, pre-move compression and volume behavior using historical candles; link ACE to its prior case identity.
3. **Instrument coverage:** verify active instrument identifiers and contract types separately for Spot, SWAP and delivery FUTURES.
4. **Failed-case comparison:** evaluate MMT, BIGTIME, MOVE and BLUR with the same continuation/giveback methodology.

The report identifies NES history verification as the single immediate market-data priority; ACE and ZETA are the next comparison group.

## 11. Research decision and project boundary

- Methodology preserved.
- Early capture not proven.
- This is a partial market scan based on ranking snapshots, not a complete market scan.
- No new validated UTC daily +20% case, intraday +20% case, or failed-spike case is claimed.
- No trading or automated execution took place.
- No changes were made to OKX CryptoScalp Pro code, parameters, thresholds or logs; no integration was performed.

**Evidence caveat:** all ranking values in this document are transcribed from the owner-supplied 2026-12-08 daily report. Raw API payloads, retrieval URLs, exact instrument identifiers and OHLCV files were not attached here, so this entry is a provenance-preserving record, not an independent market-data reproduction.
