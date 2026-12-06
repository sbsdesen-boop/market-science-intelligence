# Source Registry

The registry is the canonical index of research sources. A registry entry describes a source; it does not certify that every item from that source is reliable, licensed for redistribution, complete, or suitable for a particular study.

## Workflow
1. Add a candidate with a stable MSI source ID.
2. Verify the canonical URL, publisher, source type, coverage, and access method.
3. Review license, terms, privacy, rate limits, and redistribution restrictions.
4. Record retrieval date and a reliability rationale based on the intended use.
5. Mark the review state only after the checks are completed.
6. Revisit sources when endpoints, terms, coverage, or methodology change.

## Review states
- `candidate_unreviewed`: discovered but not yet assessed.
- `metadata_checked`: identity and metadata checked; rights/fitness may remain open.
- `rights_reviewed`: access and use restrictions reviewed for the intended workflow.
- `approved_for_research`: approved for a specified research use, not universally authoritative.
- `restricted`: use limited by terms, privacy, licensing, or other constraints.
- `deprecated`: no longer recommended; preserve history and reason.

## Registry files
- `registry/sources.json`: source records.
- `../schemas/source.schema.json`: JSON Schema for validating records.

Unknown information must be null or explicitly marked unknown. Do not infer a license from free website access.
