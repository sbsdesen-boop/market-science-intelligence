# BK-002 — Claim-to-Source Traceability Register v0.1

**Date:** 2026-12-10  
**Role:** Knowledge & Data Provenance  
**Status:** PARTIAL / SOURCE-REVIEW TRACEABILITY; NOT PRIMARY-PAGE AUDIT  
**Execution:** Prepared from existing GitHub source-review records and governance files. No independent agent runtime was run. No market data was acquired or tested.

## 1. Purpose and evidence boundary

This register links the claims used in the five-source synthesis and the adjacent methods/rights statements to the exact archived source file, bibliographic identity, review scope, and the best locator currently recorded.

Three layers are kept separate:
1. **Original-source claim:** what the historical author or official publisher/maintainer said.
2. **Review-record claim:** what the existing project review says the source contains.
3. **Momentum Radar interpretation:** a modern research translation or hypothesis.

A review note is not a substitute for the original passage. Where the review record has chapter/section but no page, this register marks the locator as incomplete. No page number, quotation, edition detail, licence permission, or causal claim is inferred.

## 2. Claim-to-source matrix

| Claim family / claim IDs | Original source and exact archive object | Locator available in review record | Review depth and provenance | MR interpretation status | Missing verification |
|---|---|---|---|---|---|
| Exchange governance, transaction visibility, short selling, rumours/manipulation, concentration, leverage and disclosure (K01–K10) | Otto H. Kahn, *The New York Stock Exchange and Public Opinion* (1917); `research/book_archives/pg29379-images.html`; source blob `67f801c9e0a19c33965deae799e7e4ea01fdfa34`; review `FULLTEXT_REVIEW_001_KAHN_1917.md` | Review has claim IDs K01–K10 and topical sections; no stable printed-page locator recorded for each claim | Full HTML text reviewed; historical institutional speech, NYSE-published; speaker had direct institutional interest | Kahn's statements are historical source claims, not verified facts about actual NYSE effectiveness; crypto translations remain hypotheses | Match each K-ID to original HTML heading/paragraph and printed page; independently corroborate institutional claims using non-NYSE sources |
| Speculative cycle, public attention vs effective position, expectations/news surprise, support/resistance, analyst bias (Selden) | G. C. Selden, *Psychology of the Stock Market* (1912), Ticker Publishing Company; `pg75570-images.html`; blob `030064106f7261a3122a0dc2a464b2e634e0a5f7`; review `FULLTEXT_REVIEW_002_SELDEN_1912.md` | Preface; Ch. I “The Speculative Cycle” pp. 9–26; Ch. II “Inverted Reasoning and Its Consequences” pp. 27–38; review continues chapter-by-chapter | All eight chapters, preface, contents and transcriber notes inspected; practitioner text, no reproducible dataset/statistical identification | Attention ≠ position/order flow; headcount ≠ capital/impact; event ≠ surprise. Cycle sequence is stylized, not universal | Page-level mapping for every claim beyond the first chapters; compare each quoted/attributed proposition to original HTML and printed page; check cited examples |
| Funding/liquidity network, intermediary access, collateral, maturity and stress convertibility (Straker) | F. Straker, *The Money Market*, 3rd ed. (1920; first published 1904), Methuen, London; `pg61605-images.html`; blob `32f8c80d8f42cc82e417b24b0a7aff822f47c1b3`; review `FULLTEXT_REVIEW_003_STRAKER_1904.md` | Chapter-level map; all 14 chapters and Appendix “The Gold Reserve”; examples often 1902–1903 | All 14 chapters and appendix inspected; historical British money-market textbook/practitioner account, not econometric study | System funds, participant-accessible funds, accounting liquidity and stress-executable liquidity are distinct analytical constructs; crypto mapping is not identity | Exact page/paragraph anchors for each mechanism; verify selected historical episodes against independent histories; retain third-edition/older-example distinction |
| Speculative cycles, credit conditions, asset-group divergence, event/fragility, periodicity caution, staged advance/decline (Gibson GIB-01–GIB-18; hypotheses GIB-H1–H7) | Thomas Gibson, *The Cycles of Speculation* (1907), The Moody Corporation, New York; `pg75687-images.html`; blob `e5f30a42345ce7f724723b40d28fc44b4ac7b18b`; review `FULLTEXT_REVIEW_004_GIBSON_1907.md` | Claim register identifies Ch. II, III, IV, V, VI, VII and named supplementary sections; per-claim locators in review table | Full HTML text inspected and first-pass claims coded; historical practitioner synthesis, selected episodes/experience, no modern empirical validation | Regime/breadth and multi-horizon ideas are hypotheses; fixed periodicity and universal stage sequence are not established | Page-level anchors and original passage audit for each GIB ID; verify historical data/charts and author's examples independently |
| Capital allocation, banking machinery, underwriting/inventory, weak public demand, reputation, cross-border capital (Withers WIT-01–WIT-14) | Hartley Withers, *International Finance* (1916); archived source and blob recorded in `FULLTEXT_REVIEW_005_WITHERS_1916.md` | Eight chapters: Capital and its Reward; Banking Machinery; Investments and Securities; Finance and Trade; Benefits/Evils of International Finance; Nationalism; Remedies and Regulations. Review claim IDs WIT-01–WIT-14 | Structured first-pass critical full-text survey; explicitly not line-by-line scholarly review | Underwriting inventory and intermediary-supported activity are source-derived mechanisms to investigate, not proof of crypto market-maker inventory or organic-demand absence | Reopen exact review and source HTML to capture source blob, edition/publisher and page/section locators per WIT ID; verify selected claims independently |
| Theory/fact discipline, ceteris paribus, shifts vs movements, marginal conditions, averages vs margins, risk-bearing/capital (HEN-01–HEN-14; HEN-H1–HEN-H5) | Hubert D. Henderson, *Supply and Demand* (1922), with J. M. Keynes introduction; `pg10612-images.html`; blob `d9bd624b4263f83f66e46bbe93fb36cd7a44f36d`; review `FULLTEXT_REVIEW_006_HENDERSON_1922.md` | Keynes introduction; Ch. I §§1–4; Ch. II §§1–7; further chapter-level structure in review | Structured partial/first-pass survey using representative passages; not paragraph-by-paragraph full reading | Marginal economic analysis is a conceptual lens, not a direct order-book metric or proof of marginal price impact | Page/paragraph anchors for all HEN IDs; verify diagrams and remaining chapters before treating synthesis as comprehensive |
| Forecast workflow, benchmarks, residual diagnostics, prediction intervals, genuine forecast evaluation and rolling-origin CV | Rob J. Hyndman & George Athanasopoulos, *Forecasting: Principles and Practice*, 3rd ed. (2021), OTexts; `https://otexts.robjhyndman.com/fpp3/toolbox.html`; review `FULLTEXT_REVIEW_010_HYNDMAN_ATHANASOPOULOS_2021_CH5.md` | §§5.1–5.10; specifically 5.1, 5.2, 5.4, 5.5, 5.8, 5.10 | Targeted chapter review only; not full-book review | Methodological guidance is source-derived; crypto target definitions and proposed tests are MR interpretations | Recheck live online edition/version and record access date/version; map each principle to exact subsection and retain online-page volatility |
| Dataset format, publication cadence, schemas, checksums, corrections | Binance Public Data repository README; URL in `reports/WF-MR-001_SOURCE_PROVENANCE.md` | README sections as cited in provenance note; exact section anchors not yet recorded | First-party repository documentation; technical descriptions, not permission by themselves | Schema/volume distinctions inform provenance; completeness and correctness still require separate checks | Record exact README commit/version and line/section anchors; confirm current revision before any acquisition |
| Vision dataset terms and permitted-use categories | Binance Vision Dataset Terms v1.0, last updated 2026-08-26; URL in `reports/WF-MR-001_SOURCE_PROVENANCE.md` | Clauses 3.1–3.4 and 4.1–4.5 as cited by existing provenance note | First-party dataset terms; terms interpretation is not legal advice | Applies to described Vision datasets only; must not be generalized to Binance Spot API or other endpoints | Re-open exact terms revision; capture immutable commit/hash and exact clause text; obtain legal/source-owner clarification for any scope beyond the cited personal non-production category |
| Clarification of purely private personal non-production historical research/backtesting | Binance Public Data issue #502; maintainer response dated 2026-11-05; URL in provenance note | Issue #502 maintainer response; response text is the locator | First-party repository maintainer statement in public issue; not a separately executed enterprise licence | Narrow clarification only; does not create blanket API permission or cover commercial/live execution, signal distribution, resale or unrelated endpoints | Preserve exact comment permalink and author identity/role; recheck issue status/context; seek written licence for any expanded purpose |
| Kraken OHLCVT schema and sparse intervals | Official Kraken support documentation, referenced in `markets/OHLCV_PILOT_RIGHTS_AND_PREFLIGHT_v0.1.md` | Article locator not embedded in that file's excerpt | Official technical documentation; format facts only | Missing intervals mean no trades in archive semantics, not necessarily zero-filled candles; this does not grant retention/reuse rights | Add exact canonical article URL/version/access date and source-specific terms; separate schema confirmation from rights decision |
| Massive historical access/entitlement | Prior connector probes summarized in `markets/OHLCV_PILOT_RIGHTS_AND_PREFLIGHT_v0.1.md` | Prior probe records; not an authoritative public licence statement | Prior access outcomes, not a complete terms review | Historical entitlement failures do not determine all future rights or product entitlements | Recheck current plan entitlement, terms, retention, derived-output and redistribution clauses before any use |

