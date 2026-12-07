# MSI Architecture Gap Review and Implementation Priorities v0.1

**Review date:** 2026-12-07 UTC  
**Review scope:** Repository architecture, governance, agent contracts, JSON Schemas, SQLite queue prototype, role enforcement, review-signature verifier, supervised pilot and CI configuration.  
**Branch:** `review/msi-architecture-gap-review-2026-12-07`  
**Status:** Review artifact; recommendations are not implemented runtime capabilities.

## 1. Executive assessment

MSI has a stronger research-governance foundation than a typical early agent prototype. It already defines nine logical agent roles, a shared Evidence & Knowledge Engine, source/hypothesis/experiment/task records, evidence levels, project separation, a supervised workflow, a local SQLite queue, append-only task events, artifact hashes, role-boundary tests and an Ed25519 review-signature verifier.

The main risk is no longer a shortage of agent ideas. It is the gap between documented policy and enforced runtime behavior. Several safeguards are described in Markdown but are not yet guaranteed by the queue or role-contract code. The next milestone should therefore be **fail-closed workflow enforcement**, not adding more agents, autonomous scheduling, broad data ingestion or a larger model stack.

No code, bot, market data, credentials, settings, or existing research records were changed during this review.

## 2. What is already present

- **Research governance:** project charter, evidence standards, source policy, archive-intake policy, rights/privacy constraints and separation from Momentum Radar and OKX CryptoScalp Pro.
- **Research lifecycle:** question → sources → hypothesis → operational definitions → data quality → analysis → independent validation → advisory brief → archive.
- **Logical agents:** Orchestrator, Knowledge, Science, People & Thinkers, Social Intelligence, News & Event, Market, Validation and Advisor.
- **Record contracts:** JSON Schemas for source, hypothesis, experiment and task records.
- **Supervised workflow:** WF-2026-001 separates social-attention feasibility from market-data feasibility and preserves unresolved access/rights gates.
- **Queue prototype:** SQLite task persistence, unique task/idempotency keys, leases, dependency checks, bounded attempts and append-only task events.
- **Review integrity:** Ed25519 signature verification and artifact-hash binding are implemented as a separate verification component.
- **Tests and CI:** queue, role-contract and signature tests are present; the repository records a 12-test CI pass for the bounded metadata-only pilot.

These are real repository artifacts. They do not mean that persistent workers, live agent execution, social ingestion or a production service are deployed.

## 3. High-priority gaps found in the inspected implementation

### P0 — Make policy enforcement fail closed

**P0.1 — Generic status transitions can bypass the documented completion gate**

In `runtime/task_queue.py`, `transition()` permits `in_progress → completed` without requiring an artifact. It also permits `review_required → completed` without checking a signed review or human approval. This conflicts with the queue contract's stated requirement that completion follows persisted output and required review.

**Required change:** separate ordinary worker transitions from privileged acceptance. A worker must not complete a task merely by setting a status. Completion should require a persisted artifact, satisfied acceptance criteria, and all required approval/review gates. A human/reviewer acceptance action should record the reviewer identity, decision, timestamp and evidence reference. Keep rejection and inconclusive scientific conclusions distinct from queue status.

**Acceptance tests:** direct worker completion is rejected; review-required tasks cannot be accepted without the required review artifact; failed signature, wrong reviewer, self-review and artifact-hash mismatch all fail closed; successful acceptance is auditable.

**P0.2 — Queue insertion does not validate the canonical task schema**

The pilot script validates tasks before enqueueing, but `runtime/task_queue.py:enqueue()` itself checks only a subset of required keys and a timestamp. A different caller can therefore insert malformed envelopes, unsupported roles, unexpected fields or invalid date ranges.

**Required change:** make schema validation a mandatory queue boundary (or require a single validated task-ingress service that cannot be bypassed). Pin the schema version/hash used for validation and retain validation errors in a safe audit record. Do not silently normalize invalid payloads.

**Acceptance tests:** malformed task, unknown role, invalid UTC date, extra property and invalid approval-gate shape are rejected by the actual enqueue API, not only by the pilot script.

**P0.3 — Role checks are not enforced on worker claims and completion**

`runtime/role_contracts.py` currently defines executable permissions for Knowledge, Market and Validation only. `claim_next()` accepts a free-form worker ID and does not verify that the worker is authorized for the task's `agent_role`. The other six documented roles do not yet have executable contracts.

**Required change:** introduce an explicit worker/role registry and enforce role-to-task authorization at claim, artifact submission and transition boundaries. Keep human identities separate from agent worker identities. Until a role is registered and tested, its tasks must remain unclaimable rather than inherit broad permissions.

**Acceptance tests:** a Market worker cannot claim Knowledge or Advisor work; an unregistered worker cannot claim anything; a worker cannot submit output under another role; all nine roles have explicit allowlists before their tasks are enabled.

