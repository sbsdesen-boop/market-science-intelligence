# MSI Knowledge Library and Runtime Integration Plan

Date: 2026-12-07
Status: PROPOSED / engineering work package
Scope: Momentum Radar / Market Science Intelligence only. Research-only; no automated orders.

## 1. Decision

The project will develop two coupled foundations:

1. A durable, source-grounded research knowledge library.
2. A supervised multi-role worker runtime that retrieves from that library, executes bounded tasks, produces inspectable artifacts, hands work to another role, and routes outputs to independent validation.

The library is not a collection of motivational biographies. It is an indexed evidence base for methods, research design, market structure, data engineering, and documented practitioner experience. Practitioner claims generate hypotheses; they do not establish that a method works in this project's crypto universe.

## 2. Source families

### A. Practitioner histories and interviews
- Jim Simons / Renaissance Technologies: interviews, public testimony, reputable long-form profiles, and documented research-culture accounts.
- Other quantitative researchers and market practitioners may be added only with traceable primary or reputable secondary sources.
- Record what the person actually said, the venue/date, and whether a statement is first-hand, reported, or inferred. Avoid treating fund performance lore or secrecy claims as verified methodology.

### B. Academic and technical research
- Time-series analysis, statistical learning, multiple testing, backtest overfitting, market microstructure, liquidity, volatility, momentum/reversal, regime change, event studies, causal inference, and data quality.
- Prefer peer-reviewed papers, working papers with identifiable authors/institutions, official technical documentation, and reproducible methods.

### C. Books
- Quantitative finance, empirical asset pricing, market microstructure, statistics, scientific method, time-series analysis, machine learning, and research engineering.
- Store bibliographic records, reading notes, chapter-level concepts, and lawful short quotations only. Do not upload or reproduce copyrighted books wholesale.

### D. Primary market/source documentation
- Exchange API and archive specifications, data terms, regulator notices, token/project announcements, and timestamped primary event records.
- Preserve source-specific rights and usage restrictions. A source being public or technically accessible is not permission to redistribute it.

## 3. Initial Jim Simons source seed

1. MIT Sloan Fireside Chat (March 2016), "From Math to Medallion": practitioner interview on the transition from discretionary/fundamental activity toward model-driven research.
   Reference: https://thinkersarchive.com/jim-simons/quantitative-investing-mit-sloan-2016/
2. CUNY Graduate Center public forum (October 2007), "From Geometry to Markets": first-person discussion of pattern research and the gradual development of models.
   Reference: https://thinkersarchive.com/jim-simons/mathematics-to-quant-investing-public-forum-2007/
3. Abel Prize conversation (2021), "Common Sense and Good Luck": retrospective discussion of mathematics, research culture, model-driven investing and luck.
   Reference: https://thinkersarchive.com/jim-simons/quantitative-investing-abel-prize-conversation-2021/
4. U.S. House testimony by James Simons on hedge funds (13 Nov 2008): first-person formal description of Renaissance's quantitative approach and operating context.
   Reference: https://www.astrid-online.it/static/upload/protected/SIMO/SIMONS_testimony_13_11_08.pdf
5. The New Yorker, "Jim Simons, the Numbers King" (2017): reported profile; secondary source, not a substitute for first-person evidence.
   Reference: https://www.newyorker.com/magazine/2017/12/18/jim-simons-the-numbers-king

Use these as starting references, not as a claim that Renaissance's proprietary models are known or reproducible. Public interviews do not reveal a complete Medallion recipe.

## 4. Initial scientific-method seed

1. Bailey et al. (2016), "Backtest Overfitting in Financial Markets": explains how repeated strategy variation on the same historical data can create spurious apparent performance.
   Reference: https://escholarship.org/uc/item/4hn4t174
2. Bailey et al. (2017), "The Probability of Backtest Overfitting": introduces a framework including combinatorially symmetric cross-validation (CSCV) for assessing backtest-overfitting risk.
   Reference: https://escholarship.org/uc/item/4w1110bb
3. Bailey & López de Prado (2021), "How Backtest Overfitting in Finance Leads to False Discoveries": accessible overview of false discoveries from repeated backtesting.
   Reference: https://academic.oup.com/jrssig/article/18/6/22/7038278

These works reinforce existing project controls: chronological replay, held-out/walk-forward testing, explicit experiment counts, negative controls, and no predictive-edge claims from in-sample fit alone. Methods must be evaluated for suitability to the event-labeling and continuous-movement tasks before adoption.

## 5. Canonical knowledge record

Each source record must contain:
- source_id; title; authors/speaker; source_type; publisher/venue; publication/interview date; URL/DOI/ISBN where available;
- primary/secondary/tertiary classification; access date; language; version/edition;
- copyright/terms/rights status and permitted use;
- exact claim or concept being extracted; page/timecode/section locator;
- faithful summary; context; limitations; counter-evidence; confidence;
- related hypotheses, feature definitions, experiments, cases, and task IDs;
- review state: candidate, screened, extracted, independently_reviewed, accepted_for_reference, rejected.

