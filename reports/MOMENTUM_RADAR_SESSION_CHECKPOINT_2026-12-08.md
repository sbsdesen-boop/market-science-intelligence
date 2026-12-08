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


## 8. Continued work — ten-role prompt architecture and security re-audit

**Latest review timestamp:** 2026-12-08 (GitHub repository state).

### PR #19 re-audit
- Re-queried PR #19: still open, draft, unmerged; head remains `24a5e5996f560355f876709cd2cd6b2ed1099ff5`; no independent review submissions.
- Re-queried exact-head CI: Runtime Contract Tests run `47928360244` SUCCESS and Windows Runtime Smoke Test run `47928360190` SUCCESS. The previously recorded Runtime Tests run `47928344667` SUCCESS remains part of the exact-head evidence set from the prior check.
- Inspected `runtime/review_signatures.py`, `scripts/sign_review_envelope.py`, `scripts/finalize_signed_review.py`, `runtime/task_queue.py`, and `tests/test_task_queue.py`.
- The finalization path performs its state and ownership checks within `BEGIN IMMEDIATE`; binds the review task to the target task and target artifact; requires an assigned reviewer identity and a trusted key provisioned for that identity with `human_reviewer` role; verifies that target and review artifacts belong to their declared tasks; recomputes artifact hashes; checks the Validation report's target IDs/hash/decision; verifies the signed envelope against the two exact artifact hashes; and commits receipt plus task transitions atomically.
- The trusted reviewer registry remains intentionally unprovisioned for real human review. No independent review was found. PR #19 remains draft and must not be merged yet.
- Remaining adversarial-test opportunities include explicit tampering cases for artifact ownership/report binding, missing or malformed producer identity, key rotation/revocation lifecycle, and transaction rollback under injected database failures. Passing CI does not establish human identity or key custody.

### PR #20 ten-role prompt update
- Updated `agents/ROLE_PROMPTS.md` on branch `agents/six-role-evidence-pipeline-2026-12-08`.
- New commit: `4b1e015076a1ec8a3ca4f6eff055994e7a0938a2`.
- The prompt document now defines all ten permanent roles distinctly: Research Orchestrator; Knowledge & Data Provenance; Market Universe & OHLCV; Technical & Lifecycle Science; News & Catalyst Intelligence; Social & Attention Intelligence; Behavioral & Cross-Disciplinary Science; Case Autopsy & Archive Curator; Independent Validation; Research Advisor.
- Strengthened the Technical & Lifecycle Science prompt to distinguish the historical UTC daily >=20% event label from early movement monitoring and to preserve watch/candidate/weakening/exit/re-entry states without universal fixed thresholds.
- Added explicit Behavioral & Cross-Disciplinary Science falsifiability requirements and Case Autopsy archival requirements, including pre-event windows, post-event horizons, false positives, missed events and source lineage.
- Verified the committed file contains all ten numbered role headings.
- PR #20 remains open/draft/unmerged, now at the new commit above. No independent review is present. No workflow run was returned for the new head at the time of this checkpoint update; the prior successful contract run `47926159844` applies to the earlier head `9e10f227c33b0257f7545b49b7726144d34e0c91`, not this new prompt commit.
- Important distinction: this updates the durable role operating prompts only. The executable task contracts and handlers are still a transitional six-specialist prototype plus support contracts; the ten live agents are not deployed. Next implementation step is to align canonical role IDs, permissions, task schema, executable handlers and tests to the ten-role model.

### Next actions
1. Continue PR #19 adversarial tests for artifact/task/report tampering, reviewer/producer identity binding, revocation and transaction rollback; keep the real trusted-key registry empty until an authorized reviewer provisions it.
2. Align PR #20 executable role IDs and task schema to the ten-role architecture; add separate technical/lifecycle, behavioral, and case-autopsy handlers with strict evidence-only boundaries.
3. Add per-role positive, negative, missing-data, malformed-input, permission and handoff tests; rerun CI on the updated PR #20 head.
4. Do not merge either draft PR without current CI and independent review. Preserve the local Windows working copy and OKX project untouched.


## 9. PR #20 — first executable ten-role expansion

