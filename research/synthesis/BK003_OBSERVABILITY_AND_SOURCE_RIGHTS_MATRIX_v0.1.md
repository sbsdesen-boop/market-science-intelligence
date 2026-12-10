# BK-003 — Observability, Proxy Limits and Source-Rights Matrix v0.1

**Date:** 2026-12-10 UTC  
**Status:** DESIGN ONLY / READ-ONLY SYNTHESIS. No acquisition, no empirical calculation, no rights expansion.  
**Inputs reviewed:** Phase 1 Unified Science Feature Catalog v0.1; Withers-to-Data Test Plan v0.1; WF-MR-001 source provenance and scope/gates; OHLCV Pilot Rights and Preflight v0.1; Source Policy; Q-001–Q-027 register; operational lifecycle ontology v0.1; five-source comparison v0.1.

## 1. Why this artifact exists

The repository already contains feature definitions, a bounded Binance Spot USDT cohort candidate, a Withers-derived test design, and source-rights notes. This document does not repeat those plans. It maps each open research question to what the currently documented data can and cannot observe, the minimum additional data class, and the existing rights/quality gate.

**No new data source is declared approved.** Rights status is source-, endpoint-, dataset-, purpose- and retention-specific. The Binance Vision maintainer clarification for private non-production historical research is not a blanket licence for Binance API endpoints, commercial use, live execution, or redistribution. The earlier OHLCV pilot preflight's STOP/HOLD decisions remain operative unless a documented source-specific approval supersedes them.

## 2. Existing documented feature/data baseline

The Phase 1 feature catalog defines F-001–F-024 for a bounded candidate cohort of ten Binance Spot USDT symbols. It specifies closed UTC candles, source/instrument identity, separate base/quote volume, trade count and taker-buy fields, missingness/integrity flags, and past-only feature availability. The catalog explicitly says it is a definition artifact, not data authorization or evidence.

The Withers test plan identifies F-006, F-007, F-014, F-015, F-016, F-019, F-020, F-021, F-023 and F-024 as the currently defined feature subset for limited activity-breadth and price-progress research. It also explicitly states that these do not measure executable depth, spread, order-book replenishment, beneficial ownership, market-maker inventory or independent counterparties.

## 3. Question-to-observability matrix

| Question | Existing documented fields/proxies | Minimum additional data if pursued later | What remains unobservable / main confounds | Gate |
|---|---|---|---|---|
| Q-020 Marginal price impact | OHLCV returns, quote volume, trade count, taker-buy quote share; F-015 is only a quote-volume price-progress proxy | Trade-level aggressor side and notional; synchronized L2 snapshots/events for depth-normalized flow | Causal impact, hidden orders, participant identity; volatility, spread, venue mix and trade-sign error | OHLCV definitions available; trades/L2 rights and lineage NOT REVIEWED |
| Q-021 Absorption vs venue/data artefact | Candle returns/range, volume, trade count, missingness and integrity flags | Sequenced trades plus L2 add/cancel/execute/replenishment events and feed-quality telemetry | Passive intent, iceberg identity and spoofing cannot be inferred from a single snapshot; sampling frequency matters | Current OHLCV insufficient; L2/trade source rights NOT REVIEWED |
| Q-022 Intermediation dependence | Venue-level volume only if separately collected with aligned instrument identity; current bounded cohort is one venue | Multi-venue trade/depth, market-maker/issuer disclosures where public and reliable, listing/incentive metadata | Beneficial ownership, internalized flow and dealer inventory often unavailable; venue concentration alone is not manipulation | Multi-venue rights and comparability NOT REVIEWED |
| Q-023 Funding/order-liquidity interaction | Spot catalog does not include funding or OI | Perpetual funding, open interest, liquidations and instrument metadata, aligned with spot timestamps; optional L2 | OI does not identify net direction; funding is not full positioning; derivatives cannot be merged into spot candles | Separate derivatives source/terms/market-type schema required; NOT REVIEWED |
| Q-024 Breadth vs asset-specific movement | F-019 BTC-relative return and F-020 fixed-cohort breadth | Broader point-in-time universe membership and sector/group mapping; multi-venue alignment if scope expands | Active-only survivorship bias, changing membership, listing age, quote differences, common BTC shock | Existing ten-symbol cohort supports only bounded descriptive breadth; full universe NOT APPROVED |
| Q-025 Reproducibility of phase labels | Past-only OHLCV features and candidate lifecycle ontology; label contract requires blinded labeler/time/evidence fields | No new source necessarily; independent labelers and versioned replay dataset required | Subjective labels, hindsight, inter-rater disagreement, boundary tuning and future leakage | Definition/reviewer protocol required before any test; NOT TESTED |
| Q-026 Event × fragility interaction | Event timestamps only if source-backed; OHLCV volatility/activity/depth proxies limited | Primary event sources with publication/revision/ingestion timestamps; pre-event trades/L2/funding where licensed | Coincidence is not causality; anticipation, common causes, revised timestamps and selection | News/event evidence protocol and source rights required; NOT REVIEWED |
| Q-027 Regime-conditioned marginal relationships | OHLCV returns/volatility, BTC-relative return and bounded cohort breadth | Same as Q-020/Q-023 when marginal flow and funding interaction are required | Regime definition instability, structural breaks, sparse strata, multiple testing | Operational regime definition first; broader data NOT REVIEWED |

