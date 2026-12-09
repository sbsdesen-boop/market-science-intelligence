# Momentum Radar — Açık Araştırma Soruları ve Ajan Görev Dağılımı
**Version:** v0.1  
**Date:** 2026-12-10  
**Status:** Open research register; archive-first; no signal acceptance or immediate test mandate.

## 1. Purpose
Preserve valuable questions and competing possibilities raised during archive synthesis so they are not prematurely closed by cautious wording. These questions are to guide continued reading, source comparison, conceptual refinement and later doctrine construction. They do not authorize data acquisition, testing, trading rules or promotion of any feature to a validated signal.

## 2. Nuanced feature questions

### Q-001 — Trend strength and future movement
Do some forms of trend strength contain information about the probability, direction, magnitude or persistence of a subsequent move under identifiable conditions? Do not assume the answer is no merely because trend strength is descriptive. Distinguish trend definition, input series, window, direction, regime, asset liquidity, and whether the feature is measured before or after the movement is underway. Explore leading, coincident and lagging interpretations separately.

### Q-002 — Hurst and persistence control
Can a high Hurst estimate help characterize continuation/persistence in a price, return, volatility or activity series? Keep it under observation rather than treating it as a standalone continuation signal. Clarify estimator sensitivity, finite-window bias, nonstationarity, regime mixing, heavy tails, jumps and scale dependence. Ask what independent context would be needed before interpreting it.

### Q-003 — Spectral entropy and market organization
Under what conditions might low spectral entropy describe an organized, concentrated or more regular market state that is relevant to subsequent movement? Do not equate it with profitability or direction. Examine sensitivity to sampling frequency, detrending, window length, dominant periodic components, noise, structural breaks and multiple seasonalities. Preserve the possibility that low entropy is meaningful in some contexts and misleading in others.

### Q-004 — Change points and causal attribution
A detected change point does not itself identify news, an actor or a mechanism. Investigate how to distinguish market-internal transitions, broad-market shocks, venue/feed anomalies, scheduled events and external catalysts. Keep detection time separate from event time and from the time at which information became publicly available. Avoid causal claims without independent evidence.

### Q-005 — Cycles and periodicity
Historical cycle narratives are not statistical proof of periodicity, but periodic or quasi-periodic structure remains an open possibility. Explore stable, unstable, regime-dependent, calendar-linked, market-microstructure and chance explanations. Distinguish cycle narratives, seasonal patterns, spectral peaks and out-of-sample repeatability. Do not dismiss or presume cycles.

## 3. Cross-domain questions
- **Q-006:** Do price, volume, trade count and aggressive-buy activity tell the same story, or reveal different participant/activity dimensions?
- **Q-007:** Is an asset's movement primarily asset-specific, cohort-wide, sector-wide or driven by the broader market/BTC regime?
- **Q-008:** How can pre-movement structural changes be distinguished conceptually from changes that occur only after a move is already underway?
- **Q-009:** Does the meaning of the same technical feature change materially between high- and low-liquidity assets, venues, quote currencies or listing-age groups?
- **Q-010:** Which latent concepts from historical sources (marginal participation, absorption, confidence, intermediary support, crowd synchronization) are observable, partially proxied or unobservable with available data?
- **Q-011:** Which combinations of features provide genuinely different perspectives, and which are redundant measurements of the same underlying phenomenon?
- **Q-012:** How do false appearance mechanisms—wash-like activity, fragmented liquidity, isolated venue impulses, stale feeds, thin order books, token supply events or derivatives-led activity—alter interpretation? Do not infer any such mechanism from OHLCV alone.

## 4. Interpretation discipline
For each question, maintain:
1. Source statements and exact source scope.
2. Definitions: same term, same construct or merely similar wording?
3. Supporting sources and opposing sources.
4. Plausible alternative mechanisms.
5. What is observable, proxy-only or latent/unobservable.
6. Conditions where the idea may hold and where it may fail.
7. What evidence would narrow uncertainty.
8. Current status: open / partially clarified / archive conflict / later operationalization candidate.

Do not convert cautious statements into categorical rejection. Do not convert possibility into evidence. Maintain both sides until the archive supports a narrower conclusion.

## 5. Agent work allocation

### BK-002 — Provenance / source auditor
Own source traceability for Q-001–Q-005 and historical claims: edition, page/section, exact wording, context, author scope, translation/terminology ambiguity, and whether a review is full, targeted or partial. Flag claims that have drifted beyond their source.

### BK-003 — Universe / OHLCV / market-structure data steward
Map observability for Q-006–Q-012: price, base/quote volume, trade count, taker-buy fields, venue, quote currency, listing age, liquidity/depth and data gaps. Separate available fields from inaccessible latent concepts. Check permissions before proposing any acquisition; no new bulk collection is authorized by this register.

### BK-004 — Technical / lifecycle researcher
Study conceptual interpretations of trend strength, Hurst, entropy, change points and cycles (Q-001–Q-005), including timescale and lifecycle distinctions. Produce competing interpretations and confounds, not thresholds or trade instructions.

### BK-005 — Behavioral / cross-disciplinary researcher
Investigate marginal participation, crowd synchronization, confidence, absorption, intermediary support and reflexivity across historical sources; connect them to Q-006–Q-012 while explicitly marking what OHLCV cannot reveal.

