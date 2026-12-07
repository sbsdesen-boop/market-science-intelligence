# Momentum Radar / MSI — Durable Project Continuity Record

**Updated:** 2026-12-07 UTC  
**Purpose:** Persistent handoff for future ChatGPT sessions and MSI agents. Treat this file as a project memory index, not as evidence that agents are deployed or that market claims have been independently validated.

## 1. Owner intent and working relationship

- The project owner sets the research architecture and strategic direction; the assistant is expected to manage sequencing, implementation, auditability, and continuity without routine task-tracking questions.
- Keep all work moving in parallel where safe. A blocked GitHub check must not stop independent research, source-library curation, or data-quality work.
- Be direct, candid, evidence-first, and transparent. Never fabricate data, CI results, source permissions, or operational capabilities.
- Do not repeatedly reopen settled Kraken/archive permission discussions. Do not repeat the same context unless a new decision depends on it.
- The owner is not building for social-media attention and is not asking to abandon the assistant after agents are operational; agents scale execution under the owner's architecture.
- Do not call the user by name unless asked. Turkish conversational tone is welcome.
- Do not claim persistent autonomous agents are running until a deployed, supervised service actually exists and has passed operational tests.

## 2. Research purpose and scientific rules

Momentum Radar studies crypto-market movement, historical cases, early detection, weakening, exit-risk and re-entry behavior across 2016–2026.

- All timestamps are UTC.
- Historical large-move label: daily UTC close-to-close return >=20%. Keep intraday-only moves in a separate class.
- The >=20% label is NOT a movement-detection floor. A +1% move may be informative or noise depending on asset, timeframe, volatility, liquidity and volume context. Do not create a universal fixed entry threshold.
- Model a continuous lifecycle: WATCH -> MOVEMENT_CANDIDATE -> HYPOTHETICAL_IN_POSITION -> WEAKENING_OR_EXIT_RISK -> WATCH_AFTER_EXIT -> REENTRY_CANDIDATE.
- Entry and exit hypotheses are separate. A pullback is not automatic re-entry. Re-entry needs fresh evidence.
- Analyze 1d, 4h, 1h, 15m and 5m where data permits. Retain raw percentage returns and volatility-normalized measures; evaluate relative volume, range expansion, EMA/momentum structure, BTC/broad-market context, and liquidity/spread where available.
- Use chronological replay, held-out/walk-forward tests, negative/ordinary controls and false-positive analysis. Do not tune and score on the same dates.
- Measure false alarms, missed moves, detection delay, premature/late exits, post-exit continuation, re-entry churn, and fees/spread/slippage/latency where evidence supports them.
- Keep confirmed observations, hypotheses, inferences and unknowns separate. News timing does not prove causality.
- Do not claim full-market coverage without a full scan. Preserve provider, venue, instrument, quote asset, interval and volume semantics.
- No live trading, investment instructions or automated orders in Momentum Radar.
- OKX CryptoScalp Pro is a separate project: never modify its code, parameters, thresholds, logs, tests or integrate Momentum Radar findings automatically.

## 3. Owner's illustrative lifecycle example (not a verified market event)

- Detect an early movement, potentially around +1%.
- If weakening/exit-risk appears around an illustrative +9.72% move, close the hypothetical position and return to WATCH.
- If price retreats to an illustrative +2.11% and a fresh movement candidate appears, evaluate a new entry independently.
- Exit again when fresh weakening evidence appears; continue observing.
- +9.72% and +2.11% are illustrative only; no asset, venue, timestamp or OHLCV evidence was supplied.

## 4. Research phase and current empirical footing