**Branch:** `agents/six-role-evidence-pipeline-2026-12-08`  
**Latest observed head:** `c5851c969c1649b8eb26eef385613ac07f15d9c7`  
**PR:** #20, open/draft/unmerged; no independent review submissions.

### Implemented in this increment
- Expanded `runtime/role_contracts.py` with the distinct `case_autopsy` role and its bounded `CASE_AUTOPSY_ARCHIVE` task permission. Existing `science` role now also permits `TECHNICAL_LIFECYCLE_ANALYSIS`; `people_thinkers` retains `BEHAVIORAL_HYPOTHESIS_REGISTER`. The ten registered role IDs are: market, science, news_event, social_intelligence, validation, advisor, case_autopsy, knowledge, research_orchestrator, people_thinkers.
- Added deterministic `TECHNICAL_LIFECYCLE_ANALYSIS` handler. It accepts supplied lifecycle observations and feature objects, validates allowed lifecycle states, UTC timestamps and source references, and explicitly does not calculate indicators, predict moves or set universal thresholds.
- Added deterministic `BEHAVIORAL_HYPOTHESIS_REGISTER` handler. Each hypothesis must state mechanism, measurable proxy, expected direction, boundary conditions, alternative explanations, disconfirmation test and source reference. Output remains NOT_TESTED and does not assert causality.
- Added deterministic `CASE_AUTOPSY_ARCHIVE` handler. It preserves supplied event class, UTC event time, pre-event windows, post-event outcomes, source-quality label and source-linked lifecycle transitions. It does not calculate missing values or retrieve price data.
- Extended `schemas/agent-task.schema.json` with the new task types, case-autopsy role ID and bounded payload shapes.
- Added positive/negative handler tests and role-permission tests.
- Updated `agents/ROLE_PROMPTS.md` earlier in this branch to define the permanent ten roles with distinct scopes.

### CI evidence
- Push workflow run `47930118479` — MSI Runtime Contract Tests — SUCCESS on exact head `c5851c969c1649b8eb26eef385613ac07f15d9c7`.
- Job `contract-tests` completed successfully, including `python -m unittest discover -s tests -v`, task-ledger validation and supervised pilot script.
- This is CI evidence for the configured contract-test workflow, not proof of production deployment or independent human review.

### Boundaries and remaining work
- This is now a ten-role contract/handler prototype, not ten independently deployed autonomous agents. No LLM runtime, scheduler expansion, live exchange ingestion, live news/social collection or trading authority was added.
- The existing role IDs `science` and `people_thinkers` are retained for compatibility; their canonical responsibilities are documented as Technical & Lifecycle Science and Behavioral & Cross-Disciplinary Science. A future schema migration may standardize identifiers, but should be versioned and backward-compatible.
- The handlers normalize supplied evidence only. Technical indicators still require a separately permissioned raw OHLCV adapter and reproducible calculation pipeline. Case outcome figures remain unverified until independently reproduced from raw data.
- PR #20 remains stacked on PR #19. Do not merge it before PR #19 has current checks and independent review. PR #20 itself still needs independent review and broader end-to-end tests.

### Next
1. Run Windows runtime smoke and any other required CI suites against this updated PR #20 head; current run above covered the contract workflow only.
2. Add schema-validation tests for all new task payloads and worker-dispatch tests proving each new handler is reachable only by its authorized role.
3. Add negative tests for case record event-class confusion, source-reference mismatch, malformed transitions, and incomplete pre/post windows; keep missing values explicit.
4. Continue signed-review adversarial tests in PR #19 and maintain the no-merge gate.
5. Only after the security/runtime base is independently accepted, begin the bounded Kraken raw OHLCV adapter pilot.


## 10. 2026-12-08 — supervised research run and bounded live market snapshot

### User decision reaffirmed
The project owner explicitly reaffirmed that **+20% is the historical large-move classification, not the minimum threshold for early movement detection**. Research must retain smaller movement observations and separately study weakening, hypothetical exit, continued observation after exit, pullbacks and fresh re-entry candidates. The illustrative +9.72% to +2.11% sequence remains an example, not a universal threshold or verified market case.

