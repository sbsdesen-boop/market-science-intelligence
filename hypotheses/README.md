# Hypothesis Register

Every testable claim receives a stable `HYP-...` identifier and a record conforming to `schemas/hypothesis.schema.json`.

## Status lifecycle
`proposed` → `approved_for_testing` → `testing` → `supported` / `rejected` / `inconclusive` → optionally `retired`.

A hypothesis is not promoted because it sounds plausible or because one chart looks persuasive. Record the claim type, operational definitions, sample, primary metric, baseline, out-of-sample plan, known risks, and reviewer.

## Claim types
- descriptive: characterizes an observed distribution or association;
- predictive: forecasts an outcome on unseen data;
- causal: estimates an intervention or causal effect using a suitable design;
- mechanistic: proposes a process explaining an effect and requires evidence beyond association.

Keep the initial statement narrow enough to falsify. Do not edit the hypothesis after seeing final test results; create a new version or linked hypothesis instead.
