# Momentum Radar — Archive-Closed Research Completion & Release Plan

**Version:** 0.1  
**Recorded:** 2026-12-10  
**Status:** BINDING PROJECT DIRECTION; execution in progress  
**Owner:** Momentum Radar research orchestrator  
**Repository:** sbsdesen-boop/market-science-intelligence

## 1. User decision: freeze the source universe

The user has stated that the existing archive is sufficient and that they cannot provide further additions. Therefore:

- Treat the currently archived corpus and its existing manifests/inventories as the **closed source universe** for this research cycle.
- Do not request or expect additional books, files, documents, or external archive additions from the user.
- Do not expand the corpus by opportunistic web/book collection. External sources may still be consulted only when required to verify provenance, historical claims, scientific methods, or current data rights; record them separately and do not silently add them as new archive books.
- Work through **all eligible archived source objects**, not only the already reviewed titles. “All” means every unique, in-scope source object after deduplication and file-integrity triage; corrupted, empty, inaccessible, duplicate, non-book, or out-of-scope objects must be explicitly classified rather than silently counted as reviewed.
- Reconcile archive counts, duplicate groups, source identities, reading statuses and file hashes before declaring corpus coverage. Historical inventory snapshots must not be presented as current counts.
- If a file cannot be read or decoded, record the exact path, hash, failure mode and retry/alternative method. Do not infer contents from filename or metadata.

## 2. End-state objective

The research cycle is intended to converge on a coordinated set of deliverables:

1. **Research-complete evidence base:** full archive triage and source reading/review, source-claim traceability, contradictions, limitations, and relevant technical-literature comparison.
2. **Momentum Radar doctrine:** a versioned, falsifiable and evidence-labelled research doctrine, with observable inputs, hypotheses, decision states (if supported), invalidation conditions, and explicit non-claims. The doctrine must not be declared validated merely because source reviews are complete.
3. **Agent operating system ready for activation:** role definitions, shared task schema, dependencies, queue contracts, input/output schemas, evidence standards, permissions, failure/retry rules, reviewer separation, run logging, and acceptance tests prepared before activation. Agents should begin substantive execution only after the research corpus and doctrine candidate reach the agreed readiness gate. Preparation is not execution; no agent may be marked RUNNING or COMPLETE without actual runtime evidence and inspectable outputs.
4. **Separate scalp workstream readiness assessment:** the user wants the scalp system's final state to be usable alongside the research outcome. This repository's Momentum Radar research must **not** modify OKX CryptoScalp Pro code, parameters, thresholds, credentials, logs or live deployment. The scalp workstream must be handled separately, with its own repository/code review, exchange/data rights, risk controls, test evidence, paper/shadow validation, operational monitoring and explicit release approval. Do not claim “ready for live use” absent those gates. No automatic transfer of Momentum Radar findings into the scalp system.
5. **Integrated handoff:** final research report, case database, doctrine version, agent operating pack and scalp readiness/release assessment, each with provenance and status.

## 3. Research sequence — archive first, then evidence, then doctrine

### Stage A — Corpus freeze, inventory and integrity
- Freeze the existing archive snapshot for this cycle.
- Reconcile manifests, live repository tree, archive inventory and reading inventory.
- Compute/verify unique source hashes and duplicate groups.
- Classify each object: source book, technical reference, chapter extract, note, dataset, auxiliary material, duplicate, corrupt/empty, inaccessible or out-of-scope.
- Assign a stable source ID and canonical path to each unique in-scope source.
- Do not claim coverage until all rows have terminal dispositions.

**Exit evidence:** reconciled manifest, unique-source list, duplicate map, integrity exceptions, and explicit denominator.

### Stage B — Complete source reading and review
- Read every eligible archived source using a repeatable protocol; use targeted chapter review only where the object is explicitly a chapter extract or the review is clearly labelled partial.
- Preserve bibliographic identity, edition, archive path, immutable blob SHA, review scope and reading depth.
- Extract stable source claim IDs and exact page/paragraph/section locators where available.
- Separate author assertions, later reviewer interpretation, independent corroboration, project-data support, hypotheses and untested claims.
- Compare each source against relevant earlier books, scientific/technical literature and the existing project case archive.
- Record convergence, contradiction, period/scope mismatch, alternative mechanisms, source bias and falsification paths.
- Keep numerical/table transcription caveats visible; do not use unreliable historical values as data without verification.

**Exit evidence:** every eligible source has a completed review or a documented exception; claim-to-source mapping has auditable locators; no silent omissions.

### Stage C — Scientific synthesis and hypothesis adjudication
- Consolidate duplicate/overlapping claims into a mechanism ontology without erasing contradictions.
- Map every candidate construct to observable, proxy-only, latent or unavailable status.
- Define data grain, UTC cutoffs, point-in-time availability, venue/instrument/quote semantics, source lineage and quality gates.
- For each hypothesis, define null/alternative, measurable variables, sample, controls, confounders, leakage risks, failure criteria and minimum evidence.
- Use positive cases, failed cases, non-events and matched controls; preserve selection and survivorship risks.
- Do not promote source convergence to empirical confirmation.
- Distinguish research hypotheses from operational signals. Do not set thresholds or trading rules before adequate testing.

**Exit evidence:** claim/hypothesis register with status, test protocol, data requirements, falsification and unresolved blockers.

