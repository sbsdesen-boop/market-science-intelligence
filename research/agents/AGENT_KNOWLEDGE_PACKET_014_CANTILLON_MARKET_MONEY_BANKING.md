# Agent Knowledge Packet 014 — Cantillon: market clearing, money circulation, FX and bank-credit fragility

**Date:** 2026-12-10  
**Source review:** `research/book_archives/FULLTEXT_REVIEW_024_CANTILLON_ESSAI_SUR_LE_COMMERCE.md`  
**Source object SHA:** `debf648b079c5cd586ef2aa7b040bc9f3273c58a`  
**Status:** Staged context only; no autonomous agent execution is claimed.

## Purpose
Carry Cantillon's full-text historical mechanism map into BK-001–BK-010 in a way that can be compared with Cotton, Duguid, Straker, Withers, Henderson and FPP3. Keep historical claims, modern interpretations and testable hypotheses separate.

## Source boundary
- All 35 chapters (17 + 10 + 8) of the French text were inspected.
- Project Gutenberg #62318; Richard Cantillon; Henry Higgs editor; 1892 Harvard reprint of the 1755 French edition; public domain in the USA according to the archived metadata.
- Historical theory and institutional description, not modern empirical evidence.
- Historical money, bills, banking and merchant practices are not equivalent to modern exchange, stablecoin, derivatives or custody systems.
- CAN-01–CAN-16 and CAN-H1–CAN-H10 are in Review 024. All hypotheses OPEN / NOT TESTED.

## Key distinctions to preserve
1. Intrinsic/production value is not market price and neither is automatically a predictive fair value.
2. Trade volume is not money stock; turnover requires a valid denominator.
3. Venue net flow is not necessarily new external capital; internal transfers and duplicated records matter.
4. Funding rates are not the same construct as historical lending interest.
5. Displayed depth is not executable depth; OHLCV does not reveal dealer inventory or unique participants.
6. A bill of exchange is a credit/settlement claim, not merely a price difference.
7. A bank liability can increase apparent payment capacity while introducing redemption and reserve risk.
8. Historical monetary examples and numerical ratios are not transferable constants.

## Role assignments
| Role / BK task | Bounded assignment | Required output | Starting status |
|---|---|---|---|
| BK-001 Orchestrator | Deduplicate CAN-H1–H10 against existing market-clearing, intermediation, money-flow and bank-fragility questions. | Hypothesis crosswalk and dependency graph | DESIGN_ONLY |
| BK-002 Provenance | Verify chapter locators for CAN-01–16 and separate Cantillon's text from Henry Higgs's editorial note and modern MR interpretation. | Claim locator / attribution addendum | PARTIAL / OPEN |
| BK-003 Universe & observability | Map trade tape, L2, inventory, settlement, FX, stablecoin flows, funding, reserves and custody data to observable/proxy-only/latent and rights status. No acquisition. | Observability / rights matrix addendum | DESIGN_ONLY |
| BK-004 Technical & lifecycle | Define candidate past-only measures for quote imbalance, price progress, turnover, velocity denominators and cross-venue alignment. No thresholds or scores. | Operational feature definitions | DESIGN_ONLY |
| BK-005 Behavioral & mechanism | Compare entrepreneur uncertainty, inventory risk, price formation, money-entry path and confidence with Cotton/Duguid/Straker/Withers. Preserve contradictions and alternative mechanisms. | Cross-source mechanism matrix | DESIGN_ONLY |
| BK-006 News & catalyst | Map policy, settlement and monetary events with event/publication/revision/retrieval timestamps. | Event-time requirements | DESIGN_ONLY |
| BK-007 Social & attention | Keep attention distinct from executed trade flow; no social collection until rights and sampling are reviewed. | Rights-gated measurement note | BLOCKED_BY_RIGHTS_REVIEW |
| BK-008 Case autopsy | Check whether existing cases can distinguish activity spikes, persistent turnover and cross-venue divergence; no new test by default. | Case audit template | DESIGN_ONLY |
| BK-009 Independent validation | Red-team money-flow proxies, reserve inference, cross-venue arbitrage assumptions, hindsight and common-cause risks. Reviewer must be genuinely separate. | Adversarial review | NOT_STARTED |
| BK-010 Research advisor | Synthesize only after role outputs and preserve T/H versus empirical evidence. | Evidence-graded synthesis | WAITING_FOR_EVIDENCE |

## Questions to preserve
- Does quote-side imbalance add information beyond candle returns and volume?
- Do money/activity entry paths produce heterogeneous responses across venues and assets?
- Can turnover/velocity be measured with a defensible denominator?
- Do settlement or funding windows change market quality after controlling for common volatility?
- Are cross-venue gaps executable after transfer, custody, fee and timing costs?
- Do credit/liquidity stress indicators precede dislocations, or do they merely react to them?

## Data and permission constraints
No new data permission is granted. Existing STOP/HOLD/NO-GO decisions remain binding. No API calls, downloads, trade/L2/derivatives/news/social collection, paid access or bulk acquisition are authorized by this packet. Any future source class needs its own terms, entitlement, retention and lineage review.

## Activation and evidence rules
- This is not a RUNNING agent record.
- Every role output requires a real run record, UTC timestamps, source refs, version/hash and inspectable artifact.
- A role cannot self-certify independent validation.
- No threshold, composite score, trading instruction, strategy or live integration.
- OKX CryptoScalp Pro remains separate and untouched.