### Agent/automation execution
- Triggered the existing daily Momentum Radar research automation for an immediate run. The runner returned an inline execution prompt in this conversation; the work was carried out as a bounded read-only snapshot below.
- Triggered the existing Kraken BTC/USD verification automation. It returned its specialist research prompt for execution; no claim is made here that the full Kraken archive or local files were independently inspected.
- Reviewed the repository README, the Phase 0.3 continuation package, the Phase 0.3 closure/Phase 1 entry record and the continuous movement/lifecycle protocol before market work.
- The README continues to state that production multi-agent workers are not deployed. Existing MSI role contracts/handlers remain a supervised prototype; triggering a scheduled task does not turn them into ten autonomous production agents.

### Binance Spot bounded snapshot
Source: connected Binance Spot market-data actions; instruments are the ten-symbol initial candidate cohort already recorded in the Phase 1 entry document. Retrieval was performed during this 2026-12-08 session. Market-data response timestamps are Unix milliseconds; UTC normalization is used below.

- Retrieved individual rolling 24-hour ticker statistics and the latest three UTC 1d klines for each of BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT and PARTIUSDT.
- The 24h ticker is a rolling window, not a UTC daily close-to-close return. The last returned daily kline opens at 2026-12-07 00:00 UTC and was still forming at retrieval; it is not treated as a completed daily close.
- The latest completed daily candle in this small response window opens 2026-12-06 00:00 UTC and closes at 2026-12-06 23:59:59.999 UTC. Its close-to-close return is computed against the preceding completed candle close. These are one-day sample observations, not a historical event scan.

| Spot symbol | Rolling 24h change | Latest completed UTC daily close-to-close return |
|---|---:|---:|
| BTCUSDT | +3.264% | +7.77% |
| ETHUSDT | +1.261% | +7.68% |
| ADAUSDT | +1.793% | +5.65% |
| SOLUSDT | -3.258% | +8.07% |
| XRPUSDT | +2.583% | +4.31% |
| DOGEUSDT | +0.266% | +10.05% |
| SHIBUSDT | +3.416% | +7.67% |
| AAVEUSDT | -0.234% | +11.55% |
| PEPEUSDT | +4.558% | +16.56% |
| PARTIUSDT | -1.942% | +5.08% |

Interpretation and limitations:
- None of these ten latest completed UTC daily candles met the historical >=20% close-to-close label.
- The largest completed daily move in this snapshot was PEPEUSDT (+16.56%); this is below the historical event threshold and does not establish an early predictive signal.
- Rolling 24h leaders and completed UTC daily leaders differ; keep these classes separate.
- No full-market scan was run. This was a bounded ten-symbol Binance Spot snapshot only; no SWAP/FUTURES data were included.
- Three daily candles per symbol are insufficient to calculate reliable RVOL baselines, EMA/RSI/MACD regimes, volatility compression, lifecycle transitions, false-positive rates, or MFE/MAE. No pre-breakout candidate is claimed because no timestamped rule-trigger and subsequent outcome replay was established.
- Raw values were returned by the connected data tool; this checkpoint records the summary, not a complete raw response archive. Re-fetch raw OHLCV and preserve response hashes before promoting any row into the formal case database.

### Confirmed / hypothesis / unresolved
**Confirmed within this retrieval:** the individual Binance Spot ticker responses and short UTC 1d kline windows returned for the ten named symbols; the reported percentages above are calculated from those returned values.

**Hypothesis:** a continuous lifecycle detector may provide earlier and more useful observation than a single large-daily-candle label. It still requires chronological replay, negative examples and out-of-sample evaluation.

**Unresolved:** finer 4h/1h/15m/5m pre-event behavior, historical depth beyond the three-candle sample, market-wide coverage, derivative-market state, order book/order flow, news/social catalyst chronology, and net-of-cost hypothetical entry/exit performance.

### Immediate next work
1. Preserve raw OHLCV responses with endpoint, retrieval timestamp, instrument identity, UTC candle boundaries and response hash.
2. Extend the ten-symbol sample backward in bounded increments and calculate UTC close-to-close events separately from intraday/rolling-24h moves.
3. Implement/validate timestamp-safe lifecycle feature extraction (movement candidate, weakening/exit-risk, post-exit watch, fresh re-entry candidate) with no universal percentage threshold.
4. For Kraken, complete official documentation checks and the narrowly scoped BTC/USD daily endpoint comparison; keep the user's local archive/hash claims labeled as user-reported unless independently inspectable.
5. Keep PR #19 and #20 review/merge gates unchanged; do not touch the user's local Windows environment or OKX CryptoScalp Pro.