### BK-006 — News / event-context researcher
For Q-004/Q-007/Q-008, develop a source-backed taxonomy of scheduled/unscheduled events, announcement time vs occurrence time, public availability, broad-market shocks and venue incidents. No causal attribution from temporal coincidence alone.

### BK-007 — Social / attention researcher
For Q-006/Q-007/Q-010/Q-012, examine attention, crowd coordination and social activity as distinct from executed market activity. Record archive coverage, timestamps, platform bias and provenance limitations; do not infer coordinated behavior without evidence.

### BK-008 — Case autopsy researcher
When historical cases are already in the archive, use them to illustrate competing explanations and counterexamples for Q-001–Q-012. Do not begin new event testing as a default; first audit case documentation and identify missing evidence.

### BK-009 — Independent validation / adversarial reviewer
Challenge definitions, hidden assumptions, confirmation bias, hindsight leakage in historical narratives, proxy overreach and alternative explanations. Review whether a synthesis preserves open possibilities without quietly turning them into claims. This is a conceptual red-team role at this stage, not a mandate to run statistical tests now.

### BK-010 — Research advisor / synthesis editor
Maintain the cross-source map, identify conceptual gaps and duplicated questions, propose reading order, and recommend when the archive is sufficiently understood to draft a coherent doctrine. Must state why a question remains open or can be narrowed.

### Orchestrator
Sequence the work in small, cumulative packets. Do not dump the full archive on every role. Each assignment must include relevant prior packets, exact source scope, unresolved conflicts, expected artifact and handoff dependencies. GitHub task packages are staged context; they do not prove autonomous runtime execution or successful injection into agents.

## 6. Suggested staged order
1. Source audit and terminology reconciliation for Q-001–Q-005 (BK-002 + BK-004).
2. Historical economic/behavioral concept mapping (BK-005 + BK-010).
3. Data observability and proxy boundaries (BK-003).
4. Event/social context taxonomy (BK-006 + BK-007).
5. Case archive gap audit (BK-008).
6. Adversarial conceptual review (BK-009).
7. Integrate into a doctrine draft only after cross-source tensions and open alternatives are explicit.

## 7. Current state
All Q-001–Q-012 remain OPEN. This document is a preservation and task-allocation artifact, not a test plan, not evidence of agent execution, and not a validated signal catalogue.

## 8. Expanded mechanism questions and archive-first principle — 2026-12-10

**Bir ihtimali kanıtlanmadı diye reddetmeyeceğiz; mümkün görünüyor diye de doğru kabul etmeyeceğiz.** Kanıt yokluğu kategorik ret değildir; teorik makullük de kabul kanıtı değildir. Cevapsız sorular araştırma varlığı olarak korunur, bağlantıları ve gerekli kanıtları geliştirilir.

New synthesis: [HISTORICAL_MARKET_MECHANISM_CROSS_SOURCE_SYNTHESIS_v0.1.md](HISTORICAL_MARKET_MECHANISM_CROSS_SOURCE_SYNTHESIS_v0.1.md).

### Q-013–Q-019 — Movement-generation mechanism
- **Q-013:** What sequence links initial conditions, expectations, attention, positioning, order flow, liquidity, price impact and feedback? Which components lead, coincide or lag, and when does the sequence change?
- **Q-014:** How can marginal participation and marginal price impact be distinguished from total participant count and aggregate volume?
- **Q-015:** How do executable liquidity, spread, depth, replenishment, inventory and aggressive order flow interact to produce different price impact?
- **Q-016:** How can organic/broad participation be distinguished from intermediary-supported, venue-concentrated or incentive-driven flow, and what remains unobservable?
- **Q-017:** Are speculative phases—accumulation, broad participation, acceleration, concentration, distribution, liquidity withdrawal and forced closing—empirically distinguishable or retrospective narratives?
- **Q-018:** Does pre-existing market fragility condition the response to the same news or shock?
- **Q-019:** Under what observable conditions do liquidity providers withdraw, widen spreads or stop replenishing depth, and what cannot be inferred about intent/funding from public data?

All Q-001–Q-019 remain OPEN. Q-013–Q-019 extend rather than replace Q-001–Q-012.

### Expanded assignments
- **BK-002:** source terminology and exact context for marginal participation, expectation, position, liquidity, intermediation and speculative phases.
- **BK-003:** observability map for Q-014–Q-016/Q-019 across OHLCV, trades, taker fields, L2, derivatives and on-chain data; separate data classes and rights.
- **BK-004:** conceptual mapping of trend/persistence/entropy/cycles to possible movement phases; no thresholds or trade rules.
- **BK-005:** lead Q-010 and Q-013–Q-018; compare marginal participation, crowd behavior, confidence, absorption, intermediation and reflexivity.
- **BK-006:** event time, publication time, public availability, prior expectations and pre-event fragility for Q-004/Q-018.
- **BK-007:** distinguish social attention from executed participation and intermediary/organic flow.
- **BK-008:** use existing cases to map competing explanations and evidence gaps; no default new test run.
- **BK-009:** inspect every proposed mechanism link for reverse causality, common causes, selection, survivorship and proxy overreach.
- **BK-010:** maintain Q-001–Q-019 relationship map, glossary, contradiction register and doctrine-readiness rationale.

Every role must preserve exact source scope; distinguish source claim, interpretation, hypothesis and unknown; identify supporting/opposing sources; state alternatives; classify constructs as directly observable, proxy-only or latent; and preserve conditions where they might hold or fail. These are staged assignments, not evidence of background agent execution.