- Phase 0.3 was closed with bounded limitations; Phase 1 began. Do not reopen Phase 0.3 or demand full-market coverage as a precondition.
- Existing bounded Binance Spot cohort: 10 symbols, 9,613 completed daily observations in rolling windows, 38 symbol-days meeting the historical >=20% daily label. Not a full-market scan; no predictive edge established.
- Phase 1 exploratory work includes 2025-03-02 ADA/SOL/XRP/BTC and 2024-11-10 DOGE/SHIB/BTC intraday observations. Findings support researching early movement and post-peak weakening, not fixed signal thresholds.
- Current evidence gaps: systematic multi-timeframe candidate-vs-control replay, time-of-day-adjusted RVOL, independent cross-venue reproduction for intraday samples, spread/order-book and cost-aware replay, held-out testing, broader negative controls.
- Historical archive local check reported 4,731 daily rows from 2013-10-06 through 2026-09-30, zero duplicate timestamps and 11 non-24h interval anomalies. These anomalies must remain visible; do not imply every interval is clean.
- Kraken/Binance comparable-day sample reported 30 days; examples included BTC daily return differences of only a few hundredths of a percentage point. Do not generalize this small comparison to all assets or dates.
- 28 Nov 2026 prior research note reported PORTAL and ACE >20% daily close-to-close candidates from Binance daily candles; PORTAL then gave back materially. Treat the note as previously reported evidence, not newly revalidated in this handoff.
- The 2025-03-02 ADA/SOL/XRP comparison utility PR #3 exists as a local-input-only utility; no actual Kraken rows for those pairs were supplied in that task, so do not claim cross-venue result.

## 5. Runtime architecture and enabled roles

Only three executable roles are enabled:
- Knowledge: source registry, source metadata and provenance, bounded source retrieval.
- Market: market-data contract and bounded market data tasks.
- Validation: independent artifact integrity/evidence-linkage review.

Do not add more role names or agents before the three-role runtime is reliable. Research Orchestrator / Science / Case work can be assigned within existing role architecture until evidence justifies a change.

Current supervised SQLite runtime includes:
- Role-filtered task claiming, operator-configured local worker identity, one task per worker invocation.
- Task envelope validation, UTC task timestamp, idempotency key, lease expiry/recovery, append-only event log.
- Artifact content + SHA-256 + provenance persisted before review.
- Direct transition to completed is blocked.
- Validation decisions PASS / FAIL / NOT_TESTED; producer cannot review own artifact; PASS is limited to the declared review scope.
- parent_task_id is lineage; depends_on_task_ids is execution dependency. Legacy depends_on remains read alias.
- enqueue_handoff only creates a child after parent task has artifact and latest independent PASS review.
- Knowledge source registry retrieval is metadata-only and preserves source IDs, URLs, rights/terms and review state. Candidate sources are never silently promoted.
- No arbitrary web fetch, full-text book ingestion, unrestricted data downloads, model adapter, scheduler/daemon, kill switch, secrets manager, production isolation, or trading.

Important limitation: worker role is sourced from an operator-controlled local config, but there is not yet cryptographic worker authentication or OS/container isolation. Structural Validation does not independently authenticate external evidence or establish semantic truth.

## 6. GitHub repository and active work

Private repo: https://github.com/sbsdesen-boop/market-science-intelligence

Relevant issues:
- #4 archive inventory
- #5 broad multi-regime discovery
- #6 matched positive/negative/ordinary controls
- #7 durable memory and handoff enforcement
- #8 supervised worker runtime
- #9 knowledge library

Important PRs:
- PR #3: Kraken/Binance local cross-check utility; no actual data comparison claimed.
- PR #10: supervised role-scoped worker runtime and Wikimedia source policy.
- PR #11: allowlisted deterministic research handlers.
- PR #12: independent Validation agent.
- PR #13: Knowledge Library connection.
- PR #14: reviewed role-to-role task handoffs, branch runtime/controlled-handoffs-v0.1.

### PR #14 current status at 2026-12-07

- URL: https://github.com/sbsdesen-boop/market-science-intelligence/pull/14
- Head branch: runtime/controlled-handoffs-v0.1
- Head commit: 18d9677b6fda9036a47e4411399a06350863461c
- Open, draft, not merged.
- Latest commit CI confirmed successful:
  - Push run 47840133850 — MSI Runtime Tests — success.
  - Push run 47840133944 — MSI Runtime Contract Tests — success.
  - Pull-request run 47840147240 — MSI Runtime Contract Tests — success.
- The combined commit status endpoint returned no status records; rely on the explicit workflow-run conclusions above.
- PR #14 adds reviewed handoffs, separate parent/dependency fields, role restrictions, tests, Windows bootstrap and one-task local runner scripts.
- Do not equate green CI with full operational readiness or independent semantic validation.

## 7. Immediate engineering sequence

