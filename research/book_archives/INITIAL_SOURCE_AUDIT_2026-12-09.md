# Momentum Radar — Book Archive Audit: Initial Source Inspection
Date: 2026-12-09
Status: IN_PROGRESS — metadata/structure inspection only; not a full-text review.

## Scope and integrity
Repository: sbsdesen-boop/market-science-intelligence
Directory: research/book_archives
README confirms that files are uploaded in small batches and that reading/review status must be tracked separately.
The pasted inventory report states 420 file entries (322 PDF, 95 HTML, 2 RAR, 1 Markdown) and warns that duplicate Git blobs exist. These counts are treated as a reported inventory, not independently re-enumerated in this audit.
No claim is made that all 420 entries or all source sentences have been read.

## Five directly re-fetched HTML sources
| Gutenberg ID | Work | Author | Blob SHA | Bytes | Initial content/structure observation |
|---|---|---|---|---:|---|
| pg56006 | One Thousand Ways to Make Money | Page Fox | b22cc6dbd12acb8c0fdc96fe7a36ee7dc16cda2b | 645,374 | HTML contains text and image tags; title and main heading verified. |
| pg57359 | The Logic of Chance | John Venn | 2f4cb07ec071d987bcb5d6eb47d80e4877a4602a | 1,184,119 | HTML contains text and image tags; title verified; two preface headings detected. |
| pg57628 | The Principles of Psychology | William James | c1599aab95d6ccb7cd393e82d68789cc6c65fe35 | 2,100,538 | HTML contains text and image tags; title and main heading verified. |
| pg59042 | The Stock Exchange | Charles Duguid | ca2cf49b307f998453c78942293f16b6bb5e0b35 | 268,165 | HTML contains text and image tags; title and main heading verified. |
| pg59844 | The Science of Getting Rich | Wallace D. Wattles | 546909f44b74f9879a3eade33cbf9c12e57f444d | 179,024 | HTML contains text and image tags; title and main heading verified. |

## Provisional thematic routing (title-level only; not conclusions)
- Probability, uncertainty, and inference: Venn, *The Logic of Chance*.
- Psychology and behavioral mechanisms: James, *The Principles of Psychology*.
- Market institutions, trading practices, and historical market structure: Duguid, *The Stock Exchange*.
- Business/wealth claims requiring claim-by-claim evidence scrutiny: Fox, *One Thousand Ways to Make Money*; Wattles, *The Science of Getting Rich*.

These are classification hints only. No trading rule, causal claim, or predictive edge is inferred from a title or historical text.

## Immediate research safeguards
1. Deduplicate by Git blob SHA, while preserving distinct editions/transcriptions and source provenance.
2. Distinguish machine-readable text, image-only pages, mixed HTML, OCR, and scanned PDFs.
3. Record per-source status: metadata checked, structure checked, text extracted, full text reviewed, claims coded, external evidence checked.
4. For each claim, capture exact passage/page, operational definition, mechanism, supporting evidence, counter-evidence, scope limits, and a falsification test.
5. Separate historical description, theoretical argument, empirical study, practitioner advice, and metaphysical/self-help assertion. They do not receive equal evidentiary weight.
6. Do not promote any idea into the Momentum Radar feature set until it has a measurable proxy, leakage-safe test, baseline comparison, and out-of-sample evaluation.

## Next work package
Obtain a complete path-level inventory and duplicate map for all entries; then process the archive in bounded batches, beginning with probability/statistics, market structure/microstructure, psychology/behavior, and volume/price/technical analysis. RAR contents must be separately enumerated before they count as reviewed sources.

## Audit conclusion
Five HTML files were successfully fetched from the repository and their metadata/structure inspected. This establishes that at least these five source artifacts are accessible and contain mixed text/image HTML. It does not establish full reading, the accuracy of their arguments, or completion of the archive review.
