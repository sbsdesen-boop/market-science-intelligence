# MSI specialist evidence pipeline (prototype)

This increment adds bounded task contracts and deterministic handlers for the six specialist roles.

## Specialist roles

- `market`: supplied market-data contract and OHLCV coverage metadata; no bulk download or trading.
- `science`: classifies task-supplied research records as CONFIRMED, HYPOTHESIS, or UNVERIFIED; no live literature retrieval.
- `news_event`: registers supplied events with UTC timestamps; temporal proximity is not causality.
- `social_intelligence`: accepts only task-supplied observations when both `collection_authorized` and `source_terms_confirmed` are true; performs no collection or scraping.
- `validation`: performs the existing bounded structural/evidence-linkage review; signed human finalization remains a separate gate.
- `advisor`: separates records whose input labels say PASS from unresolved/rejected records; no trade instruction.

## Execution status and limitations

Handlers are deterministic and evidence-input-only. They do not make network calls, invoke an LLM, fetch exchange data, read social accounts, or perform trades. A handler output is an artifact submitted for independent review, not a verified scientific conclusion. The Advisor does not treat the input's `validation_status=PASS` label as authenticated. It reports those labels as claims from the task input; it does not inspect signed review receipts. The queue's signed review gate remains authoritative for task completion and downstream handoff.

The support roles `knowledge`, `research_orchestrator`, and `people_thinkers` have explicit role contracts. Orchestrator/behavioral task types are contract declarations only until reviewed handlers are implemented. This is a prototype increment, not production agent deployment.