A claim is not accepted merely because a source is prestigious. Keep source statements separate from our interpretation and from empirical results in crypto data.

## 6. Agent responsibilities and retrieval contract

- Research Orchestrator: assigns bounded tasks, resolves dependencies, requires source IDs for literature-derived claims, and prevents unsupported source-to-market generalization.
- Knowledge & Data Provenance: owns source registry, bibliography, rights status, retrieval snapshots, extraction notes, source versioning, and citation integrity.
- Technical & Lifecycle Science: turns relevant concepts into explicit, falsifiable, preregisterable hypotheses and feature definitions.
- Market Universe & OHLCV: supplies the project's own validated datasets and coverage limitations.
- Case Autopsy & Archive Curator: links each hypothesis to positive, negative, failed-move, and ordinary controls.
- Independent Validation: checks whether a proposed method is actually supported by cited sources and whether the empirical test avoids leakage, survivorship, selection bias, multiple testing, and overfitting.
- Research Advisor: synthesizes accepted evidence; clearly distinguishes practitioner account, academic finding, project observation, hypothesis, and untested idea.

Every literature-derived assertion in a task output must carry one or more source IDs and a locator. If retrieval finds no supporting passage, the agent must say so rather than invent a citation.

## 7. Runtime engineering sequence

### R0 — Contract and safety baseline
- Freeze task envelope, artifact envelope, role permissions, status transitions, dependency semantics, idempotency and audit-event schema.
- Enforce role authorization at claim time; worker identity must map to an allowed role.
- Prevent direct task completion without required artifact and validation state.
- Separate task parentage from dependency edges.
- Distinguish agent review, independent validation, and human acceptance.

### R1 — Executable supervised worker
- A single dispatcher claims eligible tasks from the SQLite queue using leases.
- Role-specific workers run in isolated processes with least-privilege tool allowlists.
- Each worker reads the canonical task, retrieves only permitted sources, writes an immutable artifact with checksum/provenance, and emits a structured handoff.
- Retries are bounded and idempotent; expired leases are recoverable; failures are explicit.
- No worker receives credentials or access beyond its role.

### R2 — Handoff and independent validation
- Orchestrator routes a completed artifact to the next role only when dependencies pass.
- Validation worker must be a distinct execution identity from the originating worker. If no distinct reviewer is available, state remains review_required.
- Validator returns PASS / FAIL / NOT_TESTED with evidence and findings; human acceptance remains a separate state.
- No self-review is labelled independent.

### R3 — Scheduled operation and observability
- Add scheduler only after supervised execution is stable.
- Record run ID, worker ID, role, task ID, start/end UTC, model/tool versions, token/cost usage if available, artifacts, retries, failures, and review outcome.
- Provide pause/kill switch, concurrency limits, rate limits, budget limits, and a dead-letter queue.
- Scheduled execution does not imply continuous real-time monitoring; cadence and coverage must be explicit.

### R4 — Research-library retrieval
- Start with GitHub Markdown/YAML/JSON records and indexed references; optionally add a searchable local SQLite/FTS index.
- Retrieval must be citation-first and permission-aware. Do not ingest whole copyrighted books or restricted raw exchange datasets into GitHub.
- Each task records which source IDs were retrieved and which were actually used.
- Keep the project-specific empirical knowledge base separate from general literature notes but cross-link them.

## 8. Acceptance tests before calling agents operational

1. A task is claimed only by an authorized worker role.
2. A worker cannot claim another role's task by changing a caller-supplied role string.
3. A task cannot become completed without its required artifact and required review state.
4. Duplicate dispatch does not create duplicate artifacts or side effects.
5. Worker crash/lease expiry permits safe recovery.
6. Handoff preserves task, artifact, source, and parent/dependency lineage.
7. Validator identity differs from producer identity.
8. Missing citation/locator causes a literature-derived claim to fail validation.
9. Restricted source data is rejected from repository publication.
10. Full run is reproducible from recorded inputs/configuration, with UTC timestamps and checksums.
11. No task can access or modify OKX CryptoScalp Pro code, parameters, logs, or execution.
12. Human acceptance is explicit and cannot be simulated by an agent.

Until these pass in an inspectable run, describe the system as prototype/supervised workflow, not autonomous multi-agent production.

## 9. Priority recommendation

Make R0 and R1 the immediate engineering priority, while building the source registry in parallel. Seed the library with Simons primary interviews/testimony and the backtest-overfitting literature first. Next add market microstructure, time-series/statistics, volatility/momentum, and event-study/causal-inference references. The first use case should be a supervised literature-to-hypothesis workflow for early movement, weakening, exit-risk and re-entry research—not live trading.

## 10. Evidence discipline

- Practitioner stories are context, not proof.
- Academic results may not transfer directly to crypto or to intraday timeframes.
- Books and papers must be cited with precise edition/page/section when possible.
- A hypothesis inspired by a source must be separately registered and tested on project data.
- Preserve negative results and contradictory sources.
- No claims about Renaissance's secret methods beyond what sources actually disclose.
- No investment instructions or automated order generation.
