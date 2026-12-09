# Momentum Radar — Continuation Record

**As of:** 2026-12-07 UTC  
**Active phase:** Phase 0.3 — historical instrument universe  
**Gate 1:** NOT PASSED

## Completed this session

1. Queried Binance Vision Spot monthly and daily kline CommonPrefixes alphabetically A-Z.
2. Built a Spot master CSV with 3,750 distinct raw symbols and separate monthly/daily packaging flags:
   - 3,729 monthly
   - 3,737 daily
   - 3,716 in both
   - 13 monthly-only
   - 21 daily-only
3. Sampled monthly 1d child object keys for eight symbols. Their observed monthly spans were contiguous. Two parent folders (BNBUSDSOLD and OLDSKYBNB) had no 1d ZIP keys in the queried child prefixes.
4. Queried USD-M monthly kline folders A-Z and captured 1,063 names.
5. Queried COIN-M monthly kline folders A-Z and captured 272 names; five prefix responses (H/J/P/Q/Y) were malformed and excluded.
6. Created a separate futures master CSV with 1,063 USD-M + 272 parsed COIN-M rows.
7. Updated source coverage matrix to v0.5 and prepared a fuller Phase 0.3 evidence report.

## Current artifacts

- Spot symbol master: https://github.com/sbsdesen-boop/market-science-intelligence/blob/main/markets/BINANCE_VISION_SPOT_SYMBOL_FOLDER_MASTER_2026-12-07_v0.1.csv
- Futures symbol master: https://github.com/sbsdesen-boop/market-science-intelligence/blob/main/markets/BINANCE_VISION_FUTURES_SYMBOL_FOLDER_MASTER_2026-12-07_v0.1.csv
- Source coverage matrix v0.5: https://github.com/sbsdesen-boop/market-science-intelligence/blob/main/markets/PHASE_0_3_SOURCE_COVERAGE_MATRIX_v0.5.csv
- Detailed report v0.2: to be committed in this update.

## Dataset note

The prior 70-row TinyFish dataset is exploratory only, not the authoritative master. It mixes market families and some monthly period observations were not derived specifically from 1d. Expansion to 250 was blocked by the available wallet balance; no top-up was made. The exact folder master CSVs were built from read-only S3 listing output instead.

## Next priorities

1. Audit S3 continuation/pagination metadata for all Spot alphabet prefixes and preserve the raw prefix responses.
2. Build a bounded per-symbol Spot monthly 1d key index: first month, last month, expected month count, observed ZIP count, missing-month list, and whether the 1d child prefix is empty.
3. Retry the five malformed COIN-M prefixes and validate the parsed 272 against the actual returned listing.
4. Build equivalent USD-M and COIN-M 1d date-range tables, preserving contract expiry/perpetual identity.
5. Match lifecycle candidates to official Binance listing/delisting/rename announcements. Archive first-seen dates must never be substituted for official dates.
6. Only after rights approval, decide whether archive payload retrieval, checksum verification and OHLCV content tests can proceed.

## Boundaries

- No ZIP/CSV/checksum payload was downloaded.
- Binance Vision rights gate remains HOLD.
- Kraken multipart archive remains unmerged/unextracted.
- CI remains frozen after successful Run #12.
- No independent human review signature was fabricated or requested.
- OKX CryptoScalp Pro remains untouched.


## Follow-up work — retry and announcement discovery (2026-12-07)

1. Retried COIN-M monthly kline prefixes H, J, P, Q and Y through the metadata fetch route. All five requests returned at the fetch layer, but extracted text contained only abbreviated prefix/limit/truncation markers and no contract folder names. No names were added. The earlier 272 parsed names remain a lower bound; retry status is INCONCLUSIVE, not empty.
2. Searched Binance's official announcement domain for delisting and spot-pair removal notices. Search results surfaced candidate notices dated 2024-06-28, 2024-11-06, 2025-03-28 and 2026-04-23. Direct page extraction was blocked, so exact affected symbols/effective timestamps have not been independently extracted from notice bodies and no archive symbol has yet been lifecycle-matched.
3. The next technical requirement is an XML-preserving/pagination-aware S3 ListObjectsV2 retrieval path. The current text extractor is not sufficient for a reliable prefix completeness claim.

## Updated next priorities

1. Continue the 3,750-symbol Spot monthly 1d key scan in bounded batches, recording first/last month, expected calendar months, observed ZIP keys, gaps and empty 1d children.
2. Resolve S3 pagination and preserve per-prefix raw response evidence.
3. Retry COIN-M H/J/P/Q/Y with raw XML or a method that exposes CommonPrefixes, KeyCount, IsTruncated and NextContinuationToken.
4. Build separate USD-M and COIN-M 1d coverage tables, preserving exact contract identities and expiry/perpetual suffixes.
5. Extract official Binance notice bodies through an accessible official endpoint or indexed copies; only then create exact alias/delist matches with UTC effective times.
6. Keep payload checksums and raw OHLCV validation behind the rights HOLD.


## S3 ListObjectsV2 pagination probe — Spot monthly A-Z (2026-12-07)

A corrected ListObjectsV2 request was tested against the S3 regional endpoint with literal query separators (not percent-encoded ampersands). The JSON document-tree extractor returned the flattened response text. Across all 26 Spot monthly kline alphabet prefixes:

- Prefixes queried: 26/26 (A-Z)
- Sum of reported KeyCount values: 3,729
- Each prefix reported MaxKeys=1000 and IsTruncated=false
- No continuation token was indicated for these 26 responses (consistent with IsTruncated=false)
- Largest per-prefix KeyCount: 395
- No prefix approached the 1,000-key page limit

This resolves the practical pagination concern for the **Spot monthly parent-folder listing**: every alphabet prefix returned a single non-truncated page, and the summed KeyCount is consistent with the 3,729 monthly folders in the existing inventory. However, the extractor still does not preserve byte-for-byte raw XML or explicit XML element boundaries; evidence is flattened text parsed from the S3 response. Therefore retain the original response text where available and describe this as a structured metadata probe, not a raw-XML archival capture. This does not validate daily prefixes, the 3,750-symbol union, per-symbol 1d child listings, or futures prefixes.

Per-prefix KeyCount (A-Z): 395, 348, 185, 145, 186, 127, 126, 96, 91, 29, 67, 151, 187, 131, 115, 186, 34, 154, 329, 181, 110, 60, 103, 111, 25, 57.

## Resource and continuity note

A TinyFish low-balance notice supplied by the user reports USD 7 remaining and a USD 5 low-balance threshold as of 2026-12-06 22:08 UTC. No top-up was made. Do not spend down the remaining balance on broad 3,750-symbol expansion. Use existing/native web search and connected sources for news monitoring where available; keep the S3 scan bounded until a non-metered or already-authorized retrieval route is established. News research must continue independently of the TinyFish balance, but label source freshness and any coverage gaps.

## Immediate next actions

1. Spot monthly parent listing pagination probe is now **metadata-verified single-page/non-truncated A-Z**, but raw XML retention remains open.
2. Continue a small, explicitly bounded Spot 1d key scan only if the call budget is acceptable; do not claim 3,750-symbol 1d coverage from the eight-symbol pilot.
3. Search official Binance announcement pages through native web search / alternate official endpoints, recording notice publication date and effective UTC separately from archive first/last key dates.
4. Keep COIN-M H/J/P/Q/Y unresolved; no change to the 272 lower-bound count.


## Bounded monthly 1d archive-key sample — 2026-12-07

Following the project's evidence-first rule, a 24-instrument metadata-only sample was queried rather than attempting a costly full scan. No ZIP payloads or checksum objects were downloaded. The exact per-instrument table is committed at:

- `markets/BINANCE_VISION_1D_MONTHLY_KEY_SAMPLE_2026-12-07_v0.1.csv`
- 20 Spot symbols, 2 USD-M perpetuals, 2 COIN-M perpetuals; read-back verified.

Spot sample results (first month → last month; expected months in inclusive span / ZIP keys found):
- BTCUSDT 2017-08→2026-10: 111/111
- ETHUSDT 2017-08→2026-10: 111/111
- ADAUSDT 2018-04→2026-10: 103/103
- AAVEUSDT 2020-10→2026-10: 73/73
- SHIBUSDT 2021-05→2026-10: 66/66
- ADABIDR 2021-06→2023-09: 28/28
- ADAPAX 2019-03→2020-04: 14/14
- AAVEUPUSDT 2020-11→2021-11: 13/13
- SOLUSDT 2020-08→2026-10: 75/75
- XRPUSDT 2018-05→2026-10: 102/102
- DOGEUSDT 2019-07→2026-10: 88/88
- PEPEUSDT 2023-05→2026-10: 42/42
- PARTIUSDT 2025-03→2026-10: 20/20
- PAXGUSDT 2020-08→2026-10: 75/75
- LUNAUSDT 2020-08→2026-10: 75/75 (do not conflate with LUNC)
- SNTUSDT 2023-05→2025-04: 24/24 (archive end predates current date; lifecycle unresolved)
- FTTUSDT 2019-12→2026-10: 74/83; missing keys 2022-12 through 2023-08 inclusive
- BNBUSDSOLD and OLDSKYBNB: parent folder existed in prior inventory but no monthly 1d ZIP key in this query
- MONUSDT: present in daily folder master, no monthly 1d ZIP key returned