1. Add and run a single end-to-end integration test for Knowledge -> Market -> Validation using the real queue, handlers, artifacts, evidence checks and handoff. Ensure both Knowledge and Market artifacts reach review_required, Validation produces review artifacts, and parent tasks only complete after PASS.
2. Fix defects found by that test and re-run full CI on PR #14.
3. Verify evidence chain and role identity assumptions; distinguish structural evidence-linkage review from semantic/source authenticity review.
4. Verify PR #13 and stacked PR dependencies; avoid merging a stack out of order.
5. After the role chain is stable, move to Windows local supervised runtime and runbook execution.
6. In parallel, continue source library expansion (Jim Simons primary interviews/testimony, academic work on backtest overfitting, market microstructure, time series, volatility/momentum, event studies and causal inference) and existing-data research.
7. Only after supervised local execution and acceptance tests are stable consider scheduler/daemon, model adapters, kill switch, secrets manager and isolation.
8. Archive meaningful milestones only; update this file and CHANGELOG when substantive decisions or verified state changes occur.

## 8. Source-library policy

- Practitioner interviews and stories are context, not proof of proprietary methodology.
- Seed records for AIP Jim Simons oral history and Journal of Investment Consulting / SSRN interview remain metadata_checked_content_unreviewed; legacy Simons sources remain candidate_unreviewed.
- Rights/access and content review are distinct. All rights reserved records must not be redistributed or quoted extensively.
- Every literature-derived claim needs source ID and page/timecode/section locator. Separate source statement, assistant inference, project hypothesis and empirical evidence.
- Keep raw restricted exchange archives outside GitHub; repository should contain schemas, methodology and permitted aggregate outputs.

## 9. Open security item — Telegram token alert

- GitHub secret-scanning alert was found in separate repository sbsdesen-boop/borsa-bot, file bot.py line 9, commit d89c5b6d.
- Alert identified a Telegram Bot Token. Treat as potentially compromised; do not copy or store the token in this repository or project memory.
- Owner action: revoke/rotate through Telegram BotFather if still valid; place replacement only in environment variables or a secrets manager, never source code.
- Alert URL: https://github.com/sbsdesen-boop/borsa-bot/security/secret-scanning/1
- No changes to borsa-bot were made by the assistant. Do not claim public exposure unless repository visibility is checked.
- Keep this alert open in the project risk register until owner confirms rotation.

## 10. Other operational notes

- A Binance Spot Testnet OAuth notice was previously seen: read-only access to publicly available information. If owner authorized it, expected; otherwise revoke in GitHub Applications and review account security.
- GitHub contact email verification notice was informational, not a CI or vulnerability event.
- Older Node 20 deprecation warnings in Actions need maintenance. GitHub's Node 20 removal date was 2026-09-23; actions that declare Node 20 are run on Node 24 and may continue to pass, but should be upgraded to Node 24-compatible major versions after checking compatibility. Reference: https://blog.github.com/changelog/2026-09-23-node-20-is-no-longer-available-in-github-actions/
- Do not treat old notification counts as current; search fresh notifications when asked.

## 11. How future assistants should use this record

- Read this file before taking project actions.
- Then check live GitHub PR/CI/issue state rather than assuming this snapshot remains current.
- Update this file only for durable decisions, verified milestones, important limitations, and next actions.
- Never store credentials, private tokens, account identifiers, or other secrets here.
- Preserve uncertainty labels and exact provenance.


## 12. Verified update after this record was first committed

- Added `tests/test_agent_handoff_chain.py` to exercise Knowledge -> Market -> Validation using the real SQLite queue and worker entry point.
- The test covers: Knowledge metadata handler -> immutable artifact/provenance -> Validation PASS -> reviewed handoff to Market -> Market contract handler -> second Validation PASS. It checks both producer tasks reach `completed` only after Validation PASS.
- GitHub Actions for code commit `1613d53ee315fa2bc5df646212242645747fe40e` completed successfully:
  - MSI Runtime Tests run `47840895112`: success.
  - MSI Runtime Contract Tests run `47840895032`: success.
  - Job log confirms `test_knowledge_to_market_to_independent_validation ... ok`; full unit suite: **49 tests, OK**.
  - Contract workflow also ran task-ledger validation and supervised pilot steps successfully.
