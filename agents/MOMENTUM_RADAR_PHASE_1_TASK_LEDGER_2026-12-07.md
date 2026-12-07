# Momentum Radar — Phase 1 MSI Agent Task Ledger

**Created:** 2026-12-07  
**Workflow:** MR-PHASE1-001  
**Status:** active — supervised research queue  
**Runtime note:** MSI role contracts and task ledger are documented. This file does not imply persistent workers, scheduler execution or independent model instances are live.

## Workflow objective

Build and test a continuous, multi-timeframe movement-detection research process using the bounded ten-symbol Binance Spot cohort and existing historical observations. The historical UTC daily close-to-close >=20% threshold remains a **large-move case label only**; it is not a minimum entry, alert or movement-detection threshold. Small early movements, momentum acceleration, weakening structure, exit-risk signals and re-entry candidates must also be studied. Intraday-only events remain separately classified from daily-close events.

## Shared task envelope

- Project: Momentum Radar / MSI
- Workflow: MR-PHASE1-001
- Time standard: UTC
- Evidence classes: verified observation; supported claim; hypothesis; inference; unknown/not checked
- Required provenance: provider, endpoint/archive, venue, market type, instrument ID, quote asset, timeframe, retrieval timestamp, coverage, raw hash, transformations and rights status
- Every event record must distinguish observation time, signal time, hypothetical decision time and evaluation horizon.
- Every signal study must preserve both positive and negative examples, including false positives, missed moves, delayed exits and premature exits.
- Prohibited: fabricated data, unapproved bulk acquisition, paid access, external publication of restricted data, trading execution, OKX CryptoScalp Pro changes or automatic integration
- Completion requires artifact reference, acceptance check, limitations and handoff role

## Task queue

| Task ID | Owner role | Depends on | Status | Output |
|---|---|---|---|---|
| MR-P1-001 | Research Orchestrator | None | active | Versioned cohort snapshot and dependency ledger |
| MR-P1-002 | Knowledge Agent | MR-P1-001 | completed_with_limits | Provider terms/rights matrix for Binance API, Binance Vision and Kraken archive |
| MR-P1-003 | Market Agent | MR-P1-001, MR-P1-002 | completed_initial_snapshot | Ten-symbol instrument metadata and daily OHLCV coverage/quality matrix |
| MR-P1-004 | Validation Agent | MR-P1-003 | queued | Independent reproduction and challenge report |
| MR-P1-005 | Science Agent | MR-P1-004 | queued | Falsifiable multi-timeframe movement, continuation and reversal hypotheses |
| MR-P1-006 | News & Event Agent | Price-qualified events from MR-P1-003 | queued / dependency-gated | Event/publication/retrieval timeline with source quality |
| MR-P1-007 | Social Intelligence Agent | Rights/method approval and price-qualified event | blocked_pending_access_review | Aggregate attention protocol and, only if approved, timestamped observations |
| MR-P1-008 | Advisor Agent | Reviewed outputs from MR-P1-004 through MR-P1-007 | queued / dependency-gated | Evidence-labeled scenario brief; no execution authority |
| MR-P1-009 | Case Autopsy & Archive Curator | Validated event and outcome records | queued / dependency-gated | Case record, post-event outcomes and false-positive archive entry |
| MR-P1-010 | Market Agent | MR-P1-003 | pilot sample collected; expansion pending | Multi-timeframe movement panel (1d/4h/1h/15m/5m where available), volatility-normalized movement and volume context |
| MR-P1-011 | Science Agent | MR-P1-010 | queued | Entry-candidate, continuation, weakening, exit-risk and re-entry hypotheses; no fixed universal percentage threshold |
| MR-P1-012 | Validation Agent | MR-P1-010, MR-P1-011 | queued | Event-driven replay, false-positive/false-negative analysis, delay and whipsaw assessment |
| MR-P1-013 | Case Autopsy & Archive Curator | MR-P1-012 | queued | Lifecycle case records: watch → candidate → hypothetical entry → weakening/exit → watch → re-entry candidate |
| MR-P1-014 | Research Orchestrator | MR-P1-012, MR-P1-013 | queued | Phase 1 movement-detection milestone and agent handoff package |

## Acceptance criteria

### MR-P1-001 — Orchestrator
- Freeze the initial candidate cohort exactly as: BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT, PARTIUSDT.
- Record that this is a candidate snapshot, not a guarantee of current listing status.
- Maintain task dependencies and mark source/rights blockers explicitly.

### MR-P1-002 — Knowledge & provenance
- Check current terms from primary provider sources.
- Separate API access, metadata access, archive download and research reuse rights.
- Kraken archive support response supplied by the project owner permits personal-use programmatic collection, storage, analysis and AI/ML use, subject to Kraken terms, API limits and no redistribution/publication as a data service.
- Binance Vision terms v1.0 permit private personal non-production, non-commercial historical research/backtesting subject to CC BY-NC-SA 4.0 and additional terms; no commercial use, live production trading or redistribution of raw/derivative historical feeds.
- Record source URL, access date, version and decision rationale. These sources are usable within the stated boundaries; do not mark them as generally unrestricted.

### MR-P1-003 — Market data
- Snapshot instrument metadata before acquisition.
- Preserve spot identity and quote currency; do not mix derivatives.
- Validate UTC boundaries, chronological order, duplicate timestamps, OHLC constraints, missing dates, volume units and incomplete current candle handling.
- Start with bounded permitted API requests; no broad archive download.
- Flag every symbol/date not covered. Do not claim market-wide completeness.