All complete spans above mean only that every expected monthly ZIP filename was present between the first and last observed month. They do not prove daily candle completeness, data validity, or trading activity on every day. FTT's nine missing monthly ZIP keys are a real archive-key gap, not proof that there were no daily trades. Zero returned ZIP keys are not interpreted as zero historical market activity.

Futures sample, kept separate by market family:
- USD-M BTCUSDT perpetual: 2020-01→2026-11, 83/83 monthly 1d ZIP keys
- USD-M ETHUSDT perpetual: 2020-01→2026-11, 83/83
- COIN-M BTCUSD_PERP: 2020-08→2026-11, 76/76
- COIN-M ETHUSD_PERP: 2020-08→2026-11, 76/76

These are representative contract samples, not complete USD-M/COIN-M historical coverage. Current exchange-information metadata is a present-day contract snapshot and must not be substituted for the historical archive universe. COIN-M H/J/P/Q/Y prefix listing issue remains unresolved; the current exchange-info connector response did not provide a usable H/J/P/Q/Y symbol list, so the prior 272 COIN-M folder count remains a lower bound.

## Official Binance announcement evidence — selected delisting examples

Official Binance search results were accessible and provide publication and effective times separately. Examples captured:
- Spot pair removals 2026-01-27: published 2026-01-26 07:30 UTC; effective 2026-01-27 08:00 UTC (announcement lists pair-level removals).
- Spot pair removals 2026-07-03: published 2026-06-30 07:30 UTC; updated 2026-07-01 08:31 UTC; the updated notice advanced effective time to 2026-07-01 12:00 UTC. Treat the update as the governing timing record.
- Spot pair removals 2026-05-22: published 2026-05-19 08:00 UTC; effective 2026-05-22 03:00 UTC.
- Spot pair removals 2025-12-12: published 2025-12-10 03:00 UTC; effective 2025-12-12 03:00 UTC.

These are selected notices, not a complete historical announcement corpus. Pair delisting is not equivalent to token delisting; the official 2026-01-27 notice explicitly says the token may remain available on other spot pairs. Pair lifecycle matching to archive symbol keys is pending. Do not infer archive first/last ZIP date from announcement date.

Official source URLs:
- https://www.binance.com/en/support/announcement/detail/9faa3bdf8c614aa6a1dac40e9f38acef
- https://www.binance.com/en/support/announcement/detail/323b8b8ebe79436ca833cc1e870158af
- https://www.binance.com/en/support/announcement/detail/5a086ab9b6844ebd89838fbc8e5ac266
- https://www.binance.com/en/support/announcement/detail/4c79639f9d264dbfaa82f6b291d2e52a

## Revised practical priorities

1. Continue Spot 1d key scans in bounded batches, prioritizing the 3,750-symbol raw folder master by likely relevance and lifecycle diversity; keep every batch and coverage denominator explicit.
2. Investigate FTTUSDT missing archive months and distinguish archive packaging gaps from venue trading/delisting history.
3. Resolve symbol/pair delisting mapping for selected cases (SNT, FTT, LUNA/LUNC, old leveraged tokens) using exact official notices and effective UTC times.
4. Sample more USD-M and COIN-M contract families only where useful; do not hold up Spot work for full derivatives completeness.
5. Keep Binance Vision rights HOLD: metadata-only listings so far; no payload/checksum download or OHLCV validation.


## Lifecycle cross-check — FTTUSDT and SNTUSDT (2026-12-07)

### FTTUSDT — confirmed pair-removal notice; archive reappearance unresolved

Official Binance search-indexed notice:
- Title: "Notice of Removal of Trading Pairs - 2022-11-15"
- Announcement URL: https://www.binance.com/en/support/announcement/detail/47642955ae7f4a3688133df8067ac3c2
- Search-indexed publication timestamp: 2022-11-15 13:33:27 UTC (index metadata; not independently verified from page body)
- Effective time stated in the notice snippet: 2022-11-15 04:30 UTC
- Spot pairs explicitly listed: FTT/BNB, FTT/BTC, FTT/ETH and FTT/USDT
- Notice snippet says users could still trade the asset on FTT/BUSD.

This aligns directionally with the Vision monthly 1d key gap starting 2022-12, but it does not fully explain the later FTTUSDT monthly 1d key reappearance in 2023-09. The same-day pair removal must not be treated as permanent token delisting. A separate Binance search result for the 2023-09-22 pair-removal notice says FTT/BUSD was among pairs removed effective 2023-09-29 03:00 UTC; this is not proof of FTTUSDT relisting. The present-day Binance Spot exchange-info response (2026-12-07) returned FTTUSDT status=TRADING, which is a current snapshot and cannot establish when/how it became available again.

A Binance Spot kline connector request for FTTUSDT with a historical start/end window unexpectedly returned only ten candles dated 2023-09-22 through 2023-10-01, not the requested Dec-2022–Sep-2023 window. Treat this response as connector/request behavior anomaly; do not use it to infer historical trading continuity or daily candle counts.

**Assessment:** the 2022-11 pair removal is confirmed by official indexed notice content; the archive gap 2022-12–2023-08 remains confirmed as missing monthly ZIP keys; the relationship is plausible but the subsequent archive reappearance and pair relisting timeline remain unresolved.

### SNTUSDT — official Spot token delisting aligns with archive end month

Official Binance search-indexed notice:
- Title: "Binance Announced the First Batch of Vote to Delist Results and Will Delist BADGER, BAL, BETA, CREAM, CTXC, ELF, FIRO, HARD, NULS, PROS, SNT, TROY, UFT, VIDT on 2025-04-16"
- Announcement URL: https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c
- Search-indexed publication date: 2025-04-07 (index date; exact publication time not independently verified from page body)
- Effective Spot removal time stated in search snippet: 2025-04-16 03:00 UTC
- SNT is explicitly named among the Spot tokens/pairs being delisted.

The Vision monthly 1d sample records SNTUSDT from 2023-05 through 2025-04, 24/24 expected monthly ZIP keys, with no missing month inside that observed span. Its last archive month therefore contains the official effective date. This is a strong lifecycle alignment, but monthly ZIP presence alone does not establish the final candle date/time or prove that trading continued until 03:00 UTC on April 16.

Current Binance Spot exchange-info snapshot returned SNTUSDT status=BREAK on 2026-12-07. This is not a historical status record and does not override the 2025 official delisting notice. A historical Spot kline connector request for April–June 2025 returned candles only from 2025-04-01 through 2025-04-16 03:59 UTC (16 records, with the final record shorter than a full UTC day); this is suggestive of an endpoint/connector response boundary but should not be used as the authoritative final-trade timestamp without raw API verification.

**Assessment:** official SNT Spot delisting effective time and archive final month are aligned. Exact last tradable candle remains unverified.

### Evidence limitations and next actions

- Direct retrieval of all three Binance announcement pages through the page-fetch route returned bot_blocked. Current details above come from official Binance search-indexed snippets/results; record them as official indexed evidence, not full page-body extraction.
- Keep announcement publication date/time, update time, effective time, archive first/last month, and last actual candle as separate fields.
- For FTT, next resolve the 2023-09 archive key reappearance against any official relisting/market-status evidence; do not assume it is a continuation of the original FTTUSDT market.
- For SNT, next verify daily archive key/candle coverage around 2025-04-15/16 and compare against the exact 03:00 UTC effective time.
- No ZIP payloads or checksum files were downloaded; Binance Vision rights gate remains HOLD.


## Lifecycle verification update — FTTUSDT relisting and SNTUSDT final candle (2026-12-07)

### FTTUSDT — relisting is now confirmed

Official Binance notice:
- Title: "Notice of Addition & Removal of Trading Pairs - 2023-09-22"
- URL: https://www.binance.com/en/support/announcement/detail/fe93095a80944d31b42fa7eb2afdb12c
- Published: 2023-09-21 04:30 UTC
- FTT/USDT Spot trading opened: 2023-09-22 08:00 UTC.
- FTT/BUSD was separately removed at 2023-09-29 03:00 UTC.

This resolves the previously open question about the FTTUSDT monthly archive key reappearance in 2023-09. The September 22, 2023 UTC daily kline returned by the Binance Spot kline connector is consistent with the official 08:00 UTC relisting. The API candle is timestamped to the UTC day boundary (00:00), so the candle's timestamp must not be misread as the actual first trade time; the official notice supplies the 08:00 opening time.