## 11. Scope correction — Kraken historical archive is the primary research universe

### Owner correction and binding decision
The owner explicitly corrected the narrow ten-symbol Binance snapshot: the research must not stop at 10–15 assets. The target is a broad historical Kraken OHLCVT archive and the complete eligible instrument/pair universe that can be established from that archive and Kraken's historical listing lifecycle. Binance's ten-symbol sample is only a bounded cross-check, never the primary universe or a cap on coverage.

### Source-document alignment
Re-opened the uploaded Master Research Roadmap v2.1, Knowledge Center v1.2, Phase 0.3 coverage matrix v0.3 CSV and MSI Operating Pack v0.2. They establish:
- Phase 0.3 remains OPEN; historical delist/alias coverage, complete OHLCV coverage, gap audit and access/terms record are not yet complete.
- The universe must be tracked by venue × market type × date range × symbol/instrument × granularity × missing period × access constraint.
- Spot, margin, swap and futures are separate; margin is a permission subset, not an extra asset universe. Contract identity and quote currency must be retained.
- Current listings alone do not reconstruct the historical universe; delisted symbols, aliases, migrations and instrument lifecycle must be audited.
- No bulk acquisition beyond the approved source scope; retain exact permission/terms evidence, provenance, retrieval timestamps, checksums and raw artifacts unchanged.
- The ten-symbol Binance snapshot from this session is not suitable as a universe definition and must not drive sampling or claims of coverage.

### Kraken archive handling status
Prior project conversation records that the user assembled five archive parts and verified them against the manifest. That is user-reported local-environment evidence in this checkpoint; this assistant session did not access the user's Windows filesystem or independently inspect the archive bytes. The user's local archive must remain untouched until its exact manifest, extracted file inventory and hashes are captured in the user's controlled environment.
The project must treat the Kraken archive as the primary historical OHLCVT candidate source, subject to its exact market/pair coverage and permission scope. Do not assume every Kraken instrument, every year, every interval or every delisted pair is present merely because the archive download/manifest completed.

### Revised execution sequence
1. **Archive inventory first:** in the user's controlled local workspace, list all archive members without altering originals; record file count, names, sizes, archive/member checksums, date ranges, intervals, pair identifiers and any duplicate/part anomalies. Preserve the original five parts and verified manifest.
2. **Instrument universe reconstruction:** parse all pair/instrument identifiers from archive members; resolve Kraken pair aliases and historical symbol changes using official metadata/history where available. Build a dated instrument lifecycle table; separate spot pairs from derivatives and distinguish base asset from quote currency.
3. **Coverage matrix:** for every pair × interval, record first/last UTC timestamp, row count, missing intervals, duplicates, malformed OHLC, zero/empty volume, timestamp units and volume semantics. Keep incomplete coverage explicit.
4. **Daily event census:** from raw Kraken OHLCV, compute UTC close-to-close returns across the entire eligible pair archive, with the >=20% historical daily event label. Separately retain smaller movement/lifecycle observations and intraday-only events.
5. **Broad candidate discovery:** generate a complete candidate index across the available archive, not a hand-picked 10–15 coin list. Keep liquidity/quote/market-type strata and delisted instruments visible; do not silently apply survivorship filters.
6. **Cross-source validation:** compare only like-for-like instrument, quote currency, UTC boundaries and interval against Binance/other sources. Record basis differences and do not merge venue volume.
7. **Lifecycle science:** calculate versioned features at 24h/6h/1h/15m/5m horizons where archive granularity permits; label UP_EARLY, UP_CONTINUATION, UP_DECAY, PROFIT_PROTECTION_RISK, DOWN_BREAKDOWN, PULLBACK, RE-ACCUMULATION_CANDIDATE, RE-ENTRY_CANDIDATE, FAILED_MOVE and INTRADAY_ONLY. No universal threshold or trade instruction.
8. **Validation and archive:** run chronological replay, negative/false-positive and missed-event checks, walk-forward/held-out validation, then prepare the meaningful Phase 0.3/Phase 2A milestone outputs.

