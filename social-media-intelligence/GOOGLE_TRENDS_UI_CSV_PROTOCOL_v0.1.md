# Google Trends UI CSV Protocol — WF-2026-001

**Protocol ID:** MSI-DATA-PROTOCOL-GTRENDS-001  
**Version:** 0.1 (design draft)  
**Prepared:** 2026-12-06  
**Status:** DESIGN ONLY — no data collected; terms/reproducibility review and human approval required  
**Workflow:** WF-2026-001  
**Construct measured:** aggregate Google Search interest (not social-post volume, sentiment, investor identity, or absolute search counts)

## 1. Purpose and inference boundary

This protocol defines a small, repeatable feasibility pilot using Google Trends Explore CSV exports. The pilot asks whether a timestamped, aggregate search-interest series can be obtained consistently enough to support a later, preregistered crypto-market study.

A Trends value is a normalized relative index. It is not a count of searches, unique users, investor attention, sentiment, or evidence that a search caused a market move. A spike is descriptive evidence of elevated relative search interest only.

No predictive model, trading rule, causal claim, or profitability claim is authorized by this protocol.

## 2. Current decision

- **GO:** finalize query definitions, metadata capture, file integrity checks, and a small manual export feasibility test after the preflight gates below are reviewed.
- **STOP:** do not start a historical event study, fit a model, infer a signal threshold, or claim cross-asset attention rankings from this source.
- **STOP:** do not use unofficial scraping, automated browser extraction, undocumented endpoints, or the limited-access Trends API alpha as a workaround.
- **Human gate:** confirm applicable Google Terms, intended research use, and attribution requirements before the first export is retained or reused.

## 3. Fixed pilot scope (proposed, not yet frozen)

The first technical feasibility check should use one asset only:

- Asset: Bitcoin
- Preferred query object: the Google Trends **Topic** that unambiguously represents the Bitcoin cryptocurrency, if the UI offers that exact entity.
- Fallback: the exact search term Bitcoin, explicitly labelled as a search term rather than a Topic.
- Geography: Worldwide
- Search property: Web Search
- Category: All categories
- Period: Past 5 years
- Intended interval: Daily; record the interval actually returned. If the UI returns weekly/monthly data instead, do not interpolate it to daily.
- Export: Explore timeline chart CSV (not Associated searches / Top / Rising tables).

This is a feasibility test, not a representative asset sample. Do not add ETH, XRP, or other assets until the first export passes the technical and provenance checks and the expanded cohort is frozen in a versioned amendment.

## 4. Query semantics and comparison policy

Google distinguishes literal search terms from Topics. Terms match language-specific text; Topics group a concept across languages. Record which object type was selected and the exact UI label.

For version 0.1:
- Export one asset/query object per Explore request.
- Do not compare raw index levels across separately exported assets.
- Do not concatenate separately normalized series into a single cross-asset level scale.
- Do not add a common anchor and rescale series unless a separately specified, tested calibration protocol is approved. A shared anchor is not automatically a valid conversion to absolute search volume.
- Do not silently switch between a Topic and a term, or between BTC, Bitcoin, and other aliases.

If the exact Bitcoin Topic is unavailable, use the fallback search term only after recording the choice. Any later change to the query object creates a new series ID and breaks direct continuity unless an overlap study is explicitly designed.

## 5. Export procedure

For each approved export:

1. Open Google Trends Explore in a desktop browser.
2. Enter the frozen query and explicitly select the intended Topic or Search term.
3. Set geography to Worldwide, search property to Web Search, category to All categories, and period to Past 5 years.
4. Confirm the visible query chip and all filters before export.
5. Inspect the chart's time interval. Record the actual granularity shown; do not assume daily.
6. Export the timeline chart CSV using the chart download control.
7. Save the original downloaded file unchanged in the designated raw-data location. Do not open and resave the raw file.
8. Record the retrieval timestamp in UTC, the visible query URL, browser locale/timezone, and the metadata fields in the manifest template.
9. Compute and record SHA-256 for the original file. Keep a separate derived/cleaned copy if parsing is needed.
10. Record any UI warning, partial interval, missing values, 0, less-than-one, or other suppression/threshold representation exactly as exported. Never silently convert these to genuine zero search volume.
11. Add Google Trends attribution to any report or visualization that reuses the data.

A CSV file alone is insufficient provenance. The manifest, query URL, export timestamp, and checksum are required.

## 6. Time and alignment rules

