# Initial Candidate Source Inventory

The accompanying CSV is the original 15-record candidate seed recovered from the uploaded archive. It is a staging inventory, not blindly merged into the canonical registry.

## Provenance
- Parent archive: full arşiv.rar
- Nested member: rapor vs.rar
- Source package: MSI_Source_Inventory_Seed_v1.zip
- Original file: MSI_Source_Inventory_Seed_v1/sources/source_registry_seed.csv
- SHA-256 of original CSV: 3259a4efa474044f71cb8fcb84b6c72e5cdc79e5aea9078db463059d55186ad6
- Original rows: 15
- Package status: candidate inventory; no full-text ingestion; preliminary rights notes only.

## Reconciliation
The seed contains 15 candidate records. Eight are provider/API entries for providers already represented in the canonical MSI registry (OpenAlex, Crossref, FRED, BIS, IMF, World Bank, OECD and SEC). Enrich existing provider records rather than creating duplicate provider identities.

Seven specific people/literature references remain candidate items: James Simons testimony, Edward Thorp's official website and book, Shannon's 1948 paper, Kahneman & Tversky's 1979 paper, a 2024 sentiment/volatility paper and a 2025 social-media working paper. Publication metadata, corrections, rights and suitability require individual review before canonical registration or full-text ingestion.

The CSV preserves original seed IDs and wording. Legacy IDs do not conform to the current SRC-... convention and must not be used as canonical MSI source IDs.

## Next review
Resolve DOI/URL metadata, publication and correction status, rights/terms, and suitability. Create canonical source records only after review. No paper or book full text is included or approved by this inventory.
