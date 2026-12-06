# MSI Archive Curation Record — 2026-12-06

## Scope inspected
The uploaded full arşiv.rar was inspected as a conversation/report package. It is separate from the user's 9 GB E:\Kripto_Projeleri directory. Nested MSI packages were found inside rapor vs.rar:

- MSI_Source_Inventory_Seed_v1.zip — 4,730 bytes; SHA-256: 76db3b9a908b6520b72113189c715e112d1c2e52ce413fffe7f0b3b16717e12b.
- MSI_v1_Project_Foundation.zip — 11,682 bytes; SHA-256: 2fa47cf26ff28676a77ad422414c839d8e4d5f35ae2f512a858b137d266dfe59.

The source seed contains a README, source acquisition plan and 15-row candidate CSV. The foundation package contains a README, source and hypothesis schemas, governance documents, three templates, a proposed 30-day plan, repository blueprint and a JSON-validation workflow.

## Imported into MSI
- Agent operating model and task/handoff contract.
- Agent permission boundaries and human approval requirements.
- Agent deployment plan, explicitly marked proposed and not live.
- Initial source acquisition plan.
- Original 15-row candidate source inventory, retained in staging with legacy IDs.
- Experiment-report, thinker-case-study and advisory-brief templates.
- This curation record.

## Reconciliation decisions
1. Current MSI source and hypothesis schemas were retained. Schemas in the archived foundation are older, incompatible drafts and did not overwrite current schemas.
2. Seed CSV IDs use MSI-... and do not match the current SRC-... convention. The CSV is a staging artifact; its IDs are not canonical source IDs.
3. Eight provider/API entries overlap with providers already represented in the canonical source registry (OpenAlex, Crossref, FRED, BIS, IMF, World Bank, OECD and SEC). Enrich existing provider records rather than creating duplicate identities.
4. Seven specific people/literature references remain candidates: James Simons testimony, Edward Thorp's website and book, Shannon's 1948 paper, Kahneman & Tversky's 1979 paper, the 2024 sentiment/volatility paper and the 2025 social-media working paper. Publication metadata, corrections, rights and suitability need individual review before canonical registration or full-text ingestion.
5. The 30-day plan and source seed are historical proposals, not evidence those tasks were completed.
6. The archived repository blueprint and old schemas were not copied over because current MSI already has a newer architecture, metadata conventions and schemas.

## Excluded / kept separate
- Momentum Radar roadmaps and event archives remain in their own project. Cross-project references require explicit IDs, a documented reason and provenance.
- OKX CryptoScalp Pro code, settings, logs and outcomes remain separate and are not imported into MSI.
- The separate 9 GB E:\Kripto_Projeleri directory was not part of this uploaded conversation/report package and was not inspected here.
- No credentials, private keys, access tokens or personal identifiers were intentionally imported.

## Validation and limitations
Nested archives and MSI package members were read. This curates the MSI-specific material found in the uploaded conversation/report archive; it does not claim every file in the separate 9 GB project directory has been inventoried. Candidate source records have not been externally re-verified in this pass.
