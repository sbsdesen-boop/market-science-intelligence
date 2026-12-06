# OHLCV Pilot Rights and Preflight v0.1

**Status:** STOP — data acquisition not yet cleared.
**Scope:** One bounded instrument/time window only; no broad scan, paid access or redistribution.
**Research timezone:** UTC.

## Source gate register

| Source | Evidence available | Open issue | Current decision |
|---|---|---|---|
| Binance Spot API | Official API documentation and prior small BTCUSDT connector probes | MSI-specific permitted use, retention, storage, derived outputs, attribution and redistribution conditions not signed off | HOLD pending terms review |
| Binance Vision archive | Separate Vision Dataset Terms published | Terms apply to Vision datasets and must not be assumed to govern every API endpoint; confirm applicability | HOLD |
| Kraken OHLCVT archive | Official support article documents fields, intervals, sparse bars and archive handling | Applicable contractual terms and MSI storage/research use not established | HOLD; do not join/extract local multipart files |
| Massive | Prior probes show historical entitlement failures for several periods and rate-limit result for another | Current plan entitlement and permitted retention/use not established | NO-GO for historical acquisition |

## Binance Vision terms — scope caution
Published Binance Vision Dataset Terms describe non-commercial research and personal non-production backtesting, prohibit commercial exploitation and restrict redistribution except under stated conditions. They apply to the Vision datasets described there. Do not automatically apply them to a different Binance API endpoint. Obtain a documented source-specific determination before acquisition.

## Kraken archive semantics confirmed from official documentation
OHLCVT rows contain timestamp, open, high, low, close, volume and trades. Volume is base-asset quantity. Only intervals with trades are present; missing candles are not zero-filled. These format facts do not themselves grant a license or determine permitted retention/redistribution.

## Pilot scope after clearance
Preferred first technical pilot: Binance Spot BTCUSDT, 1d, UTC, maximum 10 completed bars, fixed date interval recorded before retrieval. This is a parser/quality-control pilot, not a market scan or hypothesis test. If Binance terms remain unresolved, do not substitute another source unless its own rights gate is cleared.

## Required preflight evidence
1. Official terms URL, version/effective date and source-specific applicability.
2. Intended-use decision: internal non-commercial research, local retention, derived statistics, publication and redistribution assessed separately.
3. Jurisdiction/entity and geographic restrictions checked.
4. API limits and endpoint semantics recorded.
5. Human approval recorded before acquisition.
6. Dataset manifest created before retrieval.

## Required manifest fields
dataset_id, source_id, provider, venue, market_type, instrument_id, symbol, base_asset, quote_asset, interval, timezone, requested_start_utc, requested_end_utc, retrieved_at_utc, endpoint_or_archive_version, terms_url, terms_version, rights_decision, approval_reference, raw_file_sha256, raw_row_count, parser_version, schema_version, limitations.

## Data quality checks
UTC timestamps and completed-bar boundaries; unique instrument+interval+bar_start key; strictly increasing timestamps; OHLC consistency and positive prices; duplicates, missing, out-of-order and partial bars identified; base and quote volume preserved separately; no cross-provider raw-volume comparison without semantic normalization; no synthetic bars; absent intervals distinguished from zero-volume intervals; raw response and transformed output retained separately.

## Stop conditions
No terms determination, no human approval, unknown instrument identity, incomplete bar boundary, checksum mismatch or unresolved volume semantics => STOP. A successful API response is not rights approval.