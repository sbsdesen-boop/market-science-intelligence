# AGENT KNOWLEDGE PACKET 010 — Brandenburg: Averaging, Diversification, Guarantees and Promotional Incentives

**Date:** 2026-12-10  
**Source:** Henry Voorce Brandenburg & Co., *Profitable Stock Exchange Investments* (1901), Project Gutenberg #44052; `research/book_archives/pg44052-images.html`; source blob SHA `05eb186d0aac6970f8b18cbc9f4789931d79b31c`.  
**Review:** `research/book_archives/FULLTEXT_REVIEW_020_BRANDENBURG_PROFITABLE_STOCK_EXCHANGE_INVESTMENTS.md`.  
**Status:** Staged role context only. No independent agent execution is claimed.

## 1. Source posture and evidence boundary

The source is a promotional investment booklet and company prospectus, not an independent performance study. It advertises a strategy and solicits funds for company debenture bonds. Source claims prove what the company said, not that it executed the method, held collateral, paid investors or achieved returns.

Key source claims: BRA-01–BRA-15. Candidate hypotheses: BRA-H1–H8. All hypotheses OPEN / NOT TESTED. The Western Union arithmetic is internally reproducible under its narrow assumptions; the broader guarantee and performance claims are not verified.

## 2. Core critical questions

1. What is the finite-capital boundary of repeated averaging down? Define maximum purchases, cash reserve, position cap and liquidation/stop/exit rules before testing.
2. How do cross-asset correlations change in stress? Do not treat nominal diversification as risk independence.
3. What happens if the issuer permanently loses earning power, cuts dividends, defaults, delists or never reverts to the assumed “normal” value?
4. Distinguish the issuer's own debenture guarantee from independent collateral, custody, legal priority, audited solvency and a liquid secondary market.
5. Reconcile cash-only trading claims with the company's debt-security funding obligations.
6. Separate advertised returns from audited realized returns; account for closed/failed securities and selection/survivorship bias.
7. Treat marketing language as a possible mechanism of investor persuasion, not proof of actual investor behavior or market impact.

## 3. Reproducible calculation to preserve

Western Union example: ten shares purchased at each price from 90 through 70 inclusive:
- 21 purchase levels × 10 shares = 210 shares.
- Sum of price levels 90+...+70 = 1,680; cost = 10 × 1,680 = $16,800.
- Average price = $80.
- At a return to 90, gross price difference = 210 × 10 = $2,100.
- If the assumed dividend is $5 per share annually, gross annual dividends = $1,050; divided by $16,800 = 6.25%, not a complete total-return calculation.
- The source's “more than 43% annual income” is not reproducible from the displayed schedule as presented. The American Sugar “4,900 times par value” statement is undefined.

This arithmetic does not validate the strategy. It excludes price below 70, permanent impairment, non-recovery, dividend cuts, costs, tax, spread, slippage, time, opportunity cost and capital constraints.

## 4. Role-specific staged tasks

| Task ID | Assigned role | Question / required work | Data / rights gate | Falsification / deliverable | Status |
|---|---|---|---|---|---|
| BK-001-BRA | Research Orchestrator | Decompose BRA-H1–H8; dependency map and priority | Existing artifacts only | Ordered task manifest; no execution claim | DESIGN_ONLY |
| BK-002-BRA | Knowledge & Data Provenance | Map every BRA claim to exact source locator, edition, and independent evidence needed | Source archive; no new acquisition | Locator ledger; mark unsupported guarantees NOT VERIFIED | DESIGN_ONLY |
| BK-003-BRA | Data & Rights Steward | Map adjusted OHLCV, corporate actions, delistings, fundamentals, contracts, custody and audit records to rights gates | Existing BK-003 only; no rights expansion | Observable/proxy/latent matrix | DESIGN_ONLY |
| BK-004-BRA | Market Lifecycle Analyst | Specify accumulation, drawdown, exhaustion, recovery, exit and failure states | Historical data only if rights-cleared | Path-dependent state definitions; avoid hindsight | DESIGN_ONLY |
| BK-005-BRA | Quantitative Researcher | Design finite-capital averaging-down and portfolio correlation tests | Corporate-action-adjusted, survivorship-free data; rights preflight | Max drawdown, capital exhaustion, time-under-water, terminal loss and return distributions | BLOCKED |
| BK-006-BRA | Event & Catalyst Researcher | Define how corporate events, dividend cuts, distress and issuer announcements are timestamped | News/filings source rights separately checked | Event timeline with publication/ingestion timestamps | DESIGN_ONLY |
| BK-007-BRA | Social & Attention Researcher | Design a study of guarantee/return language and investor attention without assuming causal effect | Social/attention data rights separately checked | Exposure/attention measures and confounders | DESIGN_ONLY |
| BK-008-BRA | Negative Case & Control Analyst | Build matched failures: delistings, bankruptcies, permanent impairments, dividend cuts and correlated crashes | Rights-cleared survivorship-free universe | Failure/control set; selection-bias audit | DESIGN_ONLY |
| BK-009-BRA | Independent Adversarial Reviewer | Independently challenge arithmetic, guarantee, collateral, recovery and survivorship assumptions | Separate reviewer and auditable artifacts required | Signed review; cannot self-approve | NOT_TESTED |
| BK-010-BRA | Evidence Synthesis Editor | Synthesize evidence grades and decision boundaries | Only outputs above | Source vs hypothesis vs data evidence matrix | BLOCKED |

## 5. Shared task schema

Every task must include: task_id, parent_task_id, assigned_role, task_title, source_refs, doctrine_ids, hypothesis_ids, question, scope_in, scope_out, required_data, source_rights_status, data_quality_gate, operational_definition, feature_availability_cutoff_utc, target_definition, comparison/control_design, evaluation_method, multiple_testing_plan, falsification_conditions, alternative_explanations, evidence_grade, execution_status, artifacts, reviewer, reviewer_independence, limitations, next_action.

Unknowns remain UNKNOWN / NOT TESTED. A task packet is not evidence that an agent ran. BK-009 cannot be complete without a genuinely independent reviewer.

## 6. Cross-source links

- Butler: intrinsic value, dividends, float, credit and price timing.
- Rice: publicity, selective success presentation, promoter self-interest.
- Francis: securities promotion, intermediary incentives and information asymmetry.
- Le Bon: persuasion/authority/repetition as conceptual context only.
- Kahn/Selden: public attention versus effective capital/position.
- Straker/Withers: financing, custody, collateral and intermediary balance sheets.
- FPP3/ARCH-GARCH: time-series/variance methods do not prove recovery or positive direction.

Conceptual overlap is not independent corroboration. No new source rights, data access, trading rule, threshold or OKX change is authorized.
