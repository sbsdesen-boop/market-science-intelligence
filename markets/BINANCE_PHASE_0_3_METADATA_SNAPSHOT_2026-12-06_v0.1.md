# Momentum Radar — Binance Phase 0.3 Metadata Snapshot Audit v0.1

**Observed:** 2026-12-06 (UTC)  
**Purpose:** Read-only current instrument-universe metadata refresh for Phase 0.3.  
**Boundary:** Metadata only. No OHLCV/trades/order-book data downloaded, no historical coverage inferred, no rights approval implied.

## 1. Source observations

| Venue / market | Server time (UTC) | Total records | Status breakdown |
|---|---:|---:|---|
| Binance Spot | 2026-12-06T21:55:21.907Z | 3,763 symbols | 1,388 TRADING; 2,375 BREAK |
| Binance USDⓈ-M Futures | 2026-12-05T02:54:10.763Z | 961 instruments | 822 TRADING; 138 SETTLING; 1 PENDING_TRADING |
| Binance COIN-M Futures | 2026-12-05T02:54:10.764Z | 30 contracts | 30 TRADING |
| Binance Options | 2026-12-06T21:55:40.696Z | 2,040 option symbols | 1,990 TRADING; 50 CLOSED_MARKET |

Spot margin-enabled subset: **813 TRADING spot symbols** where `isMarginTradingAllowed=true`. Quote distribution within this subset: USDT 512, USDC 213, USD1 23, U 38, BTC 15, ETH 4, BNB 1, FDUSD 6, SOL 1. This is a permission-filtered subset of Spot, not a separate additive universe.

USDⓈ-M: 568 TRADING instruments have `underlyingType=COIN`; other underlying classes include index, commodity, equity, premarket, FX and regional equity categories. The total 822 TRADING instruments must not be reported as 822 crypto-coin contracts.

COIN-M: 30 TRADING contracts, all with COIN underlying classification in the returned metadata.

Options: 2,040 symbols comprise 1,990 CRYPTO and 50 COMMODITY underlying types. The endpoint also returned 10 option-contract definitions and one settlement asset (USDT). Options remain a separate derivatives sub-class and are not added to Spot or Futures totals.

## 2. Snapshot alignment and comparison

The Spot snapshot is **43h 01m 11.144s newer** than the USDⓈ-M and COIN-M snapshots. These outputs are not a synchronized multi-market snapshot. A synchronized refresh is still required before cross-market universe comparison.

Compared with the 2026-12-06 16:32:37.713Z Spot snapshot recorded in the Central Information Register v1.2, the current read returned 3,763 total records versus 3,723 previously, while TRADING remained 1,388; BREAK records increased from 2,335 to 2,375. This is a metadata observation only; it does not explain why records changed.

## 3. Evidence classification

### Confirmed from this API response
- Current Spot symbol statuses and the 1,388 TRADING count at the stated server time.
- 813 currently TRADING Spot symbols report margin permission.
- USDⓈ-M and COIN-M instrument counts/statuses at their stated (older) server times.
- Options symbol count/status and underlying-type breakdown at the stated server time.
- Market-type and underlying classifications are necessary to prevent double counting and inclusion of non-crypto underlyings.

### Not established
- Historical listings, delistings, aliases, migrations or full historical instrument universe.
- Historical OHLCV availability, completeness, candle gaps, daily UTC alignment or volume semantics.
- Complete options contract count by active underlying/expiry/strike beyond the returned symbol-level breakdown.
- Rights to retain, process, publish or redistribute data from any endpoint.
- Full-market coverage for 2016–2026.

## 4. Rights and collection gate

This was a metadata-only exchange-information query. It is not authorization to acquire historical or live market data for the research archive. The existing source-specific rights gate remains in force:
- Binance Spot API: HOLD pending documented terms/use determination.
- Binance Vision: HOLD pending confirmation that the Vision terms apply to the exact dataset and intended uses.
- Kraken OHLCVT: HOLD; do not join or extract local multipart archive.
- Massive historical data: NO-GO pending entitlement and permitted-use evidence.

No OHLCV, trade, social or news collection was performed in this audit.

## 5. Phase 0.3 status and next actions

**Status: PARTIAL — current metadata refresh only. Phase 0.3 is not complete.**

1. Re-sample Spot, USDⓈ-M, COIN-M and Options within one short UTC window and record request/response timestamps.
2. Decide and document whether Options is in the primary Phase 0.3 coverage matrix or a separately reported derivative sub-class.
3. Build historical listing/delisting and symbol-alias coverage using source-specific records; current exchangeInfo cannot establish past universe membership.
4. Define the coverage matrix dimensions: venue × market type × date range × instrument count × granularity × missing periods × access constraints.
5. Keep OHLCV quality validation and any acquisition blocked until the relevant source rights and human approval gates pass.

## 6. Reproducibility

- Source: Binance public exchange-information connector endpoints (Spot, USDⓈ-M Futures, COIN-M Futures, Options).
- Retrieval mode: read-only metadata queries.
- Research timezone: UTC.
- No transformed price series or market-event labels were generated.
- This report is not an independent validation report; the observations were collected and summarized in the same project workflow.

**Decision:** retain as a dated Phase 0.3 metadata evidence artifact; do not mark Gate 1 PASS.