### Immediate implementation priority
Build a read-only Kraken archive inventory/coverage audit script and a stable CSV schema before any broad feature analysis. The script must never overwrite or delete the original archive, must emit deterministic inventories/checksums, and must be restartable. First inspect the existing repository for a compatible tool/schema before adding code. Keep the local Windows changes and OKX project untouched.

### Evidence classification
- **Confirmed from project documents:** broad historical universe, historical delist/alias reconstruction, coverage matrix and raw OHLCV quality audit are required; Phase 0.3 is not complete.
- **Recorded from prior user-provided progress:** five archive parts were assembled and matched to the manifest; this is not independently re-verified in this session.
- **Not yet verified here:** archive member inventory, all pair coverage, all interval/date coverage, historical Kraken delist universe, per-pair gaps, and complete daily event census.


### Kraken archive inventory implementation started
- Inspected repository root and scripts/; no existing Kraken archive inventory utility was present on the default branch.
- Created draft PR #21: https://github.com/sbsdesen-boop/market-science-intelligence/pull/21
- Branch: research/kraken-archive-inventory-r0-2026-12-08
- Head: b80d70616cf0c803cbd65ace1956dd3a2fd60f0d
- Added scripts/kraken_archive_inventory.py (R0): read-only inventory of a ZIP archive or extracted directory; hashes source archive and individual members/files; ZIP CRC test; records member names/sizes and small CSV structure samples; writes JSON/CSV only to a separate output directory; refuses non-empty output directories and output paths inside the source.
- The script intentionally does not extract or modify source files, infer missing candles, reconstruct delisted universe, or normalize OHLCV. Those steps require inspection of the real archive schema first.
- PR #21 is open/draft/unmerged. No workflow runs were returned for this PR head at the time of checkpointing; therefore syntax/integration tests and CI are still pending. Independent review is also pending.
- No access to the user's local Windows archive occurred; the inventory script has not yet been run against the user's real archive. Do not mark Kraken archive coverage as audited.


## 12. Owner instruction — three independent Kraken archive proofs and local execution handoff

The owner reaffirmed that the research objective is broad historical discovery across the actual Kraken archive universe, not a hand-picked list of coins. The scientific target includes when movement begins, weakens, pulls back and regains strength. The historical UTC daily close-to-close >=20% label remains a separate event class; it is not a minimum threshold for early movement monitoring.

The next local handoff is explicitly gated on PR #21 validation:
1. Finish PR #21's source review, syntax checks and synthetic tests before asking the owner to run it on the real archive.
2. In the owner's Windows environment, run the validated inventory tool against the already assembled Kraken archive. The original archive and five original parts must remain unchanged.
3. Preserve three separate evidence packages:
   - **Manifest match:** existing five-part assembly/manifest verification evidence. Prior verification is recorded as user-reported until the actual manifest and command output are reviewed in this session.
   - **File inventory:** deterministic archive/member list, sizes and SHA-256 hashes.
   - **OHLCVT coverage:** actual parsed candle coverage by pair/instrument and interval, including row counts, UTC first/last timestamps, gaps, duplicates and malformed records. An archive member listing alone is not OHLCVT coverage proof.
4. Only after schema inspection and inventory review should the next parser/coverage audit be designed. Do not assume the R0 inventory script already proves candle completeness.

The assistant cannot access the owner's Windows filesystem. The owner will run the approved command locally and share the resulting report files or console output. Do not request the entire large archive if the inventory/coverage reports are sufficient.

PR #21 status at this checkpoint:
- URL: https://github.com/sbsdesen-boop/market-science-intelligence/pull/21
- Branch: `research/kraken-archive-inventory-r0-2026-12-08`
- Head: `b80d70616cf0c803cbd65ace1956dd3a2fd60f0d`
- Open, draft, unmerged; 1 changed file, 189 additions; mergeability reported false at inspection. No completed test evidence is asserted here. The code must be reviewed and tested before real-archive execution.