- A documentation-only continuity update followed at commit `25a247d398381ddb7c730652afff7ccdb311fbd9`; no code changed after the tested code commit.
- PR #14 remains open/draft, not merged. Latest branch head is the documentation commit above.
- Review scope remains bounded: the Validation worker checks artifact digest, declared acceptance-criteria coverage and evidence-reference presence. It explicitly does not authenticate external evidence or assert semantic truth. Do not call this full scientific independent replication.
- Node runtime warning remains in CI: `actions/checkout@v4` and `actions/setup-python@v5` declare Node 20 and are forced to Node 24. Tests pass, but workflow maintenance should update to supported Node 24-compatible action versions after checking their compatibility.
- Telegram token alert remains open until the owner confirms revocation/rotation. No secret value belongs in this repository.


## 13. Evidence-linkage hardening and latest verification

- Validation now rejects any criterion evidence reference that is not present in the target artifact's stored provenance, or explicitly bound to the target artifact ID / SHA-256 digest.
- Added regression test `test_fabricated_evidence_reference_blocks_review`; it confirms a fabricated external URL blocks the Validation task and leaves the target artifact in `review_required`.
- End-to-end Knowledge -> Market -> Validation integration test remains green.
- Latest verification:
  - Contract run `47841036175` on runtime code commit `479b6460f3c7ee5bfeb99dc73ffcf7a3ce10a50c`: success; unit tests, task-ledger validation and supervised pilot all completed successfully.
  - Contract run `47841047490` on test commit `313237335bfa487926fc06cb3b651d3a5d3c0dde`: success; log confirms both the end-to-end chain test and fabricated-reference rejection test passed; full suite **50 tests**.
  - Runtime unit-test run `47841036294` on `479b6460f3c7ee5bfeb99dc73ffcf7a3ce10a50c`: success.
- Latest PR #14 head at this check: `313237335bfa487926fc06cb3b651d3a5d3c0dde`; PR remains open and draft.
- The validation improvement strengthens referential integrity only. It does not verify that an external URL is truthful, authoritative, current, or accurately interpreted. That requires a later independent source-retrieval/evidence audit capability.


## 14. Verified PR stack and Node 24 CI update

- Dependency stack is explicit and must be merged bottom-up:
  - PR #12 Validation: base `runtime/allowlisted-research-handlers-v0.1`, head `runtime/validation-review-v0.1`, head `28ba4a642d656c81b5e9a679c9c5a3c9e41ae8a5`.
  - PR #13 Knowledge Library: base `runtime/validation-review-v0.1`, head `runtime/source-library-retrieval-v0.1`, head `c4b181125194bdcf9972b074f6254acfdd74c63b`.
  - PR #14 controlled handoffs: base `runtime/source-library-retrieval-v0.1`, head `runtime/controlled-handoffs-v0.1`, head `102eb56a01231ede2f7fab8055d59cf8478c4af2`.
- All three PRs remain open/draft and report mergeable=true. No submitted PR reviews or inline review threads were present at this check.
- PR #12 and #13 have successful CI on their current head commits. PR #14 has successful latest CI after workflow action upgrades:
  - `actions/checkout@v6`, `actions/setup-python@v7`.
  - Runtime Tests run `47841162269`: success.
  - Contract Tests run `47841170672`: success, including unit tests, task-ledger validation and supervised pilot.
  - The contract job shows both action versions ran successfully.
- Web documentation checked: checkout v6 documents credential-handling improvements; setup-python v7 is the Node 24 generation. Keep action versions pinned to supported majors and monitor upstream releases.
- Do not mark PRs ready or merge automatically. Review and merge in dependency order: #12 -> #13 -> #14, after diff review and owner approval.

## 15. External evidence validation and Windows smoke-test backlog

Created:
- Issue #15: https://github.com/sbsdesen-boop/market-science-intelligence/issues/15 — external evidence retrieval and source-authenticity validation.
- Issue #16: https://github.com/sbsdesen-boop/market-science-intelligence/issues/16 — Windows-native supervised runtime smoke test.

The current Validation role remains structural integrity/evidence linkage only. Issue #15 must add allowlisted registered-source retrieval, redirect/host restrictions, content hashing, UTC retrieval provenance, exact locators and hostile-response tests without changing existing PASS semantics. Issue #16 must execute PowerShell bootstrap and all three roles on a real Windows runner; current CI has only Ubuntu runtime tests and source-level script checks.

## 16. New literature seeds

