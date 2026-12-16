# MRA Coordination Note — Binance / Massive Source Adapters
**Date:** 2026-12-16  
**Project:** Momentum Radar / Market Science Intelligence  
**Status:** Coordination design and connector-capability inspection only; no market-data retrieval in this change.

## 1. Purpose
Record how the connected GitHub, Binance and Massive capabilities should be coordinated under MRA. This note does not authorize market-data access by itself, grant new data rights, or activate autonomous agents.

## 2. Repository state observed before this change
- PR #48, measurement specification and false-signal controls: merged.
- PR #49, rapid reading batch 001: open, unmerged.
- PR #50, Gilbreth targeted reading and prior one-time Binance observation: open, unmerged.
- The operating protocol `research/agents/RESEARCH_OPERATING_PROTOCOL_MANUAL_AGENTS_AND_MARKET_READINESS.md` requires manual A/B/C role passes, orchestration, packet/task handoff, GitHub read-back, and honest evidence labels.
- Packet 052 explicitly says not to query Binance or Massive for market data unless explicitly re-authorized. Connector availability is not authorization.
- PR #50's historical note records a prior Massive crypto snapshot request as NOT_ENTITLED. Endpoint discovery now does not change that entitlement status.

## 3. Connector capability map (metadata inspection only)
### Binance
The connected Binance tool catalogue exposes read-only market-data families, including Spot and derivatives market information. Depending on the exact endpoint, these can include exchange symbol metadata, klines/OHLCV, recent trades, aggregate trades, order books, ticker statistics, funding/open-interest and taker buy/sell statistics.
- Preferred role when authorized: venue-specific exchange evidence and raw exchange-native observations.
- Required identity fields: market segment (Spot/USDT-M/COIN-M/options), exact symbol, base/quote, interval, exchange timestamp, retrieval timestamp, and endpoint semantics.
- Do not combine Spot and derivatives or different quote currencies as if they were one series.

### Massive
Endpoint discovery exposed crypto endpoints for:
- custom OHLCV aggregates: `/v2/aggs/ticker/{cryptoTicker}/range/{multiplier}/{timespan}/{from}/{to}`;
- grouped daily market aggregates: `/v2/aggs/grouped/locale/global/market/crypto/{date}`;
- daily open/close: `/v1/open-close/crypto/{from}/{to}/{date}`;
- tick-level trades: `/v3/trades/{cryptoTicker}`;
- historic crypto trades: `/v1/historic/crypto/{from}/{to}/{date}`;
- snapshots and previous-day aggregates.
- Preferred role when authorized and entitled: independent provider-level cross-check, broader market context, and an alternative data lineage.
- Massive crypto tickers use provider-specific identifiers (for example, `X:BTCUSD`); they are not automatically interchangeable with Binance `BTCUSDT`.
- Entitlement remains UNKNOWN/NOT_ENTITLED until a successful, permitted data request is actually evidenced. This coordination step made no data request.

## 4. Source responsibilities and comparison rules
1. **Binance = exchange-native reference**, not a universal market truth. Retain its market segment, symbol, quote currency and endpoint definition.
2. **Massive = independent provider reference**, only after account entitlement, source methodology and reuse rights are confirmed. Treat its aggregate as a separate series, not a drop-in replacement for Binance candles.
3. **GitHub = research control plane** for versioned source contracts, provenance, task status, review packets, issue/PR history and read-back evidence. A GitHub packet is not an agent runtime and does not prove an agent ran.
4. Cross-provider comparisons must first align the underlying instrument and quote currency, UTC bar boundaries, interval, trade eligibility, aggregation rules, volume units and missing-bar treatment. If they cannot be aligned, report a non-comparable result rather than force a match.
5. Keep raw responses immutable where collection is permitted; derived transformations must be separately versioned and reproducible.

