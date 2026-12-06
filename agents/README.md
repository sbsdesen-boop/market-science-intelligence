# MSI Agent Operating Model

**Status:** Architecture and operating contracts only. No live multi-agent runtime is deployed.

## Purpose
Define bounded research roles that can work in parallel while preserving provenance, independent validation, project separation and human approval gates. Agent role descriptions do not mean autonomous workers, schedulers or live feeds are running.

## Agent roster
| Agent | Primary responsibility | Required output |
|---|---|---|
| Research Orchestrator | Prioritize, decompose, route, track dependencies and assemble reports | Research plan, assignments and status ledger |
| Knowledge Agent | Discover sources, capture metadata, extract permitted material, deduplicate and index | Source records, passage references, provenance and rights flags |
| Science Agent | Explain concepts and turn them into measurable mechanisms | Concept note, operational mechanism and falsifiable predictions |
| People & Thinkers Agent | Study researchers and practitioners using primary/contemporary evidence | Sourced timeline, methods, decisions, successes, failures and contested claims |
| Social Intelligence Agent | Study public attention, narratives, communities and collective behavior | Timestamped observations, aggregate measures and manipulation caveats |
| News & Event Agent | Track events, announcements and macro/geopolitical timelines | Event records with event/publication timestamps and source quality |
| Market Agent | Describe authorized market and macro datasets | Universe/venue/instrument-aware analysis and data-quality report |
| Validation Agent | Independently review data, methods, hypotheses and robustness | Reproduction, challenge log and accept/reject/inconclusive recommendation |
| Advisor Agent | Synthesize validated evidence into scenarios and decision support | Cited scenarios, uncertainty, invalidation conditions and limitations |

The Evidence & Knowledge Engine is a shared system capability, not an agent with authority to certify evidence. It stores source records, passage references, hypotheses, datasets, experiments and links.

## Standard task envelope
Every routed task should include: task ID and parent ID; project ID; agent role; requester; question and scope; expected artifact and acceptance criteria; allowed source classes and access constraints; required approval gates; as-of timestamp and date range in UTC; input record IDs and immutable source references; status; output artifact IDs; provenance; assumptions; limitations; unresolved questions.

Suggested statuses: queued, in_progress, blocked, review_required, completed, rejected.

## Handoff protocol
1. Orchestrator creates a scoped task and identifies dependencies.
2. Knowledge Agent establishes provenance and access/rights status before extraction.
3. Domain agents produce bounded notes or analyses and separate verified facts, hypotheses and unknowns.
4. Hypothesis author hands work to a different Validation Agent.
5. Validation Agent records independent checks and may reject or mark inconclusive.
6. Advisor uses reviewed outputs and labels unresolved hypotheses; it cannot upgrade evidence levels.
7. Orchestrator archives artifacts and records remaining blockers.

## Non-negotiable controls
- No agent fabricates sources, timestamps, measurements, rights or completed work.
- Assistant-generated transcript claims are not verified without evidence checks.
- Preserve source identity, retrieval time, version, hash and transformations.
- Do not silently merge contradictions or overwrite original source data.
- Prevent look-ahead in historical prediction tests.
- Disclose coverage, missingness, selection effects and null/failed results.
- Hypothesis author cannot be sole independent validator.
- No authority to trade, move funds, publish externally, incur paid access, change credentials or delete/overwrite source material.
- MSI must not modify Momentum Radar or OKX CryptoScalp Pro code, settings, logs or execution workflows.

## Deployment status
A production agent system still requires a deployed orchestrator, task queue, worker runtime, persistent state store, approved source connectors, observability, retry/dead-letter handling and a human approval interface. Until these exist and are tested, agents are designed roles, not running agents.