Combined with the official 2022-11-15 04:30 UTC removal notice for FTT/USDT and the 2023-09-22 08:00 UTC addition notice, the observed missing monthly 1d ZIP keys from 2022-12 through 2023-08 are strongly explained by the pair being unavailable on Binance Spot during that interval. This conclusion is specific to FTT/USDT on Binance Spot; FTT token availability and other FTT pairs are separate.

### SNTUSDT — final daily candle boundary is now corroborated

Official Binance notice:
- URL: https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c
- Published: 2025-04-08 06:00 UTC.
- Spot trading for SNT and the other named tokens ceased: 2025-04-16 03:00 UTC.

The historical Binance Spot kline connector returned the 2025-04-16 daily candle with:
- Open timestamp: 2025-04-16 00:00:00 UTC.
- Close timestamp: 2025-04-16 02:59:59.999 UTC.
- This is a partial UTC daily candle ending exactly at the official 03:00 UTC cessation boundary.

This is a strong timestamp-level corroboration of the official Spot trading cessation. The response is connector/API evidence, not a raw archived ZIP payload; raw archive candle rows and checksum remain unverified. The April monthly ZIP key is therefore consistent with the final partial daily candle.

### Updated evidence classification

- FTTUSDT 2022 removal: CONFIRMED by official Binance notice.
- FTTUSDT 2023 addition/relisting: CONFIRMED by official Binance notice.
- FTTUSDT monthly archive gap 2022-12..2023-08: CONFIRMED as missing monthly 1d ZIP keys in the inspected listing sample; strongly explained by pair unavailability.
- SNTUSDT 2025 Spot delisting: CONFIRMED by official Binance notice.
- SNTUSDT final daily kline boundary at 2025-04-16 03:00 UTC: CORROBORATED by Binance Spot kline connector response.
- Raw Vision ZIP contents, checksum integrity, and complete intraday trade continuity: NOT VERIFIED.

### Next bounded sample

Prioritize archive lifecycle edge cases rather than another batch of only large active symbols:
1. ADABIDR — historical quote-currency/pair lifecycle.
2. ADAPAX — historical quote-currency/pair lifecycle.
3. AAVEUPUSDT — leveraged-token lifecycle.
4. BNBUSDSOLD — legacy/renamed symbol with parent folder but no monthly 1d ZIP key.
5. OLDSKYBNB — legacy/renamed symbol with parent folder but no monthly 1d ZIP key.
6. MONUSDT — present in daily folder master but no monthly 1d ZIP key returned.

For each, keep separate fields for exact archive folder, monthly/daily packaging presence, 1d child key range, official notice publication/update/effective times, and historical exchange kline evidence. Do not infer token delisting from pair removal or a missing archive key.

Rights remain HOLD. No Binance Vision ZIP payloads or checksum objects were downloaded. No OKX CryptoScalp Pro changes.


## Bounded lifecycle sample — legacy pairs, leveraged token, and new listing (2026-12-07)

### AAVEUPUSDT — leveraged-token archive gap requires follow-up

Official Binance notices:
- AAVEUP/AAVEDOWN Spot leveraged tokens listed 2020-11-26 07:00 UTC: https://www.binance.com/en/support/announcement/detail/b9e985a8d2b24d0d8dfe80aee90ea7d7
- AAVEUP/AAVEDOWN delisting and redemption cessation scheduled for 2022-02-17 03:00 UTC: https://www.binance.com/en/support/announcement/detail/83b0ed10abd646328bf104d871d03d70

The inspected Vision monthly 1d key sample for AAVEUPUSDT runs 2020-11 through 2021-11 (13/13 monthly keys within that observed span). Therefore the archive key sequence ends about three months before the official delisting date. The gap from 2021-12 through the delisting month is not explained by the delisting date alone.

A bounded historical Spot kline connector query for 2021-11-15 through 2021-12-05 returned an empty result. This is inconclusive: it may reflect historical endpoint/connector limitations or pair availability, and does not prove no trading occurred.

**Assessment:** official listing and delisting schedule confirmed; archive end before official delisting is an unresolved archive/lifecycle anomaly. Keep separate from ordinary token delisting.

### ADABIDR and ADAPAX — historical kline check inconclusive

- ADABIDR monthly 1d key sample: 2021-06 through 2023-09 (28/28 observed month keys).
- ADAPAX monthly 1d key sample: 2019-03 through 2020-04 (14/14 observed month keys).
- Bounded Binance Spot kline connector requests near the last observed month returned empty results for both symbols.

No official pair-removal notice with a reliable exact effective time was identified in this bounded search. The empty kline responses are not evidence of zero trades or a specific delisting date. Keep both cases as lifecycle-unresolved.

A Binance 2023 announcement mentioning ADABIDR concerned disabling the Market Order - Total interface feature, not delisting; it must not be misclassified as a pair removal notice.

### MONUSDT — recent listing explains why current history is short, not archive policy

Official Binance listing notice states MON/USDT Spot trading opened 2026-12-02 10:00 UTC: https://www.binance.com/en/support/announcement/detail/05eeda9d94484204b67d2fb8dd7ebd38

A bounded Binance Spot kline connector request returned daily candles for the first observed trading days from 2026-12-02 onward. The master inventory has MONUSDT in the daily packaging folder list but the earlier monthly 1d child-key query returned no ZIP keys. Because this is a newly listed market after the prior monthly sample snapshot, do not classify it as a delisting or missing-history event yet; recheck monthly packaging after the next archive publication cycle.

### Evidence classification and next actions

- AAVEUP listing/delisting schedule: CONFIRMED by official Binance notices.
- AAVEUP archive ending 2021-11 before scheduled 2022-02-17 delisting: CONFIRMED as a key-list observation; cause UNRESOLVED.
- ADABIDR/ADAPAX last-month lifecycle: UNRESOLVED; empty connector kline responses are inconclusive.
- MONUSDT listing at 2026-12-02 10:00 UTC: CONFIRMED by official Binance notice; monthly archive availability pending recheck.
- No raw Binance Vision ZIP payloads/checksums downloaded; rights remain HOLD.


## AAVEUPUSDT official lifecycle notice — date precision update (2026-12-07)

The official Binance leveraged-token notice was published on 2022-01-06 06:54 UTC and updated on 2022-01-06. It schedules AAVEUP and AAVEDOWN delisting and cessation of redemption for 2022-02-17 03:00 UTC:
https://www.binance.com/en/support/announcement/detail/83b0ed10abd646328bf104d871d03d70

The official listing notice states AAVEUP/USDT and AAVEDOWN/USDT trading opened on 2020-11-26 07:00 UTC:
https://www.binance.com/kk-KZ/support/announcement/detail/b9e985a8d2b24d0d8dfe80aee90ea7d7

The sampled monthly Vision 1d keys for AAVEUPUSDT are 2020-11 through 2021-11 (13 monthly keys). Thus the observed archive sequence ends before the January 6 delisting announcement and before the February 17 effective delisting. The missing interval to inspect is 2021-12 through 2022-02 inclusive. The prior bounded Spot kline connector query for 2021-11-15 through 2021-12-05 returned an empty array and is inconclusive, not proof of no trading.

**Updated classification:** leveraged-token listing/delisting lifecycle CONFIRMED; archive end before official notice/effective delisting CONFIRMED as metadata observation; reason for missing Dec-2021 to Feb-2022 monthly keys UNRESOLVED. Do not label the 2021-11 archive end as the actual delisting date.


## AAVEUPUSDT — historical Spot kline boundary found (2026-12-07)

A wider Binance Spot kline connector query materially narrows the prior archive anomaly:
- 1d query for 2021-11-01 through 2022-02-20 returned 11 rows, dated 2021-11-01 through 2021-11-11.
- The final 1d row opens 2021-11-11 00:00:00 UTC and closes 2021-11-11 02:59:59.999 UTC (partial UTC day).
- A 1h query for 2021-11-10 00:00 through 2021-11-13 00:00 returned 27 hourly rows; the final row opens 2021-11-11 02:00 UTC and closes 02:59:59.999 UTC. No later hourly rows were returned in that query window.
- The prior query from 2021-11-15 through 2021-12-05 returned an empty result.

This supports a Binance Spot AAVEUPUSDT kline/trading-activity boundary at approximately 2021-11-11 03:00 UTC, well before the official 2022-01-06 announcement scheduling delisting/redemption cessation for 2022-02-17 03:00 UTC. The API response is not a raw trade tape or raw Vision ZIP payload. Absence of later klines can mean no trades or pair unavailability; it does not alone establish the administrative reason.

