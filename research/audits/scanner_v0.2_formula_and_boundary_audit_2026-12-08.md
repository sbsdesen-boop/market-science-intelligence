# Scanner v0.2 — formula and boundary audit (source inspection)

**Date:** 2026-12-08  
**Scope:** Static source review of `scripts/research/momentum_radar_kraken_daily_scan_v0_2.py`.  
**Evidence class:** Confirmed source-code observations; no new raw-data recomputation performed in this review.  
**Not a PASS:** This is a bounded static audit, not independent validation.

## 1. Confirmed implementation behavior

| Area | Implemented behavior | Interpretation |
|---|---|---|
| Daily return | Exact timestamp lookup at `t - N*86400` | Correctly avoids silently substituting a nearby bar for a missing calendar target |
| Bar return | Uses prior observation index | Not equivalent to calendar-day return when gaps exist |
| RVOL20 | Current volume divided by mean of preceding 20 observations; current bar excluded | Observation window can span more than 20 calendar days when data is sparse |
| EMA | Recursive EMA12/EMA26, seeded with first close | Early values are initialization-sensitive |
| RSI | Simple rolling mean of gains/losses over 14 changes | Explicitly not Wilder RSI |
| ATR | Simple mean of 14 true-range observations | Not Wilder ATR |
| Prior high | Maximum high of preceding 20 observations, current bar excluded | Observation-count lookback, not fixed calendar lookback |
| Candidate rows | A row is emitted if one or more of five flags are true | Row count is not event count; flags overlap |

## 2. Confirmed issues and limitations

### A-01 — Indicator and rolling-window state crosses data gaps
**Severity:** High for interpretation.

The scanner builds EMA, RSI, true-range/ATR, volume, and high arrays over all valid observations in each symbol file. A timestamp gap is counted later, but the indicator state is not reset at the gap. As a result:
- EMA recursion carries pre-gap state into post-gap values;
- RSI and ATR rolling windows can include observations from before a gap;
- RVOL20 and prior-20 high can span long calendar intervals;
- the first post-gap observations are not marked as a fresh warm-up segment.

This can make a nominally “20-observation” or “14-observation” feature represent a much longer and discontinuous calendar interval. The gap-aware local WF-MR-002 worker is intended to address segment boundaries, but its output still requires independent verification.

### A-02 — Flag names are hard-coded while thresholds are configurable
**Severity:** Medium; provenance/interpretability defect.

CLI values `--rvol-threshold` and `--atr-pct-threshold` are configurable, but emitted flag names remain `flag_rvol20_ge_1_5` and `flag_atr_pct_ge_5`. If the operator changes either threshold, the column name becomes misleading. The up/down flags have similar semantic coupling to default names while their thresholds are CLI parameters.

**Required correction before a future production scanner:** store the actual threshold values in the manifest and use neutral flag names or dynamically encoded names.

### A-03 — Parser accepts extra fields without reporting them
**Severity:** Medium; schema drift can be silent.

`parse_row` rejects rows with fewer than seven fields but accepts rows with more than seven fields and ignores the extras. A changed upstream schema could therefore pass without a warning.

### A-04 — Non-monotonic rows are skipped, not retained for diagnosis
**Severity:** Medium; audit trail limitation.

The parser increments `non_monotonic_rows` and skips a timestamp that is not strictly greater than the preceding accepted timestamp. This preserves ordered calculations, but the skipped raw row is not written to a dedicated quarantine/discrepancy file. The manifest count alone is insufficient for row-level investigation.

### A-05 — ATR true range bridges the previous available close
**Severity:** Medium; interpretation requires explicit policy.

True range uses the previous valid observation's close, even when that observation is separated by a multi-day gap. This can place a multi-day discontinuity into a single observation's true range. That may be a deliberate gap-sensitive measure, but it must not be described as ordinary contiguous daily ATR without qualification.

## 3. Important safeguards already present

- Calendar returns require an exact UTC timestamp at `t-N*86400`; absent targets produce blank values.
- Missing candles are not synthesized.
- Current volume is excluded from the prior-20 RVOL denominator.
- Current high is excluded from the prior-20 breakout reference.
- Source ZIP SHA-256 is recorded in the manifest.
- Candidate flags are explicitly exploratory, not validated signals.
- The scanner does not claim full-market coverage.

## 4. Required independent tests

1. Build synthetic price/volume series with a multi-day gap and compare scanner v0.2 against a segment-reset reference implementation.
2. Test first valid feature timestamp and warm-up behavior after every segment boundary.
3. Test exact UTC calendar returns where the target timestamp is absent.
4. Test configurable RVOL/ATR thresholds and ensure emitted labels/manifest cannot misstate them.
5. Feed 6-, 7-, and 8-field rows and verify explicit schema outcomes.
6. Feed duplicate and out-of-order timestamps and preserve rejected-row provenance.
7. Compare ATR behavior immediately before and after a gap under at least two declared policies: bridge previous close vs segment reset.
8. Recompute a stratified sample from raw archive members independently of the scanner.

## 5. WF-MR-002 next action

The latest local WF-MR-002 worker run reported:
- 1,758 daily files processed; 0 failed;
- 1,686,086 valid rows;
- 17,263 gaps over one day;
- 37,395 estimated missing daily slots;
- 1,473,037 candidate-day rows;
- episode counts: bridge_0d 100,082; bridge_1d 46,580; bridge_2d 29,165;
- synthetic boundary tests passed.

These are execution outputs supplied for the run, not independent validation. The candidate-day ratio is high and must be decomposed using the worker manifest's nonexclusive flag counts before interpretation. In particular, volatility flags (e.g. ATR%) must not be treated as directional momentum.

**Immediate next task:** inspect `worker_manifest.json` → `flag_row_counts_nonexclusive`; then independently recompute features and audit raw OHLCV on a stratified sample. Do not alter the source archive or OKX CryptoScalp Pro.
