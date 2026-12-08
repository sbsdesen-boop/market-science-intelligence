# Momentum Radar — Kraken Daily Scan v0.2 Run Record

**Status:** User-executed run reported; outputs pending independent inspection  
**Scanner:** `scripts/research/momentum_radar_kraken_daily_scan_v0_2.py`  
**Version:** `0.2.0`  
**Run output directory:** `E:\\Kripto_Projeleri\\Momentum_Radar\\KrakenPilot\\Momentum_Scan_v0_2`  
**Run date:** 2026-12-08 (conversation record date; exact execution timestamp not supplied)

## Reported execution summary

The following figures were pasted by the user from the local PowerShell run. They have not yet been independently checked against the generated manifest or CSV outputs.

| Metric | Reported result |
|---|---:|
| Daily files found | 1,758 |
| Files processed | 1,758 |
| Files failed | 0 |
| Valid rows | 1,686,086 |
| Malformed rows | 0 |
| Invalid rows | 0 |
| Duplicate timestamps | 0 |
| Non-monotonic rows | 0 |
| Gaps over one day | 17,263 |
| Estimated missing daily slots | 37,395 |
| Candidate rows | 1,497,246 |

## Interpretation and limitations

1. File-level execution completed without reported file errors.
2. Structural counters reported no malformed/invalid rows, duplicate timestamps, or non-monotonic rows.
3. The archive contains substantial temporal gaps. No missing candles should be synthesized or filled.
4. `candidate_rows` is **not** a count of independent momentum events. A row is included when one or more exploratory flags are true (calendar daily return threshold, prior-volume RVOL, prior-high breakout, or ATR percentage). Overlap is possible and must be decomposed by flag and event grouping before case counting.
5. No full-market coverage claim follows from this run. The 1,758 files represent the available scanned archive subset only.
6. No event, signal, strategy, or trading conclusion is validated by these summary counters alone.

## Required next validation

Obtain and inspect `scan_manifest.json` and `candidate_events.csv`. First verify source ZIP SHA-256, completion metadata, per-flag counts, candidate overlap, timestamp distribution, symbol distribution, and representative rows. Then group candidate rows into distinct episodes and validate UTC daily close-to-close returns from raw OHLCV. Do not proceed to multi-timeframe case studies until the daily candidate set has passed this review.

**Evidence grade:** User-reported execution summary; output artifacts not yet inspected.