A bounded official-announcement search did not identify an AAVEUP-specific notice explaining the November 11 boundary. Other leveraged-token pair cessation notices from November 2021 exist for different tokens, but must not be attributed to AAVEUP. Keep the exact reason UNRESOLVED pending a primary source or trade-level evidence.

**Updated classification:**
- AAVEUP/AAVEDOWN listing 2020-11-26 07:00 UTC: CONFIRMED by official Binance listing notice.
- AAVEUPUSDT kline activity last observed through 2021-11-11 02:59:59.999 UTC: CORROBORATED by Binance Spot 1d and 1h connector responses.
- AAVEUP/AAVEDOWN scheduled delisting and redemption cessation 2022-02-17 03:00 UTC: CONFIRMED by official Binance notice.
- Reason for the gap between observed kline boundary and later scheduled delisting: UNRESOLVED.
- Raw Vision ZIP contents/checksum and trade-by-trade continuity: NOT VERIFIED; rights remain HOLD.


## Legacy symbol identity leads — OLDSKY and USDSOLD (2026-12-07)

### OLDSKYBNB — likely legacy Skycoin namespace, exact pair mapping still open

Official Binance notice published 2021-10-29 states that Skycoin (ticker SKY) was delisted and trading ceased on 2021-11-05 09:00 UTC; the notice explicitly names SKY/BTC. A later official Binance announcement about the 2025 Maker-to-Sky ticker transition states that SKY had previously been used by Skycoin, which Binance delisted on 2021-11-05, and that the Skycoin ticker was changed to SKYCOIN to avoid collision with the new Maker/Sky ticker.

The archive contains a parent folder named OLDSKYBNB, but the sampled monthly `1d/` child returned no ZIP keys. The official notice confirms the historical Skycoin ticker and delisting date, but does not establish that the archive alias OLDSKY maps specifically to the old Skycoin BNB pair; the cited notice explicitly lists SKY/BTC. Treat `OLDSKYBNB -> old Skycoin/BNB` as a plausible identity hypothesis, not a verified mapping.

### BNBUSDSOLD — likely legacy StableUSD quote-pair namespace, exact archive alias not yet confirmed

Official Binance notice published 2020-06-24 states that StableUSD (USDS) trading pairs were delisted at 2020-06-24 07:00 UTC and remaining USDS balances were to be swapped to BUSD at 1 USDS = 1 BUSD within three days. The archive parent folder `BNBUSDSOLD` is consistent with a legacy BNB/USDS pair namespace, but the official notice does not use the archive alias string `USDSOLD` or explicitly name BNBUSDSOLD. No monthly `1d/` ZIP keys were returned for this parent in the inspected query.

**Classification:** Skycoin (SKY) Binance delisting effective 2021-11-05 09:00 UTC: CONFIRMED by official notice. Reuse of SKY ticker for later Maker/Sky asset and Binance's SKYCOIN alias for old Skycoin: CONFIRMED by official Binance announcement. `OLDSKYBNB` exact pair identity: HYPOTHESIS / UNVERIFIED. StableUSD (USDS) Binance pair delisting and 1:1 BUSD balance swap: CONFIRMED by official notice. `BNBUSDSOLD` exact archive alias mapping: HYPOTHESIS / UNVERIFIED. Both archive parents having no sampled monthly `1d` ZIP keys: CONFIRMED as a bounded key-list observation only; payloads and checksums not retrieved.

Keep token identity, pair identity, archive alias, and quote-currency migration as separate fields. Do not merge either legacy alias into a current token's history without an explicit mapping source.


## ADABIDR and ADAPAX — historical kline boundaries and present exchange status (2026-12-07)

### ADABIDR
- Vision monthly 1d key sample: 2021-06 through 2023-09 (28/28 month keys within observed span).
- Binance Spot 1d query for 2023-08-01 through 2023-10-15 returned 39 rows; last row opens 2023-09-08 00:00 UTC and closes 08:59:59.999 UTC.
- Binance Spot 1h query for 2023-09-06 through 2023-09-10 returned 57 rows; final row opens 2023-09-08 08:00 UTC and closes 08:59:59.999 UTC.
- Official Binance notice published 2023-05-06, updated 2023-05-23, includes ADABIDR for suspension of the Market Order - Total interface feature. It says users may still place market orders using Market Order - Amount. This is NOT a pair delisting notice.
- Current Binance Spot exchangeInfo returns ADABIDR with status BREAK, base ADA, quote BIDR, and isSpotTradingAllowed true. This is a current snapshot only.
- A third-party historical market page labels ADABIDR inactive at 2023-09-08 00:00 UTC, conflicting with Binance connector klines extending to 09:00 UTC. Retain the discrepancy; do not adopt that third-party timestamp as the cessation time.

Assessment: pair identity and quote asset are confirmed by current exchangeInfo; last returned Binance kline boundary is corroborated at 2023-09-08 09:00 UTC. Official delisting/cessation date and administrative cause remain UNRESOLVED.

### ADAPAX
- Vision monthly 1d key sample: 2019-03 through 2020-04 (14/14 month keys within observed span).
- Binance Spot 1d query for 2020-03-01 through 2020-05-15 returned 34 rows; final row opens 2020-04-03 00:00 UTC and closes 11:59:59.999 UTC.
- Binance Spot 1h query for 2020-04-01 through 2020-04-06 returned 60 rows; final row opens 2020-04-03 11:00 UTC and closes 11:59:59.999 UTC. The first returned hour had zero volume and zero trades, showing zero-trade intervals may appear in API output.
- Current Binance Spot exchangeInfo returns ADAPAX with status BREAK, base ADA, quote PAX, and isSpotTradingAllowed true. This current snapshot does not reveal when or why the pair entered BREAK.
- No official Binance announcement identifying an ADAPAX delisting or exact cessation time was found in this bounded search.

Assessment: pair identity and quote asset are confirmed by current exchangeInfo; last returned Binance kline boundary is corroborated at 2020-04-03 12:00 UTC. Official delisting/cessation date and administrative cause remain UNRESOLVED.

### Combined classification
- ADABIDR final returned 1h kline close 2023-09-08 08:59:59.999 UTC: CORROBORATED by Binance Spot kline connector.
- ADABIDR Market Order - Total feature suspension: CONFIRMED by official Binance notice, but NOT pair delisting.
- ADABIDR current exchangeInfo status BREAK: CONFIRMED as current snapshot only.
- ADAPAX final returned 1h kline close 2020-04-03 11:59:59.999 UTC: CORROBORATED by Binance Spot kline connector.
- ADAPAX current exchangeInfo status BREAK: CONFIRMED as current snapshot only.
- Exact historical pair delisting/cessation notices and administrative reasons: NOT FOUND / UNRESOLVED in bounded search.
- Raw Vision ZIP contents, checksums and trade-by-trade tape: NOT VERIFIED; Vision rights remain HOLD.

Do not label either pair officially delisted until a primary notice or authoritative historical exchange record establishes it. These timestamps are observed kline boundaries, not proven legal delisting times.


## ADABIDR exact delisting confirmed; ADAPAX quote-pair review (2026-12-07)

### ADABIDR — official delisting notice found

Binance official announcement `Notice of Removal of Trading Pairs - 2023-09-08`, published 2023-09-06 05:00 UTC, explicitly lists ADA/BIDR among pairs to be removed at 2023-09-08 09:00 UTC. This exactly matches the last returned hourly kline boundary: final row opens 2023-09-08 08:00 UTC and closes 08:59:59.999 UTC. The previous daily kline result likewise ended at 08:59:59.999 UTC. This upgrades the classification from unresolved to `CONFIRMED_SPOT_PAIR_DELISTED`.

The earlier May 2023 Binance notice concerning Market Order - Total feature suspension is a separate interface feature change, not the delisting event. Keep both events in the timeline but do not conflate them.

Official primary source: https://www.binance.com/en/support/announcement/detail/90f2f17c043c43e7a75e01aacf911282

### ADAPAX — no direct ADA/PAX delisting notice identified yet

Bounded official Binance announcement searches for `ADAPAX`, `ADA/PAX`, and PAX quote-pair removals did not surface a notice explicitly naming ADA/PAX. Notices found include:
- 2019-09-30 removal list includes ANKR/PAX, BCPT/PAX, DOGE/PAX, ERD/PAX, FTM/PAX, GTO/PAX, ONE/PAX, PHB/PAX, TFUEL/PAX and WAVES/PAX, but not ADA/PAX.
- 2019-11-01 list includes ATOM/PAX and ETC/PAX, but not ADA/PAX.
- 2020-02-20 list includes BAT/PAX and ONT/PAX, but not ADA/PAX.
- 2020-07-31 list includes BTT/PAX, but not ADA/PAX.

