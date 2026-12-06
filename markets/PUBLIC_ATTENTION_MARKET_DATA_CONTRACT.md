# Market Data Contract — WF-2026-001

**Status:** Draft contract from existing MSI Phase 0.3 smoke-test evidence; not a complete or approved dataset.  
**Prepared:** 2026-12-06 UTC

## Intended role
Provide the market-side target and controls for the public-attention feasibility study. The market dataset must be independently described from social/search data.

## Candidate source and evidence
- Binance Spot and USDⓈ-M are distinct venue segments and must remain separate.
- Massive crypto aggregates are a separate provider/instrument construction.
- The existing Phase 0.3 report records a four-completed-day BTC comparison: Binance BTCUSDT spot 1d UTC klines versus Massive X:BTCUSD 1d crypto aggregates. The comparison is a smoke test only (one asset, four dates).
- No historical asset universe, social overlap or broad provider reliability has been established.

## Required instrument identity fields
dataset_id, provider, venue, market_type (spot/perpetual/dated future), instrument_id, symbol, base_asset, quote_asset, contract_type, contract_multiplier where applicable, listing_time_utc, delisting_or_expiry_time_utc, status, alias_lineage, retrieved_at_utc, raw_response_hash, terms_version.

## Required bar fields
bar_start_utc, bar_end_utc, interval, open, high, low, close, raw base volume, raw quote/notional volume where available, trade count where available, provider-specific volume definition, completeness flag, retrieval timestamp and source reference.

Do not synthesize missing bars. Do not treat zero-trade intervals and absent records as equivalent until provider semantics are checked. Keep raw and normalized values separately.

## Target construction candidate
A prespecified forward realized-volatility measure from fixed-interval log returns, calculated only from observations available after the prediction timestamp. Candidate horizons remain unset until source overlap and sampling frequency are known. Do not select the primary horizon after looking at final holdout performance.

## Controls
- Lagged realized volatility and returns.
- Liquidity/volume measures with explicit base/quote/notional units.
- BTC/systemic market volatility.
- Market regime labels defined without look-ahead.
- Venue, market type and quote currency kept explicit.
- Funding/open interest only if a separate derivatives extension is predeclared; do not silently mix into spot.

## Quality gates before modeling
1. Verify UTC timestamp convention and completed-bar semantics.
2. Detect duplicate, missing, out-of-order and incomplete bars.
3. Check OHLC consistency (high >= open/close/low; low <= open/close/high).
4. Preserve volume units and provider definitions; no cross-provider raw-volume comparison without normalization.
5. Validate symbol/asset aliases and historical listings/delistings.
6. Cross-check a stratified set of assets, venues and periods.
7. Verify a nontrivial overlapping sample with the chosen attention source.

## Current decision
Market-side feasibility is **partially demonstrated** by the BTC smoke test but is not sufficient for model fitting. The historical universe, multi-asset OHLCV quality and attention overlap remain unverified.

## Provenance
reports/PHASE-0-3-MARKET-UNIVERSE-SMOKE-TEST-2026-12-06.md in this repository.


## 2026-12-06 bounded overlap probe
See markets/HISTORICAL_OHLCV_TRENDS_OVERLAP_PLAN_v0.1.md and reports/MARKET_DATA_COVERAGE_PROBE_2026-12-06.md.
- Binance Spot BTCUSDT 1d UTC probes returned five rows in sample windows 2017-08-17, 2021-12-01 and 2026-12-01; 2016 sample returned empty.
- Massive BTCUSD historical custom bars for 2016/2017/2018/2020 returned NOT_ENTITLED; 2024 returned RATE_LIMIT (inconclusive); 2026 sample returned rows. Grouped crypto daily 2016 NOT_ENTITLED, 2026-12-05 returned records.
- Google Trends export and actual overlap remain unverified. No modeling is authorized.
