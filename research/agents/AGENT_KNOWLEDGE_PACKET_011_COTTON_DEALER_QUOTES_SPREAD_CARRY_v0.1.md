# Agent Knowledge Packet 011 — Cotton: Dealer Quotes, Spread, Carry and Intermediary Incentives

**Version:** 0.1  
**Date:** 2026-12-10  
**Source review:** `research/book_archives/FULLTEXT_REVIEW_021_COTTON_EVERYBODYS_GUIDE_TO_MONEY_MATTERS.md`  
**Source:** William Cotton (1898), *Everybody's Guide to Money Matters*, Project Gutenberg #1903  
**Archive SHA:** `207c07b4df9d84bab9233b4e0db0afc9825468c4`  
**Status:** Staged context; not automatic runtime injection and not proof of independent agent execution.

## 1. Why this packet matters

Cotton adds a concrete historical dealer-market description to the existing project ontology: broker/customer instruction → jobber two-way quote → execution at bid/offer → spread income plus separate brokerage commission. He also describes bill discounting, deposit maturity, carry/settlement, rumour-driven booms and intermediary conflicts.

This is a conceptual bridge to modern execution research, not a direct description of crypto electronic order books. The historical source does not contain trade-level, quote-level or order-book data.

## 2. Source claim IDs to preserve

- COT-07–08: bill discounting, money scarcity, deposit maturity and funding terms.
- COT-09–10: broker/jobber intermediation, two-way quotes, bid/offer spread and brokerage commission.
- COT-11/COT-14: contango, backwardation and periodic settlement.
- COT-12–16: rumour, boom/slump/panic, surplus-stock distribution and intermediary advice conflicts.
- COT-02/COT-04/COT-05/COT-17/COT-18/COT-19: unpaid capital calls, collateral/title, secured debt, claim seniority, common shocks and withdrawal/governance risk.

All are SOURCE-ASSERTED historical statements. They are not independently corroborated or project-data-supported.

## 3. Cross-source placement

- **Selden / Kahn:** attention and public opinion are not executed positions; Cotton adds an intermediary execution path.
- **Straker / Withers:** funding, collateral and intermediation; quoted liquidity is not funding liquidity.
- **Butler:** float, short exposure, financing and transaction cost.
- **Rice / Francis / Le Bon:** publicity, rumours, prestige, misinformation and conflicts; distinct mechanisms, not one generic “crowd” factor.
- **Gibson / Henderson:** regime and marginal conditions; retrospective narrative is not periodicity or causal proof.
- **FPP3 / ARCH-GARCH:** time-series/variance features cannot reconstruct spreads, depth, order flow or issuer solvency from daily closes.

## 4. Candidate questions (all OPEN / NOT TESTED)

1. Does the relation between activity and price progress vary with spread/executable liquidity? (COT-H1)
2. Do funding/carry conditions change continuation or reversal distributions? (COT-H2)
3. Can public attention/rumour intensity rise without matching executed participation? (COT-H3)
4. Is price acceleration more fragile under supply/ownership/intermediary concentration? (COT-H4)
5. Do venue-specific funding/settlement calendars alter activity or liquidity? (COT-H5)
6. Can apparent price strength coexist with issuer/collateral/governance fragility? (COT-H6)
7. Does cross-sectional breadth conceal common exposure under credit/funding stress? (COT-H7)
8. Are intermediary communications associated with inventory/distribution incentives? (COT-H8)

No hypothesis is a signal, threshold, score or trading rule.

## 5. Data observability and rights

- OHLCV: venue-specific price/range and reported base/quote volume only.
- Quotes/trades: needed for spread, aggressor classification and executed-flow analysis; separate rights and data-quality gates.
- L2: needed for displayed/executable depth and replenishment; separate rights, sequence and sampling checks.
- Funding/borrow/settlement: instrument-specific data and rights.
- News/social: public-source permissions, event/publication/update/ingestion timestamps, representativeness and platform bias.
- Ownership/inventory/collateral/solvency: external records; latent from OHLCV.

No acquisition is authorized. Existing rights matrix is unchanged: Binance Vision narrow private non-production historical research/backtesting only; Binance Spot API HOLD; Kraken retention/rights unestablished; Massive NO-GO pending entitlement/rights; trades/L2/derivatives/news/social separate approvals required.

## 6. Staged assignments

- BK-001: maintain dependencies and prohibit premature empirical work.
- BK-002: paragraph/page locators and edition/table verification.
- BK-003: observable/proxy-only/latent and rights crosswalk.
- BK-004: past-only lifecycle mapping; no thresholds.
- BK-005: mechanism comparison and reverse-causality alternatives.
- BK-006: event/publication/update/retrieval timestamps.
- BK-007: attention vs executed participation and permitted sampling.
- BK-008: positive/failed/non-event/matched-control case mapping.
- BK-009: independent adversarial review; no PASS without a separate auditable reviewer.
- BK-010: synthesis and doctrine-readiness, preserving contradictions.

## 7. Hard boundaries

Do not equate jobbers with modern market makers, historical contango with perpetual funding, rumour with manipulation, volume with buyer-initiated flow, or daily OHLCV with spread/depth. Do not infer intent, causality or solvency from price action. No OKX CryptoScalp Pro changes or integration.

**Packet status:** staged context only. No agent is marked RUNNING or COMPLETE; no market data was acquired or tested.