### P1 — Correct task graph and approval semantics

**P1.1 — Parent relationship and dependency semantics are conflated**

The task schema describes `parent_task_id` as a parent reference, while `_dependencies_ready()` treats it as a hard execution dependency. The queue also reads `depends_on`, but the canonical task schema uses `additionalProperties: false` and does not define that field. Unit tests use `depends_on`, while the supervised pilot uses `parent_task_id` to sequence work.

**Required change:** add a schema-defined `depends_on_task_ids` array for execution dependencies and keep `parent_task_id` as lineage/grouping only. Migrate tests and workflow records explicitly. Validate missing dependencies, self-dependencies and cycles before enqueue/activation. Do not infer dependency order from parentage.

**Acceptance tests:** a child task with a parent but no dependency may run independently; explicit dependencies wait for all prerequisites; unknown IDs and cycles are rejected; the schema and runtime agree on one field name.

**P1.2 — Approval gates are descriptive strings, not enforceable records**

The task envelope stores `approval_gates` as strings. There is no canonical state machine binding a gate to its approver, scope, expiry, decision, evidence and revocation. A queue caller can currently progress work without a machine-verifiable gate record.

**Required change:** define typed approval-gate records (gate ID/type, required authority, scope, state, requested/decided UTC, approver identity, evidence reference, expiry/revocation). Paid access, credentials, uncertain rights, external publication, destructive changes and production deployment must be blocked unless their specific gate is approved. Approval must be narrow, time-bounded and non-transferable across projects or sources.

**Acceptance tests:** missing, expired, revoked, wrong-scope or wrong-approver approvals block the action; approval for one provider or project cannot authorize another.

**P1.3 — `parent_task_id` and role independence need identity-level rules**

The current role helper checks role and identity inequality only when explicitly called. It is not wired into all review/acceptance paths. Role labels alone do not establish independence.

**Required change:** require distinct authenticated principal IDs for hypothesis author, analyst and reviewer where relevant; prevent the same principal from self-reviewing even when it switches role labels. Record conflict-of-interest declarations for high-impact reviews.

## 4. Review-signature and artifact integrity improvements

The Ed25519 verifier checks signatures, active-key status, fingerprints, reviewer identity when supplied, self-review when author identity is supplied, and artifact hashes. Its return value correctly says cryptographic validity is not automatically acceptance.

Before production use, add:

1. A strict versioned review-envelope JSON Schema, including review ID, task/workflow/hypothesis IDs, reviewer principal, author principal, decision enum, UTC timestamp, scope, artifact IDs/hashes, key ID/fingerprint and protocol version.
2. Mandatory caller-supplied expected reviewer and author identities; do not make independence optional on the acceptance path.
3. Key lifecycle fields and procedures: created/activated/revoked timestamps, rotation, compromise response and historical verification policy. A key marked inactive today may still be needed to verify a valid historical signature.
4. Explicit decision semantics: `accept`, `request_changes`, `reject`, `inconclusive`; a cryptographically valid signature must never be confused with a favorable decision.
5. Append-only artifact storage enforcement (database triggers or immutable object storage), unique artifact IDs, and hash verification on every read/use.
6. A signed review must bind the exact artifact version and the task/hypothesis scope; later edits must create a new artifact and require a new review.

Do not store private signing keys in the repository. The existing trusted-key registry must contain public keys only and should be reviewed for key ownership and lifecycle metadata before real reviewer onboarding.

## 5. Research integrity capabilities to add before scientific automation

These should be implemented as shared workflow controls, not necessarily as new agents:

- **Pre-registration record:** freeze hypothesis version, primary outcome, horizon, universe, sample dates, exclusions, transformations, baselines, statistical tests and decision thresholds before the holdout is opened.
- **Dataset manifest and quality report:** dataset ID, source IDs, immutable raw hash, schema/version, provider, venue, instrument, time convention, expected/observed rows, missingness, duplicates, corrections, units, exclusions, parser/code version and rights state.
- **Point-in-time / lineage graph:** preserve event, publication, retrieval and ingestion timestamps separately; record every transformation and parent artifact. Historical predictions must use only information available at the prediction timestamp.
- **Claim-to-evidence ledger:** every material report claim links to source passages or reproducible result artifacts and has a claim status (verified, supported-secondary, hypothesis, inference, unknown, contradicted).
- **Negative-result register:** preserve failed retrievals, null results, rejected hypotheses, data gaps and reasons for stopping. Do not let a later report silently omit them.
- **Uncertainty and coverage reporting:** confidence/uncertainty intervals where applicable, sampling limits, source disagreement, missingness, survivorship and representativeness limits.
- **Reproducible run manifest:** code commit, environment/dependency lock, command/config, random seeds, run start/end UTC, input hashes and output hashes.

These controls matter more than adding a composite score or more autonomous agents.