Owner handoff instructions to provide in chat:
- Wait for an explicit “PR #21 testleri geçti, çalıştırmaya hazır” confirmation from the assistant before running against the real archive.
- Keep the original ZIP and all five parts in place; do not extract over, rename, delete, or rewrite them.
- Use a new, empty output folder outside the source archive/folder.
- Run the exact command supplied by the assistant after PR validation, from the user's Windows PowerShell session.
- Return the full console output plus the generated JSON/CSV inventory reports. Redact nothing from technical diagnostics except private credentials (which must never be included).
- The assistant will inspect those outputs, then issue a separate, schema-specific OHLCVT coverage-audit command. Do not conflate the inventory run with the later candle audit.

No claim is made that the manifest, file inventory or OHLCVT coverage has been newly re-verified by the assistant in this session. The local run is pending PR #21 validation.


## 13. Six scientific research layers — owner reminder and agent curriculum

The owner supplied the “Momentum Radar – 6 Scientific Research Katmanı” methodology extension (dated 2026-11-20) and explicitly requested that the MSI research roles be taught to apply these layers. This is a methodology extension only, not a bot/strategy change.

A durable methodology document was added:
- `research/SIX_SCIENTIFIC_RESEARCH_LAYERS_METHODOLOGY_v1.0.md`
- Commit: `5dbd5165a9abf8ce87862b0e1d656c8f3be239c8`
- It preserves the six owner-specified layers: probability theory; statistics; combinatorics; financial/risk mathematics; game theory/participant behavior; data science/AI with news and social intelligence.
- It records the integrated research flow, UTC news/social event schema, implementation sequence, acceptance checklist, limitations and role ownership.
- It explicitly retains the >=20% historical UTC daily close-to-close event label as separate from smaller early-movement/lifecycle observations; prohibits causal claims from timing alone, unsupported universal thresholds, automatic strategy creation and OKX integration.

The shared agent instructions were updated:
- `agents/ROLE_PROMPTS.md`
- Commit: `9a71c47a07b4f16dcc22082affa93583e3450370`
- Every role is directed to apply the six-layer methodology only within its authorized scope, preserve the dependency order (data/provenance first; baselines; controlled combinations; risk/cost simulation; behavior/news/social according to coverage; AI only after clean labels and leakage-safe evaluation), and avoid opaque composite scores.
- This updates the written role curriculum/prompts; it does not mean ten autonomous agents are deployed or have completed training/execution.

## 14. PR #21 — initial code-review corrections; tests and independent approval still pending

A fresh read of `scripts/kraken_archive_inventory.py` on PR #21 identified two issues before real-archive use:
- CSV delimiter sniffing passed the literal backslash-plus-t sequence instead of a tab character.
- An existing output path that was a regular file could reach `iterdir()` and raise an unhandled `NotADirectoryError`.

Both were corrected on the PR branch:
- New head: `b85ccc1888f934f2c4b74459a2019289be861907`
- CSV sniffing now explicitly includes the tab character.
- The output path is now rejected with a clear parser error if it exists but is not a directory; non-empty output directories remain refused.

Validation truth at checkpoint:
- PR #21 remains open/draft/unmerged.
- Latest head is `b85ccc1888f934f2c4b74459a2019289be861907`.
- No workflow runs were returned for this exact head at the time of inspection.
- No PR review submissions were present.
- Synthetic ZIP/directory, CRC failure, source/output path safety, non-empty output, hashing and CSV parsing tests have not yet been completed. Do not describe the tool as tested or ready for the real archive.
- Recommended independent approval sequence: finish automated/synthetic tests first; then the owner uses the separate GitHub account for an independent review/approval; only after review and required checks pass should the tool be run against the real Kraken archive. A preliminary read-only review may happen earlier, but final approval should be based on the tested head.


## 15. 2026-12-08 — PR #21 independently approved, CI-passed and merged

