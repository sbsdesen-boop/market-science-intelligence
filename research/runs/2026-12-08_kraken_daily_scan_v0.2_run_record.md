# Momentum Radar — Kraken Daily Scan v0.2 Run Record

**Status:** Local run completed; manifest inspected; candidate/features CSVs pending independent inspection  
**Scanner:** `scripts/research/momentum_radar_kraken_daily_scan_v0_2.py`  
**Version:** `0.2.0`  
**Run output directory:** `E:\\Kripto_Projeleri\\Momentum_Radar\\KrakenPilot\\Momentum_Scan_v0_2`  
**Completed UTC:** `2026-12-08T13:17:03.471156Z`

## Execution summary

The user supplied the PowerShell run summary and subsequently uploaded `scan_manifest.json`. The manifest was inspected and its counters match the console output.

| Metric | Result |
|---|---:|
| Archive members | 12,352 |
| Daily files found | 1,758 |
| Files processed | 1,758 |
| Files failed | 0 |
| Rows read / valid | 1,686,086 / 1,686,086 |
| Malformed rows | 0 |
| Invalid rows | 0 |
| Duplicate timestamps | 0 |
| Non-monotonic rows | 0 |
| Gaps over one day | 17,263 |
| Estimated missing daily slots | 37,395 |
| Candidate rows | 1,497,246 |

## Source identity check

- Manifest source ZIP SHA-256: `bc273e9027470b07d790a7fa4df9bb43f0dfc527c20c6ecae48402e123e7b1c7`
- Previously recorded Kraken archive SHA-256: `bc273e9027470b07d790a7fa4df9bb43f0dfc527c20c6ecae48402e123e7b1c7`
- **Result:** Exact match.
- Manifest reports `source_modified: false`.
- Timestamp interpretation: Unix seconds, UTC.
- Market subtype remains unconfirmed; filename-derived symbols are not canonical instrument identities.

## Interpretation and limitations

1. The local scan completed across all 1,758 daily files found in this archive, with zero file-level failures.
2. The manifest's structural counters report no malformed/invalid rows, duplicate timestamps, or non-monotonic rows.
3. There are substantial temporal gaps. Missing candles remain unfilled; the estimated 37,395 missing daily slots are not interpreted as confirmed exchange non-trading or archive-loss causes.
4. `candidate_rows` is **not** a count of independent momentum events. A row is included when one or more exploratory flags are true. Overlap is expected and must be decomposed by flag and grouped into distinct episodes before case counting.
5. The scan does not establish full-market coverage. It covers only the 1,758 daily files present in this archive.
6. No event, signal, strategy, or trading conclusion is validated by these counters alone.

## Required next validation

Obtain and inspect `candidate_events.csv` and, if needed, `daily_features.csv`. Decompose counts by each flag, calculate flag intersections, inspect timestamp and symbol distributions, group adjacent candidate rows into episodes, and verify selected UTC close-to-close returns directly against raw OHLCV. Review scanner implementation details alongside the output, including the fixed RVOL flag field name despite a configurable threshold. Do not proceed to multi-timeframe case studies until this daily candidate set passes validation.

**Evidence grade:** Execution summary corroborated by uploaded manifest; source archive identity hash matches prior record. Candidate classifications and price-event validity remain unvalidated pending CSV inspection.