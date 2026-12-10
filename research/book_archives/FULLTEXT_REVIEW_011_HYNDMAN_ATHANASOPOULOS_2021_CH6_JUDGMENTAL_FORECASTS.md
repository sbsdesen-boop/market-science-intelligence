# Source Review 011 — Hyndman & Athanasopoulos (2021), FPP3: Chapter 6, Judgmental Forecasts

**Source:** Rob J. Hyndman & George Athanasopoulos, *Forecasting: Principles and Practice*, 3rd edition (2021), OTexts, https://otexts.com/fpp3/judgmental.html  
**Review date:** 2026-12-10  
**Online edition note:** OTexts states the online version was last updated 2026-10-18; the print third edition remains dated 2021.  
**Scope:** Targeted review of Chapter 6 §§6.1–6.8, based on the current online chapter. This is not a full-book review.

## 1. Why this chapter matters to Momentum Radar

Momentum Radar uses historical market narratives, event records, social context and expert interpretation to formulate hypotheses. These inputs can be useful where the market is structurally novel or data are incomplete, but they are also vulnerable to hindsight, anchoring, group enthusiasm and self-serving explanations. Chapter 6 provides a formal discipline for using judgment without allowing it to silently become evidence.

The chapter is particularly relevant to Selden's warnings about an analyst's position and prior beliefs, Gibson's retrospective phase narratives, and our own use of specialist roles. It does not validate historical analogies or human forecasts; it explains how judgment can be structured, documented and evaluated.

## 2. Source-derived chapter map

### §6.1 — Beware of limitations
Judgmental forecasts are subjective and may be inconsistent. The chapter identifies:
- limited memory, which overweights recent events and neglects older but important cases;
- limited attention, which causes relevant information to be missed;
- misunderstanding of causal relationships;
- psychological state effects, optimism and wishful thinking;
- personal/political agendas and confusion between forecasts and targets;
- group enthusiasm and anchoring on familiar reference values.

**Research interpretation:** analyst notes, narrative labels and event interpretations must preserve the information available at the time, the analyst's assumptions and the alternative explanations. A retrospective explanation should never be silently promoted to a contemporaneous precursor.

### §6.2 — Key principles
The chapter recommends:
1. Set the forecasting task clearly and concisely; define terms and avoid emotive or vague wording.
2. Implement a systematic approach, including checklists of relevant information and explicit weighting/decision rules.
3. Document and justify assumptions and judgments.
4. Systematically evaluate forecasts against observations when outcomes become available.
5. Segregate forecasters from users whose goals or incentives may bias the forecast.

The PBS example contrasts a structured, documented process for new medicine listings with less structured policy-impact forecasts. The authors report that judgment improved forecasts for new listings and policy impacts, while the policy-impact process still needed better structure and review. This is a case-specific evaluation, not proof that judgment generally outperforms statistical methods.

### §6.3 — Delphi method
Experts provide initial forecasts and justifications independently; a facilitator summarizes responses and feedback; experts revise in iterations; a final aggregate is produced. Anonymity is intended to reduce status, personality and group-pressure effects. Consensus is not necessarily complete numerical convergence. The chapter also discusses facilitator influence, attrition, and the trade-off between anonymity and rapid interaction.

**Research interpretation:** if specialist reviewers are ever used, independent first-pass judgments should be captured before seeing others' conclusions. A shared model-generated draft assigned several role names is not independent expert evidence.

### §6.4 — Forecasting by analogy
Analogy can be useful, but the chapter recommends multiple analogies and multiple attributes rather than relying on a single familiar case. A structured process should document similarities, differences and the rule used to combine analogies. A memorable historical episode must not become the default template for a new crypto event.

### §6.5 — Scenario forecasting
Scenarios explore plausible combinations of drivers and interactions. They are not necessarily the most likely outcome; low-probability scenarios can be useful for contingency planning. Best/middle/worst cases are examples, not calibrated probabilities unless separately estimated.

### §6.6 — New product forecasting
Where history is absent, structured judgmental methods may be necessary. Less structured approaches such as sales-force composites can introduce incentive and optimism biases. For Momentum Radar, newly listed assets and novel market structures are analogous data-sparsity cases, but this does not license confident price predictions.