## 3. Bibliographic and review-depth register

| Source | Edition / publication facts currently recorded | Review status | Confidence in identity vs claim coverage |
|---|---|---|---|
| Kahn | 1917 speech; NYSE-published; delivered 24 Jan 1917 according to review | Full HTML reviewed | Identity: high within review record; claims: variable, institutional-interest caveat |
| Selden | Ticker Publishing Company, New York, 1912; Project Gutenberg #75570; LOC catalog item 12018135 cited | All eight chapters + preface inspected | Identity: high within review record; claims: practitioner observations, not statistical evidence |
| Straker | First published 1904; third edition 1920 inspected; Methuen, London; Gutenberg #61605 | 14 chapters + Gold Reserve appendix inspected | Identity: high within review record; historical examples often refer to 1902–03 |
| Gibson | The Moody Corporation, New York, 1907; Gutenberg #75687 | Full HTML first-pass claim coding | Identity: high within review record; claim coverage first-pass, not systematic |
| Withers | 1916; eight-chapter book on City of London/international finance | First-pass critical survey | Identity: recorded; exact source hash/page map must be reopened and captured |
| Henderson | 1922; Keynes introduction; Gutenberg #10612 | Structured representative-passage survey of introduction and ten chapters | Identity: high within review record; incomplete full-text coverage |
| FPP3 | 3rd edition, 2021; OTexts online book | Targeted chapter reviews 007–010; review 010 covers Ch.5 §§5.1–5.10 | Identity: high; online source is mutable; not a full-book review |

