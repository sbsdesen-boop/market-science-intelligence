# WF-MR-001 — Scope and Approval Gates

**As of:** 2026-12-08 UTC  
**Mode:** Read-only, metadata-only source audit  
**Status:** Scope locked; downstream source and market checks in progress

## Objective
Assess Binance Vision's official archive structure, file-level discoverability, checksum/correction metadata, historical instrument coverage signals, and dataset terms before any acquisition decision.

## Included
- Official Binance Public Data repository documentation.
- Official Binance Vision Dataset Terms v1.0.
- Official repository issue-thread clarification where a repository maintainer responds on terms scope.
- Public archive path and index metadata, if it can be inspected without bulk retrieval.
- Distinction between Spot, USD-M Futures, COIN-M Futures, products, symbols, quote conventions, and timestamp units.

## Excluded
- Bulk archive downloads or mirroring.
- Trading, live order generation, strategy deployment, or production use of Binance Vision historical data.
- Paid access, account/credential changes, private data, or external publication.
- Claims of complete historical market coverage without a reproducible universe and file-index audit.

## Gates
1. **Source identity:** official Binance-owned repository and data.binance.vision origin must be identified.
2. **Terms:** current dataset terms and the specific permitted-use category must be recorded before collection.
3. **Access:** only bounded metadata inspection; respect published rate limits and access protocols.
4. **Data semantics:** Spot, USD-M and COIN-M remain separate; timestamp units and volume columns are not assumed identical.
5. **Integrity:** record sibling checksum availability and correction/update history; do not infer that a checksum proves semantic correctness.
6. **Validation:** independent reviewer required; if unavailable, gate remains NOT TESTED.
7. **Project separation:** no changes to Momentum Radar or OKX CryptoScalp Pro code, settings, thresholds, logs, or execution workflows.

## Initial decision
Proceed with documentation and metadata inspection only. Binance's current Vision terms explicitly limit permitted non-commercial uses and prohibit live proprietary trading execution and commercial signal generation. This pilot is restricted to private non-production historical research. Any use outside that category is blocked pending written licensing clarification.

## Current limitations
No complete S3/object-index crawl or per-symbol/per-interval file manifest has yet been produced. No historical universe completeness claim is made.