These notices establish that Binance removed multiple PAX-quoted pairs over time; they do NOT establish ADA/PAX removal. The `ADAPAX` archive alias and kline boundary remain consistent with an ADA/PAX pair, but exact official cessation time and administrative reason remain UNRESOLVED. Current exchangeInfo status BREAK is a present-day snapshot only.

Do not infer ADAPAX delisting from other PAX pair removals. Continue searching historical pair-specific records and distinguish a pair delisting from PAX quote asset lifecycle changes.

### Updated evidence classification
- ADABIDR pair identity ADA/BIDR: CONFIRMED by Binance Spot exchangeInfo snapshot and exact official notice.
- ADABIDR removal time 2023-09-08 09:00 UTC: CONFIRMED by Binance official announcement; hourly kline boundary matches to the millisecond.
- ADABIDR May 2023 Market Order - Total suspension: CONFIRMED separate feature event, not pair removal.
- ADAPAX ADA/PAX identity: SUPPORTED by symbol naming/current exchangeInfo base/quote fields, but historical alias mapping should remain separately tagged.
- ADAPAX final returned kline boundary 2020-04-03 12:00 UTC: CORROBORATED by Binance Spot 1h kline connector.
- ADAPAX exact official pair delisting time/reason: UNRESOLVED; no direct ADA/PAX notice found in bounded search.
- Raw Vision ZIP payload/checksum: NOT VERIFIED; Binance Vision rights remain HOLD.


## ADAPAX — PAX/USDP rebrand assessed; April 2020 cessation still unresolved (2026-12-07)

Binance officially completed the Paxos Standard (PAX) rebrand to Pax Dollar (USDP) on 2021-09-13. This is more than a year after the final ADAPAX hourly kline returned by the Binance connector (2020-04-03 11:00-11:59:59.999 UTC). Therefore the 2021 PAX-to-USDP rebrand cannot explain the April 2020 ADAPAX kline boundary. It may explain later quote-asset naming/history only; do not backdate the rebrand to 2020.

Primary source: https://www.binance.com/en/support/announcement/detail/627ea984daa44ee4a5ac27fe658cc180

A third-party historical market page (ChartExchange) labels ADAPAX inactive at 2020-04-02 20:00 EDT (= 2020-04-03 00:00 UTC), while its displayed daily data includes 2020-04-03. This timestamp conflicts with the Binance connector response, which returns hourly candles through 2020-04-03 11:59:59.999 UTC. Another third-party archive catalog (Crypto Archive) lists ADA/PAX as delisted and its minute/tick history ending 2020-04-03, but does not provide an authoritative Binance delisting timestamp in the surfaced listing. These are secondary corroborations of a delisted market and approximate last-data date, not proof of Binance's exact administrative action time.

Official Binance notices located for PAX pair removals in 2019-09, 2019-11, 2019-12, 2020-02, and 2020-07 do not explicitly name ADA/PAX. No pair-specific ADA/PAX Binance notice was identified in this bounded search. The 2021 rebrand notice is not a pair-delisting notice.

**Updated classification:**
- PAX (Paxos Standard) rebrand to USDP completed on Binance 2021-09-13: CONFIRMED by official Binance notice.
- ADAPAX market identity as ADA/PAX: SUPPORTED by third-party catalog and exchange symbol mapping; historical pair identity still should be preserved as an alias.
- Last Binance connector hourly kline returned 2020-04-03 11:59:59.999 UTC: CORROBORATED API observation.
- Third-party inactive timestamp 2020-04-03 00:00 UTC: SECONDARY / CONFLICTING; do not treat as authoritative.
- Exact official Binance ADAPAX removal timestamp and cause: UNRESOLVED.
- Raw Vision ZIP payload/checksum and trade-by-trade tape: NOT VERIFIED; Vision rights HOLD.

Next evidence target: Binance archived symbol-status snapshots or a direct historical exchange listing record for ADA/PAX around 2020-04-03. Do not substitute the later PAX->USDP rebrand or removal of unrelated PAX pairs for an ADA/PAX delisting event.


## Phase 0.3 exit policy — prioritize usable data and begin Phase 1 (2026-12-07)

Project-owner decision: Phase 0.3 must not become an open-ended historical-symbol/lifecycle investigation. Its purpose is to establish a sufficiently documented, rights-compliant dataset for the next research phase, not to achieve perfect historical instrument-universe coverage.

### Scope decision

- Stop spending research cycles on low-priority delisted/legacy symbol identity investigations (including ADABIDR, ADAPAX, BNBUSDSOLD and OLDSKYBNB). Preserve existing evidence and unresolved labels; do not delete records, but do not pursue them as blockers.
- Prioritize active or otherwise practically usable instruments with meaningful available history, beginning with the existing BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT and PARTIUSDT sample.
- Keep Spot, USD-M and COIN-M separate. Derivatives remain a secondary extension and must not delay a useful Spot research dataset.
- Continue only bounded metadata work that materially improves the selected usable dataset. Do not attempt exhaustive 3,750-symbol child-key coverage merely for completeness.
- No Binance Vision payload/checksum download or reuse while the rights gate is HOLD. Use only sources and datasets whose access/use is permitted and documented.

### Minimum Phase 0.3 exit criteria

1. A clearly named initial instrument cohort with venue, market family, symbol/contract identity and quote/settlement conventions.
2. Available date ranges and known gaps documented for the selected cohort; monthly key presence must not be represented as validated candle completeness.
3. At least one permitted historical OHLCV acquisition route identified for the initial cohort, with its access, usage and retention constraints recorded.
4. Source lineage, UTC timestamp convention, volume semantics, missing-candle behavior and known quality limitations documented.
5. A practical validation plan for raw rows, duplicate timestamps, missing intervals, OHLC consistency, volume/trade-count fields and cross-source discrepancies.
6. Explicit unresolved items and excluded instruments recorded without blocking Phase 1.

### Phase 1 start rule

Once the minimum criteria above are met for a usable initial cohort, start Phase 1 on that cohort: acquire/validate permitted OHLCV, establish UTC daily close-to-close calculations, and begin identifying candidate >=20% daily events. Intraday-only moves remain separately classified. Expand the cohort incrementally as permitted data becomes available; do not wait for complete market coverage.

### Immediate work order

1. Freeze low-priority legacy/delisted-symbol follow-up; retain current records as non-blocking evidence.
2. Reassess the selected active cohort's data routes and rights. Binance Vision remains HOLD unless documented permission changes.
3. Use an already-authorized source or public API route only after its applicable terms and intended research use are checked; do not infer that public accessibility grants every form of reuse.
4. Produce the initial permitted OHLCV cohort and validation results.
5. Move to Phase 1 as soon as the minimum exit criteria are satisfied, explicitly labeling coverage as an initial cohort rather than a full-market scan.

This policy does not authorize changes to OKX CryptoScalp Pro, does not relax the independent human-review gate, and does not imply that Phase 1 has already started.


## Initial Spot API access and schema probe — Phase 0.3 exit work (2026-12-07)

### Official documentation review
- Binance's official Spot API documentation identifies public market-data endpoints as unauthenticated (NONE) and directs public market-data requests to https://data-api.binance.vision.
- The official market-data-only page lists GET /api/v3/klines among endpoints that do not require an API key.
- Binance's official public-data README documents Spot kline fields: open time, OHLC, base-asset volume, close time, quote-asset volume, number of trades, taker-buy base volume, taker-buy quote volume and an unused field. It notes Spot timestamps from 2025-01-01 onward are in microseconds in Vision files; do not apply that archive-specific convention automatically to REST API responses.
- Official references: https://github.com/binance/binance-spot-api-docs/blob/master/faqs/market_data_only.md ; https://github.com/binance/binance-spot-api-docs/blob/master/rest-api.md ; https://github.com/binance/binance-public-data/blob/master/README.md

### Connector smoke test (not a research dataset)
- Current Spot exchangeInfo single-symbol query for BTCUSDT returned status=TRADING, baseAsset=BTC, quoteAsset=USDT, and timezone UTC.
- Spot 1d kline query for BTCUSDT with limit=5 returned five chronological daily records with the documented 12-field structure.
- A multi-symbol exchangeInfo request using a symbols array failed with HTTP 400 / Binance code -1101 ("Duplicate values for parameter 'symbols'") even though the submitted cohort list contained distinct symbols. A single-symbol request succeeded. Treat this as connector/request serialization behavior; do not infer duplicate instruments or exchange-side symbol duplication.
- The five-row kline response was inspected only as a connectivity/schema smoke test. It has not been adopted into the research dataset, archived, or used for event classification.

