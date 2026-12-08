# Context Keeper Agent — Implementation Blueprint v0.1

**Status:** design specification; not deployed.  
**Operating principle:** preserve context without inventing state, spending money, or claiming background execution without evidence.

## 1. Purpose

Maintain a durable, auditable continuation record for Momentum Radar across conversations and local research sessions. The Context Keeper is a project memory and workflow-coordination utility, not a market-signal generator and not a trading agent.

## 2. Sources of truth (priority order)

1. Git-tracked doctrine, roadmap, methodology, and decision records.
2. GitHub Issues/PRs and their timestamps/status.
3. Verified run manifests, raw-data audit outputs, hashes, and test results.
4. Session continuation records.
5. Free-form notes, explicitly marked as unverified when not supported elsewhere.

Conflicts must be surfaced, not silently reconciled. Newer does not automatically mean more authoritative; explicit decision records govern until superseded.

## 3. Required record schema

Every session record must contain:
- session timestamp in UTC, title, and source conversation reference if available;
- completed work, each linked to a commit, issue, run, or artifact;
- decisions with scope, rationale, and superseded decision if applicable;
- evidence with source, hash/identifier, method, result, and quality label;
- ideas and hypotheses, kept separate from confirmed findings;
- rejected hypotheses and counterevidence;
- data gaps, risks, and unresolved conflicts;
- open tasks with priority, dependency, acceptance test, and owner;
- one next recommended action.

Allowed epistemic states: IDEA, HYPOTHESIS, TESTED, CONFIRMED, REJECTED, BLOCKED, DATA_GAP. A hypothesis cannot become CONFIRMED without a recorded test and independent or otherwise specified validation.

## 4. Session close procedure

1. Read the latest continuation record and relevant open workflow issue.
2. Compare the current session's claims with repository evidence.
3. Extract only durable changes; do not save conversational filler.
4. Classify every new statement by epistemic state.
5. Link every claimed completed action to verifiable evidence.
6. Update one continuation record and the owning issue.
7. Verify the committed file and report the commit SHA.
8. If a source is inaccessible, mark the corresponding item BLOCKED; never fabricate a summary.

## 5. Local runtime design

Phase A — deterministic local utility:
- Python standard library only;
- read-only repository inspection by default;
- generate JSON + Markdown continuation records;
- SHA-256 for record integrity;
- no network calls, no API key, no automatic Git push.

Phase B — controlled GitHub bridge:
- use a narrowly scoped token stored outside the repository;
- explicit allowlist of writable paths;
- preview diff before writes;
- append-only audit log;
- idempotency key to prevent duplicate session records;
- no secrets in logs.

Phase C — scheduler and heartbeat:
- Windows Task Scheduler trigger configured by the operator;
- heartbeat file containing UTC timestamp, run ID, status, and last processed commit;
- stale-heartbeat detection;
- visible failure log;
- do not describe the agent as active until scheduled execution and heartbeat are demonstrated.

## 6. Safety, cost, and project boundaries

- No paid API, cloud execution, GitHub Actions run, or recurring paid service without explicit authorization.
- No automated trading, order placement, BUY/SELL recommendations, or exchange credentials.
- Do not modify OKX CryptoScalp Pro.
- Do not alter source archives.
- Do not claim that the utility can read ChatGPT conversations automatically; it can only process supplied/exported session content and accessible project records.
- Local machine access and PowerShell execution remain operator-side unless a supported remote execution channel is explicitly established.

## 7. Acceptance tests

- [ ] A continuation record is generated with valid UTC timestamp and required fields.
- [ ] Re-running with the same idempotency key does not create a duplicate.
- [ ] Missing source file is reported as BLOCKED, not silently skipped.
- [ ] Hash verification detects a modified record.
- [ ] No network or paid service is invoked in Phase A.
- [ ] GitHub writes are disabled by default and require an explicit preview/approval in Phase B.
- [ ] Scheduler heartbeat is observed across at least two scheduled runs before declaring Phase C operational.
- [ ] A human can reconstruct next actions from the latest continuation record without relying on chat history.

## 8. Immediate project priority

Before spending effort on a more elaborate agent, finish the current WF-MR-002 evidence review:
1. inspect `worker_manifest.json` and explain the high candidate-day share by individual nonexclusive flags;
2. independently reimplement feature calculations on a stratified sample;
3. audit raw OHLCV rows and UTC calendar returns;
4. measure episode sensitivity across bridge_0d/1d/2d;
5. record limitations and only then decide whether to proceed to the next research phase.

**Current truth:** GitHub Issue #34 tracks this work. This blueprint is a specification, not proof that a local worker, scheduler, or persistent agent is running.
