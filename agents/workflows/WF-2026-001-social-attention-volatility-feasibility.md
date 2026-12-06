# Agent Workflow 001 — Public Attention and Crypto Volatility Feasibility

**Workflow ID:** WF-2026-001  
**Status:** Designed; not executed by a production agent runtime.  
**Related records:** HYP-2026-001, EXP-2026-001  
**As-of:** 2026-12-06

## Objective

Determine whether a lawful, timestamped, sufficiently complete public-attention dataset can be paired with authorized crypto market data for a future predictive study. This is a feasibility workflow first. It is not a claim that attention predicts volatility.

## Task graph

| Order | Role | Task | Depends on | Exit condition |
|---|---|---|---|---|
| 1 | Research Orchestrator | Freeze scope, task IDs, acceptance criteria and approval gates | None | Bounded task graph and reviewer assigned |
| 2 | Knowledge Agent | Reconcile candidate source metadata, terms, rights, access tiers and corrections | 1 | Source matrix with allowed/blocked/unknown status |
| 3 | Social Intelligence Agent | Assess X, Reddit and Google Trends data availability, timestamp granularity, retention and alias/query design | 2 | Feasibility table; no collection until access and rights pass |
| 4 | Market Agent | Assess overlap with authorized market OHLCV, asset mapping, venue coverage, UTC semantics and missingness | 1, 2 | Market-data contract and overlap assessment |
| 5 | Science Agent | Define attention → volatility mechanisms, confounders, reverse causality and falsifiable predictions | 2, 3, 4 | Operational definitions and pre-analysis plan |
| 6 | Validation Agent | Independently challenge feasibility, data contracts, leakage controls and proposed evaluation | 3, 4, 5 | Review log; blockers or approval recommendation |
| 7 | Advisor Agent | Summarize feasibility scenarios, risks and decision gates | 6 | Evidence-labeled feasibility brief |

## Current known blockers

- No historical social-attention dataset has been acquired or rights-cleared.
- X full-archive access and pricing/entitlement are unconfirmed.
- Reddit research access requires its designated approval route; ordinary API access is not a substitute.
- Google Trends exports are normalized interest indices, not absolute search counts; programmatic API access is not assumed.
- Market/social overlapping periods, timestamp precision and point-in-time reconstructability have not been established.
- The asset universe and primary forecast horizon must be fixed before any final holdout test.

## Mandatory methodological controls

- Point-in-time attention observations only; keep event, publication, retrieval and ingestion times separate.
- Freeze asset aliases, queries, primary horizon and primary metric before the untouched test period.
- Control lagged volatility, returns, liquidity/volume and broad-market/BTC conditions.
- Use chronological splits and embargo overlapping forward labels where necessary.
- Address bot/coordinated activity, platform sampling, survivorship, cross-asset dependence, regime drift and multiple comparisons.
- Compare against simple baselines; retain null and negative results.
- Predictive association is not causation and does not establish profitability.

## Stop/go gates

**GO to data collection only if:** platform access is authorized; retention/deletion and rights requirements are implementable; timestamps and historical coverage are adequate; and the market data can be aligned without look-ahead.

**STOP / redesign if:** historical attention is unavailable, access rights are unclear, timestamps are too coarse, alias mapping is unstable, or missingness makes the sample unrepresentative.

## Current evidence classification

- Verified project-record fact: HYP-2026-001 is proposed at E0 and has no validated social dataset or threshold.
- Verified project-record fact: EXP-2026-001 is planned and reports no observations analyzed.
- Research hypothesis: public attention may add incremental predictive information for forward realized volatility.
- Unknown: whether the necessary point-in-time social data can be obtained lawfully and at adequate coverage.

No agent task in this workflow is marked completed. The next executable step is the Orchestrator's scope freeze followed by the Knowledge Agent's source and rights review.
