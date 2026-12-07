# Momentum Radar — Phase 1 MSI Agent Task Ledger

**Created:** 2026-12-07  
**Workflow:** MR-PHASE1-001  
**Status:** queued for supervised execution  
**Runtime note:** MSI role contracts and task ledger are documented. This file does not imply persistent workers, scheduler execution or independent model instances are live.

## Workflow objective

Start Phase 1 from the bounded BTC/ETH cross-provider pilot and the ten-symbol candidate Spot cohort. Produce a reproducible daily OHLCV coverage/quality matrix, then identify UTC close-to-close >=20% candidate events. Intraday-only events remain a separate class.

## Shared task envelope

- Project: Momentum Radar / MSI
- Workflow: MR-PHASE1-001
- Time standard: UTC
- Evidence classes: verified observation; supported claim; hypothesis; inference; unknown/not checked
- Required provenance: provider, endpoint/archive, venue, market type, instrument ID, quote asset, timeframe, retrieval timestamp, coverage, raw hash, transformations and rights status
- Prohibited: fabricated data, unapproved bulk acquisition, paid access, external publication, trading, OKX CryptoScalp Pro changes or automatic integration
- Completion requires artifact reference, acceptance check, limitations and handoff role

## Task queue

| Task ID | Owner role | Depends on | Status | Output |
|---|---|---|---|---|
| MR-P1-001 | Research Orchestrator | None | queued | Versioned cohort snapshot and dependency ledger |
| MR-P1-002 | Knowledge Agent | MR-P1-001 | queued | Provider terms/rights matrix for Binance API, Binance Vision and Kraken archive |
| MR-P1-003 | Market Agent | MR-P1-001, MR-P1-002 | queued | Ten-symbol instrument metadata and daily OHLCV coverage/quality matrix |
| MR-P1-004 | Validation Agent | MR-P1-003 | queued | Independent reproduction and challenge report |
| MR-P1-005 | Science Agent | MR-P1-004 | queued | Falsifiable pre-breakout feature hypotheses, clearly marked exploratory |
| MR-P1-006 | News & Event Agent | Price-qualified events from MR-P1-003 | queued / dependency-gated | Event/publication/retrieval timeline with source quality |
| MR-P1-007 | Social Intelligence Agent | Rights/method approval and price-qualified event | blocked_pending_access_review | Aggregate attention protocol and, only if approved, timestamped observations |
| MR-P1-008 | Advisor Agent | Reviewed outputs from MR-P1-004 through MR-P1-007 | queued / dependency-gated | Evidence-labeled scenario brief |
| MR-P1-009 | Case Autopsy & Archive Curator | Validated event and outcome records | queued / dependency-gated | Case record, post-event outcomes and false-positive archive entry |

## Acceptance criteria

### MR-P1-001 — Orchestrator
- Freeze the initial candidate cohort exactly as: BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT, PARTIUSDT.
- Record that this is a candidate snapshot, not a guarantee of current listing status.
- Maintain task dependencies and mark source/rights blockers explicitly.

### MR-P1-002 — Knowledge & provenance
- Check current terms from primary provider sources.
- Separate API access, metadata access, archive download and research reuse rights.
- Never mark bulk reuse approved without explicit supporting terms or permission.
- Record source URL, access date, version and decision rationale.

### MR-P1-003 — Market data
- Snapshot instrument metadata before acquisition.
- Preserve spot identity and quote currency; do not mix derivatives.
- Validate UTC daily open/close boundaries, chronological order, duplicate timestamps, OHLC constraints, missing dates, volume units and incomplete current candle handling.
- Start with bounded permitted API requests; no broad archive download.
- Flag every symbol/date not covered. Do not claim market-wide completeness.

### MR-P1-004 — Independent validation
- Reviewer must not be the author of the calculations under review.
- Recompute from raw inputs and documented transformations.
- Report disagreements and inconclusive outcomes; do not smooth conflicts away.
- The previous Kraken/Binance comparison is a pilot result, not a universal tolerance standard.

### MR-P1-005 — Science
- Form measurable, falsifiable hypotheses only after the data cohort and event definitions are fixed.
- Candidate concepts include range compression, relative-volume expansion, pullback structure and momentum change.
- No thresholds or predictive claims before adequate comparison with false positives and baselines.

### MR-P1-006 — News & event
- Record event time, publication time and retrieval time separately in UTC.
- Corroborate claims and distinguish rumor, announcement, correction and confirmed event.
- Do not infer causality from temporal proximity.

### MR-P1-007 — Social intelligence
- Remain blocked until lawful access, platform/query, sampling, timezone, retention and aggregate-data rules are documented.
- Do not infer sensitive personal traits or treat attention as sentiment or behavior.

### MR-P1-008 — Advisor
- Use only traceable and reviewed evidence.
- Present uncertainty, alternative explanations and invalidation conditions.
- No guaranteed outcomes or trade execution instructions.

### MR-P1-009 — Case archive
- Capture pre-event windows (24h, 6h, 1h, 15m, 5m) where data permits.
- Capture post-event outcomes (24h, 48h, 72h, 7d) where data permits.
- Include failed moves and false positives.
- Preserve data gaps and venue-specific semantics.

## Current evidence carried forward

- Kraken BTC XBT/USD 1440 file: 4,731 rows; ETH/USD 1440 file: 4,067 rows; user-reported structural checks show UTC midnight alignment, zero duplicate timestamps and zero invalid OHLCV rows, with historical gaps.
- Kraken/Binance September 2026: 30 matched days each for BTC and ETH. Mean absolute daily-return differences: BTC 0.022364 pp; ETH 0.020770 pp. Mean close ratios: BTC 0.9997151782; ETH 0.9997172270.
- These are bounded pilot observations. User supplied terminal outputs; they have not been independently rerun in this workflow.
- Kraken archive rights review remains pending. Binance Vision bulk rights review remains separate and pending. Permitted API retrieval may proceed within provider terms.
- No complete ten-symbol OHLCV validation, no full-market scan and no predictive edge are claimed.

## Handoff order

Orchestrator → Knowledge → Market → Independent Validation → Science → (News / Social when event and access gates permit) → Case Archive → Advisor.

No role may self-certify its own work as independent validation.