### Rights status — do not overstate
- Public unauthenticated access is confirmed by official API documentation; this establishes technical accessibility, not a blanket licence for bulk extraction, retention, redistribution, publication or commercial use.
- Binance Vision's separate dataset terms remain HOLD and must not be conflated with REST API endpoint documentation.
- Applicable terms for the intended research use of public Spot REST market data have not yet been conclusively resolved in this project record. Keep this route TECHNICALLY_ACCESSIBLE_RIGHTS_REVIEW_REQUIRED; no bulk acquisition or persistent dataset build until reviewed.
- References: https://developers.binance.com/en/docs/products/spot/rest-api ; https://github.com/binance/binance-spot-api-docs/blob/master/faqs/market_data_only.md

### Immediate next action
Resolve the applicable terms for non-commercial historical research using public Spot REST klines. In parallel, prepare the cohort manifest and validation specification without copying or retaining market-data payloads. Once a permitted route is documented, acquire the bounded initial cohort and begin Phase 1. No OKX bot changes.


## Phase 1 definition work opened — bounded Spot cohort (2026-12-07)

A first versioned feature-definition artifact has been created and read-back verified:
- `research/PHASE_1_UNIFIED_SCIENCE_FEATURE_CATALOG_v0.1.md`
- Commit: `c3ee1901942de364681627eef8a20520a70dcb3b`
- Blob SHA: `4a95b8194f8460057a6dcc8253f8584ecb1bdba1`

The draft contains 24 initial feature definitions across returns, volatility/range, relative activity, trend/momentum, compression/expansion, effort-versus-progress, market context and data-quality flags; ten initial falsifiable hypotheses; v2.1 lifecycle-label mapping; and leakage/robustness safeguards. It explicitly makes no predictive, profitability or causal claims and authorizes no trading or composite score.

### Bounded API schema smoke test

A fresh Binance Spot connector request was made for each of the ten initial USDT Spot cohort symbols (BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT, PARTIUSDT), interval=1d, limit=3, UTC. All ten returned three chronological records with the documented 12-field kline structure. The returned open timestamps corresponded to 2026-12-04, 2026-12-05 and 2026-12-06 UTC. This is a bounded connectivity/schema observation only: the payloads were not committed as a research dataset, no historical completeness or OHLCV quality gate was run, and no persistent acquisition is authorized.

### Phase status clarification

- Phase 1 definition work: STARTED as a draft catalog artifact.
- Formal Phase 0.3 exit: NOT PASSED.
- Formal Phase 1 data-analysis execution: NOT STARTED; it remains dependent on the minimum Phase 0.3 exit criteria, especially a documented permitted historical OHLCV route and Gate 1 validation.
- Binance public Spot REST: technically accessible; applicable terms for intended research use, retention and publication remain unresolved. Public endpoint access is not treated as a blanket data licence.
- Binance Vision remains RIGHTS HOLD; no ZIP/CSV/checksum payload was downloaded.
- The ten-symbol initial cohort is a bounded research cohort, not a full-market scan.

### Next work order

1. Resolve the terms applicable to non-commercial historical research, retention and publication using public Binance Spot REST klines.
2. Prepare a frozen ten-symbol cohort manifest with a single UTC observation timestamp, trading status, base/quote identity and archive date-range observations.
3. Once the route is documented as permitted, acquire a bounded sample and execute Gate 1 checks for timestamp uniqueness, gaps, OHLC consistency, nonnegative volume, quote/base volume semantics and source lineage.
4. Complete a concise Phase 0.3 exit review. Do not wait for full-market or delisted-symbol completeness.
5. Then formally activate Phase 1 analysis on the bounded cohort and incrementally expand coverage.

No OKX CryptoScalp Pro changes. No independent reviewer sign-off has been fabricated.

## Binance Vision rights decision — conditional local research approved (2026-12-07)

Project-owner decision: use the expressly stated non-commercial research permissions in Binance Vision Terms and Conditions v1.0 (last updated 2026-08-26) as the operating basis. The project will not wait for an individual Binance response before conducting bounded local research.

### Operational classification

- `CONDITIONAL_NONCOMMERCIAL_LOCAL_RESEARCH`: private/local non-commercial research and personal non-production historical backtesting, provided the CC BY-NC-SA 4.0 licence and all applicable dataset terms are followed.
- `HOLD_PUBLIC_REDISTRIBUTION`: do not publicly host or redistribute raw archives or derivative historical/real-time data feeds until the applicable licence obligations and scope have been separately reviewed.
- `HOLD_COMMERCIAL_PRODUCTION`: no commercial use, live proprietary trading execution, commercial order generation, compensated signal distribution, or integration into commercial trading-bot/platform products without the required separate written licence.

### Working controls

1. Acquire only a bounded initial cohort needed for research; do not mirror the full archive.
2. Keep raw ZIP/CSV payloads in the private local research environment; do not commit raw payloads to the public GitHub repository.
3. Record the official dataset source, retrieval UTC, exact object key, sidecar checksum, local SHA-256, licence/version and any transformations.
4. Attribute Binance Vision and preserve the applicable CC BY-NC-SA obligations for any permitted sharing of research outputs.
5. Treat third-party data embedded in a dataset as potentially subject to separate terms.
6. This is a documented operational interpretation for the stated non-commercial research use, not a legal opinion or blanket authorization for every downstream use.

### Phase 0.3 next action

Proceed with a small, bounded Binance Vision Spot 1d monthly ZIP sample for the frozen initial cohort, then run Gate 1: checksum verification, UTC timestamp interpretation, duplicate timestamps, daily interval gaps, OHLC consistency, nonnegative base/quote volume, trade-count validity, nulls and source lineage. Keep the result local/private. Update the coverage matrix only with observed evidence. Do not wait for full-market coverage or legacy-symbol resolution.

No changes to OKX CryptoScalp Pro. The independent human-review gate remains separate and open.


## Kraken market-data rights clarification — support ticket #23755644 (2026-12-07)

The project owner supplied a written response from Kraken Support (Larry, Kraken Market Data Team), dated 2026-12-06 16:39 GMT-8. The response states that programmatic collection, storage and analysis of Kraken market data are permitted for personal use, provided the underlying data are not sold, redistributed, sublicensed, published as a data service, or otherwise made available to third parties. It states there is no data-retention/deletion policy restriction for this personal-use scope, derived metrics may be used freely, and AI/ML use is permitted. Use remains subject to Kraken's applicable Terms of Service, API documentation, rate limits and law. If the use case changes to a customer-facing product, third-party access, publication/distribution, or other commercial use, Kraken asks to be contacted before proceeding.

Kraken Support additionally states that BTC/USD data are available from the market's beginning, are UTC-aligned, and therefore match UTC days for 1440-minute candles; no licence, written approval or fee is required for this stated personal-use scope.

### Operational classification

- `KRAKEN_PRIVATE_PERSONAL_RESEARCH_ALLOWED`: written provider support clarification permits private programmatic collection, storage, analysis and AI/ML use for the stated personal-use scope.
- `HOLD_THIRD_PARTY_DISTRIBUTION_AND_COMMERCIAL_PRODUCT`: no raw-data redistribution, sublicensing, data-service publication, third-party access, or commercial/customer-facing use under this clarification.
- Preserve the support ticket number, sender/team, message date, original-language email if available, and applicable terms/API version in the private provenance record. The email is user-supplied evidence; it has not been independently authenticated by this assistant.
- Do not generalize the BTC/USD 1440-minute UTC statement to every Kraken pair, market family, interval or archive format without checking the relevant product documentation.

### Research consequence and next actions

1. Kraken BTC/USD becomes an eligible private historical comparison source for the initial BTC daily-close validation, subject to API/archive semantics and rate limits.
2. Resume the existing Kraken OHLCVT archive pilot only as a bounded, private data-integrity task. The three existing multipart files are not a complete archive until the provider's expected part count/size and final archive checksum are established; do not merge or extract an incomplete set.
3. For the BTC cross-provider study, compare identical UTC dates and daily boundaries. Keep Kraken BTC/USD spot separate from Binance Spot BTCUSDT, Binance USDⓈ-M perpetual, Binance COIN-M perpetual and Massive X:BTCUSD. Do not compare volume as if units/market scope were equivalent.
4. Record Kraken OHLCVT base-volume semantics and omitted no-trade intervals; absence of a row must not be converted into a zero-volume candle without an explicit normalization rule.
5. Run a bounded Kraken BTC/USD daily sample and quality checks (UTC boundary, duplicate timestamps, gaps, OHLC validity, nonnegative volume, row count and provenance) before using it as corroboration. Retain raw payloads privately; publish only permitted summaries/derived metrics.
6. This rights clarification does not close Phase 0.3 by itself. The initial cohort, permitted acquisition route, lineage, gap semantics and Gate 1 quality validation still need to be documented. It does not change Binance Vision rights status or authorize any OKX CryptoScalp Pro integration.



## Kraken OHLCVT archive completeness — official provider documentation cross-check (2026-12-07)

