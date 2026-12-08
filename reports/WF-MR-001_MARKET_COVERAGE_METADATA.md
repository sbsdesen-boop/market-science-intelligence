# WF-MR-001 — Market Coverage Metadata (bounded pass)

**As of:** 2026-12-08 UTC  
**Role:** Market Universe & OHLCV  
**Status:** PARTIAL — documentation-level metadata verified; object-index crawl and historical coverage remain NOT TESTED  
**Evidence grade:** E2 for official README structure; no file-level coverage claim

## Scope actually performed

Read-only review of Binance's official `binance-public-data` README and downloader documentation. No archive ZIPs or market-data payloads were downloaded. No S3/object-index crawl was completed in this pass.

## Confirmed from official documentation

1. Binance describes `data.binance.vision` as its public historical-data archive, organized into daily and monthly files. The README states that daily data becomes available the next day and monthly data on the first Monday of the month.
2. The documented Spot kline path pattern is:
   `data/spot/{daily|monthly}/klines/{SYMBOL}/{INTERVAL}/{SYMBOL}-{INTERVAL}-{YYYY-MM[-DD]}.zip`
3. The repository separately documents Spot, USD-M Futures (`um`) and COIN-M Futures (`cm`) datasets. They must remain distinct market types.
4. Each ZIP has a sibling `.CHECKSUM` file. This supports file-integrity checking against the supplied digest; it does not establish candle correctness, historical completeness, or absence of upstream revisions.
5. The README lists archive update packages, including a Spot kline correction package dated 2022-08-08 and an aggregate-trade update package dated 2022-04-21.
6. Spot data from 2025-01-01 onward uses microsecond timestamps, according to the README. Timestamp interpretation must therefore be product- and date-aware.
7. The official Python downloader documentation exposes market-type selection for Spot, USD-M and COIN-M and supports symbol, interval and date-bound filters. Its default kline download start date is documented as 2020-01-01; that downloader default is not evidence that the archive itself begins in 2020.

## Not established in this pass

- No complete S3/object listing or file-level manifest was retrieved.
- No earliest/latest archive date was established per symbol, interval or market type.
- No historical delisted-symbol universe or alias/migration map was established.
- No per-symbol missing-month/day, checksum availability or correction-application matrix was generated.
- No evidence supports a claim that all 2016–2026 assets or intervals are covered.
- Options and margin coverage were not audited in this task.

## Evidence and source links

- Official README: https://github.com/binance/binance-public-data/blob/master/README.md
- Official downloader documentation: https://github.com/binance/binance-public-data/blob/master/python/README.md
- Official repository: https://github.com/binance/binance-public-data
- Archive origin named by the README: https://data.binance.vision/

## Current decision

**PARTIAL / CONTINUE.** The archive's documented organization, market-type distinctions, checksum companions, correction history and timestamp boundary are sufficiently established for an initial metadata note. The Market task must remain `in_progress` until a reproducible object-index/file-manifest audit records exact paths and date coverage. Independent validation has not been performed.

## Next bounded actions

1. Retrieve the official object listing using a reproducible, read-only listing method.
2. Capture a bounded manifest sample for Spot, USD-M and COIN-M klines, preserving symbol, interval, package period and checksum companion.
3. Determine whether historical delisted symbols can be enumerated from the archive listing; if not, record the limitation and identify a separate authoritative listing-history source.
4. Do not bulk-download ZIP payloads during this metadata task.
