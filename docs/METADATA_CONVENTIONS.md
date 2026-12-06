# Metadata and Time Conventions

## Identifiers
Use stable, non-recycled IDs:
- sources: `SRC-...`
- hypotheses: `HYP-...`
- experiments: `EXP-...`
- reports: `RPT-...`
- datasets: `DS-...`

## Time
- Store timestamps in ISO 8601 UTC with a trailing `Z`.
- Preserve original source timezone and timestamp when it differs from UTC.
- Distinguish publication time, event time, retrieval time, and ingestion time.
- Never silently convert date-only observations into exact timestamps.

## Unknown values
Use JSON null for unknown/not available values. Use a separate status or note to distinguish unknown, not applicable, and not yet checked where needed. Do not invent values to satisfy a schema.

## Provenance
Every derived dataset or result should link to input source IDs, retrieval timestamp, transformation/version, and any known exclusions. Preserve the original source reference where lawful.

## Units and market identifiers
Record units, currency, venue, instrument identifier, contract type, and market/session conventions. Never assume similarly named symbols across venues represent the same instrument.