### Stage D — Rights-cleared empirical validation
- Recheck the binding source-rights matrix before every data access class.
- No technical availability is permission. No review or task plan authorizes acquisition.
- Respect existing decisions: Binance Vision only within its narrow private non-production historical research/backtesting scope; Binance Spot API HOLD; Kraken rights/retention not established by technical availability; Massive NO-GO pending entitlement/rights; trades/L2/derivatives/news/social each require separate rights evidence.
- If a required source class is not approved, mark the hypothesis NOT TESTED / BLOCKED; do not substitute unauthorized data.
- Validate UTC OHLCV, gaps, duplicates, partial candles, volume semantics, venue/instrument identity and point-in-time universe.
- Conduct pre-registered event studies, matched-control comparisons, robustness checks and out-of-sample tests only when the evidence base supports them.
- Include false positives and post-event outcomes. No full-market coverage claim unless a documented universe scan justifies it.

**Exit evidence:** reproducible analysis artifacts, data manifests, quality reports, tests, controls, limitations and independent review.

### Stage E — Doctrine candidate and adversarial review
- Draft the doctrine only from the completed evidence and explicit unresolved hypotheses.
- Every doctrine statement must carry an evidence status and source/analysis lineage.
- Define scope, non-scope, states, inputs, calculation rules, invalidation, risk constraints and prohibited interpretations.
- Conduct a red-team review for proxy overreach, hindsight, leakage, survivorship, venue bias, regime instability and source conflicts.
- Independent validation must be genuinely separate and auditable; otherwise retain NOT TESTED.
- A doctrine may be “research-complete / provisional” without being “empirically validated” or “production-ready.”

**Exit evidence:** versioned doctrine, evidence map, adversarial report, limitations and explicit readiness decision.

## 4. Agent system — prepare now, activate after research gate

Prepare BK-001–BK-010 as a coordinated system, but defer substantive execution until Stage B is complete and the orchestrator confirms the Stage C task set. Each role must have:

- role charter and non-overlapping responsibility;
- task input contract and required source references;
- output schema with evidence labels and citations/locators;
- dependency and queue state transitions;
- permission/rights checks;
- idempotency, retry and failure handling;
- run ID, timestamps, version/hash, logs and artifact references;
- human approval boundaries for consequential actions;
- explicit “not tested / blocked / failed” states;
- acceptance tests and independent reviewer requirements.

Recommended activation order:
1. BK-001 orchestrator validates corpus and queue state.
2. BK-002 provenance/claim traceability.
3. BK-003 observability and source-rights gate.
4. BK-004 technical/lifecycle feature mapping.
5. BK-005 behavioral/economic mechanism and proxy audit.
6. BK-006 news/event catalyst evidence.
7. BK-007 social/attention evidence, only if rights-cleared.
8. BK-008 case archive, positive/negative/non-event controls.
9. BK-009 independent adversarial validation, separately staffed.
10. BK-010 synthesis and doctrine release recommendation.

No simultaneous role execution is assumed until the runtime, permissions and artifact flow have been tested. The current queue/packets are staged plans, not proof that agents are deployed.

## 5. Scalp workstream boundary and release gate

The user's desired end-state includes a finished, usable scalp system. This is recorded as a **parallel deliverable objective**, not permission to alter the bot from this research repository.

- Maintain OKX CryptoScalp Pro as a separate project.
- Do not change its code, parameters, thresholds, credentials, logs, exchange settings or deployment from Momentum Radar work.
- Do not import Momentum Radar features automatically.
- Before any “ready for use” claim, require a separate, versioned scalp release review: source/code integrity, strategy specification, data rights, realistic fee/slippage/funding assumptions, risk sizing, hard loss limits, order/reconciliation safety, outage/restart behavior, paper/shadow tests, walk-forward/out-of-sample evidence, monitoring/alerts, rollback and explicit user approval.
- If the bot code, runtime logs or test artifacts are unavailable, mark the corresponding gates NOT AVAILABLE / NOT TESTED and do not claim readiness.
- Any future integration proposal must be a separate decision supported by independent research and testing.

## 6. Archive and deliverable policy

Do not create a file for every minor operation. Create/update durable artifacts only for meaningful progress:
- source review and agent packet when a source materially contributes;
- reconciled archive inventory and exception ledger;
- claim/hypothesis and rights/observability registers;
- research report and case database when a meaningful phase is complete;
- doctrine and agent operating pack at release-candidate maturity;
- scalp readiness report in its separate project context;
- continuation handoff with exact next actions.

Every GitHub write must be read back and checked for expected markers/content and resulting SHA. No successful write is claimed without read-back verification.

## 7. Definition of done

The research phase is complete only when:
- the frozen archive denominator and all source dispositions reconcile;
- every eligible source has a documented review or a transparent exception;
- BK-002 traceability is closed to its stated acceptance criteria;
- BK-003 rights/observability blockers are explicit and no unauthorized data is used;
- hypotheses have documented test outcomes or remain explicitly untested/blocked;
- false positives, failed cases and matched controls are represented;
- doctrine candidate has an independent adversarial review;
- final research report, case database and handoff are reproducible and versioned.

The agent system is ready only when its contracts, permissions, runtime and acceptance tests pass; it is activated only after the research gate.

The scalp system is ready only under its separate release criteria. Research completion alone cannot certify it.

## 8. Non-negotiable integrity rules

- Never claim all books read, all market scanned, an agent run, a test passed, rights obtained, or a bot ready unless there is inspectable evidence.
- Never convert source assertion, conceptual overlap, synthetic examples or a prepared task into empirical support.
- Never conceal missing files, corrupt data, source conflicts, legal uncertainty or test failures.
- Never modify OKX CryptoScalp Pro from this workstream.
- Preserve UTC, point-in-time and source lineage throughout.
