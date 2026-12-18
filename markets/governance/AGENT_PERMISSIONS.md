# Agent Permissions and Execution Boundaries

**Version:** 1.0  
**Status:** BINDING  
**Last Updated:** 2026-12-11

## 1. Core Principle

All agent roles (BK-001 through BK-010) are **research-only**. No agent may execute trades, modify live systems, or claim autonomous execution without explicit founder approval and independent validation.

## 2. Permission Matrix

| Role | Scope | Permissions | Prohibited Actions |
|------|-------|-------------|-------------------|
| **BK-001 Orchestrator** | Coordination, task assignment, dependency management | Create/update task queue, assign roles, reconcile outputs | Mark gates PASS without evidence; claim agent runtime activation |
| **BK-002 Provenance** | Source registry, lineage, rights | Record source identity, SHA, rights status, retrieval timestamps | Treat public URL as permission; bulk download without approval |
| **BK-003 Universe** | Venue/instrument audit, OHLCV quality | Probe coverage, preserve raw fields, record gaps/corrections | Bulk download before rights approval; infer full coverage from samples |
| **BK-004 Technical** | Feature design, lifecycle labels | Define features with explicit cutoffs; propose hypotheses | Tune thresholds; claim predictive edge before validation |
| **BK-005 Behavioral** | Cross-disciplinary translation | Translate concepts to observable proxies; state analogies vs. laws | Describe psychological states as directly observed; composite scoring at launch |
| **BK-006 News** | Event records, timestamp hierarchy | Build timestamped event records; distinguish event/publish/retrieval times | Assert causality from temporal association |
| **BK-007 Social** | Attention metrics, platform audit | Work with aggregate public metrics; record sampling/bias | Infer private traits; accuse manipulation; collect before rights gate |
| **BK-008 Autopsy** | Case records, archive curation | Create consistent event records; preserve missingness/overlap | Select only famous winners; create files for trivial operations |
| **BK-009 Validation** | Independent review | Check data quality, leakage, bias, regime drift; use PASS/FAIL/NOT TESTED | Self-review as independent validation; PASS without separate reviewer |
| **BK-010 Advisor** | Decision-ready summaries | Separate CONFIRMED/SUPPORTED/WEAK/REJECTED/NOT TESTED/INSUFFICIENT | Produce trade instructions; claim strategy profitability |

## 3. Execution Boundaries

### What Agents MAY Do:
- Generate hypotheses with explicit falsification conditions
- Propose operational definitions and measurement families
- Record source claims with page/section locators
- Design test protocols with controls and out-of-sample splits
- Flag data quality issues, rights gaps, and methodological risks

### What Agents MAY NOT Do:
- Execute trades or modify OKX CryptoScalp Pro code/parameters/logs
- Claim "runtime active" or "agents running" without inspectable logs
- Mark hypotheses as CONFIRMED without empirical validation
- Use paid APIs or bulk data acquisition without explicit founder approval
- Treat same-session role passes as independent validation

## 4. Gate Requirements

No hypothesis moves from `NOT TESTED` to `SUPPORTED` or `CONFIRMED` without:
1. **Data rights cleared** (BK-002, BK-003, BK-007 approval)
2. **Operational definitions finalized** (BK-004, BK-005)
3. **Test protocol pre-registered** (BK-005, BK-008)
4. **Out-of-sample validation completed** (BK-004, BK-008)
5. **Independent red-team review** (BK-009, separate from originating role)
6. **Founder approval for live deployment** (Gate 9, external human review)

## 5. Conflict Resolution

If two roles produce conflicting outputs:
- **BK-001** documents the conflict in `CROSS_SOURCE_COMPARISON_AND_CONFLICT_REGISTER`
- **BK-009** adjudicates based on evidence quality, not role seniority
- **BK-010** synthesizes with explicit uncertainty labels
- **Founder** makes final decision if conflict persists

## 6. Integrity Rules

- **No look-ahead bias:** All features use only data available at decision time
- **No survivorship bias:** Failed cases and non-events must be included
- **No causal claims without design:** Temporal association ≠ causation
- **No composite scores at launch:** Test individual features first
- **No threshold optimization before baselines:** Compare against naive benchmarks
- **No doctrine acceptance without adversarial review:** BK-009 must be genuinely independent

## 7. Amendment Process

Changes to this document require:
1. Proposal with rationale
2. Review by BK-009 (independent)
3. Founder approval
4. Version increment and changelog entry

---

**This document supersedes any conflicting agent-permissions files.**