- PR #21: https://github.com/sbsdesen-boop/market-science-intelligence/pull/21
- Independent GitHub review: APPROVED by `oyunvsserkan-png` at 2026-12-07T22:32:13Z (review body: “kullanılabilir ok”).
- PR was marked ready for review and merged with squash.
- Final PR head: `3a3599e607d3ea43aedf2b5b600a241047f2a9b3`
- Merge commit on main: `cdcdd206d29e783471d9a5825dc35875e3a98ac7`
- GitHub Actions run `47934707452`: MSI Runtime Contract Tests — SUCCESS. The job completed unittest discovery, task-ledger validation and supervised pilot steps successfully.
- Nine synthetic tests were added in `tests/test_kraken_archive_inventory.py`, covering ZIP and extracted-directory inventories, archive/member hashes, comma/semicolon/tab delimiter detection, corrupt ZIP CRC, invalid source, output path inside/equal to source, non-empty output and output path that is a file.
- Script improvement: output directory is created only after source inspection and CRC validation succeeds, so invalid/CRC-failing inputs do not leave an empty report directory.
- Main-branch script verified at `scripts/kraken_archive_inventory.py`, blob SHA `ed943445d8fbfbbcea5debf7f36b304a51a89b9d`.
- The tool is approved and CI-tested for synthetic inputs. It has NOT been run against the owner's actual Kraken archive. No local Windows files were accessed.

### Next local execution handoff
The previously reported archive location is `E:\Kripto_Projeleri\Momentum_Radar\KrakenPilot\Kraken_OHLCVT_Full.zip`; confirm existence before execution. The existing MSI local working copy may contain uncommitted changes, so do not switch branches, reset, stash, clean, overwrite or delete anything there. Obtain the merged script in a separate clean working directory or otherwise preserve the current local worktree unchanged. Run the inventory with a new empty output directory outside the archive source, for example:
`E:\Kripto_Projeleri\Momentum_Radar\KrakenPilot\Inventory_R0_2026-12-08`.
Expected outputs:
- `kraken_archive_inventory.json`
- `kraken_archive_members.csv`

After the run, inspect the console result and both reports. The R0 inventory is not the OHLCVT candle coverage audit. Design that second-stage parser only after the CSV schema samples and actual member layout have been reviewed. Preserve three separate proofs: five-part manifest match, file/member inventory, and parsed OHLCVT pair × interval coverage. Do not rerun archive inventory unless the source archive changes or a concrete anomaly requires it.


## 16. 2026-12-08 — Kraken inventory single-pass refinement (PR #22)

- Reconfirmed PR #21 is closed/merged. Independent review by `oyunvsserkan-png` is APPROVED; merge commit `cdcdd206d29e783471d9a5825dc35875e3a98ac7`.
- Confirmed PR #21 head `3a3599e607d3ea43aedf2b5b600a241047f2a9b3` has GitHub Actions run `47934707452` SUCCESS; nine synthetic tests are included.
- Code review of the merged inventory found that ZIP members were fully decompressed once by `ZipFile.testzip()` and then fully streamed again for SHA-256. This is unnecessary for the owner's large archive and conflicts with the intended single-pass inventory.
- Opened draft PR #22: https://github.com/sbsdesen-boop/market-science-intelligence/pull/22
- Branch: `research/kraken-inventory-single-pass-r01-2026-12-08`; head: `54a82ad64c80bbafdf202237c0beda3528e4b585`.
- PR #22 removes the separate `testzip()` pass and relies on `ZipExtFile` CRC verification while each member is streamed to EOF for SHA-256; CRC errors are wrapped with the member name. Added a regression test that fails if a separate `testzip()` pass is invoked.
- At checkpoint update time, no workflow run was yet returned for PR #22 head. Therefore PR #22 is NOT yet CI-validated, independently reviewed, or merged. Do not run the real archive with PR #22 until those gates pass.
- The actual Kraken ZIP and the user's local Windows machine remain inaccessible to the assistant and have not been modified. Once PR #22 passes CI and independent review, provide a single local execution command; preserve the archive and five source parts unchanged. The R0 report still does not replace the subsequent OHLCVT candle coverage audit.


### PR #22 validation update
- PR #22 head `54a82ad64c80bbafdf202237c0beda3528e4b585` completed GitHub Actions run `47935892238` — MSI Runtime Contract Tests: SUCCESS.
- Job steps completed successfully: dependency installation, `python -m unittest discover -s tests -v`, task-ledger validation, and supervised pilot.
- PR #22 remains open/draft and has no independent review submission yet. Mergeability is currently reported false by GitHub; do not infer a merge or approval from the successful CI run.
- The next gate is independent human review of the exact PR #22 head. After approval and required checks are stable, merge and then provide the single-pass local command.