## 4. Cross-source attribution and overreach controls

1. **Attention vs position:** Selden/Kahn provide historical arguments; neither provides modern actor-level crypto holdings. Do not label social attention as executed demand.
2. **Capital vs marginal flow:** Selden/Kahn's capital/headcount discussion is not equivalent to Henderson's marginal analysis or signed aggressive flow.
3. **Liquidity:** Straker/Withers discuss institutional funding and intermediation; L2 depth is only a market-display proxy, not a balance-sheet or stress-funding measure.
4. **Organic demand:** Withers' underwriting examples do not establish that a modern market-maker-supported crypto move is artificial. Actor inventory and beneficial ownership may remain latent.
5. **Cycles/phases:** Selden/Gibson narratives do not establish universal phase order, periodicity or reproducible labels.
6. **News causality:** historical claims that events can expose fragility do not show that a particular modern news item caused a move. Publication, event, revision and ingestion times must be separated.
7. **Marginal price impact:** Henderson's economic marginal concepts do not directly specify trade-level price impact; executable depth and signed flow would be required for a modern operational proxy.
8. **Forecast methodology:** FPP3's benchmark and rolling-origin principles do not validate any Momentum Radar feature; they govern later evaluation design.

## 5. Rights and source-lineage decisions

- Binance Vision terms and the Binance Spot API are separate source/endpoint decisions. The public maintainer clarification for Vision cannot be inherited by Spot API.
- Kraken technical schema documentation is not a licence. Retention, storage, analysis, derived output, publication and redistribution remain separate rights questions.
- Massive access/entitlement errors are not rights approval and are not proof of permanent lack of entitlement.
- Historical books in the archive may be public domain in the USA according to source metadata, but jurisdiction, edition, transcription and reuse scope still require source-specific review. A Project Gutenberg transcription is not automatically proof that every scan/edition is unrestricted in every jurisdiction.
- FPP3 is an online book that may be updated; preserve edition and access date for future reproducibility.
- No copyrighted full text is reproduced in this register; references point to repository source/review objects and official URLs.