## 5. Shared data contract required before any authorized retrieval
Every observation/bar/trade record must carry:
- `source_id`, `provider`, `venue`, `market_segment`, `instrument_id`, `base_asset`, `quote_asset`;
- `event_time_utc`, `bar_open_time_utc` and `bar_close_time_utc` where applicable, `retrieved_at_utc`;
- `interval`, `price_unit`, `volume_unit`, `aggregation_method`, `endpoint_id`;
- `raw_payload_hash`, `request_parameters`, `source_rights_status`, `entitlement_status`;
- `missingness_status`, `quality_flags`, `transformation_version`, `evidence_grade`.
Unknown values must remain UNKNOWN; do not infer a venue, currency, timestamp convention or entitlement.

## 6. UTC event and comparison policy
- Historical daily event labels use UTC close-to-close, with the exact instrument and venue/provider series stated.
- Rolling 24-hour ticker changes, provider “previous day” bars, and UTC calendar-day close-to-close returns are different measures. Never substitute one for another.
- For an aggregate bar, preserve the provider's bar timestamp semantics and independently verify the UTC boundary before assigning an event date.
- Missing intervals are explicit. Do not silently forward-fill or interpret an absent bar as zero volume.
- A cross-provider discrepancy is recorded in percentage points and absolute price/volume units, with the source definitions alongside it.

## 7. Access and safety gates
Current status for this coordination change:
- Binance market-data query: NOT PERFORMED.
- Massive market-data query: NOT PERFORMED.
- Massive entitlement: previously recorded as NOT_ENTITLED in PR #50; current status not re-tested.
- Historical OHLCV, trades, order books, derivatives, replay, backtest, simulation and paper trading: NOT PERFORMED.
- Orders/account actions: NOT PERFORMED.
- OKX CryptoScalp Pro: untouched and outside MRA.
No data access is authorized by this note. Before a future query, record the user's explicit authorization, intended source, market segment, instrument/universe, date/time window, fields and whether the request is live or historical. Do not assume that a request to inspect connectors authorizes all data classes.

## 8. MRA coordination task handoff
| Task | Role | Required output | Current state |
|---|---|---|---|
| MRA-SRC-01 | Research Orchestrator | Maintain source matrix, dependencies, task IDs and decision log | DESIGN_ONLY |
| MRA-SRC-02 | Knowledge & Data Provenance | Verify endpoint semantics, entitlement, rights, timestamp and raw-payload lineage | BLOCKED pending entitlement/rights evidence |
| MRA-SRC-03 | Market Universe & OHLCV | Define common instrument mapping and UTC bar-quality checks; no retrieval | DESIGN_ONLY |
| MRA-SRC-04 | Technical & Lifecycle Science | Specify source-neutral feature calculations and point-in-time cutoffs | DESIGN_ONLY |
| MRA-SRC-05 | Independent Validation | Red-team venue mismatch, quote-currency mismatch, aggregation differences, missing bars and leakage | NOT_STARTED |
| MRA-SRC-06 | Research Advisor | Synthesize only after source and validation outputs exist | WAITING_FOR_EVIDENCE |

Manual role work must be explicitly recorded as manual. No task is RUNNING or COMPLETE merely because this table or a knowledge packet exists. An independent validation PASS requires a genuinely separate reviewer.

## 9. Next smallest verifiable actions
1. Read back this note and its commit from the new branch.
2. Review PR #49 and PR #50 separately; do not merge either automatically or treat them as merged.
3. Complete the source/rights/entitlement review before any market-data query.
4. If and when data access is explicitly authorized, start with a narrow, declared instrument/timeframe pilot; preserve raw source payloads and compare only like-for-like series.
5. Do not connect this research to OKX or any execution system.

## 10. Evidence classification
- **Verified in this step:** connector catalogue exposes the listed endpoint/tool families; GitHub reports PR #48 merged and PR #49/#50 open; PR #50 records a prior Massive NOT_ENTITLED response; repository operating notes require manual role work and strict access gates.
- **Hypotheses/design:** the division of source responsibilities and proposed common data contract.
- **Unknown / blocked:** current Massive entitlement, exact reuse rights for each dataset, source-level equivalence of any future series, and all empirical market conclusions.
