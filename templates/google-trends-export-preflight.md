# Google Trends Export Preflight — WF-2026-001

**Status:** Not yet executed. This is a review checklist, not a declaration of approval.

## A. Before first export
- [ ] Confirm applicable Google Terms and intended research use.
- [ ] Confirm Google attribution will accompany reused data.
- [ ] Freeze the initial Bitcoin query object: Topic if unambiguous; otherwise exact Search term.
- [ ] Confirm Worldwide / Web Search / All categories / Past 5 years.
- [ ] Confirm the chart interval actually shown; do not infer daily granularity.
- [ ] Save the exact Explore URL and screenshot or equivalent filter evidence.
- [ ] Confirm raw-data storage location and immutable-vintage convention.

## B. For every retrieval
- [ ] Record retrieval timestamp in UTC.
- [ ] Record browser timezone and locale.
- [ ] Save original CSV unchanged.
- [ ] Compute SHA-256 on original file.
- [ ] Populate every applicable manifest field.
- [ ] Record first/last date, row count, interval, missing/suppressed values, and UI warnings.
- [ ] Keep parsed/cleaned data separate from the raw export.
- [ ] Do not interpret zero as zero searches or an isolated spike as a real attention event.

## C. Repeatability gate
- [ ] Obtain at least three retrieval vintages of the same frozen query.
- [ ] Compare overlapping dates and quantify value revisions.
- [ ] Check whether the same query and filters reproduce the same interval and date coverage.
- [ ] Document all differences; do not silently overwrite earlier vintages.

## D. Acceptance gate
- [ ] UTC date labels are clear and match the market-data contract.
- [ ] Raw file, manifest, query URL, and checksum are complete.
- [ ] Terms and attribution requirements are recorded.
- [ ] Independent reviewer has checked the export and manifest.
- [ ] Only after all checks pass, mark the series accepted for a later study.

**Fail state:** INCONCLUSIVE / DO NOT MODEL. No threshold relaxation after looking at market outcomes.
