# Momentum Radar / MSI — Session Checkpoint
**Date:** 2026-12-08  
**Purpose:** Durable handover of project status, owner requirements, decisions, and next actions.

## 1. User direction and standing requirements
The project owner explicitly requests that meaningful assistant work, project decisions, and concise summaries of user requirements be archived in this GitHub repository so both parties can resume from a durable source of truth.

Standing operating expectations:
- The assistant should manage research order and technical priorities proactively; do not make the user perform routine project tracking.
- Proceed decisively, but never call incomplete or untested work complete.
- Preserve research honesty: distinguish verified facts, hypotheses, and unknowns; do not invent data, permissions, CI results, agent capabilities, or operational status.
- Keep the Momentum Radar research project separate from OKX CryptoScalp Pro. Do not modify or integrate OKX code, parameters, logs, or runtime without a separate evidence-backed decision.
- Preserve the existing local Windows working copy and its uncommitted changes/backups. GitHub connector work does not imply access to the user's local PC.
- The permanent MSI target organization is **10 roles: one Research Orchestrator and nine specialist research agents**:
  1. Research Orchestrator
  2. Knowledge & Data Provenance
  3. Market Universe & OHLCV
  4. Technical & Lifecycle Science
  5. News & Catalyst Intelligence
  6. Social & Attention Intelligence
  7. Behavioral & Cross-Disciplinary Science
  8. Case Autopsy & Archive Curator
  9. Independent Validation
  10. Research Advisor

## 2. Research principles to preserve
- Historical daily-event definition: UTC daily close-to-close return >=20% for the historical event archive. Intraday events remain a separate class.
- Live/early movement research is not constrained to +20%; smaller movements can be monitored as candidates, with weakening/exit, pullback, and possible re-entry treated as lifecycle observations rather than hard-coded thresholds.
- Use raw OHLCV where possible; preserve exchange, market, quote currency, volume methodology, source, retrieval time, and UTC timestamps.
- Do not claim complete market coverage without evidence.
- Evaluate positive cases, failed candidates, false positives, and missed events.
- Do not claim news/social causality without evidence.
- Keep confirmed findings, hypotheses, and unverified/data-gap records separate.
- Use chronological replay and held-out/walk-forward validation; avoid evaluating on the same sample used to tune.
- The 10-role organization is the durable target. The earlier six-role implementation is a transitional prototype, not a competing final architecture.

## 3. GitHub repository and current PR state
Repository: https://github.com/sbsdesen-boop/market-science-intelligence

### PR #19 — R0 signed-review security gate
URL: https://github.com/sbsdesen-boop/market-science-intelligence/pull/19  
Branch: `runtime/worker-runtime-r0-fail-closed-2026-12-08`  
Observed head at checkpoint: `24a5e5996f560355f876709cd2cd6b2ed1099ff5`  
State: open, draft, not merged. No independent PR review was present at the time of inspection.

Recent work on this branch:
- Added/extended offline Ed25519 review-envelope signing and signed-review finalization tooling in the preceding work.
- Tightened `runtime/review_signatures.py` verification: required protocol fields, protocol version, decision allowlist (PASS/FAIL/NOT_TESTED), trusted registry structure and unique key ID, Ed25519 algorithm, active-key status, fingerprint matching, optional expected reviewer identity, reviewer-role check when present, self-review rejection when author identity is supplied, exactly two distinct artifact bindings, SHA-256 format and digest matching, and detached signature verification.
- Added regression tests for non-protocol decisions, incomplete artifact sets, malformed registry shape, and other signature/envelope failure cases in `tests/test_review_signatures.py`.

Validation status:
- The earlier head had successful runtime, contract, and Windows smoke checks.
- The latest commits triggered new CI runs. At the last query, checks for head `24a5e5996f560355f876709cd2cd6b2ed1099ff5` were queued/in progress; therefore the latest code is **not yet validated by completed CI**.
- The trusted reviewer-key registry remains intentionally unprovisioned/empty for real human review. Do not invent or install a real reviewer key. No production human-signing workflow is established until identity/key custody, trusted-key provisioning, and independent review are completed.
- Do not merge PR #19 until all latest checks pass and the required independent review is complete.

