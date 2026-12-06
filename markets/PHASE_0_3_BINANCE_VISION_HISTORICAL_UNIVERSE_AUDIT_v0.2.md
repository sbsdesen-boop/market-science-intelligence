# Phase 0.3 — Binance Vision, Historical Universe and Provider Coverage Audit v0.2

**Prepared:** 2026-12-07 UTC  
**Status:** PARTIAL — metadata and documentation audit advanced; no dataset downloaded; Gate 1 remains OPEN/NOT PASSED.  
**Scope:** Binance Vision archive discoverability, correction/checksum documentation, historical-symbol limitations, market-type decisions, and Massive access evidence.

## Executive decision

The read-only audit found a concrete BTCUSDT Spot monthly archive listing from **2017-08 through 2026-10** (111 expected monthly object keys) with ZIP and .CHECKSUM sidecars visible in the directory listing. This is evidence of object discoverability for one symbol and interval only. It does not establish ZIP integrity, daily row continuity, completeness across all symbols, or delisted-asset coverage.

The official Binance Public Data README documents daily/monthly archives, Spot/ USD-M / COIN-M kline schemas, checksum sidecars, and two correction-log entries. The specific checksum sidecar content was not independently retrieved in this pass, and no ZIP payload or correction payload was downloaded.

**Rights gate remains HOLD.** The Vision terms reviewed are version 1.0 dated 2026-08-26. They provide CC BY-NC-SA 4.0 non-commercial terms, exclude commercial use absent a separate written enterprise licence, prohibit specified live/commercial trading and commercial bot integrations, and impose attribution/share-alike obligations. Project use compatibility has not been approved. No archive download or reuse is authorized by this report.

## 1. Binance Vision archive discoverability

### Confirmed listing observation
Directory inspected:
`data/spot/monthly/klines/BTCUSDT/1d/`

The listing displayed monthly ZIP files and matching .CHECKSUM sidecars from `BTCUSDT-1d-2017-08` through `BTCUSDT-1d-2026-10`. Inclusive calendar-month count: **111**.

This is a prefix listing, not a download. It does not prove:
- each ZIP is valid or contains every expected UTC daily row;
- no missing days exist within files;
- every other symbol has the same date coverage;
- the archive contains all historically listed/delisted symbols;
- corrections have already been applied to every file vintage.

### Archive organization and data schema
README states:
- public data is organized into daily or monthly files;
- all symbols are supported as an archive design statement;
- daily files become available the next day and monthly files at the first Monday of the month;
- Spot klines derive from `/api/v3/klines`;
- USD-M and COIN-M klines have separate source endpoints and separate field semantics;
- Spot timestamps from 2025-01-01 onward are in microseconds; the API probes previously used milliseconds. Raw timestamp values and source units must be preserved before normalized UTC fields are derived.

Spot kline fields: open time, OHLC, base volume, close time, quote volume, trade count, taker-buy base volume, taker-buy quote volume, ignore. USD-M and COIN-M have different volume field meanings. Do not pool raw volume across them.

### Checksum and correction evidence
README confirms a same-folder `.CHECKSUM` sidecar per ZIP and gives SHA-256 verification commands.

README correction log lists:
- **2022-08-08:** kline update archive; note says inconsistent data fixed.
- **2022-04-21:** aggregate-trade update archive; aligns with the 2022-04-12 Spot aggregate-trade data change.

The aggregate-trade correction is not a kline correction and must remain a separate lineage. The correction log links replacement archive and old/new checksum references, but those payloads were not inspected here. The BTCUSDT 2017-08 sidecar body fetch failed in this pass; no checksum has been independently matched to a downloaded ZIP.

## 2. Historical symbols and delisted universe

Current `exchangeInfo` is a current-state listing, not a historical symbol master. It cannot identify all delisted pairs, renamed symbols, quote migrations, contract expiries, or periods when a symbol was active.

The present audit has one concrete archive prefix example (BTCUSDT 1d) and documentation that the archive supports symbols. It has **not** performed an exhaustive object-key crawl across Spot, USD-M, and COIN-M. Therefore no count of historical unique symbols, delisted symbols, first/last listing dates, or historical market coverage is asserted.

Required historical instrument key should preserve at least:
- venue and market family;
- raw symbol and normalized base/quote where derivable;
- contract type, expiry, multiplier and settlement asset for derivatives;
- first observed archive object date and last observed archive object date;
- official listing/delisting evidence where available;
- alias/migration relationship with evidence and effective UTC dates;
- source and retrieval vintage.

An archive's first file date is only first observed archive availability, not necessarily official listing date.

## 3. Scope decisions for Phase 0.3

| Market family | Decision | Treatment |
|---|---|---|
| Spot | **Core scope** | Primary historical event universe; pair + quote currency remain distinct |
| Spot Margin | **Overlay, not additive** | Permission subset of Spot; track margin eligibility separately over time if historical records exist |
| USDⓈ-M Futures | **Separate extension** | Include only crypto-underlying contracts in crypto derivative research; keep TradFi underlyings out; never merge with Spot |
| COIN-M Futures | **Separate extension** | Preserve inverse/coin-margined contract semantics, contract multiplier and settlement; never merge with Spot or USDⓈ-M |
| Options | **Out of core Phase 0.3; future extension** | Distinct payoff, strike, expiry and underlying dimensions; report separately if later scoped |