### PR #22 merged and merge-commit CI verified
- Independent approval received from `oyunvsserkan-png` (APPROVED; comment: "güzel devam et ok").
- PR #22 merged: https://github.com/sbsdesen-boop/market-science-intelligence/pull/22
- Merge commit: `99a88c102b4577049cae27de1456cd6bd5e1bf6c`.
- PR head workflow `47935892238` SUCCESS; merge-commit workflow `47936370010` SUCCESS. All job steps completed, including unit tests, task-ledger validation, and supervised pilot.
- The merged R0 now validates each ZIP member's CRC during the same decompression stream used to calculate that member's SHA-256; separate `ZipFile.testzip()` pass removed. Regression test confirms no separate pass.
- Ready to run the approved tool once against the user's local ZIP, subject to local path checks. Assistant has not accessed or modified the local archive.
- Expected outputs remain `kraken_archive_inventory.json` and `kraken_archive_members.csv`. R0 still inventories structure/checksums only; it does not establish candle completeness, timestamp gaps, or delisted-market universe completeness. A separate schema-aware OHLCVT coverage audit follows from these reports.


## 17. 2026-12-08 — reminder archive reviewed; Kraken BTC/USD evidence gate recorded

### Uploaded reminder package review
- Inspected the uploaded `hatırlatma.rar` contents: MSI Agent System v0.2 role contracts/workflow/schemas/governance, the 2026-12-06 core-agent pilot report and continuation files, and Kraken Source Assessment v0.1.
- Retained the durable ten-role architecture, evidence-only handoffs, UTC/source lineage, independent-validation boundary, raw OHLCV-first sequence, and no-OKX-change boundary.
- The reminder package's `WF-MR-001` is a Binance Vision file-level audit and is historical context, not the current primary Kraken archive workflow.
- The package's Kraken source assessment still marks rights pending. The newer owner-supplied Kraken Support response updates permission status only for private personal research/collection/storage/analysis; it does not establish redistribution or commercial rights.
- The 2026-12-06 Binance symbol snapshot and BTC probes remain bounded historical pilot evidence, not a full historical universe or current Kraken archive proof.
- The agent package describes supervised role specifications/prototypes, not ten deployed autonomous workers; that limitation remains unchanged.

### New durable source/integrity record
- Added `reports/KRAKEN_BTCUSD_SOURCE_AND_INTEGRITY_GATE_2026-12-08.md`.
- It records the five-part archive structure/order and supplied official assembled-ZIP SHA-256:
  `bc273e9027470b07d790a7fa4df9bb43f0dfc527c20c6ecae48402e123e7b1c7`.
- It preserves the reported part00–part02 manifest matches, while explicitly leaving local existence and actual hashes for all five parts unverified by the assistant; part03/part04 remain open in the supplied report.
- It records the documented headerless seven-field OHLCVT schema, base/quote volume semantics, no-trade interval omission in archive files, and BTC/USD-only 1440-minute UTC alignment as SUPPORTED by owner-provided Kraken Support ticket #23755644. Sender identity was not independently authenticated.
- It records REST's distinct no-trade representation and 720 completed-candle limit as documentation claims from the supplied report; no live REST BTC/USD sample was saved or tested here.
- It defines five separate comparison series: Kraken BTC/USD Spot, Binance BTCUSDT Spot, Binance USDⓈ-M BTCUSDT perpetual, Binance COIN-M BTCUSD_PERP perpetual, and Massive X:BTCUSD. No aligned sample or comparison statistic currently exists.
- It explicitly prevents broadening personal research permission into redistribution/commercial rights and preserves all OKX separation rules.

### Current gate and next action
- Do not concatenate or extract until the owner confirms all five local parts exist and each actual local SHA-256 matches Kraken's official manifest.
- After all five part hashes pass, concatenate in official order and verify the assembled ZIP hash. Then run the already merged PR #22 inventory tool once; review its reports before designing the separate OHLCVT candle-coverage pass.
- The assistant has not accessed the owner's Windows filesystem, computed local hashes, or inspected actual archive members. The archive inventory and candle coverage remain NOT TESTED.