### §6.7 — Judgmental adjustments
The section addresses adjustments to statistical forecasts. Any adjustment should be documented and justified, rather than silently overwriting the model output. Forecasts, targets and decisions must remain distinct. The adjustment should later be evaluated to determine whether it improved accuracy.

### §6.8 — Further reading
The chapter points to broader literature on judgmental forecasting. Those references are candidates for later source review; they are not treated as reviewed here.

## 3. Cross-source comparison with the existing historical archive

| Theme | Selden (1912) | Gibson (1907) | FPP3 Ch.6 contribution | Momentum Radar rule candidate |
|---|---|---|---|---|
| Analyst bias | Position and prior belief can distort interpretation. | Retrospective narratives can turn events into apparent causes. | Memory, attention, anchoring, optimism and incentives create systematic judgment errors. | Store contemporaneous evidence and analyst rationale separately from later interpretation. |
| Historical analogy | Warns against mechanical use of past patterns. | Cycle/phase stories are suggestive but not fixed periodic laws. | Use multiple analogies and compare attributes; document similarities and differences. | No single famous coin/event may define a lifecycle template. |
| Group review | Individual judgment can be distorted by exposure and conviction. | Market narratives can become persuasive after the fact. | Delphi-style independent first judgments and controlled feedback can reduce group dominance. | Preserve independent reviewer outputs before reconciliation; do not call same-model role drafts independent. |
| Event interpretation | News impact depends on expectations and prior positioning. | News may reveal prior fragility rather than be the sole cause. | Judgment must be systematic, documented and evaluated. | Keep event, publication, revision, ingestion and market-response times distinct; causal claims require separate evidence. |
| Novelty / sparse data | Historical market analogies have limits. | New regimes may not repeat old phases. | Judgment may be needed when data are absent or conditions are unique, but must be structured. | Label low-history assets/regimes as sparse-evidence; lower confidence rather than inventing precision. |

## 4. Momentum Radar interpretation — candidates, not accepted doctrine

- **JUD-H1 / Contemporaneous record:** judgments recorded before the outcome are less vulnerable to hindsight than retrospective labels; preserve immutable timestamped snapshots.
- **JUD-H2 / Independent first pass:** independent initial assessments may expose disagreement and reduce anchoring; measure disagreement before consensus.
- **JUD-H3 / Analogy diversity:** multiple historical analogies with explicit similarity/difference attributes may be less fragile than one-case matching.
- **JUD-H4 / Scenario separation:** plausible scenarios must remain distinct from calibrated outcome probabilities.
- **JUD-H5 / Judgment adjustment audit:** any human or analyst adjustment to a statistical estimate must record the original estimate, adjustment, rationale, information set and later realized outcome.
- **JUD-H6 / Forecaster-user separation:** research interpretation should not be biased by a desired strategy result, target, position or implementation objective.

All six are **OPEN / NOT TESTED**. They are method-design candidates, not evidence that judgmental forecasts improve crypto prediction.

## 5. Relevance to current agent governance

The chapter supports a distinction already required by the Operating Pack:
- task assignment is not task execution;
- role labels are not independent reviewers;
- a consensus document is not independent corroboration;
- a judgment must retain its author, timestamp, information set, rationale and later outcome;
- the orchestrator should reconcile disagreements only after preserving the separate initial outputs.

A genuinely independent BK-009 review still requires a separate reviewer with inspectable work. The current model cannot certify its own output as independent validation.

## 6. Evidence boundaries and non-actions

- **Source-derived:** the chapter's judgmental forecasting limitations and structured methods in §§6.1–6.7.
- **Cross-source synthesis:** comparison with the existing Selden and Gibson review records.
- **Research hypotheses:** JUD-H1–H6; none tested.
- **Not established:** that judgment, Delphi, analogy or scenarios improve crypto movement forecasts.
- **Not performed:** no OHLCV analysis, event study, forecast, statistical test, backtest, signal threshold or strategy work.
- **Project boundary:** no OKX CryptoScalp Pro code, parameters, thresholds, logs or tests were accessed or changed.

## 7. Next reading direction

Proceed to FPP3 Chapter 7 (time-series regression models) only after recording the judgmental-forecasting safeguards. For Chapter 7, focus on the distinction between association and causal explanation, predictor availability at forecast time, regression assumptions under serial dependence, and whether external predictors add value beyond time-series baselines. Do not start model fitting or crypto empirical testing from this chapter review.
