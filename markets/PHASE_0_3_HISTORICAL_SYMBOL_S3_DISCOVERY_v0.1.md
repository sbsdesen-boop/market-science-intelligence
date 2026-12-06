# Phase 0.3 — Historical Symbol Inventory: S3 Prefix Discovery v0.1

**Prepared:** 2026-12-07 UTC  
**Status:** IN PROGRESS — first read-only S3 symbol-prefix discovery recorded; no complete historical symbol master yet.  
**Rights gate:** HOLD. No archive payloads downloaded or processed.

## 1. Discovery method

The Binance Vision public bucket was queried through its S3-compatible ListObjects interface using `delimiter=/` and the prefix:

`data/spot/monthly/klines/A`

This returned CommonPrefix-style folder paths, allowing exact symbol-folder names to be read without retrieving ZIP/CSV market-data objects.

Visible examples included:
- `ADABIDR`
- `ADAPAX`
- `AIONUSDT`
- `ADADOWNUSDT` / `ADAUPUSDT`
- multiple AAVE, ADA, ALGO, ATOM and AVAX quote-currency pairs.

These examples demonstrate that the archive namespace contains legacy quote markets and leveraged-token-style symbols that should not be assumed to exist in today's active `exchangeInfo` output. They are archive folder names only; they do not establish exact listing or delisting dates, tradability throughout any period, or daily OHLCV completeness.

## 2. Dataset inventory run

A structured metadata-only inventory job was started:
- Dataset ID: `f5457ad8-26e1-443c-9cae-bed758080b28`
- Run ID: `713cc997-bc4e-4bc2-bb23-2b3d8ea0500a`
- Status at creation: `populating`
- Requested target: 250 rows
- Wallet-supported initial target: 70 rows
- Output was not ready at the time of this record.

Dataset page: https://agent.tinyfish.ai/playground/datasets/f5457ad8-26e1-443c-9cae-bed758080b28

The intended schema keeps each raw symbol separate by market family and records monthly/daily folder presence, oldest/newest monthly period only when directly observed, listing coverage limitations, and source listing URL. No ZIP/CSV payload, checksum, trade or OHLCV content is in scope.

## 3. Evidence classification

### Verified
- S3-compatible listing endpoint is accessible for the Spot monthly kline prefix.
- The A-prefix listing exposes many exact symbol folder paths, including the examples above.
- Binance's official public-data README describes archive folder conventions and says the helper script fetches currently running symbols; this reinforces that current exchangeInfo/script output is not a historical symbol registry. Source: https://github.com/binance/binance-public-data/blob/master/README.md

### Hypothesis / interpretation
- Legacy quote-market folders and leveraged-token-style symbols are likely to include historical instruments no longer present in the current active symbol set. This must be checked against per-symbol monthly child listings and official listing/delisting records before classification.

### Not established
- Total count of unique Spot archive symbols.
- Exhaustive coverage across all prefixes/pages.
- Exact oldest/newest month for symbols other than previously inspected BTCUSDT.
- Historical USD-M and COIN-M symbol counts or per-contract date ranges.
- Official listing/delisting dates and alias migrations.
- Any OHLCV completeness, checksum integrity or data rights clearance.

## 4. Next steps

1. Complete paginated/partitioned CommonPrefixes enumeration for Spot monthly and daily klines; preserve raw symbols exactly.
2. For each discovered symbol folder, inspect child interval prefixes and 1d monthly object keys to record first/last archive month and gaps.
3. Repeat separately for USD-M and COIN-M futures; preserve contract identifiers, expiry and settlement semantics.
4. Cross-reference candidate lifecycle dates with official Binance listing/delisting announcements; archive first-seen is not official listing date.
5. Deduplicate only exact same raw symbol within same market family; never merge Spot and futures symbols.
6. Keep acquisition blocked pending written rights/use decision and human approval.

**Gate 1 remains NOT PASSED.** This is an initial namespace-discovery milestone, not a complete historical universe.
