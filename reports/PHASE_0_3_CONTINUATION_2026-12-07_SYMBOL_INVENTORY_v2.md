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
