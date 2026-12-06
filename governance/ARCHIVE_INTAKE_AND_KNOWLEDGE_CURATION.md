# MSI Archive Intake & Knowledge Curation Policy
**Version:** 1.0  
**Date:** 2026-12-06  
**Status:** Initial policy

## Purpose
Bring useful historical conversations, project archives, research documents, and datasets into MSI without turning the knowledge base into an unsearchable file dump. Intake is staged, provenance-preserving, rights-aware, and reversible.

## Core rule
**Ingest broadly into a quarantine/staging inventory; curate selectively into the canonical knowledge base.** An uploaded archive is not automatically trusted, approved, or incorporated as fact.

## 1. Intake classes
| Class | Examples | Default handling |
|---|---|---|
| MSI conversations | Research questions, decisions, hypotheses, validation discussions | Extract decisions, hypotheses, evidence links, unresolved questions and chronology |
| Research literature | Papers, books excerpts where permitted, official reports, datasets | Preserve bibliographic metadata and lawful source references; extract limited research notes |
| Market data | OHLCV, trades, listings/delistings, macro series | Keep raw immutable; profile schema/grain/time/coverage before analysis |
| Project documentation | Architecture, roadmaps, specifications, changelogs | Version, date, project tag and reconcile conflicting revisions |
| Operational/bot archives | Bot source, configs, logs, credentials | Keep separate from MSI; no automatic import or modification |
| Personal/private material | Emails, identifiers, credentials, private conversations | Exclude unless specifically authorized and necessary; redact secrets |

## 2. Large archive handling
1. Do not upload a monolithic archive until the container format, file count, total uncompressed size, and content categories are known.
2. Create an inventory first: file path, extension, size, modified time, archive member path, and (where feasible) SHA-256 hash.
3. Check for nested archives, duplicate files, corrupted entries, encrypted/password-protected items, and extreme compression ratios.
4. Split into logical batches only after inventory (for example: conversations, research papers, market data, project docs).
5. Process one representative sample from each class before bulk extraction.
6. Preserve original files in a read-only source area; extracted text and normalized records are derivatives with links back to originals.
7. Avoid sending credentials, API keys, private keys, passwords, session cookies, identity documents, or unrelated personal data. Secrets found in archives must be excluded and treated as exposed; rotate them if they may have been shared.

## 3. Conversation archive extraction
For each conversation record, retain where available: conversation ID and message IDs; created/updated timestamps and original timezone; role/speaker and message order; project/workspace label; attachments and original filenames/references; source archive path and content hash; extraction tool/version and extraction timestamp.

Derived knowledge records should be separated into decisions and rationale; hypotheses (including rejected/failed hypotheses); verified findings with exact source references; unresolved questions and data gaps; methods, definitions, and project constraints; action items and status history.

Do not treat assistant-generated statements as verified facts merely because they appear in a transcript. Verify claims against cited primary sources or data. Preserve contradictions and chronology rather than silently merging versions.

## 4. Research-document processing
For each document, capture title, author/publisher, publication date, URL/DOI where available, source archive path, checksum, document version, language, page count, rights/terms status, and extraction quality. Keep quotations short and within applicable copyright limits. Prefer summaries, structured notes, and references over storing full copyrighted text in the canonical repository.

## 5. Market-data processing
Before analysis, document provider, venue, market type, instrument/symbol and quote currency; timestamp units, timezone, candle boundary and interval; data grain, volume definition/unit, adjustment methodology; first/last timestamp, expected/observed rows, missing intervals; duplicates, invalid OHLC relationships, nulls, outliers and revisions; licensing, redistribution and retention conditions.

Raw provider datasets must remain distinct. Do not merge venues, quote currencies, spot and derivatives, or base-volume and quote-notional fields without explicit transformations and retained lineage.

## 6. Trust and evidence labels
- verified: supported by inspectable primary evidence or reproducible calculation
- supported_secondary: supported by a credible secondary source, primary confirmation pending
- hypothesis: testable interpretation, not established
- unverified: source or evidence insufficient
- contradicted: conflicts with stronger evidence; retain the conflict record
- historical_context_only: useful background, not a current fact

Conversation content alone is not sufficient to label an empirical market claim verified.

## 7. Project separation
MSI, Momentum Radar, and OKX CryptoScalp Pro remain distinct projects. Shared source material may be cross-referenced only with explicit project tags and a documented reason. No OKX bot code, parameters, logs, credentials, or execution workflows are imported into MSI by default.

## 8. Canonical storage design
- intake/manifests/ — archive inventories, checksums, batch manifests
- intake/staging/ — temporary extracted derivatives, not canonical knowledge
- knowledge/conversations/ — curated decision/hypothesis/findings records
- knowledge/literature/ — bibliographic records and research notes
- markets/datasets/ — dataset metadata and data contracts; large raw data stored outside Git
- reports/ — durable synthesis and audit reports

GitHub is for code, schemas, manifests, small metadata and curated notes. Large raw datasets and full-text archives belong in appropriately secured object storage or a dedicated database, subject to provider terms. Do not commit multi-gigabyte files or private data to Git.

## 9. Intake acceptance checklist
- [ ] Archive owner and intended purpose are clear
- [ ] Project classification is assigned
- [ ] File inventory and uncompressed size are known
- [ ] Duplicate/corruption/encryption checks completed
- [ ] Secrets and unnecessary personal data excluded
- [ ] Rights and platform terms reviewed
- [ ] Representative sample extraction quality checked
- [ ] Provenance and hashes preserved
- [ ] Contradictions and unknowns retained
- [ ] Canonical knowledge is curated separately from raw staging

## 10. Initial recommendation
Start with MSI conversations and the existing research/roadmap documents, then add scientific literature and market-data archives in separate batches. Inspect the 9 GB archive's manifest before deciding whether any of it belongs in MSI. Do not upload the OKX project archive as part of the MSI knowledge base; keep it isolated unless a narrowly scoped, non-operational research question justifies a reference.
