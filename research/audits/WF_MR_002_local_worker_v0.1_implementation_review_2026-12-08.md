# WF-MR-002 local worker v0.1 — implementation review

**Scope:** Static inspection of the exact worker source bundled as `Momentum_Radar_WF_MR_002_Local_Workers_v0_1.zip`, compared with the supplied run summary.
**Evidence grade:** Source-code observations are confirmed; runtime outputs are operator-reported; no independent raw OHLCV recomputation in this review.
**Status:** REVIEWED — NOT INDEPENDENTLY VALIDATED.

## 1. Confirmed improvements over scanner v0.2

1. Each symbol's rows are sorted by timestamp before calculations.
2. Duplicate timestamps are counted and later duplicates are dropped.
3. Every non-24-hour interval starts a new segment.
4. EMA, RSI, ATR, RVOL and prior-high windows restart inside each segment.
5. Calendar returns require exact UTC timestamp predecessors within the segment.
6. Threshold labels are neutral (`flag_*_threshold`) rather than falsely hard-coded to default numeric values.
7. Manifest explicitly states that the validator is not independent and that the archive does not prove full market coverage.

These are source-code properties, not proof that the implementation is bug-free.

## 2. Important semantic interpretation

The candidate definition is an OR across five conditions: positive one-day return threshold; negative one-day return threshold; prior-20-observation RVOL threshold; close above prior-20-observation high; ATR percentage threshold.

The ATR condition measures volatility magnitude, not direction. RVOL measures relative activity, not direction. Therefore, a candidate day may be highly volatile or active without having directional momentum. The aggregate candidate count must never be described as a count of momentum events.

The operator-reported ratio is `1,473,037 / 1,686,086 = 87.36%` (rounded). This is a broad exploratory filter, not a performance result. The exact contribution and overlap of each flag remain unknown until `flag_row_counts_nonexclusive` is inspected.

## 3. Additional source-level limitations to test

### W-01 — Duplicate policy is lossy
Rows are sorted, then only the first row for a timestamp is retained. Duplicate count is recorded, but conflicting duplicate OHLCV values are not preserved in a quarantine output. If duplicate count is nonzero, the chosen row is dependent on archive order.

### W-02 — Parser validation is less strict than the earlier R2 archive audit
The worker checks numeric parseability, integer timestamps, OHLC relationships, nonnegative volume and trade count. It does not explicitly require positive OHLC prices or nonnegative timestamps. The earlier archive audit reported no such anomalies, but the parser contract should still encode these invariants.

### W-03 — Non-24-hour intervals are all treated as segment boundaries
This is conservative and prevents indicator state from crossing irregular intervals. It also means a sub-day timestamp irregularity splits the segment, while `gaps_over_one_day` only counts intervals greater than one day. The manifest does not separately count short/irregular intervals. Add a `non_86400_intervals` counter and preserve examples.

### W-04 — Warm-up values are emitted with explicit age, not suppressed
`warmup_observations` records the number of observations since segment start, but EMA values are present from the first row and ATR/RSI become available after their respective windows. Downstream analysis must apply a declared warm-up eligibility policy rather than treating every feature as equally mature.

### W-05 — Episode bridge rules include intervening non-candidate days
For bridge_1d and bridge_2d, pending non-candidate rows are included in the episode's `included_observation_count`, duration, and first-to-last close return. `candidate_day_count` remains the count of actual candidate days. This is a defensible clustering convention, but the output must not imply every included day itself passed a candidate flag.

### W-06 — Episode return is endpoint close-to-close, not path quality
`episode_close_return_pct` compares the first and last included closes. It does not measure MFE, MAE, maximum drawdown, intraday excursions, or whether the path was monotonic. These must be calculated separately for case autopsy.

## 4. Required manifest review

Extract and inspect `flag_row_counts_nonexclusive`, `thresholds`, `errors`, `synthetic_tests`, output file row counts, and `duplicate_timestamps_dropped`.

PowerShell summary (change only the output directory if necessary; do not rerun the scan just to obtain these fields):

```powershell
$m = Get-Content "E:\Kripto_Projeleri\Momentum_Radar\KrakenPilot\WF_MR_002\worker_manifest.json" -Raw | ConvertFrom-Json
$m.flag_row_counts_nonexclusive | Format-List
$m.thresholds | Format-List
$m.duplicate_timestamps_dropped
$m.errors | ConvertTo-Json -Depth 6
```

## 5. Next validation sequence

1. Inspect manifest flag counts and calculate each flag's share of valid rows.
2. Calculate candidate overlap/intersections from `daily_features_segment_aware.csv`; do not sum nonexclusive counts as unique rows.
3. Select a stratified sample across symbols, dates, gaps, volatility tiers, and flag combinations.
4. Independently recompute returns, RVOL, prior high, RSI, ATR and EMA from raw archive members using a separately written reference implementation.
5. Compare every field with explicit numeric tolerances and report discrepancies.
6. Audit bridge_0d/1d/2d episode membership; then add MFE/MAE and path drawdown for sampled episodes.
7. Only after these checks, freeze the first exploratory case cohort.

No OKX bot changes, paid calls, or source archive modifications are authorized or required.