- Store all timestamps in ISO 8601 UTC.
- For chart ranges of 30 days or longer, Google's FAQ states chart time is UTC. Preserve the chart's date labels as daily UTC dates when daily granularity is returned.
- For ranges of 7 days or shorter, chart time uses the browser/device local timezone. Such short-range data are outside this daily historical pilot; if ever used, record the local timezone and explicitly convert only with a defensible timestamp convention.
- Store retrieved_at_utc separately from the date represented by each observation.
- Do not assume the last visible day is complete. Mark the final partial/current day as provisional or exclude it from analyses.
- Market OHLCV bars must use matching UTC day boundaries. Any mismatch in date convention, interval, or timezone blocks joins.
- Historical Trends exports are retrieved now; they are not automatically point-in-time snapshots of what a researcher could have known at each historical date. Do not use a retrospective export as a real-time predictor without proving vintage availability.

## 7. Sampling, normalization, and revision risks

Google states Trends uses a sample of searches, normalizes values to the selected geography and time range, and scales the result from 0 to 100. Low-volume terms can appear as 0; statistical noise can produce apparent spikes, especially for low-interest queries. Repeated exports may therefore differ.

Required controls:
- Preserve every raw export as an immutable retrieval vintage.
- Re-export a fixed query on at least three separate retrieval dates during the feasibility check; compare overlapping dates and quantify revisions.
- Record the export retrieval date and file checksum for every vintage.
- Do not interpret 0 as proof of no searches.
- Flag isolated spikes that are not stable across retrieval vintages.
- Do not normalize, smooth, interpolate, or winsorize the raw series in place.
- Keep any transformed series as a separate derived artifact with code/version and rationale.

A revision check is a stability diagnostic, not proof that the index is an unbiased measure of all searches.

## 8. Minimum manifest fields

The manifest template requires:
- protocol and series IDs;
- asset and query label;
- query object type (Topic or Search term);
- exact selected UI label and query URL;
- geography, property, category, requested period, actual interval;
- retrieval timestamp (UTC), browser timezone/locale;
- raw filename, SHA-256, row count, first/last observation dates;
- missing/suppressed value notes, warnings, and reviewer status.

Never overwrite a previous manifest row or raw export. A new retrieval is a new vintage.

## 9. Feasibility acceptance criteria

A series passes the technical feasibility gate only if all are true:

1. Query object and filters can be reproduced from the saved URL and manifest.
2. The chart returns the intended daily interval for the stated period, or the protocol is amended to a coarser interval before analysis.
3. CSV headers and date/value fields can be parsed without manual, undocumented edits.
4. UTC date labels are unambiguous and align with the market-data contract.
5. Three retrieval vintages can be retained and compared.
6. Missing, low-volume, and suppressed values are represented without silently becoming zero.
7. Raw files, checksums, and manifests are complete.
8. Google attribution and applicable terms requirements are recorded.
9. A reviewer other than the protocol author checks the export and metadata before the series is marked accepted.

Failure of any criterion means **INCONCLUSIVE / DO NOT MODEL**. Do not relax criteria after seeing market outcomes.

## 10. Later market-study gates (not authorized yet)

Before any predictive experiment:
- select a survivorship-aware asset universe and document listing/delisting coverage;
- establish historical OHLCV coverage, venue, instrument type, quote currency, and UTC bar definitions;
- align attention and market observations with strict availability timestamps;
- freeze primary outcome, horizon, baseline, controls, missing-data rules, holdout period, and multiple-testing plan;
- test both directions: attention-to-future-volatility and past-volatility-to-future-attention;
- control lagged returns, realized volatility, volume/liquidity, BTC/systemic volatility, and market regime;
- include null/failed results and independent review.

The current MSI market smoke test (one asset, four completed daily bars) is not sufficient for this stage.

## 11. Source notes

Official Google documentation reviewed for this draft:

- FAQ about Google Trends data: https://support.google.com/trends/answer/4365533  
  Sampling, normalization, 0–100 scaling, low-volume zero values, noise, and timezone behavior.
- Export, embed, and cite Trends data: https://support.google.com/trends/answer/4365538  
  CSV export procedure and attribution requirement.
- Compare search terms and topics: https://support.google.com/trends/answer/4359550  
  Distinction between language-specific search terms and cross-language Topics.
- Find associated searches: https://support.google.com/trends/answer/4355000  
  Distinguishes Topics and Queries and explains related-search exports; these tables are not the timeline series used in this protocol.

Documentation facts do not establish MSI's legal status, access entitlement, or permission for any specific downstream use. Terms review remains a gate.

## 12. Change control

Any change to query object, label, geography, property, category, period, sampling method, export method, or transformation creates a new protocol version or series ID. Record the change before collecting the changed series. Never retroactively redefine a series after inspecting outcomes.