Kraken Support's official downloadable OHLCVT article (last updated 2026-11-02) was reviewed:
https://support.kraken.com/articles/360047124832-downloadable-historical-ohlcvt-open-high-close-volume-trades-data

The current full-archive instructions explicitly enumerate five parts, .part00 through .part04, each approximately 2 GB. The documented Windows reassembly command includes all five parts in order. The article publishes the expected SHA-256 of the reassembled ZIP: bc273e9027470b07d790a7fa4df9bb43f0dfc527c20c6ecae48402e123e7b1c7. The official page also links the per-part checksum manifest:
https://assets.kraken.com/marketing/institutions/OHLCVT_Full_PARTS_SHA256SUMS.txt
The manifest endpoint was not readable through the available web fetch route in this run; therefore individual published part hashes have not been compared.

### Consequence for the existing local pilot

The user previously reported only part00, part01, and part02 present, each 2,097,152,000 bytes, with local SHA-256 values recorded in the earlier continuation section. On the official five-part specification, part03 and part04 are missing from that reported set. The archive is therefore incomplete and must not be concatenated or extracted yet. The three reported hashes remain user-reported and have not been independently recomputed or compared with Kraken's per-part manifest.

Kraken's article specifies:
- OHLCVT rows: timestamp, open, high, low, close, volume, trades, no header.
- Timestamps are Unix/POSIX epoch timestamps.
- Available intervals include 1, 5, 15, 60, 240, 720 and 1440 minutes.
- Volume is in base-asset units; trade count is the number of individual trades.
- Only intervals with trades are included; missing intervals are not zero-filled.
- The full archive covers market history through 2026-09-30.
- Kraken REST OHLC is limited to the latest 720 candles for the requested interval.
These are provider-documented semantics, not a validation of the local payload.

### Phase 0.3 impact

- Kraken BTC/USD is an eligible private research route under the user-supplied support clarification, subject to its stated personal-use restrictions; the email remains user-supplied and not independently authenticated.
- Kraken's archive packaging and data semantics are now provider-documented.
- Gate 1 remains NOT PASSED for Kraken archive payload integrity: two of five parts are missing from the reported local set, per-part checksums were not retrievable, and no merged archive/CSV rows were inspected.
- This does not block all Phase 1 preparation, but it does block claiming Kraken raw archive validation.
- Next action for the local machine: obtain part03 and part04, compare all five parts to Kraken's published manifest, concatenate in the documented order, then verify the assembled ZIP against the published full-archive SHA-256 before extraction. Do not overwrite or delete the existing parts.

### Source and evidence classification

- Five-part count/order and full ZIP SHA-256: CONFIRMED by Kraken's official support article.
- OHLCVT schema, timestamp, volume, trades and missing-interval semantics: CONFIRMED by the same official article.
- Existing three local files' actual integrity: UNRESOLVED (reported hashes only; no local file access in this agent environment).
- Kraken individual part hashes: UNRESOLVED (linked manifest not readable in this run).
- BTC/USD specific UTC daily alignment: supported by the user-supplied Kraken Support ticket response; do not generalize to other pairs or formats.

No OKX CryptoScalp Pro changes. No public raw-data redistribution. Independent reviewer gate remains separate.


## Execution checkpoint — Kraken recovery and Phase 0.3 exit decision (2026-12-07)

### Kraken archive: provider facts rechecked
The official Kraken OHLCVT article was reopened on 2026-12-07:
https://support.kraken.com/articles/360047124832-downloadable-historical-ohlcvt-open-high-close-volume-trades-data

Confirmed provider instructions:
- Full archive consists of exactly five ordered parts: .part00 through .part04, each approximately 2 GB.
- Official Windows reassembly order is .part00 + .part01 + .part02 + .part03 + .part04.
- Expected assembled ZIP SHA-256: bc273e9027470b07d790a7fa4df9bb43f0dfc527c20c6ecae48402e123e7b1c7.
- Official per-part manifest URL: https://assets.kraken.com/marketing/institutions/OHLCVT_Full_PARTS_SHA256SUMS.txt
- The manifest URL returned an access error through the available retrieval route in this run. No per-part official hashes were obtained.
- The user's previously reported local set still contains only .part00–.part02. This environment cannot inspect the user's Windows E: drive, so no claim is made that .part03/.part04 have been downloaded or that any local hash has been recomputed.
- Do not concatenate, extract, overwrite, or delete until all five local parts match the official per-part manifest and the assembled ZIP matches the expected full checksum.

Provider data semantics re-confirmed:
- CSV fields: timestamp, open, high, low, close, volume, trades; no header.
- Timestamp is Unix/POSIX epoch.
- Volume is base-asset quantity; trades is individual trade count.
- Only intervals containing trades are included; missing intervals are not zero-filled.
- 1440-minute candles are available; REST OHLC is limited to the latest 720 candles.
- The user-supplied Kraken Support ticket statement about BTC/USD UTC alignment remains pair-specific user evidence, not independently authenticated and not generalized to other pairs.

### Kraken scheduled verification agent
The existing automation was read back and is enabled:
- Title: Kraken BTC Veri Doğrulama
- Schedule: daily, DTSTART 2026-12-08 08:00 Europe/Istanbul (flexible recurring schedule; not a guaranteed exact execution minute)
- Next run reported: 2026-12-08 08:00 +03:00
- An immediate run was requested on 2026-12-07 and accepted for execution in the current conversation. Acceptance is not a completed research result.
This is scheduled automation, not a continuously running worker.

### Phase 0.3 / Phase 1 decision
Phase 0.3 is NOT CLOSED. The minimum exit gate is not yet evidenced because:
1. Binance Vision payload retrieval remains behind the recorded rights HOLD.
2. No bounded raw OHLCV payload for the ten-symbol initial cohort has yet passed content-level Gate 1 checks in the available record.
3. Kraken's local multipart archive is incomplete in the last user-reported state and per-part checksums remain unresolved.

Do not hold Phase 1 design/preparation hostage to Kraken's full-market archive. The Phase 1 feature catalog exists as a draft, but it explicitly does not authorize bulk acquisition or claim Phase 0.3 passed. A Phase 1 data-validation pilot may begin only after selecting a permitted bounded acquisition route and recording a raw sample with reproducible provenance. Current 10-symbol candidate cohort remains BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT, PARTIUSDT (Binance Spot, USDT quote); membership/status must be snapshotted at acquisition time.

### Next executable gate
A. On the user's Windows machine: retrieve .part03 and .part04 from Kraken's official links, verify all five part hashes against the published manifest, concatenate in order, verify the full ZIP SHA-256, then inspect BTC/USD 1440-minute rows. No local action has been performed by this assistant.
B. In the research environment: resolve an explicitly permitted source route for a small ten-symbol 1d raw sample; run timestamp/UTC, duplicate, missing-interval, OHLC, volume, trade-count, null and lineage checks. Keep source/market/quote semantics separate.
C. Only after A or an independently sufficient alternative source route and B are evidenced, close Phase 0.3 with a signed-off bounded-scope decision and formally open Phase 1.

No OKX CryptoScalp Pro changes or integration. No raw data redistribution.


## Kraken BTC/USD focused verification — archive checksums and REST semantics (2026-12-08)

### Official archive integrity metadata

Kraken's official OHLCVT support article enumerates exactly five ordered parts, `.part00` through `.part04`, each described as approximately 2 GB. Its Windows concatenation order is 00, 01, 02, 03, 04. The official per-part SHA-256 manifest is now readable and has been checked against the three hashes previously reported by the project owner:

| Part | Official SHA-256 | Comparison with user-reported hash |
|---|---|---|
| part00 | `12ce809a0cc12c421f9bb871434f71eca8b3c258cb194efae258318a683b9491` | MATCH |
| part01 | `7086e1915e79b5157fae05978ca9603da7f918a091652b5fdedda7d7a53d03ee` | MATCH |
| part02 | `880fcf84e177e50ca946f3f5cb6d57c721a4950853ca1bf6bdde526896013cc7` | MATCH |
| part03 | `3fa1fdfbb94c5a3cc861068a11b5c309502a8ac8da0f4c6f091c5a2968451157` | Not locally checked |
| part04 | `db2c8b80c92a2e09b3f71f464b0b55574bd56c645d2560169dbbe4887b9c00eb` | Not locally checked |

The three MATCH results establish that the owner-reported hash strings exactly equal Kraken's published expected hashes; they do **not** establish that the local files currently present on the user's computer hash to those values. This agent cannot access the user's Windows E: drive and has not recomputed any local file hash. No missing part was downloaded; no files were concatenated or extracted.

Kraken publishes the assembled ZIP SHA-256 as `bc273e9027470b07d790a7fa4df9bb43f0dfc527c20c6ecae48402e123e7b1c7`. Exact byte sizes for each part are not stated in the official article or checksum manifest; only “approximately 2 GB” is documented. Do not infer exact sizes from that phrase. Full archive coverage is through 2026-09-30.