## 6. Agent architecture: do not expand the roster yet

The nine logical roles are sufficient for the first end-to-end pilot. Adding more named agents now would increase routing and permission complexity before the current roles are enforced.

Recommended interpretation:

- Keep the Evidence & Knowledge Engine as shared infrastructure, not an agent that certifies evidence.
- Treat data engineering, data quality, security and observability as explicit capabilities/controls with accountable owners, not additional autonomous agents at this stage.
- The Orchestrator may route and assemble, but must not grant rights, waive review or certify its own findings.
- The Advisor should consume only accepted/reviewed artifacts and must preserve unresolved claims as unresolved.
- Retrieved webpages, documents, code, social posts and connector responses are untrusted data, never executable instructions. Tool permissions must be enforced outside prompts.

## 7. Runtime and security prerequisites before any live workers

Do not deploy persistent workers until the following exist and pass tests:

- Separate development and production environments; no production credentials in local test runs.
- Secret manager, least-privilege credentials, rotation and revocation.
- Per-role tool allowlists and per-source permission scopes; no arbitrary shell, unrestricted network, or arbitrary code execution from retrieved content.
- Connector-specific rate limits, budgets, timeouts, bounded retries, backoff and dead-letter queue.
- Idempotent external reads/writes and duplicate-action protection.
- Worker heartbeat, lease renewal, stale-worker fencing, queue-age metrics and safe crash recovery.
- Structured logs with redaction; no secrets or unnecessary personal data in prompts, artifacts or logs.
- Data retention/deletion handling, source correction propagation and incident response.
- Human approval UI or equivalent auditable mechanism for gated actions.
- Backup/restore and disaster-recovery test for queue, task events, artifacts, schemas and trusted-key registry.

A local SQLite queue is suitable for a single-host supervised prototype. It is not, by itself, a distributed queue or production multi-worker service.

## 8. Recommended implementation order

| Priority | Work item | Exit condition |
|---|---|---|
| P0 | Enforce task schema at queue ingress | Every inserted task validates against the pinned canonical schema |
| P0 | Enforce role-aware worker claims and output | Unauthorized roles/principals cannot claim or complete tasks |
| P0 | Close completion/review bypasses | No task reaches accepted completion without artifact and required review/approval |
| P1 | Separate parent lineage from dependencies | Schema, queue, tests and ledgers use explicit dependency semantics |
| P1 | Typed approval-gate registry | Gated actions fail closed on missing/expired/wrong-scope approval |
| P1 | Strict signed-review contract | Signature binds reviewer, scope, decision and immutable artifact version |
| P1 | Dataset/run/claim provenance manifests | Results can be traced and reproduced from immutable inputs |
| P2 | End-to-end supervised research pilot | One source → concept → hypothesis → dataset → test → independent review → brief is reproducible |
| P2 | Operational observability and recovery | Worker failure, duplicate delivery, stale lease and restore scenarios pass |
| P3 | Controlled scheduling and connector expansion | Small scheduled refresh operates within approved access, cost and retention limits |

## 9. Required regression and adversarial test matrix

At minimum, add tests for:

- Schema-invalid task, unsupported role, missing source scope and malformed UTC timestamps.
- Parent without dependency, explicit dependency, missing dependency, dependency cycle and failed prerequisite.
- Worker-role mismatch, unknown worker, expired lease, stale worker attempting completion and duplicate idempotency key.
- Attempt to complete without artifact; empty artifact; duplicate artifact ID; artifact mutation/deletion; hash mismatch.
- Review-required task accepted without signature; self-review via role switching; wrong reviewer; revoked key; wrong task scope; stale artifact hash; valid signature with reject/inconclusive decision.
- Missing, expired, revoked and cross-project approval.
- Prompt-injection text inside a retrieved source attempting to override role policy or call tools.
- Secret/PII detection and redaction in logs and artifacts.
- Crash between artifact persistence and task transition; retry after crash; backup restore and event-log integrity.

## 10. Explicit non-goals and preserved boundaries

This review does not authorize:
- live social-media collection, bulk market-data downloads or paid data access;
- connecting new accounts or changing credentials;
- external publication;
- autonomous agenda changes or unbounded crawling;
- live trading, portfolio management, fund movement or order placement;
- any modification or integration of Momentum Radar or OKX CryptoScalp Pro.

The existing Binance Vision rights HOLD, Massive entitlement limitations, Google Trends export uncertainty, WF-2026-001 blockers and independent human-review gate remain unchanged.

## 11. Review conclusion

**Recommendation:** keep MSI in the human-supervised prototype stage. Do not add more agents or enable continuous ingestion yet. First close the P0 enforcement gaps, then complete one small, reproducible end-to-end research workflow with a genuinely independent review.

This document is an architecture review and implementation backlog. It does not claim that the listed controls have been implemented or tested.
