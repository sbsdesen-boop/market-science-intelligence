# Kraken R2 — Daily OHLCVT audit

- Run date: 2026-12-08
- Evidence: user-executed local run; values transcribed from console output
- Archive: `Kraken_OHLCVT_Full.zip`
- Archive SHA-256: `bc273e9027470b07d790a7fa4df9bb43f0dfc527c20c6ecae48402e123e7b1c7`
- Source archive modified: **false**

## Result

**R2 file-level checks: PASS for 1,758 / 1,758 daily files.**

| Metric | Result |
|---|---:|
| Daily files found / scanned | 1,758 / 1,758 |
| Total rows | 1,686,086 |
| Duplicate timestamps | 0 |
| Non-monotonic steps | 0 |
| Gaps greater than one day | 17,263 |
| Estimated missing daily slots | 37,395 |
| UTC-midnight alignment flags | 0 |
| Malformed rows | 0 |
| Invalid numeric / timestamp rows | 0 |
| OHLC violations | 0 |
| Negative volume rows | 0 |
| Invalid trade-count rows | 0 |
| Elapsed time | 30.25 s |

## Interpretation and limitations

All 1,758 scanned files passed the implemented structural and value checks. This is **not** proof of complete market coverage or continuous history. The 17,263 gaps and estimated 37,395 missing daily slots are material coverage findings. They must be investigated against listing/delisting lifecycle, archive semantics, and possible omission of no-trade intervals; do not automatically classify them as corruption or fill them synthetically.

All observed timestamps aligned to UTC midnight. No duplicates, ordering faults, malformed rows, invalid numeric/timestamp rows, OHLC violations, negative volumes, or invalid trade counts were reported.

Scope is limited to ZIP members matching `*_1440.csv`. No independent source cross-check or full-market completeness claim is made.

**Artifact provenance:** this record is based on the console output pasted by the user. The generated local files `kraken_r2_daily_summary.json` and `kraken_r2_daily_file_audit.csv` have not yet been uploaded; therefore per-symbol gap attribution is pending.
