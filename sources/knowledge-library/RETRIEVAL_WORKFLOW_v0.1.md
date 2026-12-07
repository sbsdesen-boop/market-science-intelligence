# MSI Knowledge Library — Retrieval Workflow v0.1

Date: 2026-12-07
Status: implemented metadata retrieval prototype; external full-text retrieval not implemented.

## Purpose

Knowledge workers can now retrieve candidate source records from the canonical local registry at `sources/registry/sources.json`. Retrieval is a discovery and routing step, not evidence acceptance.

## Task contract

Use a normal MSI task envelope with:
- `agent_role: knowledge`
- `task_type: KNOWLEDGE_LIBRARY_RETRIEVAL`
- one or more of `source_query`, `source_ids`, or `domains`
- optional `limit` from 1 to 20
- optional `approved_only: true` to restrict results to records explicitly marked `approved_for_research`

Example payload fields:

```json
{
  "task_type": "KNOWLEDGE_LIBRARY_RETRIEVAL",
  "source_query": "backtest overfitting",
  "domains": ["backtest_overfitting", "multiple_testing"],
  "limit": 10,
  "approved_only": false
}
```

## Output

The worker returns source ID, title, publisher, canonical URL, source type, domains, coverage, access method, terms, review state, reliability assessment, limitations, and notes. The canonical URL and source ID are attached as artifact provenance.

## Guardrails

- Retrieval reads only the checked-in registry file.
- It does not access the network, download full text, or ingest books or paywalled content.
- It does not infer copyright or usage permissions.
- It does not promote a candidate record to a reviewed state.
- Candidate and metadata-checked records must be presented with their actual state.
- A source statement must be tied to an exact page, section, paragraph, or timecode before it is used in a research claim.
- Practitioner accounts can generate hypotheses; they cannot establish a crypto-market signal without project data and controls.
- Knowledge outputs remain `review_required` until a separate Validation identity checks the artifact.

## Current seed coverage

The source registry contains general research/data discovery entries plus nine cross-linked practitioner, academic and book candidates from `SEED_REGISTER_v0.1.md`. All nine added seed records are `candidate_unreviewed`. Their titles, URLs and basic metadata were carried forward from the seed register and still require verification.

## Next implementation steps

1. Add citation/locator extraction notes as separate immutable records.
2. Add source-specific terms and access review with dated evidence.
3. Add approved research connectors one at a time, with per-source rate limits and retrieval snapshots.
4. Build a local SQLite/FTS index over metadata and lawful short notes only.
5. Add a literature-to-hypothesis task type that requires source IDs, exact locators, falsifiable outcomes, and negative controls.