Current metadata snapshots (not historical universe counts):
- Spot: 3,763 symbols; 1,388 TRADING; 2,375 BREAK.
- Spot margin-enabled subset: 813 TRADING symbols; subset of Spot, not additive.
- USDⓈ-M: 961 instruments; 822 TRADING, 138 SETTLING, 1 PENDING_TRADING; 568 TRADING instruments with COIN underlying classification. Non-crypto underlyings must be excluded from crypto universe counts.
- COIN-M: 30 contracts; 30 TRADING.
- Options: 2,040 symbols; 1,990 TRADING CRYPTO-underlying and 50 CLOSED_MARKET COMMODITY-underlying; separate extension.

The Spot snapshot is newer than the USDⓈ-M and COIN-M snapshots by approximately 43 hours. These are not synchronized universe counts.

## 4. Massive — separate access rows

| Dataset | Prior observed access evidence | Decision |
|---|---|---|
| Crypto custom bars `/v2/aggs/ticker/{cryptoTicker}/range/...` | BTCUSD daily 2016/2017/2018/2020 returned NOT_ENTITLED; 2024 returned RATE_LIMIT (inconclusive); 2026 sample succeeded | Not a proven historical primary source |
| Crypto grouped daily `/v2/aggs/grouped/locale/global/market/crypto/{date}` | 2016 NOT_ENTITLED; 2026-12-05 returned records | Isolated date only; no long-range entitlement established |
| Crypto ticker reference `/v3/reference/tickers` | Current BTCUSD lookup returned one record; 2016 query empty; broad active=false query empty | Delisted coverage and pagination remain unverified |

The prior entitlement evidence is retained as historical test evidence; this pass did not rerun paid/plan-limited Massive requests. RATE_LIMIT must not be translated into NOT_ENTITLED or success. Massive and Binance price/volume series remain separate by provider, venue and quote/instrument definition.

## 5. Source rights decision

**Binance Vision: HOLD — no download, cache, extraction, processing or redistribution approval.**

The reviewed terms state:
- CC BY-NC-SA 4.0 applies to datasets and derivatives;
- permitted non-commercial uses are limited to academic research, non-monetized open educational projects, personal non-production historical backtesting and non-commercial open-source data-science evaluations;
- commercial utilization requires a separate written enterprise data licence;
- live proprietary trading execution, automated commercial order generation, compensated signal distribution and commercial trading-bot integration are prohibited;
- derivative redistribution carries attribution and same-license requirements;
- posted rate limits and download protocols must be respected.

The project owner must review the full current Vision terms and underlying Binance Terms of Use against the actual intended use. This report does not provide legal advice or approve compatibility. OKX CryptoScalp Pro remains fully separate; no Vision dataset may be routed into it under this project workflow.

## 6. Evidence classification

### Verified
- BTCUSDT Spot monthly 1d directory listing exposes 111 expected month keys from 2017-08 through 2026-10, with ZIP and checksum sidecar names.
- README describes daily/monthly archives, kline schemas for Spot/USD-M/COIN-M, timestamp-unit change for Spot from 2025-01-01, checksum verification, and correction log entries.
- Vision terms version/date and principal non-commercial/commercial restrictions reviewed.
- Current Binance market metadata snapshots and their status counts are recorded separately.

### Hypotheses / planning
- Binance Vision may be a viable source for a bounded historical Spot panel from the first available object date onward, if rights are cleared and exhaustive per-symbol inventories and file-level QA pass.

### Unknown / incomplete
- Exact per-symbol archive completeness beyond BTCUSDT 1d.
- Actual file checksums matched to downloaded payloads.
- Kline correction archive affected-object list and old/new hash reconciliation.
- Complete historical symbol/delist/alias universe.
- Historical USD-M and COIN-M object coverage.
- Legal compatibility of the project's intended use with Vision terms.
- Massive entitlements outside previously tested dates.

## 7. Next execution plan

1. Obtain and record project-owner rights decision for Binance Vision; until then no downloads.
2. Complete metadata-only object-key inventory by market family, symbol and interval; capture first/last archive month and missing-month candidates.
3. Inspect correction manifests and checksum sidecars only after rights gate is cleared, then validate downloaded file hashes against sidecars.
4. Build a separate historical symbol master and alias/delist evidence table; never infer from current exchangeInfo alone.
5. Preserve market-family scope decisions above in the Phase 0.3 matrix.
6. Keep Massive custom bars, grouped daily and ticker reference as distinct source rows; refresh entitlement only if user authorizes the provider access and it is within existing plan.
7. Gate completion on reproducible inventory, documented gaps, rights review, and independent human review.

**Gate 1 decision: NOT PASSED.** This is a meaningful metadata/documentation milestone, not a completed historical coverage audit.
