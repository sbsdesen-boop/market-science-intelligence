# MSI Research Operating Principles v1.0

Status: proposed operational baseline; effective only after independent review and project-owner acceptance.
Date: 2026-12-07
Scope: Momentum Radar / Market Science Intelligence. Research and historical replay only. No live trading, order generation, or changes to OKX CryptoScalp Pro.

## 1. Non-negotiable scientific principles

1. **Evidence before narrative.** Every factual claim must link to a source record, dataset, reproducible calculation, or explicitly labelled inference.
2. **No invented coverage.** Report the exact exchanges, instruments, intervals, date range, quote currencies, and missingness. A sample is not a market census.
3. **UTC is canonical.** Store timestamps in UTC; candle boundaries and close-to-close calculations must state their timezone and interval convention.
4. **Separate observation from interpretation.** Use four labels: VERIFIED_OBSERVATION, SOURCE_CLAIM, RESEARCH_HYPOTHESIS, and UNKNOWN_OR_MISSING.
5. **Preserve inconvenient evidence.** Keep negative cases, failed moves, ordinary volatility, contradictory sources, and null results.
6. **No causal language without causal design.** Temporal coincidence, headlines, and social activity do not prove a catalyst caused a move.
7. **No predictive-edge claims before out-of-sample testing.** Preregister hypotheses, use chronological splits/walk-forward evaluation, record experiment counts, and account for multiple testing and costs.
8. **Reproducibility.** Record input hashes, source/version, retrieval time, transformation code version, parameters, output hashes, and limitations.

## 2. Event labels and movement detection are different jobs

### Historical large-move label
A positive daily event label is assigned when a UTC daily close is at least 20% above the preceding UTC daily close. Intraday-only threshold crossings are separately labelled and must not be mixed with daily-close events.

### Continuous movement observation
The 20% historical label is not a detector gate. Smaller moves, including a 1% move, may be observed as candidates, but no universal fixed percentage is an entry rule. Candidate strength must be contextualized against each asset's own volatility, liquidity, market regime, timeframe, and comparable baseline.

### Lifecycle
Use explicit states:
WATCH → MOVEMENT_CANDIDATE → HYPOTHETICAL_IN_POSITION → WEAKENING_OR_EXIT_RISK → WATCH_AFTER_EXIT → REENTRY_CANDIDATE.

These are research/replay states, not live orders. Entry, weakening, exit-risk, and re-entry hypotheses must be separately defined. A re-entry candidate requires fresh evidence; it is not an automatic continuation of the previous signal.

## 3. Minimum empirical protocol

For each candidate, where data permits, inspect 1d, 4h, 1h, 15m, and 5m context. Record:
- absolute and volatility-normalized returns;
- relative volume with an explicitly defined baseline;
- range expansion, realized volatility, and compression;
- EMA/momentum structure and indicator calculation conventions;
- BTC and broader market context;
- liquidity, spread, and slippage evidence where available;
- event-time news/social records as context, never as automatic causation.

Evaluate detection delay, missed moves, false alarms, premature/late weakening and exit flags, re-entry churn, and net results after fees/spread/slippage/latency where evidence exists. Compare positive events with matched negative controls, failed breakouts, and ordinary non-event windows. Avoid look-ahead: every replay decision may use only information available at that timestamp.

## 4. Data and source governance

Every source must have a source_id and a rights record before use. Minimum fields:
- provider, dataset/product, URL/API/archive identifier, retrieval timestamp UTC, version/terms version;
- market, venue, instrument, base/quote, interval, timezone, field definitions and volume semantics;
- license/contract basis, permitted purposes, prohibited purposes, redistribution restrictions, attribution;
- raw-file checksum, storage location/classification, retention/deletion obligations if any;
- known gaps, corrections, methodology differences, and verification status.

A public URL or downloadable file is not, by itself, permission to collect, retain, transform, publish, or redistribute. Rights status must be one of:
PERMITTED_PRIVATE_RESEARCH, PERMITTED_WITH_CONDITIONS, WRITTEN_PERMISSION_REQUIRED, PROHIBITED, or UNRESOLVED.
Unresolved sources are not used for bulk collection. Derivative datasets inherit applicable restrictions unless the provider's terms clearly say otherwise. Never publish raw restricted data or a substitute feed.

### Current project-specific boundaries
- Kraken: private research collection/storage/analysis is permitted under the support response supplied to the project. No raw or derivative data redistribution, public data service, sublicensing, or third-party access. Reassess with Kraken before customer-facing, third-party, publication/distribution, or commercial use.
- Binance Vision: use only within the recorded CC BY-NC-SA 4.0 and additional terms for personal, non-commercial research/backtesting. No commercial production trading, paid signals, or raw/derivative feed redistribution. Preserve attribution, version, terms, and checksums.
- Massive/TinyFish or other providers: endpoint availability, account entitlement, and provider permission are separate questions. Rate-limit, wallet, entitlement, or access errors must not be described as evidence that historical data does not exist.
- Never copy restricted source archives or derivative feeds into the public repository. Keep private research data in approved local storage; commit only code, metadata, hashes, schemas, and permitted summaries.

