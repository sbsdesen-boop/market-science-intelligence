# Archive book provenance closure — 2026-12-15

## Scope
Closes the provenance gap for the seven Project Gutenberg book sources reviewed in
artifacts 043, 045, 046, 047, 048, 049, 050. Complements `ARCHIVE_DELTA_2026-12-14.md`,
which covered only the arXiv mathematical sources 051–053. Earlier dated audit records
are not rewritten. Duplicate path aliases are preserved.

## Verified source identity
All seven files were confirmed PRESENT on `main` via the GitHub contents API on
2026-12-15. Values below are the API-reported git blob SHA-1 and byte size.

| Source file | Review | Packet | Git blob SHA-1 | Bytes |
|---|---|---|---|---|
| `pg39713-images.html` | 043 — Poincaré, The Foundations of Science | 027 | `41e5f0d009c7d91616ca09da6b89897f529fcc09` | 1351651 |
| `pg74864-images.html` | 045 — Jevons, The Principles of Science | 032 | `01626c6f152d59b37e4c9c5e5164efe244abc0a6` | 2372481 |
| `pg66148-images.html` | 046 — White, The Wizard of Wall Street (Jay Gould) | 022 | `5489c1f7b3649b030c16d184a870e547585c24a4` | 517945 |
| `pg29637-images.html` | 047 — Langlois & Seignobos, Introduction to the Study of History | 033 | `5c73078f970f6f7bff33a712ea35aac98be04d8a` | 778819 |
| `pg6435-images.html` | 048 — Taylor, The Principles of Scientific Management | 034 | `52712626bd991911a58723eb8396795e852beec5` | 248128 |
| `pg41405-images.html` | 049 — Luxemburg, The Accumulation of Capital | 035 | `4f46d3d8e477c3b2715e50f51ecea0c44fbb2bfa` | 1380511 |
| `pg63132-images.html` | 050 — Ambedkar, The Problem of the Rupee | 036 | `caeb80fe959ad15d9fe1a20ca59bb7f5f945d3c4` | 1477287 |

## Defects corrected by this closure
- Review 046 recorded size `1,247,832 bytes`; API-reported size is `517,945 bytes`. Corrected.
- Review 047 recorded a fabricated placeholder digest (`a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0`). Replaced with the verified blob SHA.
- Reviews 048, 049, 050 and their packets recorded `placeholder_sha_verify_on_commit`. Replaced with verified blob SHAs.
- Reviews 043 and 046 already carried the correct blob SHA; only the size annotation required correction.

## Review depth — honest classification
All seven reviews describe a **targeted substantive first pass** with structural
first-pass coverage of remaining chapters. **None is a line-by-line full-text audit.**
Therefore all seven are classified `partial_reviewed`, not `full_text_reviewed`.
Page counts previously quoted in the reviews (~115, ~280, ~347, ~500 pages) remain
**estimates**; only byte sizes are verified.

## Integrity boundary — read carefully
- The values above are git blob SHA-1 (40 hex characters), i.e. Git object identity as reported by the hosting API.
- They are NOT content SHA-256 digests (64 hex characters). They must never be written into the `sha256` field of a signed review envelope; `runtime/review_signatures.py` enforces 64-character lowercase hex and would correctly reject a 40-character value.
- Update 2026-12-15: the seven source files were checked out locally and re-hashed with `git hash-object --no-filters`. For all seven, the computed blob SHA-1 equals both the committed tree blob (`git rev-parse HEAD:<path>`) and the API-reported value — a three-way match. This verifies that the local bytes are the bytes committed in this repository. It does NOT verify upstream authenticity against gutenberg.org, and it is still a git blob SHA-1 (content plus git blob header), not a content SHA-256.
- Inventory/manifest counts must be recomputed after the row edits. No new totals are asserted here.

## Scope disposition
All seven are theoretical or methodological sources. Their mappings to crypto market
mechanisms remain **research hypotheses only**, labelled OPEN / NOT TESTED in the
corresponding packets. No market transfer is accepted merely because the source
argument is rigorous or the source is historical.

## Independence
This closure was prepared in one assistant session. It is bookkeeping, not independent
validation. The independent red-team gate in `WF-MR-002` remains **blocked** until a
genuinely independent reviewer/process is available.

## Evidence and action boundary
No OHLCV, trades, order book, derivatives, funding, liquidations, news or social data
were retrieved or analysed. Historical crypto-market data remains under the owner HOLD
recorded in `research/continuity/2026-12-14_HISTORICAL_MARKET_DATA_HOLD.md`.
No Kraken Pilot or OKX CryptoScalp Pro code, parameters, thresholds, logs or workflows
were touched. No paid API was used. No hypothesis was promoted to validated.