### MR-P1-004 — Independent validation
- Reviewer must not be the author of the calculations under review.
- Recompute from raw inputs and documented transformations.
- Report disagreements and inconclusive outcomes; do not smooth conflicts away.
- The previous Kraken/Binance comparison is a bounded pilot result, not a universal tolerance standard.

### MR-P1-005 — Science
- Do not use +20% as the minimum movement-detection or hypothetical-entry threshold.
- Treat +20% UTC daily close-to-close as a historical large-move case label, retained for continuity with the archive.
- Study smaller movements from the earliest observable phase, using multi-timeframe context and volatility-normalized features.
- Keep candidate entry, continuation, weakening/exit-risk and re-entry as separate labels and hypotheses.
- Do not define a universal +1%, +2% or other fixed threshold before asset/timeframe baselines and false-positive controls are tested.
- Compare against matched non-event periods, weak moves, failed breakouts, choppy ranges and missed moves.
- No predictive claims before out-of-sample or walk-forward validation.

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
- No guaranteed outcomes, personalized investment advice or trade execution instructions.

### MR-P1-009 — Case archive
- Capture pre-event windows (24h, 6h, 1h, 15m, 5m) where data permits.
- Capture post-event outcomes (24h, 48h, 72h, 7d) where data permits.
- Include failed moves and false positives.
- Preserve data gaps and venue-specific semantics.

### MR-P1-010 — Multi-timeframe movement panel
- Use the existing ten-symbol bounded cohort first; do not wait for full-market coverage.
- Calculate returns and volume context on 1d/4h/1h/15m/5m where available.
- Compare absolute percentage movement with ATR/realized-volatility-normalized movement.
- Preserve quote-volume and base-volume units separately.
- Identify the earliest observable movement time without look-ahead.

### MR-P1-011 — Lifecycle hypotheses
- Define explicit research states: WATCH, MOVEMENT_CANDIDATE, HYPOTHETICAL_IN_POSITION, WEAKENING_OR_EXIT_RISK, WATCH_AFTER_EXIT, REENTRY_CANDIDATE.
- Entry and exit hypotheses must be evaluated separately; a strong entry signal does not cancel a later weakening signal.
- A hypothetical exit returns the instrument to observation; it does not end the case record.
- Re-entry is a new candidate event with its own evidence and costs, not an automatic consequence of a pullback.
- Include fees, spread, slippage, latency and cooldown assumptions in any simulated lifecycle result; if unavailable, mark net performance unknown.
- This is research/replay only, not live order execution.

### MR-P1-012 — Replay and validation
- Use chronological event-driven replay with no future-data leakage.
- Report precision/recall or equivalent event-detection measures, false alarms per asset/time, detection delay, missed moves, premature exits, re-entry churn and net-of-cost simulated outcomes where costs are evidenced.
- Compare simple baselines (fixed percentage, volatility breakout, moving-average/momentum and range/volume baselines) against proposed features.
- Use walk-forward or held-out periods; avoid tuning and evaluating on the same dates.
- Do not declare an edge from the current small case set.

### MR-P1-013 — Lifecycle case archive
- Store each lifecycle transition with UTC timestamp, observed features, rule/model version, data source and evidence classification.
- Preserve the full path through exit and re-entry; do not collapse a multi-leg episode into one daily return.
- Label user-provided numerical examples as illustrative unless tied to a source instrument and timestamp.

## 2026-12-07 movement-detection pilot update

- Pulled Binance Spot 15m klines for ADA/SOL/XRP/BTC around 2025-03-02 and DOGE/SHIB/BTC around 2024-11-10, plus 5m post-peak bars for the 2025-03-02 cluster.
- Observed that first +1% daily-open closes had materially different preceding-24h median-volume ratios across assets and episodes; +1% is therefore a watch observation, not a universal trigger.
- Recorded post-peak retracement observations and first retrospective 5% drawdown closes for the March 2025 cluster. These are not validated exit rules.
- Added research report `research/PHASE1_EARLY_MOVEMENT_AND_WEAKENING_PILOT_2026-12-07.md`. Ordinary-day/failed-move controls, time-of-day volume adjustment and chronological replay remain outstanding.

## Current evidence carried forward

- Binance Spot daily sample: 9,613 completed observations across the ten-symbol cohort, covering 2024-03-13 through 2026-12-06 for nine symbols and 2025-03-25 through 2026-12-06 for PARTIUSDT. This is a bounded rolling sample, not full 2016–2026 coverage.
- The sample contained 38 symbol-days meeting the historical >=20% daily close-to-close label; these are candidates, not a market-wide count or a validated strategy.
- The 2025-03-02 ADA/SOL/XRP cluster is mechanically confirmed from Binance Spot responses, with sharp next-day givebacks. No common cause or predictive signal is established.
- Other multi-asset examples show that daily +20% outcomes can have different intraday paths; the daily threshold is therefore unsuitable as the sole early-movement detector.
- Kraken BTC/ETH archive and September 2026 cross-provider pilot are bounded evidence. User supplied local terminal outputs have not been independently rerun here.
- No full ten-symbol historical OHLCV validation, no full-market scan and no predictive edge are claimed.

## Handoff order

Orchestrator → Knowledge → Market → Independent Validation → Science → (News / Social when event and access gates permit) → Case Archive → Advisor.

No role may self-certify its own work as independent validation.