## 4. Data layers must remain separate

1. **Spot OHLCV:** candles, base/quote volume, trade count and taker-buy fields. Does not provide order-book state or actor identity.
2. **Spot trade tape:** individual executions and aggressor-side proxy where provider semantics support it. Not unique participants or beneficial ownership.
3. **Spot order book:** displayed depth and changes; not guaranteed executable liquidity or hidden inventory.
4. **Derivatives:** funding, OI, liquidations and contract metadata. Must remain separate from spot instrument records.
5. **News/events:** occurrence, first-publication, revision and ingestion times are distinct.
6. **Social attention:** attention/mentions are not executed demand; platform coverage, sampling and terms matter.
7. **Universe membership:** point-in-time status, listing/delisting and quote coverage are needed to avoid active-only survivorship bias.

Do not merge any layers merely because timestamps appear close. Each row requires provider, venue, instrument, market type, symbol, base, quote, timestamp unit, retrieval time, schema/version, volume semantics and source-rights record.

## 5. Rights and permission ledger — current repository evidence only

| Source class | Existing repository evidence | Current decision for this work |
|---|---|---|
| Binance Vision historical archive | Terms v1.0 and public maintainer clarification documented in WF-MR-001_SOURCE_PROVENANCE; narrow private non-production historical research/backtesting category described | Metadata/terms research documented; no new download authorized by this task. Broader/commercial/live uses remain outside stated scope |
| Binance Spot API | Earlier preflight records MSI-specific use/retention conditions unresolved | HOLD pending source/endpoint-specific review |
| Kraken OHLCVT archive | Format semantics documented; applicable contractual terms and MSI retention/research rights unresolved in preflight | HOLD; no joining or extracting local archive for this task |
| Massive | Historical entitlement failures and rate-limit observations documented; current entitlement and permitted retention/use unresolved | NO-GO for historical acquisition until re-reviewed |
| Trades/L2/derivatives/news/social providers | No source-specific approval established in the reviewed records for this task | NOT REVIEWED / NOT APPROVED |

This table records the current state of the cited project documents; it is not legal advice and not a fresh legal interpretation.

## 6. Data quality and comparability requirements

- All timestamps normalized to UTC while preserving raw timestamp and unit.
- Closed-bar boundaries and publication/retrieval time stored separately.
- Base volume, quote volume, notional, trade count and taker-buy measures never conflated.
- Spot, margin, perpetual, USD-M and COIN-M remain distinct market types.
- No synthetic bars, silent forward-fill or missing-to-zero conversion.
- Duplicate, gap, out-of-order, partial candle and OHLC integrity flags retained.
- Cross-venue comparisons require same instrument identity, quote, interval, timestamp boundary and volume semantics.
- Any point-in-time universe expansion must preserve listing/delisting history and eligibility cutoff.
- Features must be reproducible using only data available at the decision cutoff; future outcomes live separately.

## 7. Blockers and non-actions

**Blockers:** rights for Binance API, Kraken retention, Massive historical data, trade/L2, derivatives, multi-venue and social/news collection; missing complete point-in-time universe; no independent reviewer assigned for this artifact.

**Not performed:** no API call, download, market scan, OHLCV/trade/L2 calculation, feature computation, statistical test, backtest, signal threshold, score or strategy. No OKX CryptoScalp Pro code, parameters or logs were accessed or changed.

## 8. Recommended next dependency

1. BK-002 should trace each high-impact claim and source/permission statement to exact primary-source passages and distinguish Vision from API terms.
2. BK-005 should review whether proxy names imply latent mechanisms (especially “absorption”, “organic demand”, “intermediation”) beyond observable evidence.
3. BK-009 should adversarially review this matrix; until a genuinely separate reviewer is available, its status is NOT TESTED, not PASS.
4. Only after the archive-first reading priority and source-rights gates are resolved should the orchestrator reconsider empirical work.

**Conclusion:** The current bounded OHLCV design can describe returns, candle activity and a limited activity/price-progress proxy set. It cannot establish executable liquidity, independent demand, intermediary inventory, actor identity or causal news effects. Those are not missing labels to be guessed; they are separate data and identification problems.