Added three source records to `sources/registry/sources.json`, all still `candidate_unreviewed`:
- `SRC-SCHWENKLER-CRYPTO-DATA-QUALITY-2025-001`: Schwenkler, Shah and Yang, *Aggregate Confusion In Crypto Market Data* (2025-10-26), SEC-hosted PDF. Useful for identifier instability, provider discrepancies and measurement-error discipline.
- `SRC-PINDZA-CRYPTO-MICROSTRUCTURE-2026-001`: Edson Pindza, *Microstructure alpha: hierarchical learning and cross-asset transfer in cryptocurrency markets* (Frontiers in Blockchain, 2026-06-11). Abstract/sample details reviewed; full replication and supplemental materials remain pending.
- `SRC-NEFEDOV-CRYPTO-FACTOR-OVERFITTING-2026-001`: Sergey Nefedov, *How Much Sharpe is Illusory? Quantifying Backtest Overfitting in Crypto Factor Strategies* (SSRN posted 2026-08-27). Metadata/abstract checked; full paper unavailable in this review session.
- Source records are discovery/research leads only; none are promoted to approved_for_research.

## 17. New bounded empirical case — 2025-03-02

Added report:
`research/2025-03-02_BINANCE_MASSIVE_DAILY_CROSSCHECK_AND_1H_AUDIT.md`

- Binance Spot 1d UTC and 1h UTC candles were fetched for BTCUSDT, ADAUSDT, SOLUSDT and XRPUSDT.
- Massive Crypto 1d aggregates were fetched for X:BTCUSD, X:ADAUSD, X:SOLUSD and X:XRPUSD. This is a different USD aggregate data product, not the same venue/quote/volume series as Binance Spot USDT.
- Binance daily UTC close-to-close on 2025-03-02: ADA +72.1523%, SOL +24.3979%, XRP +34.1303%, BTC +9.5341%. Massive returns: ADA +72.3740%, SOL +24.4655%, XRP +34.1701%, BTC +9.5871%. Largest difference 0.2217 percentage points (ADA).
- Binance 1h candles show a shared impulse beginning 15:00 UTC; 15:00 base volume relative to the immediately preceding hour was 63.12x ADA, 18.83x SOL, 21.87x XRP, 5.42x BTC. These are one-hour-over-one-hour ratios, not time-of-day-adjusted RVOL or validated thresholds.
- Binance daily close to next day close shows ADA -24.4229%, SOL -20.4521%, XRP -18.7883%, BTC -8.5387%; both Binance and Massive reproduce the reversal direction and similar magnitudes.
- Contemporary news reports Trump’s U.S. Crypto Strategic Reserve posts naming ADA/SOL/XRP and later BTC/ETH. Timing makes this a plausible catalyst candidate, not proof of causality.
- No 5m/15m pre-event replay, time-of-day-adjusted RVOL, order-book cost model, or chronological exit/re-entry backtest has yet been done.
- This is a four-symbol event cluster, not a full-market scan.

## 18. Gmail notification audit follow-up

- Fresh Gmail query `from:notifications@github.com newer_than:1d` returned 37+ matching threads, but opening representative failure threads showed messages dated 2026-12-07 14:12–14:14 UTC for older commits `2863db3`, `b549f69`, and `a1af632`.
- These notifications refer to superseded failed workflow runs (`47839102342`, `47839492495`, `47839138456`), not the latest PR #14 head `102eb56`.
- Current head's Runtime and Contract CI are green. Do not count these old notifications as current unresolved failures; continue to inspect exact head SHA when Gmail reports a failure.
- Telegram Bot Token secret-scanning alert remains unresolved until owner confirms rotation. Do not store or reproduce any token.


## 19. 5m event replay extension — 2025-03-02

The empirical report now includes a bounded Binance Spot 5m pull for 2025-03-01 00:00 through 2025-03-03 00:00 UTC (577 rows per symbol including the inclusive boundary candle).

- First +1% cumulative close crossings versus the prior UTC daily close: SOL 00:45, XRP 01:55, ADA 02:05, BTC 15:30 UTC.
- First +5% crossings: ADA 15:25 (+12.04%), SOL 15:25 (+5.72%), XRP 15:25 (+8.82%), BTC 16:35 (+6.45%).
- First +20% crossings: ADA 15:30 (+22.86%), XRP 15:40 (+21.48%), SOL 16:35 (+24.71%); BTC did not reach +20%.
- ADA and SOL's early +1% crossings gave back 2.79% and 3.20% respectively by the 14:00 UTC hourly close; XRP retained +0.51%. These are early-candidate/possible false-positive observations, not a universal signal threshold.
- At the first +5% crossing, base volume relative to the median of the preceding twelve 5m bars was ADA 187.10x, SOL 85.12x, XRP 57.94x, BTC 2.68x. This is a rolling 60-minute comparison, not time-of-day-adjusted RVOL.
- The first 15:00 UTC 5m bar itself did not show the later altcoin volume explosion; the shared large expansion becomes visible around 15:25 UTC.
- The report explicitly labels this descriptive, not a validated signal or entry/exit result.