### PR #20 — transitional specialist evidence pipeline
URL: https://github.com/sbsdesen-boop/market-science-intelligence/pull/20  
Branch: `agents/six-role-evidence-pipeline-2026-12-08`  
Observed head: `9e10f227c33b0257f7545b49b7726144d34e0c91`  
State: open, draft, not merged. No independent PR review was present at the time of inspection.
- It adds six specialist evidence-only role contracts/handlers plus supporting role declarations.
- It is explicitly stacked on PR #19 and must not be merged before PR #19 is reviewed and merged.
- It is a deterministic task/handler prototype, not six live autonomous agents. No network calls, LLM execution, exchange downloads, scraping, or trading are provided by this PR.
- Convert the transitional six-role structure to the permanent ten-role model after the R0 security base is accepted. Add distinct executable responsibilities for Technical & Lifecycle Science, Behavioral & Cross-Disciplinary Science, and Case Autopsy & Archive Curator; standardize role IDs and handoffs without silently conflating data acquisition with technical interpretation.

## 4. Immediate execution queue
1. Re-query PR #19 head and all CI checks. Inspect any failures and fix only evidence-backed issues; rerun checks after each meaningful code change.
2. Complete adversarial tests around signed envelope parsing, identity binding, artifact ownership/hash binding, key status/rotation/revocation, replay prevention, transaction rollback, and fail-closed task transitions.
3. Exercise the operator flow end-to-end using ephemeral synthetic Ed25519 keys only. Keep private keys outside repository and task database. Do not treat synthetic tests as real human identity verification.
4. Keep PR #19 draft until CI and independent human review gates are satisfied. Never self-approve.
5. Update PR #20 to depend on the accepted security base and implement the permanent ten-role task contracts, permissions, output schemas, evidence references, UTC timestamps, status transitions, dependency/handoff rules, and independent-review boundaries.
6. Test each role with positive, negative, missing-data, malformed-input, unauthorized-source, and handoff cases. A role is not “operational” merely because its name or contract exists.
7. Only after the task/runtime gates are sound, proceed to a bounded Kraken raw OHLCV adapter pilot, using the previously documented permission evidence and recording exact scope/terms. Do not infer broader redistribution rights.
8. Preserve the research priority: provenance and raw market data first; then technical lifecycle; then event/social/behavioral evidence; then case autopsy; then independent validation; then advisor synthesis.

## 5. Operational truth at checkpoint
- Actual production status: the 10 agents are **not** deployed as ten independent live workers.
- Existing implementation includes runtime/task infrastructure and deterministic evidence handlers in draft PRs.
- No real reviewer key is provisioned.
- No PR in this checkpoint is merged.
- No live market/science/news/social ingestion should be claimed unless a later verified run demonstrates it.
- The user's local Windows repo/supervisor and OKX project were not accessed or changed in this GitHub-only session.

## 6. Archive maintenance rule
For future sessions, append or create a new dated checkpoint only when there is a meaningful change: verified milestone, material code/security decision, CI result, validated research finding, scope change, or important user instruction. Each checkpoint should record:
- user requirements/decisions,
- repository branch and commit SHA,
- PR state and review state,
- exact CI evidence and any pending checks,
- completed changes versus pending work,
- operational limitations and next actions.

This file is a dated checkpoint, not a claim that pending PR work is complete.


## 7. Post-checkpoint CI update
After the initial archive commit, the latest CI runs for PR #19 head `24a5e5996f560355f876709cd2cd6b2ed1099ff5` completed successfully:
- MSI Runtime Tests — SUCCESS (run 47928344667)
- MSI Runtime Contract Tests — SUCCESS (run 47928344655; duplicate contract run 47928360244 also SUCCESS)
- MSI Windows Runtime Smoke Test — SUCCESS (run 47928344656; duplicate smoke run 47928360190 also SUCCESS)

These results validate the tested code at that exact head for the configured CI suites. They do not replace independent human review, trusted human reviewer-key provisioning, key custody/identity verification, or broader production-readiness checks. PR #19 remains draft and unmerged; no independent review was present at last inspection.
