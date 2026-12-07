# MSI Knowledge Library — Seed Register v0.1

Date: 2026-12-07
Status: candidate records; not yet independently reviewed
Scope: Momentum Radar / MSI research only. This register stores metadata and short research notes, not copyrighted source text or restricted exchange datasets.

## Operating rule

A source can generate a question; it cannot validate a Momentum Radar signal by prestige alone. Keep four layers separate:
1. What the source explicitly says (with page/section/timecode locator).
2. Our interpretation.
3. A falsifiable hypothesis and preregistered test.
4. Empirical result from project data, including negative controls and independent review.

Do not upload complete books, paywalled papers, interview transcripts, or proprietary datasets. Store bibliographic metadata, lawful short notes, links, locators, and our own original analysis. Check the actual access and license terms before downloading or redistributing any source.

## Seed sources

| source_id | Source | Type / evidence class | Initial use | Status |
|---|---|---|---|---|
| MSI-KNOW-001 | James Simons, U.S. House testimony on hedge funds, 13 Nov 2008 | First-hand testimony / primary | Understand the publicly described quantitative research process and operating context; do not infer proprietary Medallion rules | Candidate; verify official copy and page locators |
| MSI-KNOW-002 | MIT Sloan, James Simons interview, “Math, Money and Philanthropy” | Interview / first-hand statements | Research culture, mathematical background, model-driven investing; attribute claims to speaker | Candidate; verify date and exact passages |
| MSI-KNOW-003 | Simons Foundation, Jim Simons career interview/history | Institutional profile / mixed first-hand and editorial | Career chronology and research culture; cross-check biographical claims | Candidate; inspect page and cited sources |
| MSI-KNOW-004 | Bailey et al., “The Probability of Backtest Overfitting” (2017) | Research paper | Multiple testing and backtest-overfitting controls; assess suitability before adopting CSCV | Candidate; obtain full bibliographic metadata and method details |
| MSI-KNOW-005 | Bailey et al., “Backtest Overfitting in Financial Markets” (2016) | Research paper | Explain false discoveries from repeated strategy selection | Candidate; verify publication version and locator |
| MSI-KNOW-006 | Marcos López de Prado, *Advances in Financial Machine Learning* | Copyrighted book / secondary technical source | Feature engineering, validation, financial ML pitfalls; chapter-level notes only | Candidate; no book-text ingestion |
| MSI-KNOW-007 | Larry Harris, *Trading and Exchanges: Market Microstructure for Practitioners* | Copyrighted academic/professional book | Spread, liquidity, order types, market microstructure and execution-cost concepts | Candidate; chapter-level notes only |
| MSI-KNOW-008 | Ernest P. Chan, *Algorithmic Trading: Winning Strategies and Their Rationale* | Copyrighted technical book | Strategy research workflow and implementation pitfalls; independently test all claims | Candidate; chapter-level notes only |
| MSI-KNOW-009 | Gregory Zuckerman, *The Man Who Solved the Market* | Copyrighted reported biography | Context and reported history of Renaissance; secondary narrative, not proof of proprietary methodology | Candidate; no book-text ingestion |

## Initial public references

- U.S. House testimony: https://oversightdemocrats.house.gov/imo/media/doc/migrated/20081113120509.pdf
- MIT Sloan profile/interview: https://mitsloan.mit.edu/ideas-made-to-matter/quant-pioneer-james-simons-math-money-and-philanthropy
- Simons Foundation career profile: https://www.simonsfoundation.org/news/simons-foundation-chair-jim-simons-on-his-career-in-mathematics/
- Bailey et al. (2017): https://escholarship.org/uc/item/4w1110bb
- Bailey et al. (2016): https://escholarship.org/uc/item/4hn4t174
- Wiley — *Advances in Financial Machine Learning*: https://www.wiley.com/en-us/Advances+in+Financial+Machine+Learning-p-9781119482086
- Oxford University Press — *Trading and Exchanges*: https://global.oup.com/academic/product/trading-and-exchanges-9780195144705
- Wiley — *Algorithmic Trading*: https://www.wiley.com/en-us/Algorithmic+Trading-p-9781118460146
- Gregory Zuckerman author/books page: https://gregoryzuckerman.com/

## Extraction and acceptance checklist

A source record may move from candidate to screened only after:
- exact title, author/speaker, publisher/venue, date, edition/version, URL/DOI/ISBN checked;
- primary/secondary/tertiary status assigned;
- access and reuse terms recorded;
- exact passage/page/section/timecode located;
- faithful short summary separated from interpretation;
- limitations and counter-evidence noted;
- linked hypothesis has a falsifiable outcome, timeframe, universe, controls, and analysis plan;
- a reviewer other than the extractor checks the citation and summary.

No source in this seed register is yet accepted as empirical evidence for a crypto-market signal.


## Canonical source-registry crosswalk (2026-12-07)

The following MSI source IDs were added to `sources/registry/sources.json`. They remain `candidate_unreviewed`; this crosswalk does not verify their contents, exact dates, reuse rights, or bibliographic metadata.

| Seed register ID | Canonical registry ID | Current state |
|---|---|---|
| MSI-KNOW-001 | SRC-SIMONS-TESTIMONY-001 | candidate_unreviewed |
| MSI-KNOW-002 | SRC-MIT-SIMONS-001 | candidate_unreviewed |
| MSI-KNOW-003 | SRC-SIMONS-FOUNDATION-001 | candidate_unreviewed |
| MSI-KNOW-004 | SRC-BAILEY-POBO-001 | candidate_unreviewed |
| MSI-KNOW-005 | SRC-BAILEY-BOF-001 | candidate_unreviewed |
| MSI-KNOW-006 | SRC-LOPEZDEPRADO-BOOK-001 | candidate_unreviewed |
| MSI-KNOW-007 | SRC-HARRIS-BOOK-001 | candidate_unreviewed |
| MSI-KNOW-008 | SRC-CHAN-BOOK-001 | candidate_unreviewed |
| MSI-KNOW-009 | SRC-ZUCKERMAN-BOOK-001 | candidate_unreviewed |

Next Knowledge tasks should verify each record's exact title, authors/speaker, publication or interview date, primary/secondary classification, current access/reuse terms, and a page/section/timecode locator. Until that work is reviewed, these records are discovery leads only.