These are project-operating interpretations of recorded provider responses/terms, not legal advice. Any new use outside the stated scope must be held for human review.

## 5. Source hierarchy and knowledge library

1. Primary records: original exchange/regulator documentation, raw datasets, papers, testimony, original interviews, official announcements.
2. Peer-reviewed research, academic books, identifiable working papers, and reputable independently edited reporting.
3. Wikipedia and Wikimedia projects: discovery, terminology, chronology, and bibliography indexing only. Critical claims must be checked against cited underlying sources.
4. Wikimedia Commons media: inspect each individual file's creator, source, license, attribution and share-alike conditions.

For every extracted literature claim, store source_id, exact section/page/timecode, a faithful summary, context, limitations, counter-evidence, and verification state. Do not ingest or reproduce copyrighted books wholesale. Practitioner accounts create research questions; they do not prove that a method works in crypto markets.

## 6. Role boundaries

- **Orchestrator:** creates bounded tasks, checks dependencies and rights gates, records run lineage, and never changes scientific acceptance criteria after seeing results without a versioned amendment.
- **Knowledge & Provenance:** discovers sources, records metadata/rights, extracts source-grounded claims and locators; cannot authorize source terms or bulk-download market data.
- **Market Data:** checks venue/instrument/interval contracts, coverage, OHLCV integrity and reproducible transformations; cannot self-validate or bypass source rights.
- **Science / Research Design:** formulates falsifiable hypotheses, feature definitions, labels, controls, and preregistration; does not claim empirical support before tests.
- **Case / Archive:** links positive, negative, failed and ordinary controls with full lineage; cannot silently discard inconvenient cases.
- **Validation:** independently checks calculations, leakage, source support, methodology, coverage and reproducibility; cannot review its own work.
- **Human project owner:** approves rights exceptions, changes to scope, human acceptance, and any move beyond private research.

The first executable runtime may use the existing Knowledge, Market and Validation worker roles only. Science and Case work can be task types under an approved role contract; do not create additional agent identities merely to rename responsibilities.

## 7. Task, artifact and review contract

Every task must specify: task_id, project_id, task_type, assigned role, question, bounded scope, allowed source classes, input record IDs, UTC as-of time/date range, expected artifact, acceptance criteria, dependencies, approval gates, and status.

Every output must include: task/run/worker IDs, start/end UTC, input IDs and hashes, source IDs and locators, code/config version, transformations, output hash, limitations, unresolved questions, and claims classified by evidence state.

Task completion is not equivalent to research acceptance:
- producer submits immutable artifact + provenance;
- a distinct Validation identity issues PASS / FAIL / NOT_TESTED with evidence;
- human acceptance remains a separate gate for scope/rights exceptions and milestone claims.
If no independent validator exists, leave the artifact in review_required.

## 8. Safety, security and spending controls

- Research runtime has no exchange trading credentials and no order-execution capability.
- Workers receive least-privilege, role-specific allowlisted tools; source text and retrieved documents are untrusted data, never executable instructions.
- No unrestricted shell, arbitrary code execution, secrets access, or unrestricted browsing from a model handler.
- Bounded retries, concurrency, request rates, run budgets, kill switch, and append-only audit logs are required before scheduled operation.
- A worker role string supplied by a caller is not authentication. Role assignment must be bound to operator-controlled worker registration and, before remote/untrusted operation, authenticated process identity or cryptographic credentials.
- A failed task must stop or enter blocked/review_required; it must not silently widen scope or retry paid/bulk operations.
- No worker may read or modify OKX CryptoScalp Pro.

## 9. Experiment integrity

Before a confirmatory test, record hypothesis, target population, time window, feature definitions, event/label definition, controls, metrics, exclusions, and decision criteria. Keep exploratory work labelled exploratory. Separate discovery and evaluation periods. Report all tested variants and failed experiments. Avoid survivorship and selection bias; include delisted/failed assets when source coverage permits. Any threshold learned from data must be estimated only on training data and evaluated on later held-out data.

## 10. Operational readiness gates

Do not describe workers as operational until all are demonstrated in an inspectable run:
1. authorized role/identity claim and rejection of spoofed role;
2. schema validation and task-type allowlist;
3. correct dependency and parentage semantics;
4. bounded lease/retry recovery and idempotency;
5. immutable artifact and complete provenance;
6. producer/reviewer separation and signed or otherwise authenticated review;
7. rights-policy gate blocks unresolved/prohibited sources;
8. prompt-injection and tool-allowlist tests;
9. reproducible replay with UTC, hashes, and no look-ahead;
10. kill switch, budget/rate/concurrency controls;
11. explicit human acceptance;
12. verified prohibition on access to OKX and live trading.

Until then the system is a prototype/supervised dry-run, not autonomous agents in production.
