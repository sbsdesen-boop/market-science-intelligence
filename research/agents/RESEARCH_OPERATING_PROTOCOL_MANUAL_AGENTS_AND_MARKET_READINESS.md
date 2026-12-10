# Research Operating Protocol — Manual Agent Passes and Continuous Market-Readiness Preparation

Status: ACTIVE PROJECT-WIDE OPERATING NOTE
Applies to: every source review, hypothesis evaluation, market-data investigation and research milestone in Momentum Radar.
Scope boundary: Momentum Radar only. OKX CryptoScalp Pro remains a separate project.

## A. Mandatory manual review sequence for every source
1. Agent A — source identity, edition/version, rights/licensing provenance, integrity, limitations and evidence traceability.
2. Agent B — scientific concepts, operational definitions, measurable variables, data requirements and possible tests.
3. Agent C — counterarguments, failure modes, false positives, confounding, bias, leakage, selection effects and falsifiers.
4. Orchestrator — reconcile the three lenses; distinguish direct domain evidence, methodological contribution and exploratory hypotheses.
5. Knowledge packet — prepare a durable, source-linked packet; carry open questions and limitations forward.
6. GitHub — update the relevant review, packet, task queue, inventory/manifest and continuity record; fetch/read back changed files and verify.

Each role is run manually and sequentially in the same ChatGPT workflow unless an actual independent execution environment is explicitly available and evidenced. Never imply persistent background execution, independent human review, or completed work that did not occur. Preserve role-specific outputs and disagreement; do not manufacture consensus.

## B. Continuous preparation for empirical market research
At every investigation, prepare the eventual empirical work without prematurely claiming market validation:
- maintain a source/venue/asset/timeframe observability matrix and data-rights gate;
- define UTC event-time conventions, point-in-time availability, raw OHLCV provenance, venue and quote-currency identity;
- maintain data-quality checks for gaps, duplicates, malformed intervals, symbol lifecycle, revisions and source disagreement;
- specify candidate feature definitions only when operationalizable (e.g. RVOL, EMA, RSI, MACD, realized volatility, compression, spread, depth, slippage and executable capacity);
- define pre-event windows (24h, 6h, 1h, 15m, 5m), post-event windows (24h, 48h, 72h, 7d), BTC/regime controls, event timestamps and matched controls;
- maintain positive, failed, near-miss and control cases; distinguish daily UTC close-to-close >=20% historical event inclusion from lower-threshold exploratory movement detection;
- pre-register null hypotheses, falsifiers, baseline comparisons, transaction costs and leakage/survivorship safeguards before testing;
- track missing data and access constraints explicitly; do not acquire paid data or use a source beyond documented rights;
- do not infer causality from temporal association and do not turn a historical analogy into a trading signal.

For each source/research step, record which of these preparations advanced, what remains blocked, and the next smallest verifiable action. Avoid generating files for trivial steps; update durable records at meaningful milestones.

## C. Evidence classes
- VERIFIED: supported by inspected source/data and reproducible method.
- HYPOTHESIS: operational candidate, not yet tested.
- UNVERIFIED / MISSING: insufficient source, data, rights or reproducibility.
Historical texts can inform methods or hypotheses but do not constitute crypto-market evidence.

## D. OKX separation
Do not inspect for modification, edit, parameterize, tune, deploy or integrate OKX CryptoScalp Pro based on Momentum Radar work. No changes to its code, parameters, thresholds or logs. Any future integration requires a separate decision after independent empirical validation.

## E. Completion checklist
A source review is complete only when A/B/C manual passes, orchestration, packet, task handoff, repository updates and read-back verification are recorded with honest scope labels.
