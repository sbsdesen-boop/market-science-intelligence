# MSI Agent Deployment Plan

**Status:** Proposed plan; no production multi-agent runtime is deployed.  
**Prepared:** 2026-12-06

## Objective
Turn documented MSI roles into a controlled research workflow with traceable tasks, bounded permissions, independent validation and durable outputs. The first milestone is a reproducible human-supervised workflow, not unrestricted autonomy.

## Phase 0 — Contracts and governance
- [x] Define research domains and logical components in RESEARCH_ARCHITECTURE.md.
- [x] Establish source, hypothesis and experiment metadata conventions.
- [x] Establish evidence levels and project-separation rules.
- [x] Establish archive intake and knowledge-curation policy.
- [x] Define agent roles, permissions, task envelope and handoff protocol.
- [x] Add role prompt cards and a machine-readable agent-task schema.
- [ ] Validate schemas against representative source, hypothesis, experiment and task records.
- [ ] Add task templates and reviewer checklist.

**Exit condition:** Every task has an owner, input, output, permissions, provenance and acceptance criteria.

## Phase 1 — Human-supervised agent workflow
- [ ] Orchestrator creates a small research task graph.
- [ ] Knowledge Agent prepares source metadata and lawful passage references.
- [ ] A domain agent prepares a hypothesis or descriptive analysis.
- [ ] A different Validation Agent independently reviews it.
- [ ] Advisor produces a brief using reviewed evidence only.
- [ ] Task status and decisions are recorded in versioned artifacts.

**Exit condition:** One source → concept → hypothesis → dataset → test → independent review → brief workflow is reproducible.

## Phase 2 — Minimal technical runtime
Only after Phase 1 succeeds: choose a managed runtime; implement a durable task queue and worker registry; add persistent state and artifact storage with access controls; implement connector allowlists, rate limits, retries and dead-letter handling; add structured logs, metrics, alerts and health checks; implement human approval checkpoints and an auditable action ledger; add integration and failure-recovery tests.

**Exit condition:** Workers resume safely after failure without duplicating destructive actions or losing provenance.

## Phase 3 — Controlled scheduling and expansion
Start with scheduled source refresh and metadata checks. Add social/news ingestion only after access, rights, deletion and retention rules are reviewed. Add market-data refresh only with explicit instrument universe, venue, timestamp and licensing contracts. Expand concurrency only when task isolation and independent review remain reliable.

**Exit condition:** A monitored pilot runs within documented permissions and produces auditable outputs.

## Required operational controls
Least-privilege credentials and secret manager; separate development/production environments; immutable raw-source references; idempotency keys; bounded retries, rate limits and cost ceilings; queue age, worker health, failure rate and data freshness monitoring; human approval for paid access, permission changes, uncertain rights, publication and destructive actions; no trade execution authority.

## Deferred
Fully autonomous agenda changes; autonomous paid-source subscriptions; unbounded crawling; live trading/portfolio management/order placement; automatic integration with Momentum Radar or OKX CryptoScalp Pro.

## Current truthful status
MSI has a repository foundation, documented logical agents and connector smoke tests. Persistent workers, task queue, continuous monitoring, live social ingestion and a production multi-agent system are not established by these artifacts.