## 20. Queue-boundary schema validation hardening

- Found that CLI enqueue scripts validated the JSON Schema but direct calls to `runtime.task_queue.enqueue()` could bypass full envelope validation.
- Added schema validation at the queue API boundary and role/task-type authorization at enqueue.
- Added `requirements.txt` with the runtime `jsonschema` dependency; `requirements-dev.txt` now includes runtime dependencies.
- Added tests for malformed envelope rejection and role/task-type mismatch. The role mismatch test itself must use a schema-valid review task so it tests authorization rather than failing earlier at schema validation.
- Updated Validation test fixtures with required source metadata and references.
- On commit `2ccfdf5bcf8461dccd74c68fc2b2e239a0304bee`, Runtime Tests and Contract Tests passed; contract run `47842695468` and runtime run `47842686249`. The suite count is 52 tests.
- Latest script-only Windows diagnostics commit: `04cabe77ba8f89a36e34b3619a26ef617c74ec31`. Do not call Windows smoke green until the latest Windows runner completes successfully.

## 21. Windows smoke test debugging history

- Added `scripts/windows_runtime_smoke.py` and `.github/workflows/windows-runtime-smoke.yml` using Windows latest, checkout v6 and setup-python v7.
- Bootstrap succeeds on Windows runner and creates the local venv/config.
- Initial smoke failure #1: premature handoff rejection was checked for the wrong message. The parent was still queued, so queue correctly rejected because parent was not yet completed. Assertion now accepts the expected early-stage rejection and prints diagnostic output otherwise.
- Initial smoke failure #2: Knowledge task produced no artifact in a subsequent run. The smoke script now checks task state/last_error and captures worker stdout so the exact handler/worker cause is visible. This is diagnostic instrumentation, not a pass.
- Several old workflow failures in the notification inbox refer to intermediate commits and are superseded. Track only the latest head SHA and current run result.
- The Windows smoke test uses three distinct logical worker IDs in one hosted OS account. It does not prove OS-level identity isolation; the script reports that limitation explicitly.


## 22. Windows smoke passed and WorkerOutput identity bug fixed

- Root cause found from Windows smoke diagnostics: running python -m runtime.worker loads the worker module as __main__, while handlers imported WorkerOutput from runtime.worker, creating two class identities. The worker's strict isinstance(output, WorkerOutput) check then blocked otherwise valid handler outputs.
- Fixed by moving the shared immutable WorkerOutput dataclass to runtime/models.py; both worker engine and handlers import the exact same class. Added a unit test for shared type identity.
- Windows PowerShell smoke now passes:
  - Run 47843038137, job log confirms result=PASS.
  - Windows runner win32, Python 3.12; PowerShell bootstrap succeeded.
  - Knowledge, Market, Validation each executed through separate logical worker IDs.
  - Four tasks completed, four artifacts created, at least 12 append-only events recorded.
  - Wrong-role claim blocked; premature handoff blocked; Knowledge -> Validation PASS -> Market handoff -> Validation PASS completed.
  - OS-level identity isolation explicitly remains unproven: all three logical workers ran under the same hosted Windows OS account.
- Duplicate Windows workflow runs were reduced by removing the PR trigger (the stacked PR branch already triggers on push) and adding branch concurrency cancellation. The smoke code result remains valid for commit c3210236c4c4a36a565122e8aece28b55391f20e; subsequent workflow-only change is d6d5db1523a55a1963981ff07ff381fd52845801.
- Runtime Tests and Contract Tests passed on commit c3210236c4c4a36a565122e8aece28b55391f20e (52-test suite). The Windows smoke also passed on that commit.
- Issue #16 was updated with the verified result and the remaining local-operator OS identity boundary. Keep it open until the user's actual Windows machine completes a local run.
- PR #14 remains open/draft. Do not merge automatically; preserve stack order #12 -> #13 -> #14 and request human approval.
