# MSI Research Roadmap
Version: 1.0.0
Created: 2026-12-13
Status: initial planning baseline; not a claim of completed implementation

## Mission
Build a traceable, evidence-led, multidisciplinary research and decision-support system. MSI does not execute trades or campaigns.

## Non-negotiable boundaries
- MSI is independent of Momentum Radar and OKX CryptoScalp Pro.
- No changes to their code, parameters, logs or archives; no automatic integration.
- No real-money trading, order placement, paid subscriptions, credential collection or access-permission changes.
- No claim of full-market coverage without a documented universe, point-in-time membership and coverage audit.
- Respect provider licenses, platform terms, privacy, retention and redistribution restrictions.

## Evidence scale
- E0: idea or untested analogy.
- E1: literature-supported concept.
- E2: exploratory/descriptive analysis.
- E3: controlled historical test with reproducible method, dataset, baseline and limitations.
- E4: independent robustness across periods, instruments, venues or datasets.
- E5: prospective timestamped observation; not a guarantee.

A hypothesis author cannot be its sole independent validator.

## Workstreams and gates

### Gate 0 — Governance and archive integrity
Deliverables: project charter, source policy, permissions, stable identifiers, separate MSI archive namespace, reviewed intake/migration plan.
Exit: no ambiguous cross-project ownership; no destructive migration without approval.

### Gate 1 — Source and data contracts
Deliverables: source registry, terms/rights review, timestamp conventions, event-time vs ingest-time, venue/instrument/quote currency taxonomy, raw-to-normalized lineage.
Exit: every dataset has provenance, coverage, retrieval time, license/terms state and known limitations.

### Gate 2 — Coverage and integrity
Deliverables: point-in-time instrument universes, listing/delisting history, missingness, duplicate and timestamp audits, cross-provider reconciliation.
Exit: coverage quantified; no unsupported full-universe claim.

### Gate 3 — Hypothesis preregistration
Deliverables: falsifiable statement, claim type, operational definitions, sample, exclusions, primary metric, baseline, holdout and multiplicity plan.
Exit: protocol frozen before final test outcomes are inspected.

### Gate 4 — Controlled analysis
Deliverables: chronological train/validation/test, leakage and look-ahead controls, survivorship handling, liquidity/spread/slippage, regime analysis, uncertainty intervals and negative results.
Exit: reproducible E3 report with code/data versions.

### Gate 5 — Independent robustness
Deliverables: independent review, alternative periods/instruments/venues, sensitivity and robustness tests.
Exit: E4 only when independent replication supports it.

### Gate 6 — Prospective observation
Deliverables: timestamped forward protocol, immutable predictions/observations, predefined scoring and drift checks.
Exit: E5 prospective evidence; never a guarantee of future performance.

### Gate 7 — Advisory synthesis
Deliverables: scenarios, uncertainty, source traceability, risk factors and decision-support summaries. No execution authority.

## Research domains
1. Multi-asset markets: crypto, equities, FX, bonds/rates/credit, commodities and derivatives.
2. Macro, geopolitics, trade and public policy.
3. Scientific literature and complex systems.
4. People, thinkers and practitioner case studies.
5. Behavioral science, sociology and human performance.
6. News, public attention and social-media narratives, subject to access and privacy constraints.
7. Validation, experimentation and advisory synthesis.

## Initial priorities (December 2026)
1. Correct and reconcile the BTC Binance–Massive daily benchmark; audit prior date alignment.
2. Define point-in-time crypto spot, USDⓈ-M and COIN-M universes separately.
3. Complete source rights/access reviews for social attention sources before collection.
4. Keep HYP-2026-001 feasibility-first; do not begin modeling without authorized timestamped observations.
5. Curate a small, high-quality scientific literature and thinker corpus before broad ingestion.
6. Defer always-on agents, broad social scraping, paid feeds and automated opportunity ranking.

## Risk controls
- Look-ahead, survivorship, data leakage, overfitting and multiple testing.
- Venue, quote-currency, timestamp and contract-specification mismatch.
- Liquidity, spread, market impact and slippage.
- Regime changes, missing data and provider revisions.
- Correlation is not causation; cross-disciplinary analogies are hypotheses only.
- Preserve failed, null, inconclusive and contradicted results.

## Change control
- Use additive versioned records for material changes.
- Do not silently overwrite research protocols or final results.
- Mixed-project historical artifacts remain untouched until an explicit reviewed migration plan exists.