## 6. Open gaps / next BK-002 actions

**P0 — before promoting any historical claim to “page-verified”:**
1. Reopen original archived HTML for each source and capture exact heading, paragraph context, and printed page where present.
2. Build per-claim locator rows for K01–K10, SELDEN chapter claims, STRAKER chapter claims, GIB-01–18, WIT-01–14 and HEN-01–14.
3. Capture Withers source blob SHA and exact bibliographic/title-page details in the review file.
4. Record exact immutable versions/commit SHAs for Binance README and Vision terms; preserve the issue #502 maintainer comment permalink.
5. Add exact Kraken support article URL and source-specific terms URL/version.
6. Resolve whether historical book source files, scans and transcriptions have jurisdiction-specific restrictions before republication or redistribution.

**P1 — quality and contradiction checks:**
- Compare every source claim with the review's critical limitation and counter-hypothesis; do not retain only supportive passages.
- Distinguish a source author's own assertion from later reviewer interpretation and from MR translation.
- Keep incomplete/representative review depth visible; Henderson and Withers must not be described as line-by-line complete.
- Preserve contradictions rather than force a unified causal story.

**P2 — after source locators are complete:**
- Feed the claim register to BK-005 for concept ontology and proxy-overreach review.
- Give the claim register to the user's separate human-review process; store that reviewer’s identity/signature and exact comments only when supplied. This artifact itself is not independent human validation.
- BK-009 remains NOT TESTED until a genuinely separate reviewer provides an auditable review.

## 7. Final status

- **Completed in this pass:** source/review object linkage, bibliographic identity and review-depth distinctions for the five historical authors plus Kahn and FPP3; initial official-source rights lineage separation.
- **Partially completed:** claim-to-source mapping at chapter/section and review-claim-ID level.
- **Not completed:** page/paragraph-level primary-text verification for every claim; immutable current terms snapshots; legal opinion; independent human validation.
- **No empirical work:** no OHLCV/trade/L2/derivatives/news/social data was acquired or tested.
- **No strategy work:** no signal, threshold, score or bot change was made.

**Disposition:** BK-002 is a useful first traceability register, but it is not a PASS and does not close BK-002. Keep status PARTIAL / OPEN until P0 locators and source-version snapshots are completed.