### BTC/USD OHLCVT semantics and daily boundary

The official OHLCVT article documents headerless CSV rows as `timestamp, open, high, low, close, volume, trades`; timestamps are Unix/POSIX epoch values, prices are in quote-asset units, volume is quantity in the base asset, and trades is the number of individual trades. Only intervals containing trades are emitted; missing archive rows represent no-trade intervals and are not zero-filled. The archive offers 1440-minute intervals.

The project's Kraken Support ticket #23755644 response, supplied by the owner, specifically states that BTC/USD 1440-minute candles are UTC-aligned. This is treated as **SUPPORTED** owner-supplied provider correspondence, not independently authenticated identity evidence or a direct payload-level test. It is scoped only to BTC/USD 1440-minute candles; it is not generalized to other Kraken pairs, intervals, products or market types.

### Public REST OHLC endpoint: documented behavior

Kraken's official REST OHLC documentation states:
- `interval=1440` is supported.
- Response candle timestamps are Unix seconds (the example payload uses a 10-digit epoch value); do not confuse this with the separate Trades endpoint's nanosecond `since` cursor.
- The response contains up to 720 most recent committed candles plus one always-present current, uncommitted candle (up to 721 total). Older history cannot be paged into view.
- `since` is an integer Unix timestamp; it returns entries starting at or after that time only within the latest available window. It is intended for polling using the previous response's `last` value, not for bypassing the 720-committed-candle history limit.
- A no-trade interval is explicitly represented with count=0, OHLC equal to the previous close, and VWAP/volume=0. This differs from the downloadable archive, where no-trade intervals are omitted.

A small live REST payload was not retained or admitted as a research sample in this run. The endpoint is suitable for a bounded recent read-only smoke test, but its final row must be excluded from completed-day calculations until the interval has closed and a later response confirms it as committed. REST history alone cannot validate long historical coverage.

### Cross-source comparison protocol

Keep these instruments as separate venue/market-family series:
1. Kraken BTC/USD Spot.
2. Binance BTCUSDT Spot.
3. Binance BTCUSDT USDⓈ-M perpetual.
4. Binance BTCUSD_PERP COIN-M perpetual.
5. Massive X:BTCUSD, with its instrument/feed definition recorded before comparison.

Compare only matching UTC daily dates and completed daily closes. Do not equate spot and perpetual markets, quote currencies, contract specifications, settlement conventions, or Massive's feed definition. Compare close prices/returns only after confirming the same UTC boundary and valid date coverage. Do not compare volume as though units or market scope were interchangeable: Kraken OHLCVT volume is BTC base quantity; Binance Spot kline fields distinguish base and quote volume; derivatives and Massive volume fields require their own contract/feed semantics.

### Evidence classification and gate

- **CONFIRMED:** Kraken's official five-part list/order; published part00–part04 SHA-256 values; assembled ZIP SHA-256; documented OHLCVT schema, epoch timestamp, base-volume and trade-count meanings, archive no-trade omission; REST 720 committed-candle limit, current uncommitted row, since behavior and explicit no-trade zero-count representation.
- **SUPPORTED:** owner-supplied Kraken Support ticket #23755644 statement that BTC/USD 1440-minute candles align to UTC days; owner-reported part00–part02 hash strings match Kraken's official manifest exactly.
- **UNRESOLVED:** actual current local part00–part02 bytes and their sizes; whether part03/part04 are present locally; local hash verification of all five parts; assembled ZIP checksum; inspection of BTC/USD 1440-minute rows; direct payload confirmation of UTC day boundaries; any date-matched close comparison with Binance Spot, USDⓈ-M, COIN-M or Massive. No cross-source price/volume dataset was acquired in this run.

Official sources:
- https://support.kraken.com/articles/360047124832-downloadable-historical-ohlcvt-open-high-low-close-volume-trades-data
- https://assets.kraken.com/marketing/institutions/OHLCVT_Full_PARTS_SHA256SUMS.txt
- https://docs.kraken.com/api-reference/market-data/get-ohlc-data

Scope remains private personal research under the user-supplied support clarification. No third-party distribution, public data service or commercial use is proposed. No OKX CryptoScalp Pro changes.


## Kraken BTC/USD live REST smoke test and matched UTC close comparison — 2026-12-09

A bounded, read-only public REST request was made to:
https://api.kraken.com/0/public/OHLC?pair=XBTUSD&interval=1440&since=1796515200

The response returned four daily rows beginning at UTC midnights 2026-12-06, 2026-12-07, 2026-12-08 and 2026-12-09. The `last` cursor was 1796688000 (2026-12-08 00:00:00 UTC), while the final row began 2026-12-09 00:00 UTC. Consistent with the official API documentation, the Dec 9 row is the current uncommitted candle and is excluded. The completed Dec 8 Kraken BTC/USD Spot close was 47,285.0 USD. The response also demonstrates Unix-second candle timestamps and the 00:00 UTC daily open boundary for this observed BTC/USD sample. This is a transient smoke-test observation, not a retained historical dataset or an independent test of the full archive.

For the same UTC date (2026-12-08), read-only daily kline/aggregate requests returned these completed closes:

| Series (kept separate by market/feed) | UTC daily close | Difference vs Kraken |
|---|---:|---:|
| Kraken BTC/USD Spot | 47,285.00 USD | baseline |
| Binance BTCUSDT Spot | 47,328.08 USDT | +9.11 bps |
| Binance BTCUSDT USDⓈ-M perpetual | 47,306.50 USDT | +4.55 bps |
| Binance BTCUSD_PERP COIN-M perpetual | 47,260.50 USD contract quote | -5.18 bps |
| Massive X:BTCUSD crypto aggregate | 47,422.00 USD | +28.97 bps |

The Binance Spot, USDⓈ-M and COIN-M observations were requested separately with UTC 1d bars and the exact open-time window 2026-12-08 00:00 through 2026-12-09 00:00 UTC. Their Dec 9 rows were excluded. Massive returned one UTC daily aggregate for Dec 8. Price differences are descriptive cross-venue/feed observations only; they are not evidence of a bad feed or an executable arbitrage. Massive's underlying exchange/feed composition and aggregation details for this ticker remain to be pinned to the exact entitlement/product specification. Contract/quote conventions also remain distinct.

No volume comparison is made. Kraken's base-asset BTC volume, Binance Spot base/quote volumes, derivatives contract volumes and Massive aggregate volume are not assumed interchangeable. The Massive endpoint documentation states UTC aggregates and that no bar is generated for intervals without qualifying trades; its feed composition/volume unit still needs explicit confirmation for this ticker.

### Classification

- **CONFIRMED:** A live Kraken public OHLC response was obtained for XBTUSD at interval 1440; response timestamps are Unix seconds; the Dec 8 completed close and Dec 9 current-row distinction are directly observed. Separate Binance Spot, USDⓈ-M, COIN-M and Massive daily records were obtained for the same UTC date; only the Dec 8 completed closes were compared.
- **SUPPORTED:** The Dec 8 observed Kraken candle starts at 00:00 UTC, consistent with the user-supplied Kraken Support ticket #23755644 statement that BTC/USD 1440-minute candles align to UTC days. The correspondence remains user-supplied and sender identity has not been independently authenticated.
- **UNRESOLVED:** Full historical archive local integrity and BTC/USD CSV content; no-trade row handling in this small sample (no zero-count interval was encountered); Massive ticker feed composition and volume unit; longer matched-date cross-source bias/dispersion; exact local existence/size/hash of all five archive parts. The user's computer was not accessed. No archive part was downloaded, joined or extracted.

### Sources

- Kraken OHLCVT archive documentation: https://support.kraken.com/articles/360047124832-downloadable-historical-ohlcvt-open-high-close-volume-trades-data
- Kraken part checksum manifest: https://assets.kraken.com/marketing/institutions/OHLCVT_Full_PARTS_SHA256SUMS.txt
- Kraken REST OHLC documentation: https://docs.kraken.com/api-reference/market-data/get-ohlc-data
- Kraken public read-only sample: https://api.kraken.com/0/public/OHLC?pair=XBTUSD&interval=1440&since=1796515200
- Massive Crypto Custom Bars documentation: https://massive.com/docs/rest/crypto/aggregates/custom-bars
- Binance Spot REST klines: https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints
- Binance USDⓈ-M klines: https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Kline-Candlestick-Data
- Binance COIN-M klines: https://developers.binance.com/docs/derivatives/coin-margined-futures/market-data/Kline-Candlestick-Data

The cross-source rows above are limited derived observations for the private research comparison; no raw response dump or bulk dataset was committed. No third-party data distribution or commercial use is authorized or proposed. No changes to OKX CryptoScalp Pro.
